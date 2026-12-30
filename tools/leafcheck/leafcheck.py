#!/usr/bin/env python3
"""leafcheck: do the files of one validator key contradict each other, and is the right key registered for the fork?

    python3 leafcheck.py DIR [DIR ...]            the full report, for you: it names files
    python3 leafcheck.py --counts DIR [DIR ...]   counts only, safe to share: no file, key or host name
    python3 leafcheck.py --json DIR [DIR ...]     the full report for a script

Ethereum's post-quantum drafts give every validator a leanXMSS key. It signs once at each leaf of a tree, and two
different messages signed at one leaf may let anyone forge the key's signatures (RFC 10033, NIST SP 800-208). A signer
guards its own record of used leaves; it cannot see a second keystore on another host, an old export in a backup, or a
key that already signed on a test network. This tool compares the files you point it at.

It does the same for today's BLS keys. Their slashing-protection exports go out of date with the next attestation, and a
signer restored from an old one may sign a second message for a slot or epoch, for which the validator is slashed. The
same goes for the client's own record in a server backup. The tool shows exports and records of one key that end at
different points or contradict each other, and keys kept in more than one keystore.

The key is registered by a call from the validator's withdrawal address (EIP-8483). The contract checks the length and
the proof of possession; most other mistakes it takes, and the consensus layer drops the request without an error. So
the tool also reads the calldata before it is sent, verifies each proof as the contract would, and compares the requests
with each other, with the keystores and with the signing histories. A node operator of Lido calls an adapter instead, which
knows the validators only by the numbers of their keys (LIP-46): with the operator's list of keys beside the call, the tool
checks each proof against the key that has the number, and names the keys that no call covers.

A transaction that succeeds does not show that a request counts. After sending, save the contract's log from your own node
(save_log.py beside this file does it) and put it beside the other files: the tool replays the log by the rules of the
consensus layer and says for each of your validators whether its last record names the key that your signer holds, whether
somebody else has sent another one, and which validators have none.

One file, Python 3.9 or later, standard library only. It opens files for reading, never asks for a password, decrypts
nothing, writes nothing and opens no network connection. Exit code: 0 nothing found, 1 something found, 2 not run.

Formats, as they stood on 30 December 2026 (the first six are drafts or a pre-release and may change):

* EIP-8483 as changed on 26 December 2026, and as it was before for the developer networks that still have those
  contracts: calldata of 2,394, 2,352 or 128 bytes in hexadecimal, wherever it is written: the pq_registration_data file
  of ethstaker-deposit-cli, a Safe batch, a Foundry broadcast, a multiSend or Multicall3 call, JSON, CSV or plain text
* the log of EIP-8483's two contracts, however long: the file of save_log.py, an answer to eth_getLogs, what cast logs prints
  with or without --json, or an answer of Etherscan's API. To know whose requests count and which validators have started
  to exit, a beacon node's answer to /eth/v1/beacon/states/finalized/validators, or the validators' deposit data
* LIP-46 as proposed on 28 December 2026: calls to registerPQMaterial of a staking module's adapter, written out in the same
  places, and a node operator's keys by number: an answer of Lido's Keys API, or the hexadecimal text that the staking
  module returns for getSigningKeys from key 0 on
* ERC-8519: keystore version 5 with "scheme": "leanxmss"; network and role in the path m/5326/3600/<chain>/<role>/<n>
* EIP-8310: also keystore version 5, but scheme and state are objects; leaf ranges reserved for signers that share a key
* EIP-8559: signing history, interchange version 6, with the leaf ranges each key has used
* tz-eth-signer v0.5.0-rc.1 to rc.3: its handover file, which records the same for one key under its own field names
* EIP-3076: signing history of BLS keys, interchange version 5, the slashing-protection export of today's clients
* ERC-2335: keystore version 4, a BLS key
* the clients' own signing records: slashing_protection.sqlite of Lighthouse and of Grandine, slashing_protection.sqlite3
  of Nimbus, the folder slashprotection of Teku and slashing-protection of Prysm's minimal store
* Web3Signer's own record, from a text dump of its PostgreSQL database: what pg_dump and pg_dumpall write by default or with
  INSERT commands, plain or compressed with gzip

Named and not read: a database that a client has open, archives, among them those of pg_dump (-Fc, -Fd, -Ft), encrypted
files, Borg and restic repositories, the databases of Lodestar and of Prysm's full store, the data folder of a PostgreSQL
server, Badger databases, where the signer Dirk keeps its record, and folders that cannot be listed.

SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import os
import re
import sqlite3
import sys
import time
import zlib
from collections import Counter, defaultdict
from collections.abc import Callable, Iterable, Iterator
from dataclasses import dataclass, field, replace
from functools import partial
from itertools import groupby
from operator import itemgetter
from pathlib import Path
from typing import Any, NamedTuple

__version__ = "0.6.0"
SIZE_MAX = 256 * 1024 * 1024  # a larger file is named, not read, unless it is a database, a dump or a log, which is read bit by bit
LOG_ONLY = 16 * 1024 * 1024  # a log above this size is not also searched for requests: no broadcast file is as large
UTF_16 = (b"\xff\xfe", b"\xfe\xff")  # what ">" of Windows PowerShell writes
# What may hold keys and histories but is not opened here. Backups are mostly kept like this, and silence about them would
# look like an answer.
CLOSED = {
    "archives": "Unpack them and run again: what is inside was not compared",
    "repositories of Borg or restic": "Restore a snapshot and run again: what is inside was not compared",
    "encrypted files": "What is inside was not compared",
    "databases of Lodestar": "Export the history (EIP-3076) and run again",
    "databases of Prysm's full store": "Export the history (EIP-3076) and run again",
    "archives of pg_dump": "Turn each into text (pg_restore -f FILE.sql ARCHIVE) and run again: what is inside was not compared",
    "data folders of a PostgreSQL server": "Only a server of the same version can read one. If Web3Signer keeps its history there, dump the "
                                           "database as text (pg_dump -f FILE) and run again",
    "Badger databases": "What is inside was not compared. If Dirk keeps its history there, stop it, export the history "
                        "(EIP-3076: dirk --export-slashing-protection) and run again",
}
ARCHIVES = (b"\x1f\x8b", b"PK\x03\x04", b"\xfd7zXZ\0", b"\x28\xb5\x2f\xfd", b"BZh", b"7z\xbc\xaf\x27\x1c")  # gzip, zip, xz, zstd, bzip2, 7z
ENCRYPTED = (b"age-encryption.org/", b"-----BEGIN AGE ENCRYPTED FILE-----", b"-----BEGIN PGP MESSAGE-----")


LEAF_MAX = 2**32 - 1
# EIP-155 chain IDs, as ERC-8517's path writes them, and each network's genesis_validators_root, as the histories name
# it (eth-clients' metadata and Lodestar's packages/config/src/networks.ts, read 2026-12-22).
NETWORKS = {1: "mainnet", 560048: "Hoodi", 11155111: "Sepolia"}
ROOTS = {"4b363db94e286120d76eb905340fdd4e54bfe9f06bf33ff6cf5ad27f511bfe95": "mainnet",
         "212f13fc4df078b6cb7db228f1c8307566dcecf900867401a92023d7ba99cb5f": "Hoodi",
         "d8ea171f3c94aea21ebc42a1ed61052acf3f9209c00e4efbaaddac09ed9b8078": "Sepolia"}
# Their first slot (GET /eth/v1/beacon/genesis) and the length of an epoch: 32 slots of 12 seconds on all three from the
# start, as their head slots of 23 December 2026 confirm. Only for naming the day an epoch fell on.
GENESIS = {"mainnet": 1606824023, "Hoodi": 1742213400, "Sepolia": 1655733600}
SLOTS, EPOCH_SECONDS = 32, 384
ROLES = {"0": "validator", "1": "builder"}
RECORD_FIELD = "lastSignedAttestationSourceEpoch"  # both clients write it, with or without a value
_RECORD = re.compile(r'(?m)^(genesisValidatorsRoot|la(?:st|test)SignedBlockSlot|lastSignedAttestation(?:Source|Target)Epoch)'
                     r':[ \t]*"?(\w+)"?[ \t]*\r?$')
# The leanXMSS key that ERC-8519 stores and that the registration contract of EIP-8483 verifies (ethereum/lean-xmss at its
# tag v0.2): one tree of height 32, 80 hash chains of length 4, target sum 160.
REGISTERED = {"tree_height": 32, "dimension": 80, "winternitz_w": 4, "target_sum": 160}
REGISTERED_TEXT = "h=32, v=80, w=4, T=160"

_PATH = re.compile(r"^m/5326/3600/(\d{1,10})/(\d{1,10})/(\d{1,10})$")
_HEX = re.compile(r"^(?:0x)?([0-9a-fA-F]{40,})$")
_AUTHORITY = {"synchronized": "slashing-protection", "counter": "external"}
LISTED = 5  # names in one sentence; the rest is counted

Leaves = tuple[tuple[int, int], ...]  # merged, sorted, both ends included
Marks = tuple[int, int, int]  # the last block slot, source epoch and target epoch a history records, -1 for none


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
    blocks: tuple[tuple[int, str], ...] = ()  # slot and signing root, "" when the file gives none
    votes: tuple[tuple[int, int, str], ...] = ()  # source epoch, target epoch and signing root of each attestation
    client: str = ""  # whose own record this is, "" for a file made for exchange
    floor: Marks = (-1, -1, -1)  # below these the client's own store refuses to sign, -1 where it sets no floor

    @property
    def place(self) -> str:
        return self.file if self.own_layout else f"{self.file} data[{self.index}]"

    @property
    def last(self) -> Marks:
        return (max((slot for slot, _ in self.blocks), default=-1), max((source for source, _, _ in self.votes), default=-1),
                max((target for _, target, _ in self.votes), default=-1))


@dataclass(frozen=True)
class Manifest:
    scheme: str
    hash: str
    validators: int
    keys: int


@dataclass(frozen=True)
class Problem:
    kind: str  # copies | old_history | split_history | networks | ranges | state | cipher | signed_twice | bls_split | bls_old
    files: tuple[str, ...]
    detail: str
    keys: int = 1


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
    blocks: dict[str, list[tuple[int, str]]] = defaultdict(list)
    votes: dict[str, list[tuple[int, int, str]]] = defaultdict(list)
    unreadable = 0
    for i, item in enumerate(data):
        key, ranges = public_key(_dict(item).get("pubkey")), _dict(item).get("used_leaf_ranges")
        # A key that has not signed has an empty list. Without a list nothing is known, which must not read as "no leaf used".
        if not key or (leanxmss and not isinstance(ranges, list)):
            unreadable += 1
            continue
        first_at.setdefault(key, i)
        for r in ranges if isinstance(ranges, list) else []:
            first, last = _uint(_dict(r).get("first"), LEAF_MAX), _uint(_dict(r).get("last"), LEAF_MAX)
            if first is None or last is None or first > last:
                unreadable += 1
            else:
                used[key].append((first, last))
        for b in _entries(item, "signed_blocks"):
            if (slot := _uint(b.get("slot"))) is None:
                unreadable += 1
            else:
                blocks[key].append((slot, _signing_root(b)))
        for v in _entries(item, "signed_attestations"):
            source, target = _uint(v.get("source_epoch")), _uint(v.get("target_epoch"))
            if source is None or target is None or source > target:
                unreadable += 1
            else:
                votes[key].append((source, target, _signing_root(v)))
    return [History(file, key, i, root, leanxmss, merge(used[key]), own is not None, tuple(blocks[key]), tuple(votes[key]))
            for key, i in first_at.items()], unreadable


def last_record(file: str, text: str) -> History | None:
    """What Teku or Prysm's minimal store has noted for one key, or None for another file. There is a file per key, named after
    it, so a folder of them stands for one history."""
    folder, _, name = file.replace("\\", "/").rpartition("/")
    stem, _, ending = name.rpartition(".")
    key, said = public_key(stem), dict(_RECORD.findall(text))
    if len(key) != 96 or RECORD_FIELD not in said:
        return None
    slot = _uint(said.get("lastSignedBlockSlot", said.get("latestSignedBlockSlot")))
    source, target = _uint(said[RECORD_FIELD]), _uint(said.get("lastSignedAttestationTargetEpoch"))
    return History(f"{folder}/*.{ending}" if folder else f"*.{ending}", key, 0, public_key(said.get("genesisValidatorsRoot")), False,
                   blocks=((slot, ""),) if slot is not None else (),
                   votes=((source, target, ""),) if source is not None and target is not None else (),
                   client="Teku" if "lastSignedBlockSlot" in said else "Prysm")


def _entries(item: Any, name: str) -> list[dict[str, Any]]:
    entries = _dict(item).get(name)
    return [_dict(e) for e in entries] if isinstance(entries, list) else []


def _uint(value: Any, most: int = 2**64 - 1) -> int | None:
    """A number from 0 to ``most``, which these files write as a decimal string."""
    if isinstance(value, str) and value.isascii() and value.isdigit() and len(value) <= 20:
        value = int(value)
    n = _int(value)
    return n if n is not None and 0 <= n <= most else None


def _signing_root(entry: dict[str, Any]) -> str:
    """What was signed, or "" when the file does not say. A client that keeps only its last marks leaves the root out or writes
    zeros (Teku, Nimbus)."""
    root = public_key(entry.get("signing_root"))
    return root if root.strip("0") else ""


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


def _listed(items: list[str], more: str = "and {n} more", between: str = ", ") -> str:
    """The first few, and how many more: one key may sit in hundreds of files."""
    return between.join(items[:LISTED]) + (f" {more.format(n=len(items) - LISTED)}" if len(items) > LISTED else "")


def problems(keystores: list[Keystore], signed: list[History]) -> list[Problem]:
    """What the files say about each key when they are read together."""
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
    return out + _slashing(signed)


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


# --- blocks and attestations ------------------------------------------------------------------------------------

def _slashing(signed: list[History]) -> list[Problem]:
    """What the protocol slashes, as far as the files show it: signatures of one key that contradict each other, and histories
    of a BLS key that end before another one does. An export holds every key of a host, so keys with the same files are one
    problem."""
    logs: dict[tuple[str, str], list[History]] = defaultdict(list)
    for h, root in _with_roots(signed):
        logs[h.key, root].append(h)
    twice: dict[tuple[str, ...], list[tuple[dict[tuple[int, ...], tuple[str, str]], str, str]]] = defaultdict(list)
    apart: dict[tuple[str, tuple[str, ...]], list[tuple[int, dict[str, Marks], str, str]]] = defaultdict(list)
    for (key, root), hs in logs.items():
        if pairs := _contradictions(hs):
            twice[tuple(dict.fromkeys(f for files in pairs.values() for f in files))].append((pairs, root, key))
        ends = {h.file: h.last for h in hs}
        newest = (max(e[0] for e in ends.values()), max(e[1] for e in ends.values()), max(e[2] for e in ends.values()))
        if hs[0].leanxmss or set(ends.values()) == {newest}:  # the leaves of a leanXMSS key say more: _compare
            continue
        kind = "bls_old" if newest in ends.values() else "bls_split"
        apart[kind, tuple(sorted(ends))].append((newest[2] - min(e[2] for e in ends.values()), ends, root, key))
    out = []
    for files, found in twice.items():
        (pairs, root, _), n, whose = found[0], sum(len(p) for p, *_ in found), _named(key for *_, key in found)
        numbers, where = next(iter(pairs.items()))
        en = f"{' and '.join(dict.fromkeys(where))}: {_pair(numbers, root)}; such pairs: {n:,}; keys: {len(found):,}{whose}"
        out.append(Problem("signed_twice", files, en, len(found)))
    for (kind, _), hosts in apart.items():
        _, ends, root, _ = max(hosts, key=lambda x: x[0])  # the key whose files lie furthest apart
        whose = _named(key for *_, key in hosts)
        order = sorted(ends, key=lambda f: (ends[f][2], ends[f][0], ends[f][1]))
        differ = [i for i in (2, 0, 1) if len({e[i] for e in ends.values()}) > 1][:1 if kind == "bls_old" else 3]
        en = _listed([f"{f}: " + ", ".join(_mark(i, ends[f][i], root) for i in differ) for f in order], between="; ")
        out.append(Problem(kind, tuple(order), f"{en}; keys: {len(hosts):,}{whose}", len(hosts)))
    return out


def _with_roots(signed: list[History]) -> list[tuple[History, str]]:
    """Each history with its network. Some clients' own records do not name it. The other files of the key do, unless they name two."""
    roots: dict[str, set[str]] = defaultdict(set)
    for h in signed:
        roots[h.key] |= {h.root} - {""}
    return [(h, h.root or (min(roots[h.key]) if len(roots[h.key]) == 1 else "")) for h in signed]


def _named(keys: Iterable[str]) -> str:
    """The first digits of a few BLS keys: with more of them the files say it better."""
    few = list(keys)
    return f" ({', '.join(f'0x{key[:8]}…' for key in few)})" if len(few) <= 3 else ""


def _contradictions(logs: list[History]) -> dict[tuple[int, ...], tuple[str, str]]:
    """The pairs of signatures that can be slashed, and the two files that hold each: two blocks for one slot (its number), two
    attestations for one target epoch (0 and its number), one attestation around another (source and target of both).

    A signing root tells two messages apart. Attestations with other epochs are other messages even without one: the highest
    source and target a client keeps in place of its history belong to one real attestation, unless that history held a pair
    like this itself. Two blocks, or two attestations with the same epochs, may be one message when a root is missing."""
    out: dict[tuple[int, ...], tuple[str, str]] = {}
    blocks: dict[int, tuple[str, str]] = {}
    votes: dict[tuple[int, int], tuple[str, str]] = {}  # source and target -> signing root, file
    for h in logs:
        for slot, root in h.blocks:
            if root and (first := blocks.setdefault(slot, (root, h.file)))[0] != root:
                out.setdefault((slot,), (first[1], h.file))
        for source, target, root in h.votes:
            seen, file = votes.setdefault((source, target), (root, h.file))
            if root and seen and seen != root:
                out.setdefault((0, target), (file, h.file))
            elif root and not seen:
                votes[source, target] = (root, h.file)
    by_target: dict[int, str] = {}
    for (_, target), (_, file) in votes.items():
        if target in by_target:  # from another source
            out.setdefault((0, target), (by_target[target], file))
        by_target.setdefault(target, file)
    # An attestation lies inside another whose source is lower and whose target is higher.
    widest: tuple[int, int, str] | None = None
    ordered = sorted((source, target, file) for (source, target), (_, file) in votes.items())
    for _, group in groupby(ordered, key=lambda v: v[0]):
        same = list(group)
        for source, target, file in same:
            if widest and target < widest[1]:
                out[(widest[0], widest[1], source, target)] = (widest[2], file)
        widest = max([*([widest] if widest else []), *same], key=lambda v: v[1])
    return out


def _day(epoch: int, root: str) -> str:
    start = GENESIS.get(ROOTS.get(root, ""))
    return time.strftime(" (%Y-%m-%d)", time.gmtime(start + epoch * EPOCH_SECONDS)) if start and epoch < 10**7 else ""


def _pair(numbers: tuple[int, ...], root: str) -> str:
    if len(numbers) == 1:
        return f"two different blocks for slot {numbers[0]:,}{_day(numbers[0] // SLOTS, root)}"
    if len(numbers) == 2:
        return f"two different attestations for epoch {numbers[1]:,}{_day(numbers[1], root)}"
    return f"the attestation {numbers[0]:,} to {numbers[1]:,} surrounds {numbers[2]:,} to {numbers[3]:,}{_day(numbers[3], root)}"


def _mark(which: int, n: int, root: str) -> str:
    if n < 0:
        return "no attestation" if which else "no block"
    name = ("block slot", "source epoch", "attestation epoch")[which]
    return f"last {name} {n:,}{_day(n if which else n // SLOTS, root)}"


def last_epochs(signed: list[History]) -> dict[str, str]:
    """The newest attestation in each slashing-protection history of today's keys, by file."""
    ends: dict[str, tuple[int, str]] = {}
    for h, root in _with_roots(signed):
        if not h.leanxmss and h.votes:
            ends[h.file] = max(ends.get(h.file, (-1, "")), (h.last[2], root))
    return {f: f"epoch {n:,}{_day(n, root)}" for f, (n, root) in ends.items()}


def history_notes(signed: list[History]) -> list[str]:
    """What each slashing-protection history of today's keys says by itself: the day it ends, keys it knows nothing about, and keys
    that signed elsewhere."""
    roots: dict[str, set[str]] = defaultdict(set)
    for h in signed:
        if not h.leanxmss:
            roots[h.key] |= {h.root} - {""}
    out = []
    if days := [f"{f}: {end}" for f, end in last_epochs(signed).items()]:
        out.append("last attestation in each slashing-protection history: " + _listed(days, between="; ")
                   + ". A signer restored from one knows nothing its keys signed later")
    raised: dict[str, list[int]] = defaultdict(list)
    for h in signed:
        if h.floor[2] > h.last[2] and h.floor[0] > h.last[0]:
            raised[h.file].append(h.floor[2])
    if raised:
        out.append("watermarks above the last signature: " + _listed([f"{f}: epoch {min(marks):,}, keys: {len(marks):,}" for f, marks in raised.items()],
                                                                     between="; ")
                   + ". A signer restored from such a file refuses to sign anything earlier")
    blank: dict[str, int] = defaultdict(int)
    for h in signed:
        if not (h.leanxmss or h.blocks or h.votes) and max(h.floor) < 0:
            blank[h.file] += 1
    if blank:
        out.append("keys listed without a single signature: " + _listed([f"{f}: {n:,}" for f, n in blank.items()], between="; ")
                   + ". A signer restored from such a file refuses nothing for them, which is right only for a key that has never signed")
    if several := sum(1 for seen in roots.values() if len(seen) > 1):
        out.append(f"BLS keys with a history on more than one network: {several}. A BLS key allows that, a leanXMSS key does not: its "
                   "leaves are used up on every network it signs on")
    return out


# --- databases --------------------------------------------------------------------------------------------------

SQLITE = b"SQLite format 3\0"
SIGNATURES_MAX = 5_000_000  # kept of one signer; beyond it the newest of each key

# Web3Signer's tables and what is read of each, in the order the columns were made: an INSERT may leave their names out.
_TABLES = {"validators": ("id", "public_key"), "signed_blocks": ("validator_id", "slot", "signing_root"),
           "signed_attestations": ("validator_id", "source_epoch", "target_epoch", "signing_root"),
           "low_watermarks": ("validator_id", "slot", "target_epoch", "source_epoch"), "metadata": ("id", "genesis_validators_root")}
_NEEDED = ("validators", "signed_blocks", "signed_attestations")
_NAME = rb'("(?:[^"]|"")+"|[a-z_][\w$]*)'  # pg_dump quotes every name that is not in small letters
_TABLE = rb"(?:" + _NAME + rb"\.)?" + _NAME
_HEADER = re.compile(rb"(?m)^-- PostgreSQL database (?:cluster )?dump\r?$")
_ROWS_OF = re.compile(rb"-- Data for Name: (.+?); Type: TABLE DATA; Schema: (.+?);")
_CREATE = re.compile(rb"CREATE TABLE " + _TABLE + rb" \(")
_COLUMN = re.compile(rb"\s+" + _NAME + rb" ")
_COPY = re.compile(rb"COPY " + _TABLE + rb" \((.*)\) FROM stdin;")
_INSERT = re.compile(rb"(?s)INSERT INTO " + _TABLE + rb"(?: \((.*?)\))?(?: OVERRIDING \w+ VALUE)? VALUES(.*)")
_VALUE = re.compile(rb"'(?:[^']|'')*'|[^\s,()]+")
_CONNECT = re.compile(rb"\\connect (?:.*dbname='(.+)'|\"?(.+?)\"?\s*$)")  # the first form for a name with a space, say
_BODY = re.compile(rb"\s+AS (\$\w*\$|')")  # of a function, up to the same mark


def signing_records(path: str, name: str, start: bytes) -> tuple[list[History], list[str]] | None:
    """The histories in a database file or a dump, and what could not be read of it. None for any other file, two empty lists for a
    database of another program. ``start`` is how the file begins, at least its first 4 KB, ``name`` what the report calls it."""
    if start.startswith(SQLITE):
        return _sqlite(path, name)
    return _dumped(path, name, kind) if (kind := dump_kind(start)) else None


class _Record:
    """What one signer has signed, under the number of each validator: a dump names the keys last."""

    def __init__(self, vote: Callable[[Any, Any, Any], tuple[int, int, str]]) -> None:
        self.keys: dict[Any, str] = {}
        self.blocks: dict[Any, list[tuple[int, str]]] = defaultdict(list)
        self.votes: dict[Any, list[tuple[int, int, str]]] = defaultdict(list)
        self.floors: dict[Any, Marks] = {}
        self.root = ""
        self.unreadable = self.kept = self.newest = 0
        self._vote = vote
        self._same: dict[tuple[Any, Any, Any], tuple[int, int, str]] = {}

    def add_block(self, number: Any, slot: int, root: str) -> None:
        self.blocks[number].append((slot, root))
        self._count()

    def add_vote(self, number: Any, source: Any, target: Any, root: Any) -> None:
        """Validators that attest in one slot mostly sign one message: kept once, it takes little room for each of them."""
        if (vote := self._same.get((source, target, root))) is None:
            vote = self._vote(source, target, root)
            if len(self._same) > 50_000:
                self._same.clear()
            self._same[source, target, root] = vote
        self.votes[number].append(vote)
        self._count()

    def _count(self) -> None:
        self.kept += 1
        if self.kept <= SIGNATURES_MAX:
            return
        signed: list[list[Any]] = [*self.blocks.values(), *self.votes.values()]
        self.newest = max(1, SIGNATURES_MAX // 2 // len(signed))
        for one in signed:
            if len(one) > self.newest:
                one.sort(key=itemgetter(-2))  # by slot, by target epoch
                del one[:-self.newest]
        self.kept = sum(len(one) for one in signed)

    def histories(self, name: str, client: str) -> list[History]:
        self.unreadable += sum(len(one) for rows in (self.blocks, self.votes) for number, one in rows.items() if number not in self.keys)
        return [History(name, key, i, self.root, False, blocks=tuple(self.blocks.get(number, ())), votes=tuple(self.votes.get(number, ())),
                        client=client, floor=self.floors.get(number, (-1, -1, -1))) for i, (number, key) in enumerate(self.keys.items())]

    def unread(self) -> list[str]:
        """To be asked after ``histories``."""
        return ([f"rows of this signing database that could not be read: {self.unreadable:,}"] if self.unreadable else []) + (
            [f"more than {SIGNATURES_MAX:,} signatures: only the newest {self.newest:,} of each key were compared one by one"] if self.newest else [])


def _number(value: Any) -> int:
    if (n := _uint(value.decode("ascii", "replace") if isinstance(value, bytes) else value)) is None:
        raise ValueError
    return n


# --- SQLite -----------------------------------------------------------------------------------------------------

# keys, blocks and attestations, by the client whose tables they are
_GRANDINE = ("SELECT id, pubkey FROM validators", "SELECT validator_id, slot, signing_root FROM block_proposals",
             "SELECT validator_id, source_epoch, target_epoch, signing_root FROM attestation_proposals")
_OTHERS = ("SELECT id, public_key FROM validators", "SELECT validator_id, slot, signing_root FROM signed_blocks",
           "SELECT validator_id, source_epoch, target_epoch, signing_root FROM signed_attestations")


def _sqlite(path: str, name: str) -> tuple[list[History], list[str]]:
    """The signing record of Lighthouse, Nimbus or Grandine, each three tables. The file is opened as it lies on the disk, without
    locks and without writing, so what a client keeps beside it would be missed."""
    try:
        with open(path + "-journal", "rb") as fh:
            busy = bool(fh.read(8).strip(b"\0"))  # a finished journal starts with zeros
    except OSError:
        busy = False
    if busy or (os.path.exists(path + "-wal") and os.path.getsize(path + "-wal")):
        return [], ["a client has this database open, or did not close it. Stop the client, or export its history (EIP-3076)"]
    try:
        db = sqlite3.connect(Path(path).absolute().as_uri() + "?mode=ro&immutable=1", uri=True)
    except sqlite3.Error as e:
        return [], [f"this database cannot be opened ({e})"]
    try:
        tables = {table for (table,) in db.execute("SELECT name FROM sqlite_master WHERE type = 'table'")}
        if {"validators", "block_proposals", "attestation_proposals"} <= tables:
            client, (keys, blocks, votes) = "Grandine", _GRANDINE
        elif {"validators", "signed_blocks", "signed_attestations"} <= tables:
            client, (keys, blocks, votes) = "Nimbus" if "metadata" in tables else "Lighthouse", _OTHERS
        else:
            ours = "slashing" in os.path.basename(path).lower()
            return [], ["a signing database with tables this tool does not know. Export its history (EIP-3076)"] if ours else []
        record = _Record(lambda source, target, signed: (_number(source), _number(target), _hex(signed)))
        if client == "Nimbus":  # the other two do not note the network
            record.root = _hex(next(iter(db.execute("SELECT genesis_validators_root FROM metadata")), ("",))[0])
        for number, key in db.execute(keys):
            if text := _hex(key):
                record.keys[number] = text
            else:
                record.unreadable += 1
        for number, slot, signed in db.execute(blocks):
            try:
                record.add_block(number, _number(slot), _hex(signed))
            except ValueError:
                record.unreadable += 1
        for row in db.execute(votes):
            try:
                record.add_vote(*row)
            except ValueError:
                record.unreadable += 1
        return record.histories(name, client), record.unread()
    except sqlite3.Error as e:
        return [], [f"this signing database cannot be read ({e})"]
    finally:
        db.close()


def _hex(value: Any) -> str:
    """A key or a signing root of a database, which one client stores as bytes and the other partly as text. A root of zeros says
    that the client does not know it."""
    text = value.hex() if isinstance(value, bytes) else public_key(value)
    return text if text.strip("0") else ""


# --- text dumps of PostgreSQL -----------------------------------------------------------------------------------

def dump_kind(start: bytes) -> str:
    """Whether a file that begins like this is a text dump of pg_dump or pg_dumpall: "text", "gzip" or "utf-16", "" for any other.
    A dump has only text before its first line; in a tar the zeros of a file header stand there."""
    kind = "text"
    if start.startswith(b"\x1f\x8b"):
        kind = "gzip"
        try:
            start = zlib.decompressobj(31).decompress(start, 4096)
        except zlib.error:
            return ""
    elif start.startswith((b"\xff\xfe", b"\xfe\xff")):
        kind = "utf-16"
        start = start[:8192].decode("utf-16", "replace").encode()
    m = _HEADER.search(start[:4096])
    return kind if m and b"\0" not in start[:m.start()] else ""


def _dumped(path: str, name: str, kind: str) -> tuple[list[History], list[str]]:
    if kind == "utf-16":
        return [], ["a PostgreSQL dump in UTF-16, which Windows PowerShell makes of \"pg_dump > FILE\". psql cannot load it: dump again with "
                    "pg_dump -f FILE, or convert this file to UTF-8, and run again"]
    dump = _Dump()
    try:
        with (gzip.open(path, "rb") if kind == "gzip" else open(path, "rb")) as lines:
            dump.read(iter(lines))
    except EOFError:
        dump.cut = True
    except (OSError, zlib.error) as e:
        dump.cut, dump.why = True, f" ({getattr(e, 'strerror', None) or e})"
    return dump.result(name)


class _Signer(_Record):
    """The tables in one schema of one database."""

    def __init__(self) -> None:
        super().__init__(lambda source, target, root: (_number(source), _number(target), _signed(root)))
        self.columns: dict[str, list[str]] = {}  # of the tables that the dump creates
        self.known: set[str] = set()  # those that are Web3Signer's
        self.filled: set[str] = set()  # those whose rows the dump holds, be there none

    def knows(self, table: str, columns: list[str]) -> bool:
        if table not in _TABLES or not set(_TABLES[table]) <= set(columns):
            return False
        self.known.add(table)
        return True

    def reader(self, table: str, columns: list[str]) -> Callable[[list[bytes]], None] | None:
        """What takes one row of ``table``, None for a table that is not the signer's."""
        if not self.knows(table, columns):
            return None
        self.filled.add(table)
        takes: dict[str, Callable[..., None]] = {"validators": self._key, "signed_blocks": self._block, "signed_attestations": self.add_vote,
                                                 "low_watermarks": self._floor, "metadata": self._network}
        add, pick = takes[table], itemgetter(*(columns.index(c) for c in _TABLES[table]))
        return lambda row: add(*pick(row))

    def _key(self, number: bytes, key: bytes) -> None:
        if not (text := public_key(_bytea(key))):
            raise ValueError
        self.keys[number] = text

    def _block(self, number: bytes, slot: bytes, root: bytes) -> None:
        self.add_block(number, _number(slot), _signed(root))

    def _floor(self, number: bytes, slot: bytes, target: bytes, source: bytes) -> None:
        block, low, high = (-1 if mark in (b"\\N", b"NULL") else _number(mark) for mark in (slot, source, target))
        self.floors[number] = (block, low, high)

    def _network(self, _: bytes, root: bytes) -> None:
        self.root = _signed(root)


class _Dump:
    def __init__(self) -> None:
        self.signers: dict[tuple[str, str], _Signer] = defaultdict(_Signer)  # by database and schema
        self.made = 0  # tables of any program
        self.cut, self.why = False, ""

    def read(self, lines: Iterator[bytes]) -> None:
        database, begun = "", {"cluster": False, "database": False}
        for line in lines:
            if line.startswith(b"-- "):
                if line.startswith(b"-- PostgreSQL database "):
                    what, done = "cluster" if b" cluster " in line else "database", line.rstrip().endswith(b"complete")
                    self.cut |= begun[what] and not done
                    begun[what] = not done
                elif m := _ROWS_OF.match(line):
                    if self.made and not begun["cluster"] and not any(s.known for s in self.signers.values()):
                        return  # every table is made before the first is filled: another program's database, maybe a large one
                    self.signers[database, m[2].decode("utf-8", "replace")].filled.add(m[1].decode("utf-8", "replace"))
            elif m := _INSERT.match(line):
                signer, table = self.signers[database, _name(m[1])], _name(m[2])
                if add := signer.reader(table, _names(m[3]) if m[3] else signer.columns.get(table) or list(_TABLES.get(table, ()))):
                    self._insert(lines, signer, add, m[4])
            elif m := _COPY.match(line):
                signer = self.signers[database, _name(m[1])]
                self._copy(lines, signer, signer.reader(_name(m[2]), _names(m[3])))
            elif m := _CREATE.match(line):
                self.made += 1
                signer, table = self.signers[database, _name(m[1])], _name(m[2])
                signer.columns[table] = self._columns(lines)
                signer.knows(table, signer.columns[table])
            elif m := _CONNECT.match(line):
                database = (m[1] or m[2]).decode("utf-8", "replace")
            elif m := _BODY.match(line):
                self._pass(lines, m[1], line[m.end():])
        self.cut |= any(begun.values())

    @staticmethod
    def _pass(lines: Iterator[bytes], mark: bytes, rest: bytes) -> None:
        """Goes to the end of a function's text, whose lines may look like the dump's own statements."""
        if mark == b"'":  # --disable-dollar-quoting; a quote within the text is doubled
            within = rest.count(mark) % 2 == 0
            while within and (rest := next(lines, b"")):
                within = rest.count(mark) % 2 == 0
        else:
            while mark not in rest and (rest := next(lines, b"")):
                pass

    @staticmethod
    def _columns(lines: Iterator[bytes]) -> list[str]:
        names = []
        for line in lines:
            if line.startswith(b")"):
                break
            if m := _COLUMN.match(line):
                names.append(_name(m[1]))
        return names

    @staticmethod
    def _copy(lines: Iterator[bytes], signer: _Signer, add: Callable[[list[bytes]], None] | None) -> None:
        for row in lines:
            if row.startswith(b"\\."):  # the end: COPY doubles every backslash of a value
                return
            if add and row.endswith(b"\n"):  # else the file was cut within this row
                try:
                    add(row.rstrip(b"\r\n").split(b"\t"))
                except (ValueError, IndexError):
                    signer.unreadable += 1

    @staticmethod
    def _insert(lines: Iterator[bytes], signer: _Signer, add: Callable[[list[bytes]], None], row: bytes) -> None:
        """One row a line: behind the word VALUES, or below it with --rows-per-insert."""
        while True:
            if values := _VALUE.findall(row.rpartition(b")")[0]):
                try:
                    add(values)
                except (ValueError, IndexError):
                    signer.unreadable += 1
            if row.rstrip().endswith(b";") or not (row := next(lines, b"")):
                return

    def result(self, name: str) -> tuple[list[History], list[str]]:
        ours = {at: signer for at, signer in self.signers.items() if signer.known & {"signed_blocks", "signed_attestations"}}
        cut = self.cut and (ours or not self.made)
        unread = [f"this PostgreSQL dump ends before its closing line{self.why}: a part of it is missing. Do not restore from it"] if cut else []
        found: list[History] = []
        databases = {database for database, _ in ours}
        for (database, schema), signer in ours.items():
            which = [f"database {database}"] if len(databases) > 1 else []
            which += [f"schema {schema}"] if len(databases) < len(ours) else []
            where = f" ({', '.join(which)})" if which else ""
            found += signer.histories(name + where, "Web3Signer")
            if absent := [table for table in _NEEDED if table not in signer.filled]:
                unread.append(f"this dump of a signing database has no rows of {', '.join(absent)}{where}")
            if "validators" in signer.filled:
                unread += [text + where for text in signer.unread()]
        return found, unread


def _name(raw: bytes | None) -> str:
    text = (raw or b"").decode("utf-8", "replace")
    return text[1:-1].replace('""', '"') if text.startswith('"') else text


def _names(raw: bytes) -> list[str]:
    return [_name(m[1]) for m in re.finditer(_NAME, raw)]


def _bytea(raw: bytes) -> str:
    """The bytes of a value in hexadecimal, "" for none. A COPY block doubles the backslash, an INSERT quotes the value."""
    if raw in (b"\\N", b"NULL"):
        return ""
    text = raw.strip(b"'").lstrip(b"\\").decode("ascii", "replace")
    if not text.startswith("x"):  # a server set to bytea_output = escape
        raise ValueError
    return bytes.fromhex(text[1:]).hex()


def _signed(raw: bytes) -> str:
    text = _bytea(raw)
    return text if text.strip("0") else ""


# --- registration requests (EIP-8483) --------------------------------------------------------------------------

VALIDATORS = "8b60b223eedaaffd3d87794c0233a8cb540a8483"
BUILDERS = "fda7e1f25b9142e1e4e3e2b01cf8be40620b8483"
# Where the draft had the two of them from 26 to 29 December 2026: the same requests, but the fork reads them elsewhere.
MOVED = {"49712d0f0eb49256e45299f9b50f1df6080a8483": VALIDATORS, "6314e499445033fc9cd5facdde35275e550b8483": BUILDERS}
# The two of them in the draft from 18 to 26 December 2026: one domain for both kinds of proof, the threshold's two bytes
# the other way round, and a fee.
FORMER = {"8874c93c00294137fc7f76089058d1cdf40a8483": VALIDATORS, "b02e5e352e1abbd14ebb6968110cac90270b8483": BUILDERS}
FORMER_FEE = 5 * 10**14  # wei; what comes above it stays in the contract
CONTRACTS = frozenset({VALIDATORS, BUILDERS, *MOVED, *FORMER})
VALIDATOR, BUILDER, CONSOLIDATION = "validator", "builder", "consolidation"
# BLS key 48 and key data 80, threshold 2, proof 2,264; BLS key 48, leanXMSS key 40, proof; source 48, zeros 32, target 48.
LENGTHS = {2394: VALIDATOR, 2352: BUILDER, 128: CONSOLIDATION}
_DIGITS = {2 * n for n in LENGTHS}
SWEEP_MIN, SWEEP_MAX = 32, 8192  # ETH; the fork replaces anything else by the validator's maximum (izar/fork.md),
KEPT = 2048  # which is this with 0x02 credentials and 32 with 0x01

_RUN = re.compile(r"(?<![0-9a-fA-F])[0-9a-fA-F]{256,}")
_CONTRACT = re.compile("|".join(sorted(CONTRACTS)))
_ADDRESS = re.compile(r"[0-9a-f]{40}")
_HEXADECIMAL = re.compile(r"(?:0x)?((?:[0-9a-fA-F]{2})+)")
_SIZE = re.compile("(?:" + "|".join(f"{n:04x}" for n in LENGTHS) + ")(?=[89ab])")  # the end of a word before a BLS key
_DATA_KEYS = ("data", "input", "calldata", "callData")
_CHAIN_KEYS = ("chainId", "chain_id", "chainID", "chain", "network")
_CHAIN_TEXT = re.compile(r"(?i)\bchain[_-]?id\b[\"'\s:=]{1,6}(0x[0-9a-f]{1,8}|\d{1,10})\b")
_CHAIN_NAMES = {"mainnet": 1, "ethereum": 1, "hoodi": 560048, "sepolia": 11155111}
# What a call to one of Lido's adapters is made of, as its ABI names it and as other tools may.
_OPERATOR_KEYS = ("nodeOperatorId", "operatorIndex", "operatorId")
_ITEM_KEYS = (("keyIndex", "key_index"), ("pqData", "pq_data"), ("signature",))
_KEY_DATA, _PROOF = 80, 2264  # bytes
_PROOF_AHEAD = f"{_PROOF:064x}"  # the ABI writes the length before the proof
_KEY = "[89abAB][0-9a-fA-F]{95}"  # a compressed BLS12-381 public key
_LISTED_KEY, _KEYS_ONLY = re.compile(f"(?:0x)?({_KEY})"), re.compile(f"(?:{_KEY})+")
_LONE_PROOF = re.compile(rf"(?<![0-9a-fA-F])[0-9a-fA-F]{{{2 * _PROOF}}}(?![0-9a-fA-F])")
# How a file with a list of keys begins: with a key, with the ABI's word 32 or, in JSON, with anything that numbers its keys.
_LIST_HEAD = re.compile(rf"[\s\"'\[]*(?:0x)?(?:{_KEY}|0{{62}}20)")


class Item(NamedTuple):
    """One registration in a call to an adapter of Lido."""

    number: int  # of the validator's key in the node operator's list
    data: str  # leanXMSS key and VRF root, hexadecimal like the proof
    proof: str


class Call(NamedTuple):
    """Calldata as a file spells it out, in hexadecimal, and what the file says beside it."""

    data: str
    chain: int | None = None
    to: str = ""
    wei: int | None = None
    operator: int | None = None  # these two only for a call to an adapter of Lido
    items: tuple[Item, ...] = ()


@dataclass(frozen=True)
class KeyList:
    """The BLS public keys of a node operator of Lido, by their numbers in its staking module."""

    file: str
    keys: dict[int, str]
    operator: int | None = None
    unused: frozenset[int] = frozenset()  # the numbers of keys without a deposit, if the file tells them apart
    numbered: bool = True  # False for a file of separate keys: the place of a key in it says nothing


@dataclass(frozen=True)
class Request:
    file: str
    place: str  # the file, and which request in it when it has several
    kind: str  # VALIDATOR, BUILDER, CONSOLIDATION, or "" when a call to a contract has another length
    size: int
    contract: str = ""  # the address the file sends it to, if it says
    chain: int | None = None  # the network the file names beside it
    value: int | None = None  # the wei the file sends with it, if it says
    former: bool = False  # built for the contracts of the draft before 26 December 2026
    owner: str = ""  # the BLS public key it is for, hexadecimal like the next two
    key: str = ""
    vrf_root: str = ""
    target: str = ""
    threshold: int = 0
    proof: bytes = b""
    made: tuple[tuple[str, int], ...] = ()  # what the proof was made for: a role, "" in the former draft, and a network
    fault: str = ""  # why the contract refuses it whatever the proof
    # In a call to an adapter of Lido:
    number: int | None = None  # of the validator's key in the list of this node operator
    operator: int | None = None
    call: str = ""  # the call it is part of, by its place, and how many registrations that carries
    size_of_call: int = 0
    stops: tuple[str, ...] = ()  # why the call fails because of it, apart from what the proof was made for

    @property
    def networks(self) -> tuple[int, ...]:
        """Where the contract the request was built for takes the proof."""
        return tuple(chain for role, chain in self.made if role == ("" if self.former else self.kind))

    @property
    def leaf(self) -> int:
        return int.from_bytes(self.proof[:4], "big")

    @property
    def whose(self) -> str:
        """The validator or builder: its BLS key, or its number as long as the key is not known."""
        return self.owner or f"{self.operator}/{self.number}"


# --- leanXMSS, verification only --------------------------------------------------------------------------------

def _keccak_tables() -> tuple[list[int], list[tuple[int, int]]]:
    constants, lanes, r, x, y = [], [], 1, 1, 0
    for t in range(24):
        c = 0
        for j in range(7):
            r = (r << 1 ^ (r >> 7) * 0x71) % 256
            c ^= (r >> 1 & 1) << (1 << j) - 1
        constants.append(c)
        x, y = y, (2 * x + 3 * y) % 5
        lanes.append((x + 5 * y, (t + 1) * (t + 2) // 2 % 64))
    return constants, lanes


_CONSTANTS, _LANES = _keccak_tables()
_MASK = 2**64 - 1


def _keccak256(data: bytes) -> bytes:
    data += b"\x01" + bytes(-(len(data) + 1) % 136)
    data = data[:-1] + bytes([data[-1] | 0x80])
    s = [0] * 25
    for at in range(0, len(data), 136):
        for i in range(17):
            s[i] ^= int.from_bytes(data[at + 8 * i:at + 8 * i + 8], "little")
        for constant in _CONSTANTS:
            c = [s[x] ^ s[x + 5] ^ s[x + 10] ^ s[x + 15] ^ s[x + 20] for x in range(5)]
            d = [c[x - 1] ^ (c[x - 4] << 1 | c[x - 4] >> 63) & _MASK for x in range(5)]
            s = [lane ^ d[i % 5] for i, lane in enumerate(s)]
            moved = s[1]
            for to, turn in _LANES:
                moved, s[to] = s[to], (moved << turn | moved >> 64 - turn) & _MASK
            s = [lane ^ ~s[(i + 1) % 5 + i // 5 * 5] & s[(i + 2) % 5 + i // 5 * 5] for i, lane in enumerate(s)]
            s[0] ^= constant
    return b"".join(lane.to_bytes(8, "little") for lane in s[:4])


def _best_keccak() -> Callable[[bytes], bytes]:
    """OpenSSL has Ethereum's Keccak-256 since 3.2 and is some hundred times faster; elsewhere the one above is used."""
    try:
        if hashlib.new("keccak-256", b"abc").digest() == _keccak256(b"abc"):
            return lambda data: hashlib.new("keccak-256", data).digest()
    except ValueError:
        pass
    return _keccak256


keccak256 = _best_keccak()
_ADAPTER = keccak256(b"registerPQMaterial(uint256,(uint256,bytes,bytes)[])")[:4].hex()
_TRIES = 5_000 if keccak256 is _keccak256 else 250_000  # messages tried in all to find whose a proof is: less than ten seconds
_DOMAINS = {role: keccak256(f"leanXMSS {role}{' ' if role else ''}registration proof of possession v1".encode()) for role in (VALIDATOR, BUILDER, "")}
_FRAME = b"\x00\x12leanXMSS:160-v1" + bytes(3)


def verifies(key: bytes, message: bytes, signature: bytes) -> bool:
    """Whether a leanXMSS signature of a 40-byte message is right, as the draft's verifier contract decides it."""
    if len(key) != 40 or len(message) != 40 or len(signature) != 2264:
        return False
    leaf = int.from_bytes(signature[:4], "big")
    digest = keccak256(signature[4:24] + key + _FRAME + message + signature[:4])
    digits = [digest[i // 4] >> 6 - 2 * (i % 4) & 3 for i in range(80)]
    if sum(digits) != 160:
        return False

    def tweaked(kind: int, address: tuple[int, int, int], data: bytes) -> bytes:
        return keccak256(key[:20] + bytes(9) + bytes([kind]) + b"".join(n.to_bytes(4, "big") for n in address) + data)[:20]

    ends = b""
    for i, digit in enumerate(digits):
        value = signature[24 + 20 * i:44 + 20 * i]
        for step in range(digit, 3):
            value = tweaked(0, (leaf, i, step), value)
        ends += value
    node = tweaked(1, (leaf, 0, 0), ends)
    for level in range(1, 33):
        sibling = signature[1604 + 20 * level:1624 + 20 * level]
        pair = sibling + node if leaf >> level - 1 & 1 else node + sibling
        node = tweaked(2, (0, level, leaf >> level), pair)
    return node == key[20:]


def possession_message(role: str, chain: int, owner: bytes, key: bytes) -> bytes:
    return keccak256(_DOMAINS[role] + chain.to_bytes(32, "big") + owner + key) + bytes(8)


# --- requests in one file ---------------------------------------------------------------------------------------

def _whole(value: Any) -> int | None:
    """A whole number as transaction files write it: 1, "1" or "0x1"."""
    text = str(value).strip().lower()
    try:
        return value if isinstance(value, int) and not isinstance(value, bool) else int(text, 16 if text[:2] == "0x" else 10)
    except ValueError:
        return None


def _chain(value: Any) -> int | None:
    number = _CHAIN_NAMES.get(str(value).strip().lower()) or _whole(value)
    return number if number is not None and 0 < number < 2**64 else None


def _calls(node: Any, chain: int | None, operator: int | None = None) -> Iterable[Call]:
    """Every long hexadecimal string of a JSON document, with the network, the address and the wei named beside it."""
    if isinstance(node, dict):
        chain = next((c for k in _CHAIN_KEYS if (c := _chain(node.get(k))) is not None), chain)
        operator = next((n for k in _OPERATOR_KEYS if (n := _whole(node.get(k))) is not None), operator)
        to = str(node.get("to") or node.get("target") or "").lower().removeprefix("0x")
        wei = _whole(node.get("value"))
        for name, value in node.items():
            if not isinstance(value, str):
                yield from _calls(value, chain, operator)
                continue
            body = _HEXADECIMAL.fullmatch(value.strip()) if name in _DATA_KEYS and _ADDRESS.fullmatch(to) else None
            if body and (to in CONTRACTS or len(body.group(1)) in _DIGITS):
                yield Call(body.group(1), chain, to, wei)
            else:
                sent = wei if body and body.group(1)[:8].lower() == _ADAPTER else None  # not what goes with a call inside this one
                yield from (c._replace(wei=sent) if c.items else c for c in _strings(value, chain, operator))
    elif isinstance(node, list):
        if items := _items(node):
            yield Call("", chain, operator=operator, items=items)
            return
        for i, value in enumerate(node):
            # The arguments of a call in their order: the operator stands before the list.
            before = _whole(node[i - 1]) if i and isinstance(node[i - 1], (int, str)) else None
            named = operator if before is None else before
            yield from _strings(value, chain, named) if isinstance(value, str) else _calls(value, chain, named)


def _strings(text: str, chain: int | None, operator: int | None) -> Iterable[Call]:
    """One string of a JSON document. Safe's Transaction Builder keeps the arguments of a call as JSON inside one."""
    if text.lstrip()[:1] == "[" and _LONE_PROOF.search(text):
        try:
            yield from _calls(json.loads(text), chain, operator)
            return
        except (ValueError, RecursionError):
            pass
    yield from _written(text, chain)


def _items(node: list[Any]) -> tuple[Item, ...]:
    """The registrations of a call to an adapter of Lido, written out as JSON: objects with its names or lists of three values."""
    out = []
    for entry in node:
        values = [next((entry[k] for k in names if k in entry), None) for names in _ITEM_KEYS] if isinstance(entry, dict) else entry
        if not isinstance(values, list) or len(values) != 3 or (number := _whole(values[0])) is None or number < 0:
            return ()
        texts = [_HEXADECIMAL.fullmatch(v.strip()) if isinstance(v, str) else None for v in values[1:]]
        if not (texts[0] and texts[1]):
            return ()
        out.append(Item(number, texts[0].group(1).lower(), texts[1].group(1).lower()))
    return tuple(out) if any(len(i.data) == 2 * _KEY_DATA or len(i.proof) == 2 * _PROOF for i in out) else ()


def _written(text: str, chain: int | None) -> Iterable[Call]:
    """The calldata a text spells out, and the calls packed inside a longer one, such as a Safe's or Multicall3's batch."""
    for run in _RUN.findall(text) if len(text) >= 256 else ():
        if len(run) in _DIGITS:
            yield Call(run, chain)
        else:
            run = run.lower()
            yield from (Call(data, chain, to, wei) for data, to, wei in _packed(run))
            yield from (call._replace(chain=chain) for call in _to_adapters(run))


def _to_adapters(run: str) -> Iterator[Call]:
    """Calls to an adapter of Lido, alone or inside a longer one: known by the selector and the layout behind it."""
    at = run.find(_ADAPTER)
    while at >= 0:
        call = _arguments(run, at // 2 + 4) if at % 2 == 0 else None
        if call:
            yield call
        at = run.find(_ADAPTER, at + (8 + 2 * len(call.items) * (_KEY_DATA + _PROOF) if call else 1))


def _arguments(run: str, start: int) -> Call | None:
    """registerPQMaterial(uint256 nodeOperatorId, (uint256 keyIndex, bytes pqData, bytes signature)[] registrations), taken
    apart as the ABI lays it out; None if it is not. Positions are in bytes from ``start``, where the arguments begin."""
    def word(at: int) -> int:
        digits = run[2 * (start + at):2 * (start + at) + 64]
        if len(digits) < 64:
            raise ValueError
        return int(digits, 16)

    def data(at: int) -> str:
        size, begin = word(at), 2 * (start + at) + 64
        if not 0 < size <= 65536 or len(run) < begin + 2 * size:
            raise ValueError
        return run[begin:begin + 2 * size]

    try:
        first = word(32) + 32  # behind the length of the list; what follows is counted from here
        count = word(first - 32)
        if not 0 < count <= len(run) // 384:  # six words are the least that one registration takes
            return None
        starts = [first + word(first + 32 * i) for i in range(count)]
        return Call("", operator=word(0), items=tuple(Item(word(at), data(at + word(at + 32)), data(at + word(at + 64))) for at in starts))
    except ValueError:
        return None


def _packed(run: str) -> Iterator[tuple[str, str, int | None]]:
    """Calls inside a longer one. Whatever packs them writes the length of the calldata into the word before it."""
    end = 0
    for m in _SIZE.finditer(run):
        start, size = m.end(), 2 * int(m.group(), 16)
        if start < max(end, 64) or run[start - 64:start - 4].strip("0") or len(run) < start + size or (
                size == 256 and (run[start + 96:start + 160].strip("0") or run[start + 160] not in "89ab")):
            continue
        end = start + size
        yield run[start:end], *_receiver(run, start - 64)


def _receiver(run: str, end: int) -> tuple[str, int | None]:
    """The contract a packed call goes to and the wei it carries. The address stands one word before the length in a Safe's
    multiSend and up to nine before it in ABI encodings, where one word says where the calldata begins, counted from the
    address, and the one before that word is the ether, or a flag that the call may fail."""
    for words in range(1, 10):
        at = end - 64 * words
        if at >= 40 and run[at - 40:at] in CONTRACTS:
            head = [int(run[at + 64 * i:at + 64 * (i + 1)], 16) for i in range(words)]
            where = head.index(32 * (words + 1)) if 32 * (words + 1) in head else 1 if words == 1 else 0
            return run[at - 40:at], None if where == 0 or where == 1 < words and head[0] == 1 else head[where - 1]
    return "", None


def may_hold(text: str) -> bool:
    """Whether a file is worth reading for requests: a quick look, with the scheme left out."""
    if ('"to"' in text or '"target"' in text) and _CONTRACT.search(text.lower()):
        return True
    return any(run[0] in "89abAB" and (len(run) != 256 or run[96:160] == "0" * 64) if len(run) in _DIGITS
               else len(run) == 2 * _PROOF or _ADAPTER in (low := run.lower()) or _PROOF_AHEAD in low or next(_packed(low), None) is not None
               for run in _RUN.findall(text))


def requests(file: str, text: str) -> list[Request]:
    """The requests written out in a file, each once."""
    calls: list[Call] | None = None
    if text.lstrip()[:1] in ("{", "["):
        try:
            calls = list(_calls(json.loads(text), None))
        except (ValueError, RecursionError):
            pass
    if calls is None:
        named = {_chain(c) for c in _CHAIN_TEXT.findall(text)}
        calls = list(_written(text, next(iter(named)) if len(named) == 1 else None))
    found: dict[tuple[str, int | None], Request] = {}
    adapters: dict[tuple[Item, ...], Call] = {}
    for call in calls:
        at = call.data.lower(), call.chain
        if call.items:  # a file may hold a call twice, as calldata and written out, and one of them may say more
            seen = adapters.get(call.items, call)
            adapters[call.items] = seen._replace(**{k: v for k, v in call._asdict().items() if getattr(seen, k) is None})
        elif (at not in found or call.to) and (request := _request(file, bytes.fromhex(call.data), call.chain, call.to, call.wei)):
            found[at] = request
    out = list(found.values()) if len(found) == 1 else [replace(r, place=f"{file}, request {i}") for i, r in enumerate(found.values(), 1)]
    for i, call in enumerate(adapters.values(), 1):
        out += _registrations(file, file if len(adapters) == 1 else f"{file}, call {i}", call)
    return out


def _registrations(file: str, place: str, call: Call) -> list[Request]:
    """What a call to an adapter of Lido asks for. Whose BLS key a number stands for, ``settled`` finds out."""
    out: list[Request] = []
    for number, data, proof in call.items:
        stops = []
        if out and number <= (last := out[-1].number or 0):
            stops.append(f"it comes after key {last}, and the adapter takes the numbers only in rising order")
        if len(data) != 2 * _KEY_DATA:
            stops.append(f"its key data has {len(data) // 2:,} bytes instead of {_KEY_DATA}")
        if len(proof) != 2 * _PROOF:
            stops.append(f"its proof of possession has {len(proof) // 2:,} bytes instead of {_PROOF:,}")
        if data[:64] == "0" * 64:
            stops.append("its key data begins with 32 zero bytes, which marks a consolidation")
        out.append(Request(file, f"{place}, key {number}", VALIDATOR, (len(data) + len(proof)) // 2, chain=call.chain, value=call.wei, key=data[:80],
                           vrf_root=data[80:], proof=bytes.fromhex(proof), number=number, operator=call.operator, call=place,
                           size_of_call=len(call.items), stops=tuple(stops)))
    return out


def unread_proofs(text: str, asked: Iterable[Request]) -> int:
    """How many proofs of possession a file holds outside the requests that were read in it: alone, or in a call unknown here.
    A proof is made of hash values, so no byte is frequent in it; code and other calldata of the same length are full of zeros."""
    text = text.lower()
    held = {m.group() for m in _LONE_PROOF.finditer(text)}
    for run in _RUN.findall(text):
        held |= {run[at.end():at.end() + 2 * _PROOF] for at in re.finditer(_PROOF_AHEAD, run) if len(run) >= at.end() + 2 * _PROOF}
    return sum(1 for proof in held - {r.proof.hex() for r in asked} if max(Counter(bytes.fromhex(proof)).values()) < 64)


def key_lists(file: str, text: str) -> list[KeyList]:
    """The BLS keys of a node operator of Lido by number: the answer of Lido's Keys API, or the one long string that the staking
    module returns for getSigningKeys, counted from 0. A file of separate keys is read too, without numbers. An "index"
    outside the Keys API is as a rule the validator's number on the beacon chain, and says nothing here."""
    obj: Any = None
    if not _LIST_HEAD.match(text):
        if text.lstrip()[:1] not in ("{", "[") or not re.search(r'"(?:operatorIndex|keyIndex|result)"', text) or not _LISTED_KEY.search(text):
            return []
        try:
            obj = json.loads(text)
        except (ValueError, RecursionError):
            return []
    if isinstance(obj, dict) and isinstance(obj.get("result"), str):  # of an eth_call
        text = obj["result"]
    bare = re.sub(r"0x|[\s\"',\[\]]", "", text)
    if answer := re.match(rf"{32:064x}([0-9a-fA-F]{{64}})", bare):  # as the ABI returns it
        bare = bare[128:128 + 2 * int(answer.group(1), 16)]
    if _KEYS_ONLY.fullmatch(bare):
        keys = {i // 96: bare[i:i + 96].lower() for i in range(0, len(bare), 96)}
        return [KeyList(file, keys, numbered=bool(answer) or (len(keys) > 1 and len(re.findall(r"[0-9a-fA-F]{96,}", text)) == 1))]
    lists: dict[tuple[str, int | None], tuple[dict[int, str], set[int]]] = defaultdict(lambda: ({}, set()))
    for node in _objects(obj):
        key, number = node.get("key") or node.get("pubkey"), _whole(node.get("keyIndex", node.get("index") if "operatorIndex" in node else None))
        if number is not None and isinstance(key, str) and (m := _LISTED_KEY.fullmatch(key.strip())):
            keys, unused = lists[str(node.get("moduleAddress")), next((n for k in _OPERATOR_KEYS if (n := _whole(node.get(k))) is not None), None)]
            keys[number] = m.group(1).lower()
            if node.get("used") is False:
                unused.add(number)
    return [KeyList(file, keys, operator, frozenset(unused)) for (_, operator), (keys, unused) in lists.items()]


def _objects(node: Any) -> Iterator[dict[str, Any]]:
    if isinstance(node, dict):
        yield node
    for value in node.values() if isinstance(node, dict) else node if isinstance(node, list) else ():
        if isinstance(value, (dict, list)):
            yield from _objects(value)


def distinct(asked: Iterable[Request]) -> list[Request]:
    """Without the copies of a request that lie in other files: sending one again changes nothing."""
    first: dict[tuple[Any, ...], Request] = {}
    for r in asked:
        first.setdefault((r.owner, r.key, r.vrf_root, r.target, r.proof, r.threshold, r.chain, r.kind or r.place, r.operator, r.number, r.stops, *_sent(r)), r)
    return list(first.values())


def settled(asked: list[Request], lists: list[KeyList], known: Iterable[str]) -> list[Request]:
    """The requests with the BLS keys that a call to an adapter of Lido leaves out.

    The adapter takes the key that has the number in the operator's list; the proof shows which key it was made for. The two
    are compared where ``lists`` holds the operator's keys. ``known`` are the other BLS public keys among the files: like a
    list without numbers, they tell whose proof it is, but not which number the key has.
    """
    tries = [_TRIES]
    every = dict.fromkeys([*(key for keys in lists for key in keys.keys.values()), *known, *(r.owner for r in asked if r.owner)])
    return [r if r.number is None or len(r.key) != 80 or len(r.proof) != _PROOF else _settle(r, r.number, lists, every, tries) for r in asked]


def _settle(r: Request, number: int, lists: list[KeyList], every: dict[str, None], tries: list[int]) -> Request:
    own = [keys for keys in lists if keys.numbered and (keys.operator is None or r.operator is None or keys.operator == r.operator)
           # The module may have been asked for one key by its number, and then its answer does not begin with key 0.
           and (number in keys.keys or keys.operator is not None or len(keys.keys) > 1)]
    named = [(keys, keys.keys[number]) for keys in own if number in keys.keys]
    if named and all(number in keys.unused for keys, _ in named):  # else an older answer lies beside a newer one
        r = replace(r, stops=(*r.stops, f"it has no deposit yet ({named[0][0].file})"))
    for _, owner in named:
        if made := _made(owner, r.key, r.proof, r.chain):
            return replace(r, owner=owner, made=made)
    failed = {owner for _, owner in named}
    for owner, n, file in _others(number, own, every):
        if owner in failed:
            continue
        failed.add(owner)
        tries[0] -= len(_tried(r.chain))
        if tries[0] < 0:
            break
        if made := _made(owner, r.key, r.proof, r.chain, (VALIDATOR,)):
            every[owner] = every.pop(owner)  # the next proof is most likely another key's
            why = r.stops
            if file:
                why = *why, f"its proof was made for key {n} of {file}"
            elif named:
                why = *why, f"its proof was made for another validator than key {number} of {named[0][0].file}"
            return replace(r, owner=owner, made=made, stops=why)
    if not named:
        return r
    tried = _and(network(c) for c in _tried(r.chain))
    return replace(r, owner=named[0][1], stops=(
        *r.stops, f"its proof of possession does not verify for that key of {named[0][0].file} on {tried}"))


def _others(number: int, own: list[KeyList], every: Iterable[str]) -> Iterator[tuple[str, int, str]]:
    """The operator's other keys with their numbers and files, the nearest number first, as most mistakes are off by one; then
    every other key."""
    for n in (number - 1, number + 1):
        yield from ((keys.keys[n], n, keys.file) for keys in own if n in keys.keys)
    yield from ((key, n, file) for _, n, key, file in sorted((abs(n - number), n, key, keys.file) for keys in own for n, key in keys.keys.items()))
    yield from ((key, 0, "") for key in list(every))


def _request(file: str, raw: bytes, chain: int | None, contract: str, wei: int | None) -> Request | None:
    kind, former = LENGTHS.get(len(raw), ""), contract in FORMER
    # A compressed BLS12-381 key has its first bit set and, unless it is the point at infinity, its second bit clear.
    looks = kind and raw[0] >> 6 == 2 and (kind != CONSOLIDATION or (raw[48:80] == bytes(32) and raw[80] >> 6 == 2))
    if not looks and contract not in CONTRACTS:
        return None
    found = Request(file, file, kind, len(raw), contract, chain, wei, former, owner=raw[:48].hex())
    role = MOVED.get(contract) or FORMER.get(contract, contract)
    if not kind or contract in CONTRACTS and (role == BUILDERS) != (kind == BUILDER):
        takes = "2,352 bytes" if role == BUILDERS else "2,394 bytes for a registration and 128 for a consolidation"
        return replace(found, kind="", owner="", fault=f"calldata of {len(raw):,} bytes, while the contract takes {takes}")
    if kind == CONSOLIDATION:
        return replace(found, target=raw[80:].hex(), fault="" if raw[48:80] == bytes(32) else
                       "a consolidation needs 32 zero bytes before its target")
    key, proof = raw[48:88], raw[-2264:]
    if kind == VALIDATOR and key[:32] == bytes(32):
        return replace(found, key=key.hex(), proof=proof, vrf_root=raw[88:128].hex(),
                       fault="the key data begins with 32 zero bytes, which marks a consolidation")
    made = _made(raw[:48].hex(), key.hex(), proof, chain)
    if contract not in CONTRACTS:  # only the proof can tell which version it was built for
        former = bool(made) and not made[0][0]
    found = replace(found, key=key.hex(), proof=proof, made=made, former=former)
    return found if kind == BUILDER else replace(
        found, vrf_root=raw[88:128].hex(), threshold=int.from_bytes(raw[128:130], "little" if former else "big"))


def _made(owner: str, key: str, proof: bytes, chain: int | None, roles: Iterable[str] = ()) -> tuple[tuple[str, int], ...]:
    """What a proof of possession was made for: the role and the network for which it verifies. It cannot be more than one."""
    bls, new = bytes.fromhex(owner), bytes.fromhex(key)
    return next((((role, c),) for role in roles or _DOMAINS for c in _tried(chain) if verifies(new, possession_message(role, c, bls, new), proof)), ())


def _tried(chain: int | None) -> dict[int, None]:
    return dict.fromkeys([*([chain] if chain is not None else []), *NETWORKS])


# --- several requests -------------------------------------------------------------------------------------------

def _and(names: Iterable[str], between: str = ", ") -> str:
    items = list(names)
    return between.join(items[:4]) + (f" and {len(items) - 4} more" if len(items) > 4 else "")


def _problem(kind: str, involved: list[Request], detail: str, files: Iterable[str] = ()) -> Problem:
    return Problem(kind, tuple(dict.fromkeys([*(r.file for r in involved), *files])), detail)


def request_problems(asked: list[Request], held: list[Keystore], signed: list[History]) -> list[Problem]:
    """What would go wrong with these requests, on the chain or with the keys they register."""
    out = [p for r in asked for p in (*(_alone(r) if r.number is None else ()), *_values(r))] + _to_lido(asked) + _targets(asked)
    keys = defaultdict(list)
    for r in asked:
        # Only a proof that verifies shows that the key signed; a leaf is gone even where the contract refuses it. One key
        # under two numbers of a call is one key for two validators, whether or not their BLS keys are known.
        if r.made or (r.number is not None and not r.owner):
            keys[r.key].append(r)
    for key, rs in keys.items():
        out += _key(rs, [k for k in held if k.key == key], [h for h in signed if h.leanxmss and h.key == key])
    return out


def _to_lido(asked: list[Request]) -> list[Problem]:
    """Calls that an adapter of Lido would refuse. One registration that fails takes the others of its call with it."""
    calls: dict[str, list[Request]] = defaultdict(list)
    for r in asked:
        if r.number is not None:
            calls[r.call].append(r)
    out = []
    for call, rs in calls.items():
        why = _sent(rs[0]) + [f"key {r.number}: {' and '.join(bad)}" for r in rs if (bad := [*r.stops, *(_proof(r) if r.made else [])])]
        if why:
            carries = rs[0].size_of_call
            out.append(_problem("call", rs, f"{call}, a call with {carries} registration(s): {_and(why, between='; ')}"))
    return out


def _targets(asked: list[Request]) -> list[Problem]:
    """Consolidations the chain would drop, and targets without room for what is moved into them."""
    out, own = [], defaultdict(list)  # what each validator asks for itself
    sources: dict[str, list[Request]] = defaultdict(list)
    order = {id(r): i for i, r in enumerate(asked)}
    for r in asked:
        if r.kind in (VALIDATOR, CONSOLIDATION):
            own[r.owner].append(r)
        if r.kind == CONSOLIDATION and r.target != r.owner:
            sources[r.target].append(r)
    for target, moved in sources.items():
        theirs, keys = own[target], [t for t in own[target] if t.kind == VALIDATOR]
        for r in moved if theirs and not keys else ():
            out.append(_problem("ignored", [r], f"{r.place}: its target asks only to be consolidated itself ({theirs[0].place})"))
        if keys and len({t.file for t in keys}) == 1:  # requests are taken in the order of the batch
            out += [_problem("ignored", [r], f"{r.place}: stands before the registration of its target ({keys[0].place})")
                    for r in moved if r.file == keys[0].file and order[id(r)] < order[id(keys[0])]]
        room = max((t.threshold if SWEEP_MIN <= t.threshold <= SWEEP_MAX else KEPT if t.number is None else SWEEP_MAX for t in keys), default=0)
        count = len({r.owner for r in moved})
        if keys and SWEEP_MIN * (count + 1) > room:
            total = SWEEP_MIN * (count + 1)
            out.append(_problem("values", [keys[-1], *moved], f"{keys[-1].place}: {count} validator(s) are to be consolidated into it, {total:,} ETH "
                                f"with its own at 32 ETH each, and it can hold no more than {room:,}"))
    return out


def _alone(r: Request) -> list[Problem]:
    """What the contract answers to a request, as far as the file says where it goes and with what."""
    why = ([r.fault] if r.fault else _proof(r) if r.kind != CONSOLIDATION else []) + _sent(r)
    out = [_problem("rejected", [r], f"{r.place}: {'; '.join(why)}")] if why else []
    if r.kind == CONSOLIDATION and r.owner == r.target:
        out.append(_problem("ignored", [r], f"{r.place}: consolidates a validator into itself"))
    return out


def _proof(r: Request) -> list[str]:
    """Why the contract refuses the proof of possession, if it does."""
    if not r.made:
        tried = _and(network(c) for c in _tried(r.chain))
        return [f"the proof of possession does not verify for {tried}"]
    role, where = r.made[0][0], _and(network(c) for _, c in r.made)
    if r.networks:
        if r.chain is None or r.chain in r.networks:
            return []
        return [f"sent to {network(r.chain)}, but its proof was made for {where}"]
    if role and not r.former:
        return [f"its proof was made for the {role}s' contract ({where})"]
    return [f"its proof was made for the contracts of the draft {'since' if role else 'before'} 26 December 2026 ({where})"]


def _sent(r: Request) -> list[str]:
    """Why the contract refuses a request whatever is in it: another version, or ether that comes with it."""
    why = []
    if r.former and (r.chain is None or r.chain in NETWORKS):
        why.append("built for the contracts of the draft before 26 December 2026, which only developer networks have")
    if r.contract in MOVED and any(c in NETWORKS for c in ((r.chain,) if r.chain is not None else r.networks)):
        why.append("goes to the address that the draft named until 29 December 2026; the fork reads no request from there")
    if r.value is not None and (r.value < FORMER_FEE if r.former else r.value):
        whole, rest = divmod(r.value, 10**18)
        eth = str(whole) + (f".{rest:018d}".rstrip("0") if rest else "")
        why.append(f"sent with {eth} ETH, while "
                   + ("this contract takes no less than 0.0005" if r.former else "the contract refuses a call that carries any"))
    return why


def _values(r: Request) -> list[Problem]:
    if r.kind != VALIDATOR:
        return []
    wrong, eth = [], r.threshold
    if eth and not SWEEP_MIN <= eth <= SWEEP_MAX:
        swapped = int.from_bytes(eth.to_bytes(2, "little"), "big")
        meant = SWEEP_MIN <= swapped <= SWEEP_MAX
        wrong.append(f"sweep threshold {eth:,} ETH" + (f", which is {swapped:,} with its two bytes swapped" if meant else ""))
    if r.vrf_root and not int(r.vrf_root, 16):
        wrong.append("the VRF root is zero")
    return [_problem("values", [r], f"{r.place}: {'; '.join(wrong)}")] if wrong else []


def _key(rs: list[Request], held: list[Keystore], logs: list[History]) -> list[Problem]:
    out: list[Problem] = []
    place = _and(r.place for r in rs)
    owners = {(r.kind, r.whose) for r in rs}
    if len(owners) > 1:
        kinds = [(kind, n) for kind in (VALIDATOR, BUILDER) if (n := sum(1 for k, _ in owners if k == kind))]
        whose = " and ".join(f"{n} {kind}{'s' if n > 1 else ''}" for kind, n in kinds)
        out.append(_problem("shared", rs, f"{place}: one key for {whose}"))
    rs = [r for r in rs if r.made]
    leaves: dict[int, dict[bytes, Request]] = defaultdict(dict)
    for r in rs:
        leaves[r.leaf].setdefault(r.proof, r)
    for leaf, made in leaves.items():
        if len(made) > 1:  # two signatures that both verify and differ
            two = list(made.values())
            out.append(_problem("leaf_twice", two, f"{_and(r.place for r in two)}: {len(two)} different signatures at leaf {leaf:,}"))
    out += _request_networks(rs, held, logs, place) if rs else []
    for r in rs:
        known = [h for h in logs if ROOTS.get(h.root) in (None, *(NETWORKS.get(c) for _, c in r.made))]
        if known and not any(first <= r.leaf <= last for h in known for first, last in h.used):
            names = tuple(dict.fromkeys(h.file for h in known))
            out.append(_problem("unrecorded", [r], f"{r.place}: its proof used leaf {r.leaf:,}, which {_and(names)} does not record",
                                names))
    return out


def _request_networks(rs: list[Request], held: list[Keystore], logs: list[History], place: str) -> list[Problem]:
    seen = {network(c): r.file for r in rs for _, c in r.made}
    others = [(network(k.chain), k.file) for k in held if k.chain is not None] + [(ROOTS[h.root], h.file) for h in logs if h.root in ROOTS]
    if len({name for name, _ in others}) > 1:
        return []  # the keystores and histories disagree without the requests: problems() says so
    for name, file in others:
        seen.setdefault(name, file)
    if len(seen) < 2:
        return []
    where = _and(f"{name} ({file})" for name, file in seen.items())
    return [_problem("networks", rs, f"{place}: {where}", seen.values())]


def left_out(asked: list[Request], lists: list[KeyList], registered: Iterable[str] = ()) -> list[tuple[KeyList, list[int]]]:
    """For every list with a key that is asked for here: the numbers of its keys with a deposit whose request is missing or
    would be refused, alone or with the call it is in. ``registered`` are BLS keys that the contract's log shows as done."""
    fail = {r.call for r in asked if r.stops or (r.number is not None and (_sent(r) or (r.made and _proof(r))))}
    sent = {*registered, *(r.owner for r in asked if r.kind == CONSOLIDATION or (r.made and r.networks and r.call not in fail))}
    here = {r.owner for r in asked}
    once = {frozenset(keys.keys.items()): keys for keys in reversed(lists) if keys.numbered and not here.isdisjoint(keys.keys.values())}
    return [(keys, [n for n, key in sorted(keys.keys.items()) if key not in sent and n not in keys.unused]) for keys in reversed(once.values())]


def _numbers(numbers: list[int]) -> str:
    """5, 17, 20-28"""
    runs: list[list[int]] = []
    for n in numbers:
        if runs and n == runs[-1][-1] + 1:
            runs[-1][1:] = [n]
        else:
            runs.append([n])
    return _and("-".join(str(n) for n in run) for run in runs)


def request_notes(asked: list[Request], signed: list[History], lists: Iterable[KeyList] = (), told: str = "",
          registered: Iterable[str] = ()) -> tuple[list[str], list[str]]:
    """What was checked, and what these files cannot answer. ``told``: what else is here from the chain, the "state" of these
    validators or the contract's "log"."""
    lists = list(lists)
    known = [r for r in asked if r.kind]
    proved = [r for r in known if r.networks]
    per = Counter(network(c) for r in proved for c in r.networks)
    done = [f"registration requests (EIP-8483): {_count(known)}" + (f"; {len(proved)} proof(s) of possession verify: "
            + ", ".join(f"{name} {n}" for name, n in per.most_common()) if proved else "")]
    direct, called = [r for r in known if r.number is None], [r for r in known if r.number is not None]
    latest: dict[tuple[bool, str], set[tuple[Any, ...]]] = defaultdict(set)
    for r in direct:
        latest[r.kind == BUILDER, r.owner].add((r.key or r.target, r.vrf_root, r.threshold))
    for r in called:  # the same key and proof as a request beside it are what the call was built from
        if not any(ask[:2] == (r.key, r.vrf_root) for ask in latest[False, r.whose]):
            latest[False, r.whose].add((r.key, r.vrf_root, None))
    if twice := sum(1 for asks in latest.values() if len(asks) > 1):
        done.append(f"{twice} validator(s) or builder(s) have more than one request here: the one the chain takes last counts")
    if called:
        done.append(f"{len(called)} of them are in {len({r.call for r in called})} call(s) to an adapter of Lido (LIP-46), which name a validator by "
                    f"the number of its key; the BLS key was found for {sum(1 for r in called if r.owner)}. The adapter sets the sweep threshold, and "
                    "one registration that fails takes its whole call with it")
    if plain := sum(1 for r in direct if r.kind == VALIDATOR and not r.threshold):
        done.append(f"{plain} registration(s) leave the sweep threshold at zero: the fork then keeps the validator's own maximum")
    if asks := Counter(r.threshold for r in known if r.kind == VALIDATOR and r.threshold):
        done.append("sweep thresholds asked for: " + _and(f"{eth:,} ETH in {n} request(s)" for eth, n in asks.most_common())
                    + (f"; {SWEEP_MAX:,} ETH is {SWEEP_MIN} in the byte order of the draft before 26 December 2026"
                       if any(r.threshold == SWEEP_MAX and not r.former for r in known) else ""))
    if former := sum(1 for r in known if r.former):
        done.append(f"{former} request(s) are built for the contracts of the draft before 26 December 2026; those since then refuse them")
    left = ["whether the network has the contract at that address, and whether each " + ("request is sent from its validator's withdrawal address"
            if told else "validator exists, has not started to exit, has 0x01 or 0x02 credentials and sends the request from its withdrawal address")
            + " was not checked: that is on the chain, not in these files"] if direct and told != "log" else []
    if known:
        left.append("when registration ends is not known yet: by a draft (EIP-8588) the contracts close at a time still to be set, and a "
                    "request that waits in the queue then is lost without an error")
    if called and told != "log":
        left.append("whether a call to an adapter of Lido comes from the operator's owner address or the registrant named there, before the "
                    "adapter is paused, and whether each validator has a deposit and has not started to exit was not checked: that is on the chain")
    placed = {(n, key) for keys in lists if keys.numbered for n, key in keys.keys.items()}
    for n, what in ((sum(1 for r in called if not r.owner),
                     "name their validator only by a number, and its BLS key was not found in these files: the proof could not be checked"),
                    (sum(1 for r in called if r.owner and not r.stops and (r.number, r.owner) not in placed),
                     "carry a proof for a BLS key that is among these files, but no file here says that the key has the number in the call")):
        if n:
            left.append(f"{n} registration(s) {what}. Put the operator's list of keys beside the call, as Lido's Keys API gives it or as "
                        "the staking module returns it for getSigningKeys from key 0 on")
    for keys, missing in left_out(asked, lists, registered):
        if missing:
            whose = f" of operator {keys.operator}" if keys.operator is not None else ""
            left.append(f"{keys.file}: {len(missing)} of {len(keys.keys) - len(keys.unused)} keys{whose} have no registration request here that "
                        f"would go through: {_numbers(missing)}. A validator without a registered key is exited at the fork (EIP-8530), "
                        "unless it has left before")
    if away := sum(1 for r in known if r.kind == CONSOLIDATION and (False, r.target) not in latest):
        left.append(f"{away} consolidation(s) name a target without a registration in these files: it must have registered before them")
    keep = {r.owner for r in direct if r.kind == VALIDATOR and not r.threshold}
    if into := {r.target for r in known if r.kind == CONSOLIDATION} & keep:
        left.append(f"{len(into)} target(s) of consolidations register without a sweep threshold: such a validator holds 2,048 ETH with 0x02 "
                    "credentials and 32 with 0x01, and the fork moves nothing into it beyond that")
    if other := sum(1 for r in known if r.contract and r.contract not in CONTRACTS):
        left.append(f"{other} request(s) go to an address that the draft of 29 December 2026 does not name; it changes with the contract's code, "
                    "and a call to an address without code succeeds and registers nothing")
    logged = {h.key for h in signed if h.leanxmss}
    if new := [r for r in known if r.made and r.key not in logged]:
        leaves = _and(f"{leaf:,}" for leaf in sorted({r.leaf for r in new}))
        left.append(f"{len({r.key for r in new})} key(s) registered here have no signing history among these files: their proofs used "
                    f"leaf {leaves}, and the signer that will use the key has to know it")
    return done, left


def _count(rs: list[Request]) -> str:
    kinds = Counter(r.kind for r in rs)
    return ", ".join(f"{kinds[kind]} for {kind}s" if kind != CONSOLIDATION else f"{kinds[kind]} to consolidate"
                     for kind in (VALIDATOR, BUILDER, CONSOLIDATION) if kinds[kind]) or "none that can be read"


# --- the log of the registration contract ----------------------------------------------------------------------

# Sender 20 bytes, BLS key 48, key data 80 and sweep threshold 2; for a builder the leanXMSS key of 40 bytes instead of the last two.
LOGGED = {300: VALIDATOR, 216: BUILDER}
STAYS = 2**64 - 1  # the exit epoch of a validator that has not started to exit

_OBJECT = re.compile(r"\{[^{}]*\}")
_OBJECT_MAX = 1 << 20  # characters; an entry of a log has less than a thousand
_ENTRY = "- address:"  # how each entry begins in what cast prints without --json
# One expression for each field: they are looked for a million times, and one that begins with a word is found quickly.
_FIELDS = {name: re.compile(name + r"""["']?\s*:\s*["']?([^"'\s,}\]]*)""")
           for name in ("address", "blockNumber", "data", "logIndex", "removed", "pubkey", "withdrawal_credentials", "exit_epoch")}
_NO_TOPICS = re.compile(r"""topics["']?\s*:\s*\[\s*\]""")
_LOG_ENTRY = re.compile(r"""\bdata["']?\s*:\s*["']?0x[0-9a-fA-F]{40}[89abAB](?:[0-9a-fA-F]{259}|[0-9a-fA-F]{175})(?![0-9a-fA-F])""")
_LOG_HEAD = re.compile(r'"(chainId|fromBlock|toBlock)"\s*:\s*"?(\w+)')
_RECEIPT = '"logsBloom"'  # of a transaction: its records are real, but it is no log that could show what is missing
_CREDENTIALS_FIELD = '"withdrawal_credentials"'

Who = tuple[str, str]  # a role and a BLS key

# What is said about a record.
_SAYS = {
    "blocks": "blocks {first:,} to {last:,}",
    "elsewhere": "it was sent to 0x{contract}, an address the fork does not read",
    "sender": "it was sent by 0x{sender}, and the validator's withdrawal address is 0x{address}",
    "credentials": "the validator has 0x00 withdrawal credentials",
    "taken": "its key was registered before for another validator, in block {block:,}",
    "itself": "it consolidates the validator into itself",
    "target": "the target of the consolidation had not registered a key for itself by then",
    "ignored": "{name}: the record of block {block:,} does not count: {why}{rest}",
    "still": "; the one of block {block:,} still does",
    "missing": "{n:,} validator(s) or builder(s) without a record in the log ({blocks}): {names}",
    "foreign": "{name}: the last record, of block {block:,} and sent by 0x{sender}, names a key that none of these files holds{rest}",
    "moves": ("{name}: the last record, of block {block:,} and sent by 0x{sender}, moves the validator into 0x{target}…, which none of "
              "these files asks for{rest}"),
    "unheld": ("{name}: the last record, of block {block:,}, names a key that is here only in a request: no keystore or signing history "
               "here holds it, and {spare:,} key(s) that they do hold are registered for nobody"),
    "replaced": "; it replaced the one of block {block:,}, which agrees with them",
    "values": "{name}: the record of block {block:,} has {what}",
    "root": "another VRF root than the request",
    "threshold": "a sweep threshold of {got:,} ETH, the request {meant:,}",
    "exits": "{place}: its validator has started to exit",
    "target_exits": "{place}: its target has started to exit",
    "no_address": "{place}: its validator has 0x00 withdrawal credentials, so no address can send the request",
}


def _say(text: str, /, **values: Any) -> str:
    return _SAYS[text].format(**values)


def _found(kind: str, files: Iterable[str], said: str, keys: int = 1) -> Problem:
    return Problem(kind, tuple(dict.fromkeys(files)), said, keys=keys)


class LogRecord(NamedTuple):
    """A request that the contract took, as its log holds it."""

    file: str
    block: int
    at: int  # its place among all logs of the block
    contract: str
    sender: str
    role: str  # VALIDATOR or BUILDER
    owner: str  # the BLS key it is for
    key: str = ""  # the leanXMSS key, "" for a consolidation
    vrf_root: str = ""
    target: str = ""
    threshold: int = 0

    @property
    def who(self) -> Who:
        return self.role, self.owner


class Own(NamedTuple):
    """What the other files hold: the things of the owner that the log is compared with."""

    asked: list[Request]
    held: list[Keystore] = []
    signed: list[History] = []
    lists: list[KeyList] = []
    bls: Iterable[str] = ()  # the BLS keys of the keystores

    def signers(self) -> set[str]:
        """The leanXMSS keys that a signer has: a request alone does not say that. A keystore may leave its public key out."""
        return {key for key in (*(k.key for k in self.held), *(h.key for h in self.signed if h.leanxmss)) if len(key) == 80}

    def keys(self) -> set[str]:
        return self.signers() | {r.key for r in self.asked if len(r.key) == 80}

    def validators(self) -> dict[str, str]:
        """The BLS keys whose validators should be registered, each with its number in an operator's list if there is one."""
        out = dict.fromkeys(self.bls, "")
        for keys in self.lists:
            out.update({key: f"{keys.file}, key {n}" if keys.numbered else "" for n, key in keys.keys.items() if n not in keys.unused})
        return out

    def once(self) -> set[str]:
        """The BLS keys that a signing history names: of validators that may have left long ago."""
        return {h.key for h in self.signed if not h.leanxmss}


class Standing(NamedTuple):
    """A validator as a beacon node or its own deposit data describes it."""

    address: str  # its withdrawal address, "" with 0x00 credentials
    leaves: bool = False  # it has started to exit
    live: bool = False  # said by a beacon node: deposit data knows nothing of an exit


# --- the files of the log --------------------------------------------------------------------------------------------------

def holds_log(text: str) -> bool:
    """Whether a file has records of the contract or says where validators withdraw to; the beginning of a long one is enough."""
    return _CREDENTIALS_FIELD in text or _LOG_ENTRY.search(text) is not None or ('"logs"' in text[:4000] and len(_head(text)) == 3)


def _head(text: str) -> dict[str, int]:
    """The network and the blocks that a saved log begins with, if it was saved by the script that comes with leafcheck."""
    named = {name: _whole(value) for name, value in _LOG_HEAD.findall(text[:4000])}
    return {name: value for name, value in named.items() if value is not None}


def pieces(chunks: Iterable[str]) -> Iterator[str]:
    """The innermost objects of a JSON text, or the entries of a log that cast printed as text, one at a time however long it is."""
    rest, printed = "", None
    for chunk in chunks:
        rest += chunk
        if printed is None:
            if len(rest.lstrip()) < len(_ENTRY):
                continue
            printed = rest.lstrip().startswith(_ENTRY)
            rest = "\n" + rest.lstrip() if printed else rest
        if printed:
            *entries, rest = rest.split("\n" + _ENTRY)
            yield from ("address:" + entry for entry in entries if entry)
            rest = "\n" + _ENTRY + rest
            continue
        end = 0
        for m in _OBJECT.finditer(rest):
            end = m.end()
            yield m.group()
        opened = rest.rfind("{", end)
        rest = rest[opened:] if 0 <= opened and len(rest) - opened <= _OBJECT_MAX else ""
    if printed:
        yield "address:" + rest[1 + len(_ENTRY):]


@dataclass
class RegistrationLog:
    """What the files hold about these BLS and leanXMSS keys, of the contract's log and of the validators' own state."""

    validators: frozenset[str]
    keys: frozenset[str]
    records: dict[tuple[int, int, str], LogRecord] = field(default_factory=dict)
    standing: dict[str, Standing] = field(default_factory=dict)
    read: dict[str, int] = field(default_factory=dict)  # file -> how many records of any validator it has
    sent_to: Counter[tuple[str, str]] = field(default_factory=Counter)  # role and contract of all of these
    covered: dict[int, list[tuple[int, int]]] = field(default_factory=lambda: defaultdict(list))  # network -> blocks that a file says it has searched
    seen: list[int] = field(default_factory=list)  # the first and the last block with a record, for each file that does not say it
    chains: dict[int, None] = field(default_factory=dict)
    whole: bool = False  # a file is a log from its beginning to its end, not only the receipt of some transactions
    cut: list[str] = field(default_factory=list)  # files that stop in the middle of an entry

    def take(self, file: str, chunks: Iterable[str]) -> None:
        start, end, receipt, count, low, high = "", "", False, 0, 0, 0

        def watched() -> Iterator[str]:
            nonlocal start, end, receipt
            for chunk in chunks:
                start += chunk if len(start) < 4000 else ""
                receipt = receipt or _RECEIPT in end + chunk
                end = (end + chunk)[-100:]
                yield chunk

        for piece in pieces(watched()):
            digits = _value(piece, "data")[2:].lower()
            role = LOGGED.get(len(digits))
            if role is None:
                self._validator(piece)
                continue
            block = _place(_value(piece, "blockNumber"))
            if block is None or digits[40] not in "89ab" or _value(piece, "removed") == "true" or not _NO_TOPICS.search(piece):
                continue
            count += 1
            low, high = (min(low, block), max(high, block)) if count > 1 else (block, block)
            contract, owner, data = _value(piece, "address")[2:].lower(), digits[40:136], digits[136:]
            self.sent_to[role, contract] += 1
            if owner not in self.validators and data[:80] not in self.keys:
                continue
            at = _place(_value(piece, "logIndex"))
            kept = LogRecord(file, block, count if at is None else at, contract, digits[:40], role, owner)
            if role == BUILDER:
                kept = kept._replace(key=data)
            elif data[:64] == "0" * 64:
                kept = kept._replace(target=data[64:160])
            else:
                kept = kept._replace(key=data[:80], vrf_root=data[80:160], threshold=int.from_bytes(
                    bytes.fromhex(data[160:]), "little" if contract in FORMER else "big"))
            self.records.setdefault((block, kept.at, contract), kept)
        head = _head(start)
        if cut := start.lstrip()[:1] in ("{", "[") and end.rstrip()[-1:] not in ("}", "]"):
            self.cut.append(file)
        if len(head) == 3:
            self.chains[head["chainId"]] = None
        if len(head) == 3 and not cut:
            self.covered[head["chainId"]].append((head["fromBlock"], head["toBlock"]))
        elif count:
            self.seen += [low, high]
        else:
            return
        self.read[file] = count
        self.whole = self.whole or not (receipt or cut)

    def _validator(self, piece: str) -> None:
        key = _value(piece, "pubkey").removeprefix("0x").lower()
        credentials, exits = _value(piece, "withdrawal_credentials").removeprefix("0x").lower(), _value(piece, "exit_epoch")
        if key not in self.validators or len(credentials) != 64:
            return
        live = bool(exits)
        # 0x00 credentials in deposit data may have been changed since, the other kinds keep their address.
        address = credentials[24:] if credentials[:2] in ("01", "02", "03") else ""
        if live or (address and key not in self.standing):
            self.standing[key] = Standing(address, live and _place(exits) != STAYS, live)

    def contract(self, role: str) -> str:
        """The address whose requests the fork reads: the draft's, or on a network that has another one the address with the most records."""
        ours = VALIDATORS if role == VALIDATOR else BUILDERS
        there = Counter({contract: n for (kind, contract), n in self.sent_to.items() if kind == role})
        return ours if ours in there or not there else there.most_common(1)[0][0]

    def tells_of(self, asked: Iterable[Request]) -> bool:
        """For each request, whether a beacon node's answer describes its validator."""
        return all(s is not None and s.live for s in (self.standing.get(r.owner) for r in asked if r.kind in (VALIDATOR, CONSOLIDATION)))

    def blocks(self) -> list[tuple[int, int]]:
        """The first and the last block of each network's log, and of records in files that do not say what they cover."""
        spans = [(min(a for a, _ in found), max(b for _, b in found)) for found in self.covered.values()]
        others = [n for n in self.seen if not any(a <= n <= b for a, b in spans)]
        return spans + ([(min(others), max(others))] if others or not spans else [])

    def gaps(self) -> list[tuple[int, int]]:
        """The blocks between the saved logs of one network that none of them covers."""
        merged = [merge(found) for found in self.covered.values()]
        return [(found[i - 1][1] + 1, found[i][0] - 1) for found in merged for i in range(1, len(found))]

    def complete(self) -> bool:
        """Whether a request without a record in these files has none in the contract's log either."""
        return self.whole and not self.gaps()


def _value(piece: str, name: str) -> str:
    m = _FIELDS[name].search(piece)
    return m.group(1) if m else ""


def _place(value: str) -> int | None:
    try:
        return int(value[2:] or "0", 16) if value[:2] == "0x" else int(value)  # Etherscan writes the first log of a block as "0x"
    except ValueError:
        return None


def read_logs(files: dict[str, Callable[[], Iterable[str]]], own: Own) -> RegistrationLog:
    """``files`` gives the text of each file in pieces, as often as it is asked."""
    log = RegistrationLog(frozenset([*own.validators(), *own.once(), *(key for r in own.asked for key in (r.owner, r.target) if key)]),
                          frozenset(own.keys()))
    for file, chunks in files.items():
        log.take(file, chunks())
    # The targets of consolidations, and validators that only a key in these files points to: whatever else was sent for them.
    more = frozenset(key for r in log.records.values() for key in (r.owner, r.target) if key) - log.validators
    if more:
        others = RegistrationLog(more, frozenset())
        for file, chunks in files.items():
            others.take(file, chunks())
        log.records = {**others.records, **log.records}
        log.standing = {**others.standing, **log.standing}
    return log


# --- the rules of the consensus layer ---------------------------------------------------------------------------

def _replay(log: RegistrationLog) -> tuple[dict[Who, dict[str, LogRecord]], dict[Who, list[tuple[LogRecord, str, str]]]]:
    """The registration in force for each validator and builder, and the records that count for nothing, each with the reason.

    Only the validator's withdrawal address can register it. As long as that is not known, the last record of every sender stands."""
    now: dict[Who, dict[str, LogRecord]] = defaultdict(dict)
    dropped: dict[Who, list[tuple[LogRecord, str, str]]] = defaultdict(list)
    users: dict[Who, dict[tuple[str, str], LogRecord]] = defaultdict(dict)  # a role and a leanXMSS key -> who has it registered now
    contracts = {role: log.contract(role) for role in (VALIDATOR, BUILDER)}
    for _, r in sorted(log.records.items()):
        if reason := _refused(r, now, users[r.role, r.key], log.standing.get(r.owner), contracts[r.role]):
            dropped[r.who].append((r, *reason))
            continue
        if before := now[r.who].get(r.sender):
            users[r.role, before.key].pop((r.owner, r.sender), None)
        now[r.who][r.sender] = users[r.role, r.key][r.owner, r.sender] = r
    return now, dropped


def _refused(r: LogRecord, now: dict[Who, dict[str, LogRecord]], users: dict[tuple[str, str], LogRecord], known: Standing | None,
             contract: str) -> tuple[str, str] | None:
    if r.contract != contract:
        return "elsewhere", _say("elsewhere", contract=r.contract)
    if r.role == VALIDATOR and known:
        if not known.address:
            return "credentials", _say("credentials")
        if known.address != r.sender:
            return "sender", _say("sender", sender=r.sender, address=known.address)
    if r.key:
        if first := next((other for (owner, _), other in users.items() if owner != r.owner), None):
            return "taken", _say("taken", block=first.block)
    elif r.target == r.owner:
        return "itself", _say("itself")
    elif not any(s.key for s in now.get((VALIDATOR, r.target), {}).values()):
        return "target", _say("target")
    return None


# --- the log beside the other files -----------------------------------------------------------------------------

class Compared(NamedTuple):
    problems: list[Problem]
    done: list[str]  # what was found out
    left: list[str]  # what these files cannot answer
    counted: dict[str, int]
    registered: frozenset[str]  # the BLS keys that have a registration in force, whoever made its key


def compare_log(log: RegistrationLog, own: Own) -> Compared:
    asks: dict[Who, list[Request]] = defaultdict(list)
    elsewhere = 0
    for a in own.asked:
        if a.kind and a.owner:
            on = set(a.networks) or ({a.chain} if a.chain is not None else set())
            if on and log.chains and on.isdisjoint(log.chains):
                elsewhere += 1
            else:
                asks[BUILDER if a.kind == BUILDER else VALIDATOR, a.owner].append(a)
    numbers, keys, signers = own.validators(), own.keys(), own.signers()
    expected = dict.fromkeys([*asks, *((VALIDATOR, key) for key in numbers), *(r.who for r in log.records.values() if r.key in keys)])
    mine = dict.fromkeys([*expected, *((VALIDATOR, key) for key in own.once())])
    if not mine and not keys:
        return Compared([], [f"registration log: {sum(log.read.values()):,} record(s)"], ["there is nothing to compare the registration log with: no "
                        "keystore, request or list of keys here names a validator or a leanXMSS key"],
                        {"records_in_registration_logs": sum(log.read.values()), "validators_looked_up_in_the_log": 0,
                         "validators_registered_as_these_files_say": 0}, frozenset())
    now, dropped = _replay(log)
    spare = signers - {r.key for records in now.values() for r in records.values()} if log.complete() else set()
    nameless = any(len(k.key) != 80 for k in own.held)

    def name(who: Who) -> str:
        return asks[who][-1].place if who in asks else numbers.get(who[1]) or f"0x{who[1][:8]}…"

    def agrees(r: LogRecord) -> bool | None:
        """Whether a record is what these files hold; None when they have no leanXMSS key to compare."""
        if r.target:
            return any(a.target == r.target for a in asks[r.who]) if r.who in asks else (VALIDATOR, r.target) in mine
        return r.key in keys if keys else None

    out: list[Problem] = []
    state: dict[str, list[Who]] = defaultdict(list)
    for who in mine:
        records, lost = now.get(who, {}), [d for d in dropped.get(who, ()) if d[1] != "sender"] or dropped.get(who, [])
        files = [a.file for a in asks.get(who, ())]
        if (known := log.standing.get(who[1])) and known.leaves:
            state["leaves"].append(who)
        elif not records and lost:
            r, _, why = lost[-1]
            state["ignored"].append(who)
            out.append(_found("not_taken", [r.file, *files], _say("ignored", name=name(who), block=r.block, why=why, rest="")))
        elif not records:
            state["missing" if who in expected else "silent"].append(who)
        else:
            verdicts = {sender: agrees(r) for sender, r in records.items()}
            last = _last(records)
            if all(verdicts.values()):
                state["agrees"].append(who)
                # Anyone can send the request again from another address, with other values under the same proof.
                other = [_other_values(r, asks.get(who, []), name(who)) for r in records.values()]
                out += _other_values(last, asks.get(who, []), name(who)) if all(other) else []
                if last.key and last.key not in signers:
                    state["unheld"].append(who)
                    if spare and not nameless:
                        out.append(_found("other_key", [last.file, *files], _say("unheld", name=name(who), block=last.block, spare=len(spare))))
                if lost and lost[-1][1] != "sender" and ((r := lost[-1][0]).block, r.at) > (last.block, last.at):
                    out.append(_found("not_taken", [r.file, *files], _say("ignored", name=name(who), block=r.block, why=lost[-1][2],
                                                                          rest=_say("still", block=last.block))))
            elif any(verdicts.values()):
                state["mixed"].append(who)
            elif None in verdicts.values():
                state["uncompared"].append(who)
            else:
                state["foreign"].append(who)
                before = [r for r in log.records.values() if r.who == who and r.sender == last.sender and agrees(r)]
                rest: Any = _say("replaced", block=max(r.block for r in before)) if before else ""
                said = _say("moves", name=name(who), block=last.block, sender=last.sender, target=last.target[:8], rest=rest) if last.target else \
                    _say("foreign", name=name(who), block=last.block, sender=last.sender, rest=rest)
                out.append(_found("other_key", [last.file, *files], said))
    if state["missing"] and log.complete():
        out.append(_found("missing", [*log.read, *(a.file for who in state["missing"] for a in asks.get(who, ()))], _say(
            "missing", n=len(state["missing"]), blocks=_blocks(log),
            names=_listed([name(who) for who in state["missing"]])), len(state["missing"])))
    counted = {"records_in_registration_logs": sum(log.read.values()), "validators_looked_up_in_the_log": len(mine) - len(state["leaves"]),
               "validators_registered_as_these_files_say": len(state["agrees"])}
    done, left = _notes_on(log, state, now, dropped, name)
    several = {who: _last(now[who]) for who in state["agrees"] if len({a.key or a.target for a in asks.get(who, ())}) > 1}
    if places := [next((a.place for a in asks[who] if (a.key or a.target) == (r.key or r.target)), "") for who, r in several.items()]:
        done.append(f"{len(places):,} validator(s) or builder(s) have several requests here. The last record is of "
                    + _listed([place or "another key of these files" for place in places]))
    if elsewhere:
        left.append(f"{elsewhere:,} request(s) here are for another network than the log")
    if spare:
        left.append(f"{len(spare):,} leanXMSS key(s) in keystores or signing histories here are registered for nobody in this log")
    left.append("the log shows what the contract took. What the consensus layer made of it is in the beacon state, which no endpoint returns yet")
    return Compared(out, done, left, counted, frozenset(owner for (_, owner), records in now.items() if records))


def _blocks(log: RegistrationLog) -> str:
    return " and ".join(_say("blocks", first=first, last=last) for first, last in log.blocks())


def _last(records: dict[str, LogRecord]) -> LogRecord:
    return max(records.values(), key=lambda r: (r.block, r.at))


def _other_values(r: LogRecord, asks: list[Request], name: str) -> list[Problem]:
    """The proof of possession covers neither the VRF root nor the sweep threshold: a contract that passes requests on, or whoever may use
    it, can change both. A call to an adapter of Lido does not name the threshold."""
    same = [a for a in asks if a.key == r.key and r.key]
    if not same or any(a.vrf_root == r.vrf_root and (a.number is not None or a.threshold == r.threshold) for a in same):
        return []
    a = same[-1]
    what = [_say("root")] if a.vrf_root != r.vrf_root else []
    if a.number is None and a.threshold != r.threshold:
        what.append(_say("threshold", got=r.threshold, meant=a.threshold))
    return [_found("differs", [r.file, a.file], _say("values", name=name, block=r.block, what=" and ".join(what)))]


def _notes_on(log: RegistrationLog, state: dict[str, list[Who]], now: dict[Who, dict[str, LogRecord]],
              dropped: dict[Who, list[tuple[LogRecord, str, str]]], name: Callable[[Who], str]) -> tuple[list[str], list[str]]:
    on = f" of {_listed([network(chain) for chain in log.chains])}" if log.chains else ""
    done = [f"registration log{on}: {sum(log.read.values()):,} record(s), {_blocks(log)}"
            + ("" if log.covered else ". The file does not say which blocks were searched: these are the first and the last with a record")]
    left = [f"{_listed(log.cut)} stop(s) in the middle of an entry: save or copy the log again, what came after was not compared"] if log.cut else []
    if gaps := log.gaps():
        left.append("the saved logs leave out " + _listed([f"blocks {first:,} to {last:,}" for first, last in gaps]))
    if unknown := [contract for (_, contract) in log.sent_to if contract not in CONTRACTS]:
        left.append(f"the log is of {_listed(['0x' + c for c in dict.fromkeys(unknown)])}, which the draft of 29 December 2026 does not name. "
                    "Compare the address with the one in EIP-8483 for this network")
    elif moved := [contract for (_, contract) in log.sent_to if contract in MOVED or contract in FORMER]:
        done.append(f"the log is of {_listed(['0x' + c for c in dict.fromkeys(moved)])}, an address from before 29 December 2026 that only "
                    "developer networks have")
    good = [r for who in state["agrees"] for r in now[who].values()]
    total = sum(len(state[s]) for s in ("agrees", "ignored", "missing", "mixed", "uncompared", "foreign"))
    if total:
        into = len({r.who for r in good if r.target})
        done.append(f"{len(state['agrees']):,} of {total:,} validator(s) and builder(s) are registered as these files say"
                    + (f", {into:,} of them to be consolidated" if into else ""))
    if state["missing"] and not log.complete():
        left.append(f"{len(state['missing']):,} have no record here, but " + ("the log is not complete" if log.whole or log.cut else
                    "these are receipts of single transactions, not the contract's log"))
    if state["silent"]:
        done.append(f"{len(state['silent']):,} BLS key(s) are here only in signing histories and have no record: their validators may have left before")
    if state["leaves"]:
        done.append(f"{len(state['leaves']):,} validator(s) have started to exit and need no registration")
    if state["unheld"]:
        left.append(f"{len(state['unheld']):,} of the registered keys are here only in requests: no keystore or signing history among these files "
                    "holds them. Make sure that the signer of these validators does")
    if state["uncompared"]:
        left.append(f"{len(state['uncompared']):,} validator(s) have a record, but no file here holds a leanXMSS key: whose key it names was not compared")
    if state["mixed"]:
        left.append(f"{len(state['mixed']):,} validator(s) have records from several addresses, and only one of them agrees with these files: "
                    f"{_listed([name(who) for who in state['mixed']])}. Anyone can send such a request; the one from the withdrawal address counts")
    if unsure := Counter(r.sender for r in good if r.role == VALIDATOR and r.owner not in log.standing):
        left.append("a record counts only if the validator's withdrawal address sent it. Compare these senders with yours: "
                    + _listed([f"0x{sender} for {n:,}" for sender, n in unsure.most_common()])
                    + ". The validators' deposit data or your beacon node's answer about them, put beside the log, answers this too")
    elif good:
        done.append("the records that count were sent by the validators' withdrawal addresses")
    if others := sum(1 for who in state["agrees"] for d in dropped.get(who, ()) if d[1] == "sender"):
        done.append(f"{others:,} record(s) for these validators came from other addresses, and the chain ignores them")
    return done, left


def too_late(log: RegistrationLog, own: Own) -> list[Problem]:
    """Requests that the chain would ignore because of the state their validators are in, unless they are on the chain already."""
    sent = {(r.owner, r.key or r.target) for r in log.records.values()}
    out = []
    for r in own.asked:
        if r.kind not in (VALIDATOR, CONSOLIDATION) or (r.owner, r.key or r.target) in sent:
            continue
        known, target = log.standing.get(r.owner), log.standing.get(r.target)
        why = "exits" if known and known.leaves else "no_address" if known and not known.address else "target_exits" if target and target.leaves else ""
        if why:
            out.append(_found("ignored", [r.file], _say(why, place=r.place)))
    return out


# --- the command line -------------------------------------------------------------------------------------------

# kind -> (severity, title, what to do), in the order of the report
KINDS = {
    "signed_twice": ("high", "One key has signed two messages that contradict each other",
                     "Stop every signer of the key and find the second one: another host, a failover, a restored backup. Import all of "
                     "these histories into the signer that stays before it starts again. The validator can be slashed for a pair like "
                     "this: look it up in a block explorer. Replace a leanXMSS key, both messages may share a leaf."),
    "leaf_twice": ("high", "A new key has already signed two different proofs at one leaf",
                   "Do not send the second request. Generate a new key and register it with one proof. Rebuild a stuck transaction "
                   "with the same signature bytes instead of signing again."),
    "split_history": ("high", "Signing histories of one key disagree",
                      "Stop every signer of the key and find out which of them used it. Merge the histories before any signer imports "
                      "them. If a leaf may have been used twice, replace the key."),
    "networks": ("high", "One key is tied to more than one network",
                 "A leaf used on a test network is used up for mainnet too. Use a separate key for each network."),
    "shared": ("high", "One key is to be registered for several validators or builders",
               "Give each its own key and build the requests again. If one of them is already on the chain, keep that key for its validator."),
    "unrecorded": ("high", "A signing history does not know the leaf that a registration used up",
                   "Add the leaf to the history before the key signs anything else. If the client may have signed there already, replace the key."),
    "other_key": ("high", "The last registration of a validator names a key that no signer's file here holds",
                  "Find out where the key comes from: another folder or host, a colleague, an earlier run of the key tool. If it is yours, "
                  "make sure that the signer loads it with its signing history. If nobody knows it, send your own request again from the "
                  "withdrawal address, because the last one counts, and find out who else can send from there. If the sender named here is "
                  "not the withdrawal address, the chain ignores the record, and the validator has none yet."),
    "ranges": ("high", "Leaf ranges reserved for two signers of one key overlap",
               "Stop the signers and give each a new range that starts after every leaf already used."),
    "rejected": ("medium", "The registration contract would refuse a request",
                 "Build the request again for the network and the contract it goes to, with the validator's own BLS key in the signed "
                 "message and a proof at a new leaf, and send no ether with it. Only the contracts of the draft before 26 December 2026, "
                 "which some developer networks still have, take a fee."),
    "call": ("medium", "An adapter of Lido would refuse a call",
             "First make sure that the list of keys is this operator's, from the right staking module, and begins with key 0. Then build "
             "the call again: the keys by their numbers, in rising order, each with the proof made for that BLS key, and no ether. One "
             "mistake stops every registration in the call, so several smaller calls lose less to it. A proof made for the right key can "
             "be used again; a new one needs a new leaf."),
    "ignored": ("medium", "The chain would drop a request without an error",
                "A consolidation needs another validator as its target, and that target must have registered a key for itself first: put "
                "the target's registration before it. A validator that has started to exit cannot be registered any more, and one with 0x00 "
                "credentials needs an execution address first."),
    "not_taken": ("medium", "The chain ignores a registration that the contract took",
                  "Send the request again so that it counts: from the validator's withdrawal address, to the contract that the fork reads, with "
                  "a key that no other validator has, and a consolidation only after its target has registered for itself."),
    "missing": ("medium", "The contract's log has no registration of a validator",
                "Make sure that the saved log begins before your first request. If the request was sent a few minutes ago, wait until its block "
                "is final and save the log again. Otherwise send it while registration is open: a validator without a registered key is exited "
                "at the fork (EIP-8530). A validator that has left or belongs to another network needs none."),
    "values": ("medium", "A request carries a value the fork will not use as meant",
               "Write the sweep threshold as whole ETH, 32 to 8,192, in two big-endian bytes (32 ETH is 00 20), high enough for what is to "
               "be consolidated into the validator, and take the VRF root from the tool that made the key. The proof covers neither, so "
               "the same proof may be used again."),
    "differs": ("medium", "A registration on the chain carries other values than the request here",
                "Find out which tool or contract changed them, and send the right request again from the withdrawal address. The proof covers "
                "neither the VRF root nor the sweep threshold, so the same proof may be used again."),
    "state": ("medium", "A keystore presents itself as the signing state",
              "A file goes back in time with every restored copy. Keep the state in the signer's own database."),
    "bls_split": ("medium", "Slashing-protection histories of one BLS key each lack what another records",
                  "Stop every signer of the key, export each of these histories (EIP-3076) and import them all into the signer that "
                  "stays: it keeps the last block and attestation of each. Find out why two signers had the key."),
    "bls_old": ("low", "An older slashing-protection history lies beside a newer one",
                "Restore only from the newest file. An export is out of date as soon as its key signs again, so make it when a key "
                "moves, after the old signer has stopped. If only an old file is left, start the signer at least one epoch after "
                "anything the key may have signed. Web3Signer's eth2 watermark-repair sets such a limit for every key."),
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
    requests: list[Request] = field(default_factory=list)
    lists: list[KeyList] = field(default_factory=list)
    bls: dict[str, dict[str, None]] = field(default_factory=lambda: defaultdict(dict))  # public key -> its keystore files
    read: int = 0
    unread: list[str] = field(default_factory=list)  # "file: why"
    closed: dict[str, list[str]] = field(default_factory=lambda: defaultdict(list))  # a kind of CLOSED -> files
    base: str = ""  # the folder that file names start from, "" for whole paths
    logs: dict[str, str] = field(default_factory=dict)  # the contract's log and the validators' state: name -> path, read last
    log: RegistrationLog | None = None
    compared: Compared | None = None
    late: list[Problem] = field(default_factory=list)


def walk(tops: list[str], refused: Callable[[OSError], None]) -> Iterable[str]:
    """``refused`` hears of every folder that cannot be listed: a database server keeps its own closed to other users."""
    for top in tops:
        if os.path.isfile(top):
            yield top
            continue
        for folder, dirs, names in os.walk(top, onerror=refused):  # does not follow links to directories
            dirs.sort()
            yield from (os.path.join(folder, n) for n in sorted(names))


def shared_folder(tops: list[str]) -> str:
    """The folder that holds everything given, "" when there is none below the root of a disk. Files are named from there on."""
    try:
        base = os.path.commonpath([os.path.abspath(top) for top in tops])
    except ValueError:  # two disks
        return ""
    base = base if os.path.isdir(base) else os.path.dirname(base)
    return "" if os.path.dirname(base) == base else base


def closed(path: str, start: bytes) -> str:
    """Which kind of CLOSED a file is, "" for any other. A program or a document in a zip container is none of them."""
    folder, name = os.path.split(path)
    beside = [d for d in ("data", "index", "keys", "snapshots") if name == "config" and os.path.isdir(os.path.join(folder, d))]
    if len(beside) == 4 or (beside and b"segments_per_dir" in start):
        return "repositories of Borg or restic"
    if name == "CURRENT" and os.path.basename(folder) == "validator-db":
        return "databases of Lodestar"
    if name == "validator.db" and start[16:20] == b"\xed\xda\x0c\xed":  # the mark of a Bolt database
        return "databases of Prysm's full store"
    if start.startswith((b"PGDMP", b"toc.dat\0")):  # one file or the contents of a folder; a tar
        return "archives of pg_dump"
    if name == "PG_VERSION" and not os.path.isfile(os.path.join(folder, "..", "..", name)):
        return "data folders of a PostgreSQL server"  # counted once: each base/<number> in it has a PG_VERSION too
    if name == "MANIFEST" and start.startswith(b"Bdgr"):
        return "Badger databases"
    if re.fullmatch(r"\d+\.dat\.\w+", name) and os.path.isfile(os.path.join(folder, "toc.dat")):
        return ""  # one table of a pg_dump folder, for which toc.dat is named
    if start.startswith(ENCRYPTED) or name.lower().endswith((".age", ".gpg", ".pgp")):
        return "encrypted files"
    if (start.startswith(ARCHIVES) or start[257:262] == b"ustar") and not name.lower().endswith((".jar", ".war", ".whl", ".docx", ".xlsx", ".pptx", ".odt", ".ods")):
        return "archives"
    return ""


def read(tops: list[str]) -> Found:
    f = Found(base=shared_folder(tops))
    seen: set[tuple[int, int]] = set()  # a hard link is one file, not a copy

    def named(path: str) -> str:
        return (os.path.relpath(path, f.base) if f.base else path).replace(os.sep, "/")

    def refused(e: OSError) -> None:
        f.unread.append(f"{named(e.filename)}: {e.strerror or 'cannot be listed'}. What is in this folder was not compared")

    for path in walk(tops, refused):
        name = named(path)
        try:
            if os.path.islink(path) or not os.path.isfile(path):
                continue
            st = os.stat(path)
            if (st.st_dev, st.st_ino) in seen and st.st_ino:
                continue
            seen.add((st.st_dev, st.st_ino))
            with open(path, "rb") as fh:
                start = fh.read(65536)
                if records := signing_records(path, name, start):
                    f.histories += records[0]
                    f.read += bool(records[0])
                    f.unread += [f"{name}: {why}" for why in records[1]]
                    continue
                if kind := closed(path, start):
                    f.closed[kind].append(name)
                    continue
                if b"\0" in start and not start.startswith(UTF_16):  # a program, a picture, the data of another database
                    continue
                if holds_log(_text(start)):
                    f.logs[name] = path
                    if st.st_size > LOG_ONLY:
                        continue
                if st.st_size > SIZE_MAX:
                    f.unread.append(f"{name}: larger than {SIZE_MAX // 1024 // 1024} MB")
                    continue
                raw = start + fh.read()
        except OSError as e:
            f.unread.append(f"{name}: {e.strerror or 'cannot be opened'}")
            continue
        text = _text(raw)
        if holds_log(text):  # further down in it
            f.logs[name] = path
        _take(f, name, text.encode() if raw.startswith(UTF_16) else raw)
    f.requests = settled(distinct(f.requests), f.lists, [*f.bls, *(h.key for h in f.histories if not h.leanxmss)])
    own = Own(f.requests, f.keystores, f.histories, f.lists, f.bls)
    if f.logs:
        f.log = read_logs({name: partial(_in_pieces, f, name, path) for name, path in f.logs.items()}, own)
        f.late = too_late(f.log, own)
        f.compared = compare_log(f.log, own) if f.log.read else None
    return f


def _text(raw: bytes) -> str:
    return raw.decode("utf-16" if raw.startswith(UTF_16) else "utf-8-sig", "replace")


def _in_pieces(f: Found, name: str, path: str) -> Iterator[str]:
    try:
        with open(path, "rb") as fh:
            code = "utf-16" if fh.read(2) in UTF_16 else "utf-8-sig"
        with open(path, encoding=code, errors="replace") as text:
            while chunk := text.read(1 << 20):
                yield chunk
    except OSError as e:
        f.unread.append(f"{name}: {e.strerror or 'cannot be read to its end'}")


def _take(f: Found, path: str, raw: bytes) -> None:
    text = raw.decode("utf-8-sig", "replace")
    asked, lists = requests(path, text) if (holds := may_hold(text)) else [], key_lists(path, text)
    if holds and (left := unread_proofs(text, asked)):
        f.unread.append(f"{path}: {left} proof(s) of possession in a form this tool does not know. Give it the calldata of the transaction")
    if asked or lists:
        f.requests += asked
        f.lists += lists
        f.read += 1
        return
    if RECORD_FIELD.encode() in raw and (record := last_record(path, text)):
        f.histories.append(record)
        f.read += 1
        return
    ours = any(name in raw for name in (b'"interchange_format_version"', b'"closed_intervals"')) or (b'"crypto"' in raw and b'"cipher"' in raw)
    if not ours or text.lstrip()[:1] != "{":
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


def not_opened(f: Found) -> list[str]:
    return [f"{kind}: {len(f.closed[kind])} ({_listed(f.closed[kind])}). {advice}" for kind, advice in CLOSED.items() if kind in f.closed]


def notes(f: Found) -> list[str]:
    out = []
    if f.compared:
        out += f.compared.done + f.compared.left
    if f.requests:
        told = "log" if f.compared else "state" if f.log and f.log.standing and f.log.tells_of(f.requests) else ""
        done, left = request_notes(f.requests, f.histories, f.lists, told, f.compared.registered if f.compared else ())
        out += done + left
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
        # Lighthouse, Nimbus and Lodestar name a folder after each key: written as *, the keys of a host are one line.
        where = Counter(tuple(dict.fromkeys(re.sub(r"(?i)(?:0x)?[0-9a-f]{96}", "*", name.rpartition("/")[0]) or "." for name in files)) for files in several)
        out.append(f"BLS keys in more than one keystore file: {len(several)} ("
                   + _listed([f"{n} {'in' if len(folders) > 1 else 'twice in'} {_listed(list(folders))}" for folders, n in where.most_common()], between="; ")
                   + "). Settle which copy signs before the keys change")
    out += history_notes(f.histories)
    protected = {h.key for h in f.histories if not h.leanxmss}
    if protected and (without := len(set(f.bls) - protected)):
        out.append(f"BLS keys missing from the slashing-protection histories that are here: {without} of {len(f.bls)}")
    asked = {r.owner for r in f.requests if r.owner and r.kind in (VALIDATOR, CONSOLIDATION)}
    if asked and f.bls and not f.compared and (without := len(set(f.bls) - asked)):
        out.append(f"BLS keys with a keystore here and no registration request: {without} of {len(f.bls)}. A validator without a "
                   "registered key is exited at the fork (EIP-8530)")
    return out


def counts(f: Found, found: list[Problem]) -> dict[str, Any]:
    """Numbers and this tool's version. A network it does not know is "another network": its chain ID could name a private one."""
    where = Counter(f"{k.role or 'validator or builder'}, {NETWORKS.get(k.chain, 'another network') if k.chain is not None else 'network not named'}"
                    for k in f.keystores)
    recorded = {h.key for h in f.histories if h.leanxmss}
    asked = Counter(r.kind or "unreadable" for r in f.requests)
    proved = Counter(NETWORKS.get(c, "another network") for r in f.requests for c in r.networks)
    listed = left_out(f.requests, f.lists)
    looked_up = ("records_in_registration_logs", "validators_looked_up_in_the_log", "validators_registered_as_these_files_say")
    return {"leafcheck": __version__, "leanxmss_keystores": dict(sorted(where.items())),
            "leanxmss_keys_with_a_signing_history": len({k.key for k in f.keystores} & recorded),
            "leanxmss_keys_in_histories": len(recorded), "registration_requests": dict(sorted(asked.items())),
            "proofs_that_verify": dict(sorted(proved.items())), "registrations_through_lido": sum(1 for r in f.requests if r.number is not None),
            "registrations_with_unknown_bls_key": sum(1 for r in f.requests if r.number is not None and not r.owner),
            "keys_in_operator_lists": sum(len(keys.keys) - len(keys.unused) for keys, _ in listed),
            "keys_in_operator_lists_without_a_request": sum(len(missing) for _, missing in listed),
            **(f.compared.counted if f.compared else dict.fromkeys(looked_up, 0)), "bls_keys": len(f.bls),
            "bls_keys_in_several_keystores": sum(1 for files in f.bls.values() if len(files) > 1),
            "bls_keys_in_histories": len({h.key for h in f.histories if not h.leanxmss}),
            "findings": {KINDS[k][1]: n for k in KINDS if (n := sum(p.keys for p in found if p.kind == k))}, "files_not_read": len(f.unread),
            "not_opened": {kind: len(f.closed[kind]) for kind in CLOSED if kind in f.closed}}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="leafcheck", description="Compare the keystores, backups, signing histories and registration requests of "
                                 "validator keys.", epilog="Reads only. Opens no network connection and asks for no password.")
    ap.add_argument("paths", nargs="+", metavar="DIR")
    how = ap.add_mutually_exclusive_group()
    how.add_argument("--counts", action="store_true", help="print counts only, safe to share")
    how.add_argument("--json", action="store_true", help="print the full report as JSON")
    ap.add_argument("--version", action="version", version=__version__)
    args = ap.parse_args(argv)
    global LISTED
    LISTED = sys.maxsize if args.json else 5
    if missing := [p for p in args.paths if not os.path.exists(p)]:
        print("no such file or directory: " + ", ".join(missing), file=sys.stderr)
        return 2
    f = read(args.paths)
    found = problems(f.keystores, f.histories) + request_problems(f.requests, f.keystores, f.histories) + f.late
    found += f.compared.problems if f.compared else []
    if args.counts:
        print(json.dumps(counts(f, found), indent=2))
    elif args.json:
        print(json.dumps({"names_from": f.base, "findings": [{"kind": p.kind, "severity": KINDS[p.kind][0], "files": p.files, "keys": p.keys, "detail": p.detail} for p in found],
                          "notes": notes(f), "not_read": f.unread, "not_opened": f.closed, "counts": counts(f, found)}, indent=2))
    else:
        report(f, found)
    return 1 if found else 0


def report(f: Found, found: list[Problem]) -> None:
    histories_read = len({h.file for h in f.histories})
    print(f"leafcheck {__version__}: leanXMSS keystores {len(f.keystores)}, BLS keystores {sum(len(v) for v in f.bls.values())}, "
          f"signing histories {histories_read}, registration requests {len(f.requests)}"
          + (f", records in the registration log {sum(f.log.read.values()):,}" if f.compared and f.log else ""))
    if f.base:
        print(f"Files are named from {f.base}")
    for kind, (severity, title, action) in KINDS.items():
        if these := [p for p in found if p.kind == kind]:
            print(f"\n{severity.upper()}: {title} ({sum(p.keys for p in these)})")
            for p in these[:20]:
                print(f"  {p.detail}")
            if len(these) > 20:
                print(f"  and {len(these) - 20} more (--json lists them all)")
            print(f"  What to do: {action}")
    if not found:
        print("\nNo contradiction found in the files that were read." if f.keystores or f.histories or f.requests or f.bls else
              "\nNo validator keystores, signing histories or registration requests found here.")
    for title, lines in (("Notes", notes(f)), ("Not read", not_opened(f) + f.unread)):
        if lines:
            print(f"\n{title}")
            for line in lines[:20]:
                print(f"  {line}")
            if len(lines) > 20:
                print(f"  and {len(lines) - 20} more (--json lists them all)")
    print("\nOnly these files were compared. A copy on another host, the database of a running client and "
          + ("what the chain has taken since the log was saved" if f.compared else "the chain itself") + " are not in this report.")


if __name__ == "__main__":
    try:
        sys.exit(main())
    except BrokenPipeError:
        sys.exit(1)
