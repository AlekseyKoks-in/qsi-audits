"""python3 -m unittest test_requests

Registration requests of EIP-8483. The draft's contracts are not deployed anywhere yet, so these tests run them: a small
EVM executes the bytecode the draft prints (eip8483.json), and what leafcheck calls refused must be what the contract
reverts on. The proofs come from a signer made for the tests. Every BLS key is a hash of a counter and belongs to nobody.
"""

from __future__ import annotations

import contextlib
import hashlib
import io
import json
import operator
import os
import re
import tempfile
import unittest
from collections import defaultdict
from functools import cache
from pathlib import Path

import leafcheck
from leafcheck import BUILDERS, VALIDATORS

DRAFT = json.loads((Path(__file__).parent / "eip8483.json").read_text(encoding="utf-8"))
HOODI = 560048
ROOT = {1: "0x4b363db94e286120d76eb905340fdd4e54bfe9f06bf33ff6cf5ad27f511bfe95",
        HOODI: "0x212f13fc4df078b6cb7db228f1c8307566dcecf900867401a92023d7ba99cb5f"}
WITHDRAWAL_ADDRESS = 0xA11CE
keccak = leafcheck.keccak256


# --- a signer for the tests, after evm/xmss.py of ethereum/lean-xmss at 627950c ----------------------------------

FRAME = b"\x00\x12" + b"leanXMSS:160-v1" + bytes(3)
LEAVES = 4
FOUND: dict[str, int] = {  # the message's hash -> how many randomizers were tried
    "cdf1be75": 28232, "acbecf0c": 32785, "fadb0e06": 134104, "4040a2cf": 46433, "87798f6f": 212908, "fafc40f2": 87483,
    "75722278": 38377, "6a511d31": 33743, "1afe466e": 60988, "dc9742b1": 191587, "ba1a9833": 26770, "1c25618f": 101253,
    "bc88484d": 36633, "07378ca5": 34060, "84b67e79": 25666, "27b1cf9f": 1434, "21f2386f": 151582, "23e07b5e": 21505,
}


def owner(n: int) -> bytes:
    """Shaped like a compressed BLS12-381 public key, belonging to nobody."""
    return b"\x8f" + hashlib.sha512(f"bls {n}".encode()).digest()[:47]


def _address(kind: int, a: int = 0, b: int = 0, c: int = 0) -> bytes:
    return bytes(9) + bytes([kind]) + b"".join(n.to_bytes(4, "big") for n in (a, b, c))


class Signer:
    def __init__(self, name: str) -> None:
        self.name = name
        self.parameter = self._secret("P")
        self.levels = [[self._one_time_key(leaf) for leaf in range(LEAVES)]]
        for z in range(1, 33):
            below = self.levels[-1] + ([self._secret(f"node {z}")] if len(self.levels[-1]) == 1 else [])
            self.levels.append([self._hash(_address(2, 0, z, j), below[2 * j] + below[2 * j + 1]) for j in range(len(below) // 2)])
        self.root = self.levels[32][0]
        self.key = self.parameter + self.root

    def _secret(self, what: str) -> bytes:
        return hashlib.sha256(f"{self.name} {what}".encode()).digest()[:20]

    def _hash(self, address: bytes, data: bytes) -> bytes:
        return keccak(self.parameter + address + data)[:20]

    def _chain(self, leaf: int, i: int, value: bytes, start: int, stop: int) -> bytes:
        for step in range(start, stop):
            value = self._hash(_address(0, leaf, i, step), value)
        return value

    def _one_time_key(self, leaf: int) -> bytes:
        ends = b"".join(self._chain(leaf, i, self._secret(f"{leaf} {i}"), 0, 3) for i in range(80))
        return self._hash(_address(1, leaf), ends)

    def sign(self, leaf: int, message: bytes, more: int = 0) -> bytes:
        """The signature of a message at a leaf; ``more`` asks for another one of the same message there."""
        what = hashlib.sha256(self.key + bytes([leaf, more]) + message).digest()
        first, at = int.from_bytes(what[:20], "big"), leaf.to_bytes(4, "big")
        count = FOUND.get(what[:4].hex(), 0)
        while True:
            salt = ((first + count) % 2**160).to_bytes(20, "big")
            digest = keccak(salt + self.key + FRAME + message + at)
            digits = [digest[i // 4] >> 6 - 2 * (i % 4) & 3 for i in range(80)]
            if sum(digits) == 160:
                break
            count += 1
        FOUND[what[:4].hex()] = count
        values = b"".join(self._chain(leaf, i, self._secret(f"{leaf} {i}"), 0, digit) for i, digit in enumerate(digits))
        path = b"".join(self.levels[z][leaf >> z ^ 1] if len(self.levels[z]) > 1 else self._secret(f"node {z + 1}") for z in range(32))
        return at + salt + values + path

    def prove(self, leaf: int, of: bytes, chain: int = 1, more: int = 0) -> bytes:
        return self.sign(leaf, leafcheck.possession_message(chain, of, self.key), more)


@cache
def signer(name: str) -> Signer:
    return Signer(name)


def registration(n: int, key: str | None = None, *, chain: int = 1, leaf: int = 0, threshold: int = 0, vrf: bytes | None = None,
                 more: int = 0) -> bytes:
    """What validator n sends to register the key of that name, its own by default."""
    s = signer(key or f"validator {n}")
    root = hashlib.sha512(f"vrf {n}".encode()).digest()[:40] if vrf is None else vrf
    return owner(n) + s.key + root + threshold.to_bytes(2, "little") + s.prove(leaf, owner(n), chain, more)


def builder(n: int, key: str | None = None, *, chain: int = 1, leaf: int = 0) -> bytes:
    s = signer(key or f"builder {n}")
    return owner(n) + s.key + s.prove(leaf, owner(n), chain)


def consolidation(n: int, into: int) -> bytes:
    return owner(n) + bytes(32) + owner(into)


# --- just enough of an EVM to run the draft's contracts ----------------------------------------------------------

WORD = 2**256

_TWO = {0x01: operator.add, 0x02: operator.mul, 0x03: operator.sub, 0x10: operator.lt, 0x11: operator.gt, 0x14: operator.eq,
        0x16: operator.and_, 0x17: operator.or_, 0x18: operator.xor,
        0x1A: lambda i, x: x >> 8 * (31 - i) & 0xFF if i < 32 else 0,
        0x1B: lambda n, x: x << n if n < 256 else 0, 0x1C: lambda n, x: x >> n if n < 256 else 0}


class Reverted(Exception):
    pass


class World:
    def __init__(self, chain: int) -> None:
        self.chain = chain
        self.code: dict[int, bytes] = {}
        self.storage: dict[int, dict[int, int]] = defaultdict(dict)
        self.logs: list[bytes] = []

    def create2(self, factory: int, salt: int, initcode: bytes) -> int:
        address = int.from_bytes(keccak(b"\xff" + factory.to_bytes(20, "big") + salt.to_bytes(32, "big") + keccak(initcode))[12:], "big")
        self.code[address] = self._run(address, initcode, b"", factory, 0)
        return address

    def call(self, to: int, data: bytes, caller: int, value: int = 0) -> bytes:
        before, logged = dict(self.storage[to]), len(self.logs)
        try:
            return self._run(to, self.code.get(to, b""), data, caller, value)
        except Reverted:
            self.storage[to] = before
            del self.logs[logged:]
            raise

    def _run(self, me: int, code: bytes, data: bytes, caller: int, value: int) -> bytes:
        stack: list[int] = []
        memory = bytearray()
        store = self.storage[me]
        returned = b""
        at = 0

        def pop() -> int:
            return stack.pop()

        def grown(offset: int, size: int) -> int:
            if size and len(memory) < offset + size:
                memory.extend(bytes(offset + size - len(memory)))
            return offset

        def read(offset: int, size: int) -> bytes:
            grown(offset, size)
            return bytes(memory[offset:offset + size])

        def write(offset: int, blob: bytes) -> None:
            grown(offset, len(blob))
            memory[offset:offset + len(blob)] = blob

        def part(source: bytes, offset: int, size: int) -> bytes:
            return source[offset:offset + size].ljust(size, b"\0")

        while True:
            op = code[at] if at < len(code) else 0
            at += 1
            if 0x5F <= op <= 0x7F:
                size = op - 0x5F
                stack.append(int.from_bytes(part(code, at, size), "big"))
                at += size
            elif 0x80 <= op <= 0x8F:
                stack.append(stack[-(op - 0x7F)])
            elif 0x90 <= op <= 0x9F:
                other = -(op - 0x8F) - 1
                stack[-1], stack[other] = stack[other], stack[-1]
            elif op in _TWO:
                a, b = pop(), pop()
                stack.append(int(_TWO[op](a, b)) % WORD)
            elif op == 0x15:
                stack.append(int(pop() == 0))
            elif op == 0x20:
                offset, size = pop(), pop()
                stack.append(int.from_bytes(keccak(read(offset, size)), "big"))
            elif op == 0x33:
                stack.append(caller)
            elif op == 0x34:
                stack.append(value)
            elif op == 0x35:
                stack.append(int.from_bytes(part(data, pop(), 32), "big"))
            elif op == 0x36:
                stack.append(len(data))
            elif op in (0x37, 0x39):
                to, offset, size = pop(), pop(), pop()
                write(to, part(data if op == 0x37 else code, offset, size))
            elif op == 0x3D:
                stack.append(len(returned))
            elif op == 0x46:
                stack.append(self.chain)
            elif op == 0x50:
                pop()
            elif op == 0x51:
                stack.append(int.from_bytes(read(pop(), 32), "big"))
            elif op == 0x52:
                offset = pop()
                write(offset, pop().to_bytes(32, "big"))
            elif op == 0x53:
                offset = pop()
                write(offset, bytes([pop() & 0xFF]))
            elif op == 0x54:
                stack.append(store.get(pop(), 0))
            elif op == 0x55:
                slot = pop()
                store[slot] = pop()
            elif op in (0x56, 0x57):
                to = pop()
                if op == 0x56 or pop():
                    assert code[to] == 0x5B, f"jump to {to}"
                    at = to
            elif op == 0x5A:
                stack.append(WORD - 1)
            elif op == 0x5B:
                pass
            elif op == 0xA0:
                offset, size = pop(), pop()
                self.logs.append(read(offset, size))
            elif op == 0xFA:
                _, to, start, size, out, room = (pop() for _ in range(6))
                try:
                    returned = self._run(to, self.code.get(to, b""), read(start, size), me, 0)
                    stack.append(1)
                except Reverted as e:
                    returned = e.args[0]
                    stack.append(0)
                grown(out, room)
                write(out, returned[:room])
            elif op in (0x00, 0xF3, 0xFD):
                result = b"" if op == 0 else read(pop(), pop())
                if op == 0xFD:
                    raise Reverted(result)
                return result
            else:
                raise AssertionError(f"instruction {op:#x} at {at - 1}")


# --- the cases --------------------------------------------------------------------------------------------------

def changed(raw, at):
    return raw[:at] + bytes([raw[at] ^ 1]) + raw[at + 1:]


def tx(raw, contract=VALIDATORS, **more):
    return {"to": "0x" + contract, "value": "0", "data": "0x" + raw.hex(), **more}


def batch(*raws, chain=1, contract=VALIDATORS):
    named = {} if chain is None else {"chainId": str(chain)}
    return json.dumps({**named, "transactions": [tx(r, contract) for r in raws]})


def history(key, ranges, chain=1):
    return json.dumps({"metadata": {"interchange_format_version": "6", "genesis_validators_root": ROOT[chain]},
                       "data": [{"pubkey": "0x" + key.hex(), "used_leaf_ranges": [{"first": a, "last": b} for a, b in ranges]}]})


def word(n):
    return f"{n:064x}"


def multi_send(*raws):
    """Safe's multiSend(bytes): operation, address, value, length and data, packed one after another."""
    packed = "".join("00" + VALIDATORS + word(0) + word(len(r)) + r.hex() for r in raws)
    return "0x8d80ff0a" + word(32) + word(len(packed) // 2) + packed + "0" * (-len(packed) % 64)


VALID = registration(1, threshold=32)
TWO = [registration(1), registration(2)]
ON_CHAIN = [  # name, contract, calldata, whether the draft's contract takes it
    ("a registration", VALIDATORS, VALID, True),
    ("at leaf 3", VALIDATORS, registration(2, leaf=3), True),
    ("a sweep threshold nobody signed", VALIDATORS, changed(VALID, 129), True),
    ("a VRF root nobody signed", VALIDATORS, changed(VALID, 100), True),
    ("a proof for Hoodi", VALIDATORS, registration(1, chain=HOODI), False),
    ("another validator's proof", VALIDATORS, owner(2) + VALID[48:], False),
    ("one bit of the key's parameter", VALIDATORS, changed(VALID, 50), False),
    ("one bit of the key's root", VALIDATORS, changed(VALID, 80), False),
    ("another leaf", VALIDATORS, changed(VALID, 133), False),
    ("one bit of the randomizer", VALIDATORS, changed(VALID, 140), False),
    ("one bit of the first chain", VALIDATORS, changed(VALID, 154), False),
    ("one bit of the last sibling", VALIDATORS, changed(VALID, 2393), False),
    ("a byte too few", VALIDATORS, VALID[:-1], False),
    ("a byte too many", VALIDATORS, VALID + b"\0", False),
    ("an ABI-encoded call", VALIDATORS, bytes.fromhex("0f1e2d3c") + VALID, False),
    ("a registration marked as a consolidation", VALIDATORS, VALID[:48] + bytes(32) + VALID[80:], False),
    ("a consolidation", VALIDATORS, consolidation(1, 2), True),
    ("a consolidation into itself", VALIDATORS, consolidation(1, 1), True),
    ("a consolidation without its marker", VALIDATORS, owner(1) + b"\1" * 32 + owner(2), False),
    ("a builder's request at the validators' contract", VALIDATORS, builder(1), False),
    ("a builder at the builders' contract", BUILDERS, builder(1), True),
    ("a builder's proof for Hoodi", BUILDERS, builder(1, chain=HOODI), False),
    ("a validator at the builders' contract", BUILDERS, VALID, False),
]
KEY = signer("validator 1").key
CASES = [  # name, files, the kinds of finding expected
    ("two validators and a consolidation", {"a.json": batch(*TWO, consolidation(3, 1))}, []),
    ("a proof for another network", {"a.json": batch(registration(1, chain=HOODI))}, ["rejected"]),
    ("a proof whose network nobody names", {"a.txt": registration(1, chain=HOODI).hex()}, []),
    ("one key for two validators", {"a.json": batch(registration(1, "shared", leaf=0), registration(2, "shared", leaf=1))}, ["shared"]),
    ("a rehearsal with the mainnet key", {"a.txt": TWO[0].hex(), "b.txt": registration(1, chain=HOODI).hex()}, ["leaf_twice", "networks"]),
    ("signed again for a stuck transaction", {"a.json": batch(TWO[0]), "b.json": batch(registration(1, more=1))}, ["leaf_twice"]),
    ("the same request in two files", {"a.json": batch(TWO[0]), "copy/a.json": batch(TWO[0])}, []),
    ("somebody else's bytes beside the key", {"a.json": batch(TWO[0], changed(TWO[0], 200))}, ["rejected"]),
    ("a history that knows the leaf", {"a.json": batch(VALID), "h.json": history(KEY, [(0, 40)])}, []),
    ("a history that does not know the leaf", {"a.json": batch(VALID), "h.json": history(KEY, [(1, 40)])}, ["unrecorded"]),
    ("the key already signs on Hoodi", {"a.json": batch(VALID), "h.json": history(KEY, [(0, 5)], HOODI)}, ["networks"]),
    ("a threshold with its bytes swapped", {"a.json": batch(registration(1, threshold=0x2000))}, ["values"]),
    ("a VRF root of zero", {"a.json": batch(registration(1, vrf=bytes(40)))}, ["values"]),
    ("a consolidation into itself", {"a.json": batch(consolidation(1, 1))}, ["ignored"]),
    ("a target that is only consolidated itself", {"a.json": batch(consolidation(2, 3), consolidation(3, 4))}, ["ignored"]),
]
FORMS = {
    "a Safe batch": ("batch.json", batch(*TWO)),
    "a Foundry broadcast": ("run-latest.json", json.dumps({"chain": 1, "transactions": [
        {"transactionType": "CALL", "transaction": {"to": "0x" + VALIDATORS, "input": "0x" + r.hex(), "chainId": "0x1"}} for r in TWO]})),
    "a list in JSON": ("requests.json", json.dumps(["0x" + r.hex() for r in TWO])),
    "lines of text": ("requests.txt", "".join(f"0x{r.hex()}\n" for r in TWO)),
    "a table": ("requests.csv", "validator,calldata\n" + "".join(f"{i},{r.hex().upper()}\n" for i, r in enumerate(TWO))),
    "a Safe's multiSend": ("tx.json", json.dumps({"chainId": 1, "to": "0x" + "9" * 40, "data": multi_send(*TWO)})),
}


class RequestsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.mainnet = World(chain=1)
        for name in ("verifier", "validators", "builders"):
            cls.mainnet.create2(int(DRAFT["factory"], 16), DRAFT[name]["salt"], bytes.fromhex(DRAFT[name]["initcode"]))

    def run_on(self, files, *options):
        """(exit code, output) of the tool on a directory with these files."""
        with tempfile.TemporaryDirectory() as top:
            for name, body in files.items():
                path = os.path.join(top, *name.split("/"))
                os.makedirs(os.path.dirname(path), exist_ok=True)
                with open(path, "w", encoding="utf-8") as fh:
                    fh.write(body)
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = leafcheck.main([*options, top])
            return code, out.getvalue()

    def test_the_draft_is_transcribed_right(self):
        """The addresses are CREATE2 of the printed init code and salt, so one wrong digit would show."""
        self.assertEqual(set(self.mainnet.code), {int(DRAFT[n]["address"], 16) for n in ("verifier", "validators", "builders")})
        self.assertEqual(keccak(self.mainnet.code[int(DRAFT["verifier"]["address"], 16)]).hex(), DRAFT["verifier"]["codehash"])
        self.assertEqual([DRAFT[n]["address"].lower() for n in ("validators", "builders")], ["0x" + VALIDATORS, "0x" + BUILDERS])

    def test_what_the_contract_refuses_is_what_the_tool_calls_refused(self):
        for name, contract, raw, expected in ON_CHAIN:
            with self.subTest(name):
                try:
                    self.mainnet.call(int(contract, 16), raw, WITHDRAWAL_ADDRESS, value=5 * 10**14)
                    taken = True
                except Reverted:
                    taken = False
                self.assertIs(taken, expected)
                found = json.loads(self.run_on({"a.json": batch(raw, contract=contract)}, "--json")[1])["findings"]
                self.assertIs("rejected" not in [p["kind"] for p in found], expected)

    def test_the_keccak_for_older_openssl_gives_the_published_answers(self):
        for size, digest in ((0, "c5d2460186f7233c927e7db2dcc703c0e500b653ca82273b7bfad8045d85a470"),
                             (136, "7ce759f1ab7f9ce437719970c26b0a66ff11fe3e38e17df89cf5d29c7d7f807e"),
                             (300, "a679e749a6af300c36e7ff2255d220864eab27b382f9cfdc5aa4d13563ba36ff")):
            ramp = bytes(i % 256 for i in range(size))
            self.assertEqual((leafcheck._keccak256(ramp).hex(), leafcheck.keccak256(ramp).hex()), (digest, digest))

    def test_requests_are_found_however_they_are_written(self):
        for name, (file, text) in FORMS.items():
            with self.subTest(name):
                counts = json.loads(self.run_on({file: text}, "--counts")[1])
                self.assertEqual((counts["registration_requests"], counts["proofs_that_verify"]), ({"validator": 2}, {"mainnet": 2}))

    def test_other_long_strings_are_not_requests(self):
        for text in (json.dumps({"bytecode": "0x6080" + "ab" * 2392}), json.dumps({"modulus": "8f" + "12" * 127}), "0x" + "8f" * 2395,
                     json.dumps({"logs": [{"address": "0x" + VALIDATORS, "data": "0x" + "00" * 150}]})):
            code, out = self.run_on({"x.json": text})
            self.assertEqual(code, 0)
            self.assertIn("registration requests 0", out)

    def test_what_is_wrong_with_them(self):
        for name, files, expected in CASES:
            with self.subTest(name):
                code, out = self.run_on(files, "--json")
                self.assertEqual((sorted(f["kind"] for f in json.loads(out)["findings"]), code), (expected, 1 if expected else 0))

    def test_the_report_names_no_key_and_the_counts_no_file(self):
        files = {"safe-7/a.json": batch(registration(1, "shared", leaf=0), registration(2, "shared", leaf=1), registration(3, threshold=8)),
                 "safe-7/h.json": history(signer("validator 3").key, [(1, 9)])}
        for options in ([], ["--json"], ["--counts"]):
            code, out = self.run_on(files, *options)
            self.assertEqual(code, 1)
            self.assertIsNone(re.search("[0-9a-fA-F]{40}", out), options)
        self.assertNotIn("safe-7", out)
        self.assertEqual(json.loads(out)["registration_requests"], {"validator": 3})

    def test_the_notes_say_what_was_not_checked(self):
        out = self.run_on({"a.json": batch(registration(1), consolidation(4, 9))})[1]
        for text in ("registration requests (EIP-8483): 1 for validators, 1 to consolidate; 1 proof(s) of possession verify: mainnet 1",
                     "that is on the chain, not in these files", "1 consolidation(s) name a target without a registration",
                     "the signer that will use the key has to know it"):
            self.assertIn(text, out)


if __name__ == "__main__":
    unittest.main()
