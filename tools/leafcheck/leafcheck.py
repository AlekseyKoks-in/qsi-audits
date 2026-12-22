#!/usr/bin/env python3
"""leafcheck: do the copies, backups and signing histories of one validator key contradict each other?

    python3 leafcheck.py DIR [DIR ...]            the full report, for you: it names files
    python3 leafcheck.py --counts DIR [DIR ...]   counts only, safe to share: no file, key or host name
    python3 leafcheck.py --json DIR [DIR ...]     the full report for a script

Ethereum's post-quantum drafts give every validator a leanXMSS key. It signs once at each leaf of a tree, and two
different messages signed at one leaf may let anyone forge the key's signatures (RFC 10033, NIST SP 800-208). A signer
guards its own record of used leaves; it cannot see a second keystore on another host, an old export in a backup, or a
key that already signed on a test network. This tool compares the files you point it at. It also counts today's BLS
keys that are kept in more than one keystore, a habit worth settling before the keys change.

One file, Python 3.9 or later, standard library only. It opens files for reading, never asks for a password, decrypts
nothing, writes nothing and opens no network connection. Exit code: 0 nothing found, 1 something found, 2 not run.

Formats, as they stood on 22 December 2026 (the first four are drafts or a pre-release and may change):

* ERC-8519: keystore version 5 with "scheme": "leanxmss"; network and role in the path m/5326/3600/<chain>/<role>/<n>
* EIP-8310: also keystore version 5, but scheme and state are objects; leaf ranges reserved for signers that share a key
* EIP-8559: signing history, interchange version 6, with the leaf ranges each key has used
* tz-eth-signer v0.5.0-rc.1: its handover file, which records the same for one key under field names of its own
* EIP-3076: signing history of BLS keys, interchange version 5
* ERC-2335: keystore version 4, a BLS key

SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections import Counter, defaultdict
from collections.abc import Iterable
from dataclasses import dataclass, field
from typing import Any

__version__ = "0.1.0"
SIZE_MAX = 256 * 1024 * 1024  # a larger file is named, not read


LEAF_MAX = 2**32 - 1
# EIP-155 chain IDs, as ERC-8517's path writes them, and each network's genesis_validators_root, as the histories name
# it (eth-clients' metadata and Lodestar's packages/config/src/networks.ts, read 2026-12-22).
NETWORKS = {1: "mainnet", 560048: "Hoodi", 11155111: "Sepolia"}
ROOTS = {"4b363db94e286120d76eb905340fdd4e54bfe9f06bf33ff6cf5ad27f511bfe95": "mainnet",
         "212f13fc4df078b6cb7db228f1c8307566dcecf900867401a92023d7ba99cb5f": "Hoodi",
         "d8ea171f3c94aea21ebc42a1ed61052acf3f9209c00e4efbaaddac09ed9b8078": "Sepolia"}
ROLES = {"0": "validator", "1": "builder"}
# The leanXMSS key that ERC-8519 stores and that the registration contract of EIP-8483 verifies (ethereum/lean-xmss at
# 627950c): one tree of height 32, 80 hash chains of length 4, target sum 160.
REGISTERED = {"tree_height": 32, "dimension": 80, "winternitz_w": 4, "target_sum": 160}
REGISTERED_TEXT = "h=32, v=80, w=4, T=160"

_PATH = re.compile(r"^m/5326/3600/(\d{1,10})/(\d{1,10})/(\d{1,10})$")
_HEX = re.compile(r"^(?:0x)?([0-9a-fA-F]{40,})$")
_AUTHORITY = {"synchronized": "slashing-protection", "counter": "external"}

Leaves = tuple[tuple[int, int], ...]  # merged, sorted, both ends included


@dataclass(frozen=True)
class Reserved:
    signer: str
    first: int
    last: int


@dataclass(frozen=True)
class Keystore:
    file: str
    draft: str  # "ERC-8519" or "EIP-8310"
    key: str  # the public key in lower-case hex, or "uuid:..." when the file names none
    path: str = ""
    role: str = ""  # "validator", "builder", or "" when the path does not say
    chain: int | None = None
    parameters: str = ""
    index_mode: str = ""  # EIP-8310: "synchronized" or "counter"
    kdf: str = ""
    kdf_params: dict[str, Any] = field(default_factory=dict, compare=False)
    cipher: str = ""
    checksum: str = ""
    state_errors: tuple[str, ...] = ()
    reserved: tuple[Reserved, ...] = ()
    high_water: int | None = None
    share_left: float | None = None  # the least that the capacity snapshot or a reserved range has left, 0 to 1
    missing: tuple[str, ...] = ()  # parameters without which the key cannot be rebuilt from its seed
    registrable: bool = True  # whether the parameters are those EIP-8483 registers


@dataclass(frozen=True)
class History:
    file: str
    key: str
    index: int  # position in the file's data array
    root: str  # genesis_validators_root, lower-case hex
    leanxmss: bool
    used: Leaves = ()
    own_layout: bool = False  # under a signer's own field names: a signer that follows EIP-8559 cannot import it

    @property
    def place(self) -> str:
        return self.file if self.own_layout else f"{self.file} data[{self.index}]"


@dataclass(frozen=True)
class Manifest:
    scheme: str
    hash: str
    validators: int
    keys: int


@dataclass(frozen=True)
class Problem:
    kind: str  # copies | old_history | split_history | networks | ranges | state | cipher
    files: tuple[str, ...]
    detail: str


# --- leaf ranges ------------------------------------------------------------------------------------------------

def merge(ranges: Iterable[tuple[int, int]]) -> Leaves:
    out: list[tuple[int, int]] = []
    for first, last in sorted(ranges):
        if out and first <= out[-1][1] + 1:
            out[-1] = (out[-1][0], max(out[-1][1], last))
        else:
            out.append((first, last))
    return tuple(out)


def size(leaves: Leaves) -> int:
    return sum(last - first + 1 for first, last in leaves)


def common(a: Leaves, b: Leaves) -> Leaves:
    out: list[tuple[int, int]] = []
    i = j = 0
    while i < len(a) and j < len(b):
        first, last = max(a[i][0], b[j][0]), min(a[i][1], b[j][1])
        if first <= last:
            out.append((first, last))
        if a[i][1] < b[j][1]:
            i += 1
        else:
            j += 1
    return tuple(out)


# --- one file ---------------------------------------------------------------------------------------------------

def _int(value: Any) -> int | None:
    return value if isinstance(value, int) and not isinstance(value, bool) else None


def _dict(value: Any) -> dict[str, Any]:
    return value if isinstance(value, dict) else {}


def _short(value: Any, limit: int = 40) -> str:
    return " ".join(str(value).split())[:limit]


def public_key(value: Any) -> str:
    """The key as lower-case hex without 0x, or "" for anything else (an absent or a removed value)."""
    m = _HEX.match(value.strip()) if isinstance(value, str) else None
    return m.group(1).lower() if m else ""


def keystore(file: str, obj: dict[str, Any]) -> Keystore | None:
    """A version 5 keystore of a leanXMSS key, or None when it is neither draft's format or names another scheme."""
    crypto, scheme = _dict(obj.get("crypto")), obj.get("scheme")
    if obj.get("version") != 5 or not isinstance(crypto.get("kdf"), dict) or not isinstance(crypto.get("cipher"), dict):
        return None
    name = scheme if isinstance(scheme, str) else _dict(scheme).get("name")
    if not isinstance(name, str) or name.lower() != "leanxmss":
        return None
    path = _short(obj.get("path") or "", 80)
    m = _PATH.match(path)
    shared: dict[str, Any] = {
        "file": file, "key": public_key(obj.get("pubkey")) or (f"uuid:{_short(obj['uuid'])}" if obj.get("uuid") else ""),
        "path": path if m else "", "role": ROLES.get(m.group(2), "") if m else "", "chain": int(m.group(1)) if m else None,
        "kdf": _short(crypto["kdf"].get("function", "")).lower(), "kdf_params": _dict(crypto["kdf"].get("params")),
        "cipher": _short(crypto["cipher"].get("function", "")).lower(),
        "checksum": _short(_dict(crypto.get("checksum")).get("function", "")).lower()}
    if isinstance(scheme, str):  # the scheme's name fixes every parameter
        return Keystore(draft="ERC-8519", parameters=REGISTERED_TEXT, **shared)
    p, state = _dict(_dict(scheme).get("params")), _dict(obj.get("state"))
    mode, high_water = _short(p.get("index_mode") or "").lower(), _int(state.get("high_water"))
    total, remaining = _int(_dict(state.get("capacity")).get("total")), _int(_dict(state.get("capacity")).get("remaining"))
    left = [remaining / total] if total and remaining is not None and 0 <= remaining <= total else []
    reserved = []
    ranges = state.get("reserved_ranges")
    for i, r in enumerate(ranges if isinstance(ranges, list) else []):
        first, last, mark = _int(_dict(r).get("start")), _int(_dict(r).get("end")), _int(_dict(r).get("high_water"))
        if first is not None and last is not None and 0 <= first <= last:
            reserved.append(Reserved(_short(r.get("id") or f"range {i + 1}"), first, last))
            left += [(last - mark) / (last - first + 1)] if mark is not None and first <= mark <= last else []
    named = [(label, p.get(k)) for label, k in (("h", "tree_height"), ("v", "dimension"), ("w", "winternitz_w"), ("T", "target_sum"),
                                                ("hash", "hash"))]
    return Keystore(
        draft="EIP-8310", index_mode=mode, parameters=", ".join(f"{label}={_short(v, 24)}" for label, v in named if v is not None),
        state_errors=_state_errors(state, mode), reserved=tuple(reserved), high_water=high_water,
        share_left=min(left) if left else None, missing=tuple(k for k in ("hash", *REGISTERED) if p.get(k) is None),
        registrable=all(p.get(k) == v for k, v in REGISTERED.items()), **shared)


def _state_errors(state: dict[str, Any], mode: str) -> tuple[str, ...]:
    out = []
    if state.get("authoritative") is True:
        out.append("state.authoritative is true")
    authority = _short(state.get("authority") or "").lower()
    if authority == "embedded":
        out.append("state.authority is embedded: the file itself is the signing state")
    elif authority and mode in _AUTHORITY and authority != _AUTHORITY[mode]:
        out.append(f"index_mode {mode} needs state.authority {_AUTHORITY[mode]}, the file says {authority}")
    return tuple(out)


def _handover(obj: Any) -> dict[str, Any] | None:
    """tz-eth-signer's handover file in the layout of EIP-8559, or None for any other file."""
    d = _dict(obj)
    if "data" in d or "xmss_pk" not in d or "closed_intervals" not in d:
        return None
    return {"metadata": {"interchange_format_version": "6", "genesis_validators_root": d.get("genesis_validators_root")},
            "data": [{"pubkey": d["xmss_pk"], "used_leaf_ranges": d["closed_intervals"]}]}


def histories(file: str, obj: Any) -> tuple[list[History], int]:
    """The keys of a signing history (EIP-3076, EIP-8559 or a handover file), one per public key, and how many items were
    unreadable."""
    own = _handover(obj)
    doc = own or _dict(obj)
    data = doc.get("data")
    if not isinstance(data, list):
        return [], 1
    meta = _dict(doc.get("metadata"))
    root = public_key(meta.get("genesis_validators_root"))
    leanxmss = str(meta.get("interchange_format_version")) == "6" or any("used_leaf_ranges" in _dict(d) for d in data)
    first_at: dict[str, int] = {}
    used: dict[str, list[tuple[int, int]]] = defaultdict(list)
    unreadable = 0
    for i, item in enumerate(data):
        key, ranges = public_key(_dict(item).get("pubkey")), _dict(item).get("used_leaf_ranges")
        # A key that has not signed has an empty list. Without a list nothing is known, which must not read as "no leaf used".
        if not key or (leanxmss and not isinstance(ranges, list)):
            unreadable += 1
            continue
        first_at.setdefault(key, i)
        for r in ranges if isinstance(ranges, list) else []:
            first, last = _leaf(_dict(r).get("first")), _leaf(_dict(r).get("last"))
            if first is None or last is None or first > last:
                unreadable += 1
            else:
                used[key].append((first, last))
    return [History(file, key, i, root, leanxmss, merge(used[key]), own is not None) for key, i in first_at.items()], unreadable


def _leaf(value: Any) -> int | None:
    if isinstance(value, str) and value.isascii() and value.isdigit() and len(value) <= 10:
        value = int(value)
    n = _int(value)
    return n if n is not None and 0 <= n <= LEAF_MAX else None


def manifest(doc: Any) -> Manifest | None:
    """hash-sig-cli's validator-keys-manifest.yaml: which unencrypted secret-key files a devnet's validators use."""
    d = _dict(doc)
    validators = [v for v in d["validators"] if isinstance(v, dict)] if isinstance(d.get("validators"), list) else []
    keys = sum(1 for v in validators for k in v if str(k).endswith("privkey_file"))
    if not d.get("key_scheme") or not keys:
        return None
    return Manifest(_short(d["key_scheme"], 60), _short(d.get("hash_function") or "", 24), len(validators), keys)


# --- several files ----------------------------------------------------------------------------------------------

def network(chain: int | None) -> str:
    return "" if chain is None else NETWORKS.get(chain, f"chain {chain}")


def root_name(root: str) -> str:
    return ROOTS.get(root) or (f"genesis validators root 0x{root[:8]}…" if root else "")


def _listed(items: list[str], more: str = "and {n} more") -> str:
    """The first five, and how many more: one key may sit in hundreds of files."""
    return ", ".join(items[:5]) + (f" {more.format(n=len(items) - 5)}" if len(items) > 5 else "")


def problems(keystores: list[Keystore], signed: list[History]) -> list[Problem]:
    """What the files say about each leanXMSS key when they are read together."""
    stores: dict[str, list[Keystore]] = defaultdict(list)
    for k in keystores:
        stores[k.key or f"file:{k.file}"].append(k)
    records: dict[str, list[History]] = defaultdict(list)
    for h in signed:
        if h.leanxmss:
            records[h.key].append(h)
    out: list[Problem] = []
    for key in [*stores, *(k for k in records if k not in stores)]:
        held, logs = stores.get(key, []), records.get(key, [])
        label = next((k.path for k in held if k.path), "") or (held[0].file if held else logs[0].place)
        reserved = {r for k in held for r in k.reserved}
        out += _networks(label, held, logs)
        for root in dict.fromkeys(h.root for h in logs):
            out += _compare(label, [h for h in logs if h.root == root], reserved)
        out += _reserved(label, held)
        out += _copies(label, held, reserved)
    for k in keystores:
        out += [Problem("state", (k.file,), f"{k.file}: {error}") for error in k.state_errors]
        # EIP-8310 rules out AES-128 in counter mode only, ERC-8519 everything but AES-256 in counter mode.
        if k.cipher == "aes-128-ctr" or (k.draft == "ERC-8519" and k.cipher.startswith("aes-128")):
            out.append(Problem("cipher", (k.file,), f"{k.file}: {k.draft}, {k.cipher}"))
    return out


def _networks(label: str, held: list[Keystore], logs: list[History]) -> list[Problem]:
    seen: dict[str, str] = {}  # what names the network -> the first file that says so
    chains = {k.chain: k.file for k in reversed(held) if k.chain is not None}
    roots: dict[str, list[History]] = defaultdict(list)
    for h in logs:
        if h.root:
            roots[h.root].append(h)
    if len(chains) > 1:
        seen.update({network(c): f for c, f in chains.items()})
    if len(roots) > 1:
        seen.update({root_name(r): hs[0].file for r, hs in roots.items()})
    if not seen and len(chains) == 1 and len(roots) == 1:  # the keystore's network against its history's
        (chain, store), (root, hs) = next(iter(chains.items())), next(iter(roots.items()))
        named = (NETWORKS.get(chain), ROOTS.get(root))
        # Two networks this module does not know may be the same one; mainnet is never one it does not know.
        if named[0] != named[1] and ("mainnet" in named or None not in named):
            seen = {network(chain): store, root_name(root): hs[0].file}
    if not seen:
        return []
    twice: Leaves = ()
    done: Leaves = ()
    for hs in roots.values():
        used = merge(r for h in hs for r in h.used)
        twice, done = merge((*twice, *common(done, used))), merge((*done, *used))
    where, n = _listed([f"{name} ({file})" for name, file in seen.items()], "+{n}"), size(twice)
    return [Problem("networks", tuple(dict.fromkeys(seen.values())),
                    f"key {label}: {where}" + (f"; leaves recorded as used on both: {n:,}" if n else ""))]


def _compare(label: str, logs: list[History], reserved: set[Reserved]) -> list[Problem]:
    """Histories of one key on one network: equal, one behind another, or each with leaves the other does not know."""
    whole = merge(r for h in logs for r in h.used)
    lacks = {h.file: size(whole) - size(h.used) for h in logs}
    behind = {f: n for f, n in sorted(lacks.items(), key=lambda x: -x[1]) if n}
    if not behind or _own_ranges(logs, reserved):
        return []
    complete = next((f for f, n in lacks.items() if not n), "")
    en = f"key {label}: used leaves missing from " + _listed([f"{f}: {n:,}" for f, n in behind.items()])
    if complete:
        return [Problem("old_history", (*behind, complete), f"{en}; {complete} has them all")]
    return [Problem("split_history", tuple(behind), f"{en}; no file has them all")]


def _own_ranges(logs: list[History], reserved: set[Reserved]) -> bool:
    """Whether each history stays inside the ranges reserved for one signer, a different one each (EIP-8310): then the
    histories are meant to differ."""
    if len({r.signer for r in reserved}) < len(logs):
        return False
    signers: list[str] = []
    for h in logs:
        if h.used:
            owner = {r.signer for r in reserved if r.first <= h.used[0][0] <= r.last}
            own = merge((r.first, r.last) for r in reserved if r.signer in owner)
            if len(owner) != 1 or size(common(h.used, own)) != size(h.used):
                return False
            signers += owner
    return len(set(signers)) == len(signers)


def _reserved(label: str, held: list[Keystore]) -> list[Problem]:
    first_in: dict[Reserved, str] = {}
    for k in held:
        for r in k.reserved:
            first_in.setdefault(r, k.file)
    # Sorted by first leaf, a range can only run into the one of another signer that reaches furthest so far, so the
    # two furthest of different signers are enough to remember.
    furthest: list[Reserved] = []
    for r in sorted(first_in, key=lambda r: (r.first, r.last, r.signer)):
        other = next((o for o in furthest if o.signer != r.signer), None)
        if other is not None and r.first <= other.last:
            n = min(r.last, other.last) - r.first + 1
            files = tuple(dict.fromkeys((first_in[other], first_in[r])))
            both = f"{other.signer} {other.first}–{other.last}, {r.signer} {r.first}–{r.last}"
            return [Problem("ranges", files, f"key {label}: {both}; leaves in both: {n:,} ({', '.join(files)})")]
        same = next((o for o in furthest if o.signer == r.signer), None)
        best = r if same is None or r.last > same.last else same
        furthest = sorted([best, *(o for o in furthest if o.signer != r.signer)], key=lambda o: -o.last)[:2]
    return []


def _copies(label: str, held: list[Keystore], reserved: set[Reserved]) -> list[Problem]:
    files = tuple(dict.fromkeys(k.file for k in held))
    # EIP-8310 lets signers share a key when each has its own range: a copy for each of them is the intended setup.
    if len(files) < 2 or len({r.signer for r in reserved}) >= len(files):
        return []
    marks = sorted({k.high_water for k in held if k.high_water is not None})
    en = f"; their state snapshots stop at leaves {_listed([f'{n:,}' for n in marks])}" if len(marks) > 1 else ""
    return [Problem("copies", files, f"key {label}: {_listed(list(files))}{en}")]


# --- the command line -------------------------------------------------------------------------------------------

# kind -> (severity, title, what to do), in the order of the report
KINDS = {
    "split_history": ("high", "Signing histories of one key disagree",
                      "Stop every signer of the key and find out which of them used it. Merge the histories before any signer imports "
                      "them. If a leaf may have been used twice, replace the key."),
    "networks": ("high", "One key is tied to more than one network",
                 "A leaf used on a test network is used up for mainnet too. Use a separate key for each network."),
    "ranges": ("high", "Leaf ranges reserved for two signers of one key overlap",
               "Stop the signers and give each a new range that starts after every leaf already used."),
    "state": ("medium", "A keystore presents itself as the signing state",
              "A file goes back in time with every restored copy. Keep the state in the signer's own database."),
    "copies": ("low", "One leanXMSS key is kept in several keystore files",
               "Decide which copy signs. Keep recovery copies where no client loads them, and restore them only with the key's "
               "signing history."),
    "old_history": ("low", "An older signing history lies beside a newer one",
                    "Keep the complete file and move the older ones out of reach of any import."),
    "cipher": ("low", "A version 5 keystore is encrypted with AES-128", "Encrypt it again with AES-256 and destroy the old copies."),
}


@dataclass
class Found:
    keystores: list[Keystore] = field(default_factory=list)
    histories: list[History] = field(default_factory=list)
    bls: dict[str, dict[str, None]] = field(default_factory=lambda: defaultdict(dict))  # public key -> its keystore files
    read: int = 0
    unread: list[str] = field(default_factory=list)  # "file: why", only for files that look like keys or histories


def walk(tops: list[str]) -> Iterable[str]:
    for top in tops:
        if os.path.isfile(top):
            yield top
        for folder, dirs, names in os.walk(top):  # does not follow links to directories
            dirs.sort()
            yield from (os.path.join(folder, n) for n in sorted(names))


def read(tops: list[str]) -> Found:
    f = Found()
    seen: set[tuple[int, int]] = set()  # a hard link is one file, not a copy
    for path in walk(tops):
        try:
            if os.path.islink(path) or not os.path.isfile(path):
                continue
            st = os.stat(path)
            if (st.st_dev, st.st_ino) in seen and st.st_ino:
                continue
            seen.add((st.st_dev, st.st_ino))
            with open(path, "rb") as fh:
                start = fh.read(65536)
                if start.lstrip(b"\xef\xbb\xbf \t\r\n")[:1] != b"{":
                    continue
                if st.st_size > SIZE_MAX:
                    f.unread.append(f"{path}: larger than {SIZE_MAX // 1024 // 1024} MB")
                    continue
                raw = start + fh.read()
        except OSError as e:
            f.unread.append(f"{path}: {e.strerror or 'cannot be opened'}")
            continue
        _take(f, path, raw)
    return f


def _take(f: Found, path: str, raw: bytes) -> None:
    ours = any(name in raw for name in (b'"interchange_format_version"', b'"closed_intervals"')) or (b'"crypto"' in raw and b'"cipher"' in raw)
    if not ours:
        return
    try:
        obj = json.loads(raw.decode("utf-8-sig"))
    except (ValueError, RecursionError):
        f.unread.append(f"{path}: not valid JSON")
        return
    f.read += 1
    if "metadata" in obj or "closed_intervals" in obj:
        found, bad = histories(path, obj)
        f.histories += found
        if bad:
            f.unread.append(f"{path}: {bad} entries of this signing history could not be read")
    elif ks := keystore(path, obj):
        f.keystores.append(ks)
    elif obj.get("version") == 4 and (key := public_key(obj.get("pubkey"))):
        f.bls[key][path] = None
    elif obj.get("version") in (4, 5):
        f.unread.append(f"{path}: " + ("a version 5 keystore of a scheme this tool does not know" if obj["version"] == 5
                                       else "a version 4 keystore without a public key"))


def notes(f: Found) -> list[str]:
    out = []
    keys = {k.key for k in f.keystores if k.key}
    recorded = {h.key for h in f.histories if h.leanxmss}
    if without := len(keys - recorded):
        out.append(f"leanXMSS keys without a signing history among these files: {without} of {len(keys)}. Such a keystore is enough "
                   "to recover the key, not to sign with it (ERC-8519)")
    if len({k.draft for k in f.keystores}) == 2:
        out.append("keystores of both drafts are here, and both call themselves version 5: only the type of scheme tells ERC-8519 "
                   "(a string) from EIP-8310 (an object)")
    if own := sum(1 for h in f.histories if h.own_layout):
        out.append(f"signing histories under tz-eth-signer's own field names: {own}. A signer that follows EIP-8559 cannot import them")
    if low := sum(1 for k in f.keystores if k.share_left is not None and k.share_left <= 0.1):
        out.append(f"keystores that report 10% or less of their leaves left: {low}. Prepare the next key (RFC 10033, section 3.4)")
    if other := sum(1 for k in f.keystores if not k.registrable):
        out.append(f"keystores with parameters other than {REGISTERED_TEXT}: {other}. EIP-8483 registers no other leanXMSS key")
    if several := [list(files) for files in f.bls.values() if len(files) > 1]:
        out.append(f"BLS keys in more than one keystore file: {len(several)} (" + "; ".join(_listed(files) for files in several[:5])
                   + (f"; {len(several) - 5} more not listed" if len(several) > 5 else "") + "). Settle which copy signs before the keys change")
    protected = {h.key for h in f.histories if not h.leanxmss}
    if protected and (without := len(set(f.bls) - protected)):
        out.append(f"BLS keys missing from the slashing-protection history (EIP-3076) that is here: {without} of {len(f.bls)}")
    return out


def counts(f: Found, found: list[Problem]) -> dict[str, Any]:
    """Numbers only. A network this tool does not know is "another network": its chain ID could name a private one."""
    where = Counter(f"{k.role or 'validator or builder'}, {NETWORKS.get(k.chain, 'another network') if k.chain is not None else 'network not named'}"
                    for k in f.keystores)
    recorded = {h.key for h in f.histories if h.leanxmss}
    return {"leanxmss_keystores": dict(sorted(where.items())), "leanxmss_keys_with_a_signing_history": len({k.key for k in f.keystores} & recorded),
            "leanxmss_keys_in_histories": len(recorded), "bls_keys": len(f.bls),
            "bls_keys_in_several_keystores": sum(1 for files in f.bls.values() if len(files) > 1),
            "bls_keys_in_histories": len({h.key for h in f.histories if not h.leanxmss}),
            "findings": {KINDS[k][1]: n for k in KINDS if (n := sum(1 for p in found if p.kind == k))}, "files_not_read": len(f.unread)}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="leafcheck", description="Compare the keystores, backups and signing histories of validator keys.",
                                 epilog="Reads only. Opens no network connection and asks for no password.")
    ap.add_argument("paths", nargs="+", metavar="DIR")
    how = ap.add_mutually_exclusive_group()
    how.add_argument("--counts", action="store_true", help="print counts only, safe to share")
    how.add_argument("--json", action="store_true", help="print the full report as JSON")
    ap.add_argument("--version", action="version", version=__version__)
    args = ap.parse_args(argv)
    if missing := [p for p in args.paths if not os.path.exists(p)]:
        print("no such file or directory: " + ", ".join(missing), file=sys.stderr)
        return 2
    f = read(args.paths)
    found = problems(f.keystores, f.histories)
    if args.counts:
        print(json.dumps(counts(f, found), indent=2))
    elif args.json:
        print(json.dumps({"findings": [{"kind": p.kind, "severity": KINDS[p.kind][0], "files": p.files, "detail": p.detail} for p in found],
                          "notes": notes(f), "not_read": f.unread, "counts": counts(f, found)}, indent=2))
    else:
        report(f, found)
    return 1 if found else 0


def report(f: Found, found: list[Problem]) -> None:
    histories_read = len({h.file for h in f.histories})
    print(f"leafcheck {__version__}: leanXMSS keystores {len(f.keystores)}, BLS keystores {sum(len(v) for v in f.bls.values())}, "
          f"signing histories {histories_read}")
    for kind, (severity, title, action) in KINDS.items():
        if these := [p for p in found if p.kind == kind]:
            print(f"\n{severity.upper()}: {title} ({len(these)})")
            for p in these[:20]:
                print(f"  {p.detail}")
            if len(these) > 20:
                print(f"  and {len(these) - 20} more (--json lists them all)")
            print(f"  What to do: {action}")
    if not found:
        print("\nNo contradiction found between these files." if f.keystores or f.histories else "\nNo leanXMSS key files here.")
    for title, lines in (("Notes", notes(f)), ("Not read", f.unread)):
        if lines:
            print(f"\n{title}")
            for line in lines[:20]:
                print(f"  {line}")
            if len(lines) > 20:
                print(f"  and {len(lines) - 20} more (--json lists them all)")
    print("\nOnly these files were compared. A copy on another host, or the database of a running client, is not in this report.")


if __name__ == "__main__":
    try:
        sys.exit(main())
    except BrokenPipeError:
        sys.exit(1)
