"""python3 -m unittest test_leafcheck

The first keystore is the test vector ERC-8519 publishes. The others follow the drafts; every other hex value is a
SHA-256 of a counter: shaped like a key, belonging to nobody.
"""

import contextlib
import hashlib
import io
import json
import os
import tempfile
import unittest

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
]


class LeafcheckTest(unittest.TestCase):
    def run_on(self, files, *options):
        """(exit code, output) of the tool on a directory with these files."""
        with tempfile.TemporaryDirectory() as top:
            for name, body in files.items():
                path = os.path.join(top, *name.split("/"))
                os.makedirs(os.path.dirname(path), exist_ok=True)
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

    def test_bls_keys_missing_from_the_slashing_history_are_noted(self):
        files = {"a.json": bls(3), "b.json": bls(4), "h.json": history((hexes(3, 96), []), version="5")}
        code, out = self.run_on(files)
        self.assertEqual(code, 0)
        self.assertIn("BLS keys missing from the slashing-protection history (EIP-3076) that is here: 1 of 2", out)

    def test_a_signers_own_layout_is_named(self):
        code, out = self.run_on({"a.json": handover(K, [(0, 4)]), "b.json": {"closed_intervals": []}})
        self.assertEqual(code, 0)
        self.assertIn("signing histories 1", out)
        self.assertIn("under tz-eth-signer's own field names: 1. A signer that follows EIP-8559 cannot import them", out)
        self.assertIn("b.json: 1 entries of this signing history could not be read", out)

    def test_a_long_list_of_unread_files_says_how_many_it_leaves_out(self):
        files = {f"{i:02}.json": '{"crypto": {"cipher": ' for i in range(23)}
        self.assertIn("and 3 more (--json lists them all)", self.run_on(files)[1])

    def test_what_cannot_be_read_is_named(self):
        broken = history((K, [(5, 3)]))
        code, out = self.run_on({"a.json": erc8519(1) | {"scheme": "other"}, "b.json": '{"interchange_format_version"', "c.json": broken,
                                 "d.json": {"crypto": {"cipher": {}}, "version": [5]}, "notes.txt": "hello", "e.json": "[1, 2]"})
        self.assertEqual(code, 0)
        for text in ("a.json: a version 5 keystore of a scheme", "b.json: not valid JSON", "c.json: 1 entries"):
            self.assertIn(text, out)

    def test_a_missing_directory_is_an_error(self):
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(leafcheck.main([os.path.join(tempfile.gettempdir(), "leafcheck-no-such-directory")]), 2)


if __name__ == "__main__":
    unittest.main()
