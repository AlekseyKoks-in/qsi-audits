"""python3 -m unittest test_lido

The test calls for Lido's interfaces (lido/): is every call the encoding of its fields, does the bytecode of the EIP-8483 draft
take and refuse the requests as the files say, does the call come out of the key tool's file, and what does leafcheck report?
The answers of Lido's own contracts were read in a simulation on mainnet's state, see lido/README.md. This test needs no network.
"""

from __future__ import annotations

import contextlib
import io
import json
import os
import re
import tempfile
import unittest
from pathlib import Path

import leafcheck
from test_requests import DRAFT, WITHDRAWAL_ADDRESS, Reverted, World

HERE = Path(__file__).parent / "lido"
CALLS = json.loads((HERE / "calls.json").read_text(encoding="utf-8"))
FILES = json.loads((HERE / "files.json").read_text(encoding="utf-8"))["files"]
OPERATORS = CALLS["operators"]
KINDS = {  # what leafcheck reports where it is not "a call would be refused" for a call that fails and nothing for one that goes through
    "one new key for two validators": ["shared"],
    "a VRF root of zero": ["values"],
    "no registrations": [],  # nothing to check
    "sent by somebody else": [],  # who may send, which module an adapter belongs to, whether it is paused, and the rest: that is on the chain
    "the adapter of another module": [],
    "while the adapter is paused": [],
    "after registration has ended": [],
    "a validator that is exiting": [],
}
SYSTEM = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFE  # the sender of the call that closes the contract


def raw(text):
    return bytes.fromhex(text.removeprefix("0x"))


def word(n):
    return n.to_bytes(32, "big")


def encode(operator, registrations):
    """registerPQMaterial(uint256 nodeOperatorId, (uint256 keyIndex, bytes pqData, bytes signature)[] registrations)"""
    def tail(data):
        return word(len(data)) + data + bytes(-len(data) % 32)

    items = [word(n) + word(96) + word(96 + len(tail(data))) + tail(data) + tail(proof) for n, data, proof in registrations]
    starts = [word(32 * len(items) + sum(map(len, items[:i]))) for i in range(len(items))]
    return bytes.fromhex("8ea88df2") + word(operator) + word(64) + word(len(items)) + b"".join(starts + items)


def key_list(name):
    return json.loads((HERE / "keys" / f"operator-{name}.keys-api.json").read_text(encoding="utf-8"))["data"]["keys"]


def call_from(file, name, chain=1):
    """What an interface does with the key tool's file: the call for Lido's adapter, or None, and the entries that stay out of it."""
    mine, chosen, left = {k["key"]: k for k in key_list(name)}, {}, set()
    for place, entry in enumerate(file):
        key = mine.get(entry["bls_pubkey"])
        if entry["role"] != "validator" or "target_pubkey" in entry or entry["chain_id"] != chain or key is None or not key["used"]:
            left.add(place)
            continue
        message = leafcheck.possession_message("validator", chain, raw(entry["bls_pubkey"]), raw(entry["xmss_pubkey"]))
        if leafcheck.verifies(raw(entry["xmss_pubkey"]), message, raw(entry["signature"])):
            chosen.setdefault(key["index"], []).append(place)
        else:
            left.add(place)
    left.update(place for places in chosen.values() if len(places) > 1 for place in places)
    asked = [(n, raw(file[p[0]]["pq_data"]), raw(file[p[0]]["signature"])) for n, p in sorted(chosen.items()) if len(p) == 1]
    return encode(int(OPERATORS[name]["nodeOperatorId"]), asked) if asked else None, left


class LidoTest(unittest.TestCase):
    def test_every_call_is_the_encoding_of_its_fields(self):
        self.assertEqual(leafcheck.keccak256(b"registerPQMaterial(uint256,(uint256,bytes,bytes)[])")[:4].hex(), "8ea88df2")
        named = {re.sub(r" \w+(?=[,)])", "", line.removeprefix("error ")).replace(", ", ",") for line in CALLS["abi"] if line.startswith("error ")}
        self.assertEqual(named, {call["answer"]["error"] for call in CALLS["calls"] if call["answer"].get("error")})
        for call in CALLS["calls"]:
            with self.subTest(call["name"]):
                operator = OPERATORS[call["operator"]]
                asked = [(int(r["keyIndex"]), raw(r["pqData"]), raw(r["signature"])) for r in call["registrations"]]
                self.assertEqual("0x" + encode(int(operator["nodeOperatorId"]), asked).hex(), call["data"])
                self.assertIn(call["from"], [operator["owner"], operator["registrant"]] if call["name"] != "sent by somebody else" else [call["from"]])
                answer = call["answer"]
                if answer.get("error"):
                    self.assertEqual("0x" + leafcheck.keccak256(answer["error"].encode())[:4].hex(), answer["returndata"][:10])

    def test_the_key_lists_say_the_same(self):
        for name, operator in OPERATORS.items():
            glued = raw((HERE / "keys" / f"operator-{name}.getSigningKeys.txt").read_text().strip())[64:]
            listed = {k["index"]: k for k in key_list(name)}
            for i, key in enumerate(operator["keys"]):
                self.assertEqual((listed[i]["key"], listed[i]["used"], "0x" + glued[48 * i:48 * i + 48].hex()), (key, i < operator["depositedKeys"], key))

    def test_the_contract_of_the_draft_agrees(self):
        world = World(chain=1)
        for name in ("verifier", "validators"):
            world.create2(int(DRAFT["factory"], 16), DRAFT[name]["salt"], bytes.fromhex(DRAFT[name]["initcode"]))

        def takes(request):
            try:
                world.call(int(DRAFT["validators"]["address"], 16), request, WITHDRAWAL_ADDRESS, value=0)
            except Reverted:
                return False
            return True

        for call in sorted(CALLS["calls"], key=lambda c: c.get("state") == "ended"):  # that one comes last
            keys, wrong = OPERATORS[call["operator"]]["keys"], {w["position"] for w in call.get("wrong", ())}
            if call.get("state") == "ended":
                world.call(int(DRAFT["validators"]["address"], 16), b"\1", SYSTEM)
                wrong = {0}
            for place, r in enumerate(call["registrations"]):
                if int(r["keyIndex"]) >= len(keys):
                    continue
                with self.subTest(call["name"], position=place):
                    self.assertIs(takes(raw(keys[int(r["keyIndex"])]) + raw(r["pqData"]) + word(32)[-2:] + raw(r["signature"])), place not in wrong)
            if call["answer"].get("error", "") and "Failed" in call["answer"]["error"]:
                self.assertEqual(call["answer"]["position"], min(wrong))

    def test_the_call_comes_out_of_the_file(self):
        for case in FILES:
            with self.subTest(case["name"]):
                built, left = call_from(case["file"], case["operator"])
                self.assertEqual((built and "0x" + built.hex(), left), (case["call"], {e["entry"] for e in case["left_out"]}))
                if case["same_call_as"]:
                    self.assertIn((case["same_call_as"], case["call"]), [(c["name"], c["data"]) for c in CALLS["calls"]])

    def test_what_leafcheck_says_about_every_call(self):
        for call in CALLS["calls"]:
            with self.subTest(call["name"]), tempfile.TemporaryDirectory() as top:
                sent = {"chainId": CALLS["chainId"], **{k: call[k] for k in ("from", "to", "value", "data")}}
                for name, value in (("call.json", sent), ("keys.json", {"data": {"keys": key_list(call["operator"])}})):
                    with open(os.path.join(top, name), "w", encoding="utf-8") as fh:
                        json.dump(value, fh)
                out = io.StringIO()
                with contextlib.redirect_stdout(out):
                    leafcheck.main(["--json", top])
                self.assertEqual([f["kind"] for f in json.loads(out.getvalue())["findings"]], KINDS.get(call["name"], [] if call["answer"]["sent"] else ["call"]))


if __name__ == "__main__":
    unittest.main()
