"""python3 -m unittest test_leafcheck

The first keystore is the test vector ERC-8519 publishes. The others follow the drafts; every other hex value is a
SHA-256 of a counter: shaped like a key, belonging to nobody.
"""

import contextlib
import errno
import gzip
import hashlib
import io
import json
import os
import re
import sqlite3
import tempfile
import unittest
from unittest import mock

import leafcheck

MAINNET = "0x4b363db94e286120d76eb905340fdd4e54bfe9f06bf33ff6cf5ad27f511bfe95"
HOODI = "0x212f13fc4df078b6cb7db228f1c8307566dcecf900867401a92023d7ba99cb5f"
VECTOR = {
    "crypto": {
        "kdf": {"function": "scrypt", "message": "", "params": {
            "dklen": 64, "n": 262144, "p": 1, "r": 8, "salt": "d4e56740f876aef8c010b86a40d5f56745a118d0906a34e69aec8c0db1cb8fa3"}},
        "checksum": {"function": "sha256", "params": {}, "message": "94729b1baa92f72f74cebcb4e1b1ee188a69bc1bcd889975a29a94242ef80b14"},
        "cipher": {"function": "aes-256-ctr", "params": {"iv": "264daa3f303d7259501c93d997d84fe6"},
                   "message": "418939abcc4966a0a8e8a9963704429ba647c66579fe594b08964fa5dbce5fb2"}},
    "description": "This is a test keystore.", "scheme": "leanxmss",
    "pubkey": "a981d7cfc5f9ca875237a6beb0db78ecc00eb892783b39ff49d3bd750b317fb11a4c1b5d14cf2666",
    "path": "m/5326/3600/1/0/0", "uuid": "8c5b9f4a-2f0e-4b6d-9a3c-1e7d5f2b8a60", "version": 5}


def hexes(i, n=64):
    return (hashlib.sha256(f"k{i}".encode()).hexdigest() * 3)[:n]


def erc8519(i, chain=1, cipher="aes-256-ctr"):
    crypto = {**VECTOR["crypto"], "cipher": {"function": cipher, "params": {"iv": hexes(i + 10, 32)}, "message": hexes(i + 20)}}
    return {**VECTOR, "crypto": crypto, "pubkey": hexes(i, 80), "path": f"m/5326/3600/{chain}/0/{i}", "uuid": f"u{i}"}


def eip8310(i, ranges=(), mode="synchronized", **state):
    return {
        "crypto": {"kdf": {"function": "argon2id", "params": {"salt": hexes(i + 30)}},
                   "cipher": {"function": "aes-256-gcm", "params": {"iv": hexes(i + 40, 24)}, "message": hexes(i + 50, 96)}},
        "scheme": {"name": "leanxmss", "params": {"hash": "poseidon2", "tree_height": 32, "winternitz_w": 8, "dimension": 46,
                                                  "target_sum": 200, "index_mode": mode}},
        "state": {"authoritative": False, "authority": "slashing-protection",
                  "reserved_ranges": [{"id": s, "start": a, "end": b} for s, a, b in ranges], **state},
        "pubkey": hexes(i, 80), "uuid": f"u{i}", "version": 5}


def bls(i):
    return {**{k: v for k, v in VECTOR.items() if k != "scheme"}, "pubkey": hexes(i, 96), "path": f"m/12381/3600/{i}/0/0", "version": 4}


def history(*keys, root=MAINNET, version="6"):
    """EIP-8559, or EIP-3076 with version 5, which knows no leaves."""
    return {"metadata": {"interchange_format_version": version, "genesis_validators_root": root},
            "data": [{"pubkey": "0x" + key, "signed_blocks": [], "signed_attestations": [],
                      **({"used_leaf_ranges": [{"first": str(a), "last": str(b)} for a, b in used]} if version == "6" else {})}
                     for key, used in keys]}


def signed(blocks=(), votes=(), *keys, root=MAINNET):
    """What a client of today exports (EIP-3076): blocks as (slot, message), attestations as (source, target, message)."""
    def entry(message, **numbers):
        return {**{k: str(v) for k, v in numbers.items()}, **({"signing_root": "0x" + hexes(400 + message)} if message else {})}
    doc = history(*((key, []) for key in keys or (hexes(3, 96),)), root=root, version="5")
    for item in doc["data"]:
        item["signed_blocks"] = [entry(m, slot=s) for s, m in blocks]
        item["signed_attestations"] = [entry(m, source_epoch=s, target_epoch=t) for s, t, m in votes]
    return doc


def database(blocks=(), votes=(), *keys, client="Lighthouse", root=MAINNET, beside=()):
    """The signing record of a client, with the tables its source creates: sigp/lighthouse slashing_database.rs keeps the key as text and
    no network, status-im/nimbus-eth2 slashing_protection_v2.nim keeps bytes, grandinetech/grandine slashing_protection/migrations has names
    of its own, no network and NULL for a root it does not know. ``beside``: files next to it, by ending."""
    unknown = None if client == "Grandine" else bytes(32)

    def create(path):
        db = sqlite3.connect(path)
        if client == "Grandine":
            db.executescript("PRAGMA journal_mode = WAL;"
                             "CREATE TABLE validators (id INTEGER PRIMARY KEY NOT NULL, pubkey BLOB NOT NULL, UNIQUE (pubkey));"
                             "CREATE TABLE block_proposals (id INTEGER PRIMARY KEY NOT NULL, validator_id INTEGER NOT NULL, slot INTEGER NOT NULL,"
                             " signing_root BLOB, UNIQUE (validator_id, slot));"
                             "CREATE TABLE attestation_proposals (id INTEGER PRIMARY KEY NOT NULL, validator_id INTEGER NOT NULL,"
                             " source_epoch INTEGER NOT NULL, target_epoch INTEGER NOT NULL, signing_root BLOB, UNIQUE (validator_id, target_epoch));"
                             "CREATE TABLE slashing_protection_meta (id TEXT PRIMARY KEY NOT NULL, value BLOB);")
        else:
            db.executescript("CREATE TABLE validators (id INTEGER PRIMARY KEY, public_key BLOB NOT NULL UNIQUE);"
                             "CREATE TABLE signed_blocks (validator_id INTEGER NOT NULL, slot INTEGER NOT NULL, signing_root BLOB NOT NULL);"
                             "CREATE TABLE signed_attestations (validator_id INTEGER, source_epoch INTEGER NOT NULL, target_epoch INTEGER NOT NULL,"
                             " signing_root BLOB NOT NULL);")
        proposals, attestations = ("block_proposals", "attestation_proposals") if client == "Grandine" else ("signed_blocks", "signed_attestations")
        if client == "Nimbus":
            db.execute("CREATE TABLE metadata (slashing_db_version INTEGER, genesis_validators_root BLOB NOT NULL)")
            db.execute("INSERT INTO metadata VALUES (2, ?)", (bytes.fromhex(root[2:]),))
        for i, key in enumerate(keys or (hexes(3, 96),), 1):
            db.execute("INSERT INTO validators VALUES (?, ?)", (i, "0x" + key if client == "Lighthouse" else bytes.fromhex(key)))
            db.executemany(f"INSERT INTO {proposals} (validator_id, slot, signing_root) VALUES ({i}, ?, ?)",
                           [(s, bytes.fromhex(hexes(400 + m)) if m else unknown) for s, m in blocks])
            db.executemany(f"INSERT INTO {attestations} (validator_id, source_epoch, target_epoch, signing_root) VALUES ({i}, ?, ?, ?)",
                           [(s, t, bytes.fromhex(hexes(400 + m)) if m else unknown) for s, t, m in votes])
        db.commit()
        db.close()
        for ending, content in beside:
            with open(path + ending, "wb") as fh:
                fh.write(content)
    return create


def pg_dump(blocks=(), votes=(), *keys, form="COPY", root=MAINNET, floor=None, database="", schema="public", without=()):
    """Web3Signer's record as pg_dump 16 writes it: in COPY blocks, or in INSERT commands with "INSERT". Its migrations, src/main/resources/migrations/
    postgresql of Consensys/web3signer, define the tables. ``floor``: the low watermark of every key as (slot, source, target)."""
    keys = keys or (hexes(3, 96),)
    numbers = range(1, len(keys) + 1)
    signed_root = [None, *(hexes(400 + m) for m in range(1, 9))]
    tables = {
        "low_watermarks": (("validator_id", "slot", "target_epoch", "source_epoch"), [(i, floor[0], floor[2], floor[1]) for i in numbers if floor]),
        "metadata": (("id", "genesis_validators_root", "high_watermark_epoch", "high_watermark_slot"), [(1, root[2:], None, None)]),
        "signed_attestations": (("validator_id", "source_epoch", "target_epoch", "signing_root", "id"), [(i, s, t, signed_root[m], 7) for s, t, m in votes for i in numbers]),
        "signed_blocks": (("validator_id", "slot", "signing_root", "id"), [(i, s, signed_root[m], 7) for s, m in blocks for i in numbers]),
        "validators": (("id", "public_key", "enabled"), [(i, key, True) for i, key in zip(numbers, keys)])}

    def value(v):
        if form == "COPY":
            return r"\N" if v is None else "t" if v is True else rf"\\x{v}" if isinstance(v, str) else str(v)
        return "NULL" if v is None else "true" if v is True else rf"'\x{v}'" if isinstance(v, str) else str(v)
    out = [f"--\n-- PostgreSQL database dump\n--\n\n{database and chr(92) + 'connect ' + database}\n\nSET client_encoding = 'UTF8';\n\n"
           f"CREATE FUNCTION {schema}.upsert_validators() RETURNS TABLE(id integer)\n    LANGUAGE plpgsql\n    AS $$\nBEGIN\n"
           f"INSERT INTO validators (public_key)\nVALUES (it);\nEND;\n$$;\n\n"]
    out += [f"CREATE TABLE {schema}.{table} (\n" + ",\n".join(f"    {c} {'bytea' if c in ('public_key', 'signing_root') else 'numeric(20,0)'}" for c in columns) + "\n);\n\n"
            for table, (columns, _) in tables.items()]
    for table, (columns, rows) in tables.items():
        if table in without:
            continue
        out.append(f"--\n-- Data for Name: {table}; Type: TABLE DATA; Schema: {schema}; Owner: postgres\n--\n\n")
        if form == "COPY":
            out.append(f"COPY {schema}.{table} ({', '.join(columns)}) FROM stdin;\n" + "".join("\t".join(map(value, row)) + "\n" for row in rows) + "\\.\n\n\n")
        else:
            out += [f"INSERT INTO {schema}.{table} VALUES ({', '.join(map(value, row))});\n" for row in rows]
    return "".join(out) + "--\n-- PostgreSQL database dump complete\n--\n\n"


def write(path, data):
    with open(path, "wb") as fh:
        fh.write(data)


def gzipped(text, end=None):
    return lambda path: write(path, gzip.compress(text.encode())[:end])


def teku(block, source, target, root=MAINNET):
    """slashprotection/<key>.yml: the last block and attestation, null for never."""
    return (f'---\ngenesisValidatorsRoot: "{root}"\nlastSignedBlockSlot: {block}\nlastSignedAttestationSourceEpoch: {source}\n'
            f'lastSignedAttestationTargetEpoch: {target}\n')


def handover(key, used, root=MAINNET):
    """What tz-eth-signer v0.5.0-rc.1 writes, taken from its source: crates/tz-admin-cli/src/commands_v25_eip8559.rs."""
    return {"format_version": 6, "slot_id": 0, "genesis_validators_root": root, "xmss_pk": "0x" + key, "mode": "orbit",
            "closed_intervals": [{"first": a, "last": b} for a, b in used], "highest_block_slot": 50, "highest_source_epoch": 3,
            "highest_target_epoch": 7, "frozen": False}


K = hexes(1, 80)
TWO = (("a", 0, 999), ("b", 1000, 1999))
CASES = [
    ("a keystore with its history", {"k.json": erc8519(1), "h.json": history((K, [(0, 9)]))}, []),
    ("an old export beside the new one", {"old.json": history((K, [(0, 4)])), "new.json": history((K, [(0, 9)]))}, ["old_history"]),
    ("equal histories written differently", {"a.json": history((K, [(0, 9)])), "b.json": history((K, [(0, 4), (5, 9)]))}, []),
    ("each history knows leaves the other lacks", {"a.json": history((K, [(0, 9)])), "b.json": history((K, [(0, 4), (20, 29)]))}, ["split_history"]),
    ("a signer's own export, older than the history", {"a.json": handover(K, [(0, 4)]), "b.json": history((K, [(0, 9)]))}, ["old_history"]),
    ("a signer's own exports from two networks", {"a.json": handover(K, [(0, 4)]), "b.json": handover(K, [(0, 4)], HOODI)}, ["networks"]),
    ("two signers inside their own ranges", {"k1.json": eip8310(1, TWO), "k2.json": eip8310(1, TWO), "a.json": history((K, [(0, 10)])),
                                             "b.json": history((K, [(1000, 1005)]))}, []),
    ("a signer outside its range", {"k1.json": eip8310(1, TWO), "k2.json": eip8310(1, TWO), "a.json": history((K, [(0, 10)])),
                                    "b.json": history((K, [(990, 1005)]))}, ["split_history"]),
    ("one key on mainnet and Hoodi", {"a.json": history((K, [(0, 9)])), "b.json": history((K, [(5, 14)]), root=HOODI)}, ["networks"]),
    ("a mainnet path with a Hoodi history", {"k.json": erc8519(1), "a.json": history((K, [(0, 9)]), root=HOODI)}, ["networks"]),
    ("an unknown test network on both sides", {"k.json": erc8519(1, 7032118028), "a.json": history((K, [(0, 9)]), root="0x" + hexes(70))}, []),
    ("one key in two keystores", {"k.json": erc8519(1), "backup/k.json": erc8519(1)}, ["copies"]),
    ("different keys", {"k.json": erc8519(1), "l.json": erc8519(2)}, []),
    ("ranges of two signers that meet", {"k.json": eip8310(1, (("a", 0, 1000), ("b", 1000, 1999)))}, ["ranges"]),
    ("the file claims to be the state", {"k.json": eip8310(1, authoritative=True)}, ["state"]),
    ("state inside the file", {"k.json": eip8310(1, authority="embedded")}, ["state"]),
    ("counter mode with its own store", {"k.json": eip8310(1, mode="counter", authority="external")}, []),
    ("AES-128", {"k.json": erc8519(1, cipher="aes-128-ctr")}, ["cipher"]),
    ("an old slashing-protection export", {"old.json": signed(votes=[(8, 9, 1)]), "new.json": signed([(900, 2)], [(8, 9, 1), (28, 29, 3)])}, ["bls_old"]),
    ("the last marks alone", {"a.json": signed([(100, 1), (900, 2)], [(8, 9, 1), (28, 29, 3)]), "b.json": signed([(900, 0)], [(28, 29, 0)])}, []),
    ("exports of two hosts", {"a.json": signed([(900, 2)], [(27, 28, 4)]), "b.json": signed([], [(28, 29, 3)])}, ["bls_split"]),
    ("two blocks for one slot", {"a.json": signed([(900, 2)]), "b.json": signed([(900, 5)])}, ["signed_twice"]),
    ("two attestations for one epoch", {"a.json": signed(votes=[(28, 29, 3)]), "b.json": signed(votes=[(28, 29, 4)])}, ["signed_twice"]),
    ("an attestation around another", {"a.json": signed(votes=[(10, 20, 0)]), "b.json": signed(votes=[(12, 19, 0), (12, 21, 0)])}, ["signed_twice", "bls_old"]),
    ("a BLS key on two networks", {"a.json": signed(votes=[(28, 29, 3)]), "b.json": signed(votes=[(8, 9, 3)], root=HOODI)}, []),
]


class LeafcheckTest(unittest.TestCase):
    def run_on(self, files, *options):
        """(exit code, output) of the tool on a directory with these files."""
        with tempfile.TemporaryDirectory() as top:
            for name, body in files.items():
                path = os.path.join(top, *name.split("/"))
                os.makedirs(os.path.dirname(path), exist_ok=True)
                if callable(body):
                    body(path)
                    continue
                with open(path, "w", encoding="utf-8") as fh:
                    fh.write(body if isinstance(body, str) else json.dumps(body))
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = leafcheck.main([*options, top])
            return code, out.getvalue()

    def test_what_the_files_of_one_key_say_together(self):
        for name, files, expected in CASES:
            with self.subTest(name):
                code, out = self.run_on(files, "--json")
                self.assertEqual(([f["kind"] for f in json.loads(out)["findings"]], code), (expected, 1 if expected else 0))

    def test_the_published_vector_is_read(self):
        code, out = self.run_on({"keystore.json": json.dumps(VECTOR, indent=4)})
        self.assertEqual(code, 0)
        self.assertIn("leanXMSS keystores 1, BLS keystores 0", out)
        self.assertIn("leanXMSS keys without a signing history among these files: 1 of 1.", out)

    def test_the_report_never_prints_a_key_and_the_counts_no_file_name(self):
        files = {"host-7/k.json": erc8519(1), "backup/k.json": erc8519(1), "bls/a.json": bls(3), "bls/b.json": bls(3),
                 "export/h.json": history((K, [(0, 9)])), "export/old.json": history((K, [(0, 2)]))}
        for options in ([], ["--json"], ["--counts"]):
            code, out = self.run_on(files, *options)
            self.assertEqual(code, 1)
            self.assertFalse([h for h in (K, hexes(3, 96), hexes(21)) if h in out], options)
        self.assertFalse([w for w in ("host-7", "backup", ".json", "m/5326") if w in out])
        counts = json.loads(out)
        self.assertEqual((counts["bls_keys"], counts["bls_keys_in_several_keystores"], counts["leanxmss_keystores"]), (1, 1, {"validator, mainnet": 2}))
        self.assertEqual(counts["leafcheck"], leafcheck.__version__)

    def test_bls_keys_missing_from_the_slashing_history_are_noted(self):
        files = {"a.json": bls(3), "b.json": bls(4), "h.json": history((hexes(3, 96), []), version="5")}
        code, out = self.run_on(files)
        self.assertEqual(code, 0)
        self.assertIn("BLS keys missing from the slashing-protection histories that are here: 1 of 2", out)

    def test_a_restored_backup_beside_the_running_host(self):
        """The directory of an operator of today: a second copy of the keystores and the export of an old move."""
        two = (hexes(3, 96), hexes(4, 96))
        files = {"host/k3.json": bls(3), "host/k4.json": bls(4), "backup/k3.json": bls(3),
                 "backup/history.json": signed([], [(401199, 401200, 1)], *two), "export/history.json": signed([(12700000, 2)], [(497971, 497972, 3)], *two)}
        code, out = self.run_on(files)
        self.assertEqual(code, 1)
        self.assertIn("LOW: An older slashing-protection history lies beside a newer one (2)", out)
        self.assertIn("\n  backup/history.json: last attestation epoch 401,200 (2025-10-19); export/history.json: last attestation epoch "
                      f"497,972 (2026-12-23); keys: 2 (0x{two[0][:8]}…, 0x{two[1][:8]}…)\n", out)
        self.assertIn("BLS keys in more than one keystore file: 1 (1 in backup, host). Settle", out)
        self.assertRegex(out, r"\nFiles are named from \S")
        counts = json.loads(self.run_on(files, "--counts")[1])
        self.assertEqual(counts["findings"], {"An older slashing-protection history lies beside a newer one": 2})

    def test_folders_named_after_a_key_are_one_line(self):
        """Lighthouse keeps validators/0x<key>/voting-keystore.json."""
        out = self.run_on({f"{host}/validators/0x{hexes(i, 96)}/voting-keystore.json": bls(i) for host in ("backup", "host") for i in range(3, 12)})[1]
        self.assertIn("BLS keys in more than one keystore file: 9 (9 in backup/validators/*, host/validators/*). Settle", out)

    def test_the_record_a_client_keeps_is_compared_too(self):
        """What lies in a server backup is this record, not an export."""
        old, new = ([(100, 1)], [(8, 9, 1)]), ([(100, 1), (900, 2)], [(8, 9, 1), (28, 29, 3)])
        key, other = hexes(3, 96), hexes(4, 96)

        def other_program(path):
            db = sqlite3.connect(path)
            db.execute("CREATE TABLE validators (id INTEGER)")
            db.close()

        for name, files, expected in [
            ("two databases of Lighthouse", {"backup/slashing_protection.sqlite": database(*old), "host/slashing_protection.sqlite": database(*new)}, ["bls_old"]),
            ("two databases of Nimbus", {"b/slashing_protection.sqlite3": database(*old, client="Nimbus"),
                                         "h/slashing_protection.sqlite3": database(*new, client="Nimbus")}, ["bls_old"]),
            ("a move from Lighthouse to Nimbus", {"b/s.sqlite": database(*new), "h/s.sqlite3": database(*new, client="Nimbus")}, []),
            ("two databases of Grandine", {"b/slashing_protection.sqlite": database(*old, client="Grandine"),
                                           "h/slashing_protection.sqlite": database(*new, client="Grandine")}, ["bls_old"]),
            ("a move from Lighthouse to Grandine", {"b/slashing_protection.sqlite": database(*new), "h/slashing_protection.sqlite": database(*new, client="Grandine")}, []),
            ("Grandine's last marks, without what was signed", {"b/s.sqlite": database([(900, 0)], [(28, 29, 0)], client="Grandine"), "h/s.sqlite": database(*new)}, []),
            ("a Grandine host that signed another block", {"b/s.sqlite": database([(900, 5)], [(28, 29, 3)], client="Grandine"), "h/s.sqlite": database(*new)},
             ["signed_twice"]),
            ("a database and an old export", {"e/old.json": signed(*old), "h/s.sqlite": database(*new)}, ["bls_old"]),
            ("a database and an export that contradicts it", {"e/x.json": signed([(900, 5)], [(28, 29, 3)]), "h/s.sqlite": database(*new)}, ["signed_twice"]),
            ("a folder of Teku and a database", {f"t/slashprotection/{key}.yml": teku(100, 8, 9), "h/s.sqlite": database(*new)}, ["bls_old"]),
            ("a key Teku has never signed with", {f"t/slashprotection/{key}.yml": teku("null", "null", "null"), "h/s.sqlite": database(*new)}, ["bls_old"]),
            ("Prysm's minimal store, up to date", {f"p/slashing-protection/0x{key}.yaml": "latestSignedBlockSlot: 900\nlastSignedAttestationSourceEpoch: 28\n"
                                                                                         "lastSignedAttestationTargetEpoch: 29\n", "h/s.sqlite": database(*new)}, []),
            ("another key", {"b/s.sqlite": database(*old, other), "h/s.sqlite": database(*new)}, []),
            ("another network", {"b/s.sqlite3": database(*old, client="Nimbus", root=HOODI), "h/s.json": signed(*new)}, []),
            ("another program's database", {"b/s.sqlite": other_program}, []),
            ("two dumps of Web3Signer", {"b/w3s.sql": pg_dump(*old), "h/w3s.sql": pg_dump(*new)}, ["bls_old"]),
            ("dumps of one day in two forms", {"b/w3s.sql": pg_dump(*new, form="INSERT"), "h/w3s.sql": pg_dump(*new)}, []),
            ("a compressed dump and an export", {"b/w3s.sql.gz": gzipped(pg_dump(*old)), "e/today.json": signed(*new)}, ["bls_old"]),
            ("a dump and the client the keys moved to", {"b/w3s.sql": pg_dump(*new), "h/s.sqlite": database(*new)}, []),
            ("a dump that knows another block", {"b/w3s.sql": pg_dump([(900, 5)], [(28, 29, 3)]), "h/s.sqlite": database(*new)}, ["signed_twice"]),
            ("a dump whose blocks have no signing root", {"b/w3s.sql": pg_dump([(900, 0)], [(28, 29, 0)]), "h/s.sqlite": database(*new)}, []),
            ("a dump from another network", {"b/w3s.sql": pg_dump(*old, root=HOODI), "h/s.json": signed(*new)}, []),
        ]:
            with self.subTest(name):
                code, out = self.run_on(files, "--json")
                found = json.loads(out)
                self.assertEqual(([f["kind"] for f in found["findings"]], code, found["not_read"]), (expected, 1 if expected else 0, []))
                self.assertFalse(re.search("[0-9a-f]{40}", out), "a key in the report")

    def test_a_dump_of_all_databases_holds_a_history_for_each_signer(self):
        """pg_dumpall. The key moved from one signer to the other, whose record knows less."""
        old, new = ([(100, 1)], [(8, 9, 1)]), ([(100, 1), (900, 2)], [(8, 9, 1), (28, 29, 3)])
        text = ("--\n-- PostgreSQL database cluster dump\n--\n\n" + pg_dump(*old, database="holesky_old") + pg_dump(*new, database="signer")
                + "--\n-- PostgreSQL database cluster dump complete\n--\n\n")
        code, out = self.run_on({"all.sql": text})
        self.assertEqual(code, 1)
        self.assertIn("all.sql (database holesky_old): last attestation epoch 9 (2020-12-01); all.sql (database signer): last attestation epoch 29 ", out)
        self.assertIn(f"keys: 1 (0x{hexes(3, 96)[:8]}…)", out)
        self.assertIn("signing histories 2,", out)

    def test_the_database_of_a_real_web3signer(self):
        """web3signer/: what Web3Signer 26.12.0 itself wrote for eight made-up keys, against the numbers of that trial."""
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "web3signer", "test-keys-26.12.0.sql")
        if not os.path.exists(path):
            self.skipTest("the folder web3signer is not beside this file")
        with open(path, "rb") as fh:
            start = fh.read(65536)
        found, unread = leafcheck.signing_records(path, "w3s.sql", start)
        self.assertEqual((sorted((len(h.blocks), len(h.votes)) for h in found), unread), ([(0, 0)] + [(0, 60)] * 3 + [(1, 0)] + [(12, 60)] * 3, []))
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(leafcheck.main([path]), 0)
        self.assertIn("slashing-protection history: test-keys-26.12.0.sql: epoch 427,059 (2026-02-11).", out.getvalue())
        self.assertIn("without a single signature: test-keys-26.12.0.sql: 1.", out.getvalue())

    def test_a_dump_with_something_missing_is_named(self):
        new = [(100, 1), (900, 2)], [(8, 9, 1), (28, 29, 3)]
        whole = pg_dump(*new)
        cut = "this PostgreSQL dump ends before its closing line"
        for name, text, keys, said in [
            ("whole", whole, 1, []),
            ("cut within the last line", whole[:-30], 1, [cut]),
            # Half a signing root would read as a second message for the epoch: the row in which the file ends is left out.
            ("cut within an attestation", whole[:whole.index(hexes(403)) + 9], 0, [cut, "this dump of a signing database has no rows of validators, signed_blocks"]),
            ("cut within the archive", gzipped(whole, end=-12), 1, [cut]),
            ("without the keys", pg_dump(*new, without=("validators",)), 0, ["this dump of a signing database has no rows of validators"]),
            ("without the attestations", pg_dump(*new, without=("signed_attestations",)), 1, ["this dump of a signing database has no rows of signed_attestations"]),
            ("a key in the old form of bytea", whole.replace(rf"\\x{hexes(3, 96)}", r"\\021"), 0, ["rows of this signing database that could not be read: 5"]),
            ("written by Windows PowerShell", lambda path: write(path, whole.encode("utf-16")), 0, ["a PostgreSQL dump in UTF-16"]),
            ("another program's", whole.replace("signed_blocks", "blocks").replace("signed_attestations", "attestations"), 0, []),
        ]:
            with self.subTest(name):
                out = json.loads(self.run_on({"w3s.sql": text}, "--json")[1])
                self.assertEqual(out["counts"]["bls_keys_in_histories"], keys)
                self.assertEqual([line[len("w3s.sql: "):][:len(start)] for line, start in zip(out["not_read"], said)], said)
                self.assertEqual((len(out["not_read"]), out["findings"], out["not_opened"]), (len(said), [], {}))

    def test_a_raised_watermark_is_noted(self):
        """After web3signer eth2 watermark-repair a restored record refuses what it has forgotten."""
        new = [(900, 2)], [(28, 29, 3)]
        said = "watermarks above the last signature: w3s.sql: epoch 497,972, keys: 1. A signer restored from such a file refuses"
        self.assertIn(said, self.run_on({"w3s.sql": pg_dump(*new, floor=(15_935_104, 497_972, 497_972))})[1])
        self.assertNotIn("watermarks", self.run_on({"w3s.sql": pg_dump(*new, floor=(900, 28, 29))})[1])

    def test_a_key_without_any_signature_is_noted(self):
        """An empty list says that the key has not signed yet: whoever restores a signer from the file has to know that it is so."""
        new = signed([(900, 2)], [(28, 29, 3)], hexes(3, 96))
        both = {**new, "data": new["data"] + signed([], [], hexes(4, 96))["data"]}
        code, text = self.run_on({"a.json": both, "b.json": new})
        self.assertIn("keys listed without a single signature: a.json: 1. A signer restored from such a file refuses nothing for them", text)
        self.assertEqual((code, text.count("without a single signature")), (0, 1))
        self.assertNotIn("without a single signature", self.run_on({"b.json": new})[1])

    def test_a_dump_beyond_the_limit_keeps_the_newest_signatures(self):
        with mock.patch.object(leafcheck, "SIGNATURES_MAX", 20):
            text = pg_dump([(slot, 0) for slot in range(200)], [(e, e + 1, 0) for e in range(200)], hexes(3, 96), hexes(4, 96))
            out = json.loads(self.run_on({"a.sql": text, "b.json": signed([(199, 0)], [(199, 200, 0)])}, "--json")[1])
        self.assertEqual((out["findings"], out["not_read"]), ([], ["a.sql: more than 20 signatures: only the newest 2 of each key were compared one by one"]))

    def test_a_signing_database_with_other_tables_is_named(self):
        def tables(path):
            db = sqlite3.connect(path)
            db.execute("CREATE TABLE validators (id INTEGER)")
            db.close()
        out = json.loads(self.run_on({"h/slashing_protection.sqlite": tables, "h/other.sqlite": tables}, "--json")[1])
        self.assertEqual(out["not_read"], ["h/slashing_protection.sqlite: a signing database with tables this tool does not know. Export its history (EIP-3076)"])

    def test_a_database_in_use_is_named_and_not_read(self):
        new = [(900, 2)], [(28, 29, 3)]
        magic = bytes.fromhex("d9d505f920a163d7")
        for beside, read in [([("-wal", b"x" * 40)], False), ([("-wal", b"")], True), ([("-journal", magic + b"x" * 20)], False), ([("-journal", bytes(28))], True)]:
            with self.subTest(beside=beside):
                out = json.loads(self.run_on({"h/s.sqlite": database(*new, beside=beside)}, "--json")[1])
                self.assertEqual(out["counts"]["bls_keys_in_histories"], 1 if read else 0)
                self.assertEqual([n.split(".")[0] for n in out["not_read"]], [] if read else ["h/s"])

    def test_a_database_is_left_as_it_was(self):
        """No lock file, no change, although a client in WAL mode would leave files beside it."""
        def wal(path):
            database([(900, 2)], [(28, 29, 3)], client="Nimbus")(path)
            db = sqlite3.connect(path)
            db.execute("PRAGMA journal_mode = WAL")
            db.close()
            with open(path, "rb") as fh:
                before.update(path=path, bytes=fh.read())

        def report(f, found):
            self.assertEqual(sorted(os.listdir(os.path.dirname(before["path"]))), ["s.sqlite3"])
            with open(before["path"], "rb") as fh:
                self.assertEqual(fh.read(), before["bytes"])
            real(f, found)
        before = {}
        real, leafcheck.report = leafcheck.report, report
        try:
            code, out = self.run_on({"h/s.sqlite3": wal})
        finally:
            leafcheck.report = real
        self.assertIn("h/s.sqlite3: epoch 29 (2020-12-01)", out)

    def test_a_signers_own_layout_is_named(self):
        code, out = self.run_on({"a.json": handover(K, [(0, 4)]), "b.json": {"closed_intervals": []}})
        self.assertEqual(code, 0)
        self.assertIn("signing histories 1", out)
        self.assertIn("under tz-eth-signer's own field names: 1. A signer that follows EIP-8559 cannot import them", out)
        self.assertIn("b.json: 1 entries of this signing history could not be read", out)

    def test_a_long_list_of_unread_files_says_how_many_it_leaves_out(self):
        files = {f"{i:02}.json": '{"crypto": {"cipher": ' for i in range(23)}
        self.assertIn("and 3 more (--json lists them all)", self.run_on(files)[1])

    def test_the_json_report_cuts_no_list_short(self):
        files = {f"host{i}/k.json": bls(3) for i in range(8)}
        self.assertIn("host4 and 3 more)", self.run_on(files)[1])
        self.assertIn("host4, host5, host6, host7)", self.run_on(files, "--json")[1])

    def test_what_cannot_be_read_is_named(self):
        broken = history((K, [(5, 3)]))
        code, out = self.run_on({"a.json": erc8519(1) | {"scheme": "other"}, "b.json": '{"interchange_format_version"', "c.json": broken,
                                 "d.json": {"crypto": {"cipher": {}}, "version": [5]}, "notes.txt": "hello", "e.json": "[1, 2]"})
        self.assertEqual(code, 0)
        for text in ("a.json: a version 5 keystore of a scheme", "b.json: not valid JSON", "c.json: 1 entries"):
            self.assertIn(text, out)

    def test_a_backup_that_is_not_opened_is_named(self):
        """An operator's backup is mostly an archive: passing over it without a word would read as an answer."""
        def raw(data):
            return lambda path: write(path, data)
        files = {"backup/daily.tar.gz": raw(gzip.compress(b"x" * 90)), "backup/keys.zip": raw(b"PK\x03\x04" + bytes(30)),
                 "backup/host.tar": raw(b"a" * 257 + b"ustar" + bytes(250)), "offline/keys.age": raw(b"age-encryption.org/v1\n-> X25519"),
                 "offline/keys.txt": "-----BEGIN PGP MESSAGE-----\n", "teku/lib/teku.jar": raw(b"PK\x03\x04" + bytes(30)),
                 "lodestar/validator-db/CURRENT": "MANIFEST-000002\n", "geth/chaindata/CURRENT": "MANIFEST-000002\n",
                 "prysm/validator.db": raw(bytes(16) + bytes.fromhex("edda0ced") + bytes(40)), "other/validator.db": raw(bytes(60)),
                 "borg/config": "[repository]\nsegments_per_dir = 1000\n", "borg/data/0": "", "git/config": "[core]\n", "git/data/0": "",
                 **{f"restic/{d}/0": "" for d in ("data", "index", "keys", "snapshots")}, "restic/config": raw(b"\x07\x91\0\x15"),
                 # Web3Signer's record: the data folder of the server, with a PG_VERSION for each database too, and what pg_dump writes.
                 "w3s/pgdata/PG_VERSION": "17\n", "w3s/pgdata/base/5/PG_VERSION": "17\n", "w3s/pgdata/base/16384/PG_VERSION": "17\n",
                 "w3s/pgdata/global/pg_control": raw(bytes(90)), "w3s/a.dump": raw(b"PGDMP\x01\x10\0\x04"),
                 "w3s/c.tar": raw(b"toc.dat".ljust(257, b"\0") + b"ustar" + bytes(250)), "w3s/d/toc.dat": raw(b"PGDMP\x01\x10\0\x04"),
                 "w3s/d/3412.dat.gz": raw(gzip.compress(b"1\t900\n")), "w3s/notes.sql": "-- how the PostgreSQL database dump is made\n",
                 "dirk/protection/MANIFEST": raw(b"Bdgr\0\0\0\x08"), "java/META-INF/MANIFEST": "Manifest-Version: 1.0\n"}
        code, out = self.run_on(files)
        self.assertEqual(code, 0)
        self.assertIn("No validator keystores, signing histories or registration requests found here.", out)
        for line in ("archives: 3 (backup/daily.tar.gz, backup/host.tar, backup/keys.zip). Unpack them and run again",
                     "repositories of Borg or restic: 2 (borg/config, restic/config). Restore a snapshot", "encrypted files: 2 (offline/keys.age, offline/keys.txt).",
                     "databases of Lodestar: 1 (lodestar/validator-db/CURRENT). Export the history (EIP-3076)",
                     "databases of Prysm's full store: 1 (prysm/validator.db). Export the history (EIP-3076)",
                     "archives of pg_dump: 3 (w3s/a.dump, w3s/c.tar, w3s/d/toc.dat). Turn each into text (pg_restore -f FILE.sql ARCHIVE) and run again",
                     "data folders of a PostgreSQL server: 1 (w3s/pgdata/PG_VERSION). Only a server of the same version can read one. If Web3Signer",
                     "Badger databases: 1 (dirk/protection/MANIFEST). What is inside was not compared. If Dirk"):
            self.assertIn(line, out)
        shared = self.run_on(files, "--counts")[1]
        self.assertEqual(json.loads(shared)["not_opened"], {"archives": 3, "repositories of Borg or restic": 2, "encrypted files": 2,
                                                             "databases of Lodestar": 1, "databases of Prysm's full store": 1,
                                                             "archives of pg_dump": 3, "data folders of a PostgreSQL server": 1, "Badger databases": 1})
        self.assertNotIn("backup", shared)

    def test_a_folder_that_cannot_be_listed_is_named(self):
        """PostgreSQL closes its data folder to every other user, also in a backup that keeps the owners."""
        listed = os.scandir

        def scandir(path):
            if os.path.basename(path) == "pgdata":
                raise PermissionError(errno.EACCES, "Permission denied", path)
            return listed(path)
        with tempfile.TemporaryDirectory() as top:
            os.mkdir(os.path.join(top, "pgdata"))
            path = os.path.join(top, "k.json")
            with open(path, "w", encoding="utf-8") as fh:
                json.dump(bls(3), fh)
            with mock.patch("os.scandir", scandir):
                found = leafcheck.read([top])
            self.assertEqual((len(found.bls), found.unread), (1, ["pgdata: Permission denied. What is in this folder was not compared"]))
            found = leafcheck.read([path])  # a file by itself is no folder that cannot be listed
            self.assertEqual((len(found.bls), found.unread), (1, []))

    def test_a_missing_directory_is_an_error(self):
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(leafcheck.main([os.path.join(tempfile.gettempdir(), "leafcheck-no-such-directory")]), 2)


if __name__ == "__main__":
    unittest.main()
