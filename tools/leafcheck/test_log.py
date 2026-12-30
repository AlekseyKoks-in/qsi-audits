"""python3 -m unittest test_log

What the chain says of a validator's registration. The draft's contracts are on no public network yet, so they run here in the
small EVM of test_requests.py, and a node made for the tests hands out what they log. It can refuse a long answer, cut one off
without a word, or forget the state of a block, as real clients do.
"""

from __future__ import annotations

import ast
import contextlib
import http.server
import io
import json
import os
import re
import tempfile
import threading
import unittest
from pathlib import Path

import leafcheck
import save_log
from leafcheck import BUILDERS, MOVED, VALIDATORS
from test_leafcheck import bls, erc8519
from test_requests import DRAFT, HOODI, KEYS, VALID, World, batch, builder, consolidation, history, owner, registration, signer, to_lido

ME, STRANGER = 0xA11CE, 0xB0B
FAR = 2**64 - 1
FIRST = save_log.FIRST[1]
BLS_TWO = {**bls(2), "pubkey": owner(2).hex()}  # the keystore of validator 2


class Chain:
    """Mainnet with the draft's contracts, and a block for each call."""

    def __init__(self, *calls, chain=1, start=FIRST + 10, deployed=("verifier", "validators", "builders")):
        self.world, self.number, self.block, self.logs = World(chain), chain, start, []
        for name in deployed:
            self.world.create2(int(DRAFT["factory"], 16), DRAFT[name]["salt"], bytes.fromhex(DRAFT[name]["initcode"]))
        for call in calls:
            self.take(*call)

    def take(self, raw, sender=ME, contract=VALIDATORS, same_block=False):
        self.block += not same_block
        self.world.call(int(contract, 16), raw, sender)
        self.logs.append({"address": "0x" + contract, "blockHash": "0x" + "ab" * 32, "blockNumber": hex(self.block), "data": "0x" + self.world.logs[-1].hex(),
                          "logIndex": hex(len(self.logs)), "removed": False, "topics": [], "transactionHash": f"0x{len(self.logs):064x}", "transactionIndex": "0x0"})

    def saved(self, first=FIRST, last=None):
        """The log as save_log.py writes it."""
        return json.dumps({"savedBy": "save_log.py", "chainId": self.number, "fromBlock": first, "toBlock": last or self.block + 5, "logs": self.logs})


class Node:
    """An execution client for the tests, on a free port of this computer."""

    def __init__(self, chain, most=10**9, words="query returns too many results", silent=False, forgets=False, breaks=()):
        self.chain, self.most, self.words, self.silent, self.forgets, self.breaks = chain, most, words, silent, forgets, breaks
        self.asked, self.paths = [], []
        node = self

        class Handler(http.server.BaseHTTPRequestHandler):
            def do_POST(self):
                node.paths.append(self.path)
                said = node.answer(json.loads(self.rfile.read(int(self.headers["Content-Length"]))))
                self.send_response(200)
                self.end_headers()
                self.wfile.write(json.dumps({"jsonrpc": "2.0", "id": 1, **said}).encode())

            def log_message(self, *_):
                pass

        self.server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.url = f"http://127.0.0.1:{self.server.server_port}/v3/a-secret-key"

    def answer(self, call):
        method, params = call["method"], call["params"]
        self.asked.append((method, params))
        if method == "eth_getLogs":
            first, last = (int(params[0][k], 16) for k in ("fromBlock", "toBlock"))
            if any(first <= b <= last for b in self.breaks):
                return {"error": {"code": -32000, "message": "header not found"}}
            found = [r for r in self.chain.logs if r["address"] in params[0]["address"] and first <= int(r["blockNumber"], 16) <= last]
            if len(found) > self.most and not self.silent:
                return {"error": {"code": -32005, "message": self.words}}
            return {"result": found[:self.most]}
        if method == "eth_getStorageAt" and self.forgets:
            return {"error": {"code": -32000, "message": "missing trie node"}}
        store = self.chain.world.storage
        return {"result": {
            "eth_chainId": lambda: hex(self.chain.number),
            "eth_getBlockByNumber": lambda: {"number": hex(self.chain.block + 5)},
            "eth_getCode": lambda: "0x" + self.chain.world.code.get(int(params[0], 16), b"").hex(),
            "eth_getStorageAt": lambda: f"0x{store.get(int(params[0], 16), {}).get(int(params[1], 16), 0):064x}",
        }[method]()}

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.server.shutdown()
        self.server.server_close()


class Folder(unittest.TestCase):
    def setUp(self):
        held = tempfile.TemporaryDirectory()
        self.addCleanup(held.cleanup)
        self.top = Path(held.name)

    def put(self, **files):
        for name, body in files.items():
            (self.top / name.replace("__", ".")).write_text(body, encoding="utf-8")

    def check(self, *options):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = leafcheck.main([*options, str(self.top)])
        return code, out.getvalue()

    def kinds(self):
        return [f["kind"] for f in json.loads(self.check("--json")[1])["findings"]]


class LogTest(Folder):
    """leafcheck on a saved log beside the owner's files."""

    def test_what_the_log_says_about_each_validator(self):
        one, two, foreign = registration(1), registration(2), registration(1, "somebody")
        shared = registration(2, "validator 1", leaf=1)
        for name, files, calls, expected in (
                ("registered", {"a__json": batch(one, two)}, [(one,), (two,)], []),
                ("one is missing", {"a__json": batch(one, two)}, [(one,)], ["missing"]),
                ("a key of somebody else, sent last", {"a__json": batch(one)}, [(one,), (foreign,)], ["other_key"]),
                ("and corrected", {"a__json": batch(one)}, [(foreign,), (one,)], []),
                ("a copy from a stranger", {"a__json": batch(one)}, [(one,), (one, STRANGER)], []),
                ("from the wrong wallet", {"a__json": batch(one), "v__json": state((1, ME, FAR))}, [(one, STRANGER)], ["not_taken"]),
                ("at the address of 26 December", {"a__json": batch(one, two)}, [(one,), (two,)], ["not_taken"]),
                ("a key that another validator has", {"a__json": batch(one), "b__json": batch(shared)}, [(one,), (shared,)], ["shared", "not_taken"]),
                ("another sweep threshold", {"a__json": batch(registration(1, threshold=2048))}, [(registration(1, threshold=32),)], ["differs"]),
                ("a consolidation after its target", {"a__json": batch(VALID, consolidation(2, 1))}, [(VALID,), (consolidation(2, 1),)], ["values"]),
                ("a consolidation before its target", {"a__json": batch(registration(1, threshold=64), consolidation(2, 1))},
                 [(consolidation(2, 1),), (registration(1, threshold=64),)], ["not_taken"]),
                ("a builder", {"a__json": batch(builder(3), contract=BUILDERS)}, [(builder(3), ME, BUILDERS)], []),
                ("the keystore alone", {"k__json": keystore("validator 1")}, [(one,)], []),
                ("a keystore of another run of the tool", {"a__json": batch(one), "k__json": keystore("a second run")}, [(one,)], ["other_key"]),
                ("a call to an adapter of Lido", {"a__json": to_lido((1, one), (2, two)), "keys__json": KEYS}, [(one,), (two,)], ["missing"]),  # keys 0 and 3
                ("a validator that leaves", {"a__json": batch(one, two), "v__json": state((1, ME, FAR), (2, ME, 419000))}, [(one,)], ["ignored"]),
                ("and has no request", {"a__json": batch(one), "k__json": json.dumps(BLS_TWO), "v__json": state((1, ME, FAR), (2, ME, 419000))}, [(one,)], []),
                ("a validator without a request", {"a__json": batch(one), "k__json": json.dumps(BLS_TWO)}, [(one,)], ["missing"])):
            with self.subTest(name), tempfile.TemporaryDirectory() as top:
                self.top, chain = Path(top), Chain(*calls)
                if name == "at the address of 26 December":
                    chain.logs[0]["address"] = "0x" + min(MOVED)
                self.put(**files, log__json=chain.saved())
                self.assertEqual(self.kinds(), expected)

    def test_before_anything_is_sent(self):
        """The state of the validators alone says which requests would be ignored."""
        self.put(a__json=batch(registration(1), registration(2), registration(3)), v__json=state((1, ME, 419000), (2, None, FAR), (3, ME, FAR)))
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn("MEDIUM: The chain would drop a request without an error (2)", out)
        self.assertIn("a.json, request 1: its validator has started to exit", out)
        self.assertIn("a.json, request 2: its validator has 0x00 withdrawal credentials", out)
        self.assertIn("the chain itself are not in this report", out)

    def test_the_report(self):
        chain = Chain((registration(1),), (registration(1, "somebody"),), (registration(3),))
        self.put(a__json=batch(registration(1), registration(2), registration(3)), log__json=chain.saved())
        code, out = self.check()
        self.assertEqual(code, 1)
        for text in ("records in the registration log 3", "HIGH: The last registration of a validator names a key that no signer's file here holds (1)",
                     f"a.json, request 1: the last record, of block {FIRST + 12:,} and sent by 0x{ME:040x}, names a key that none of these files holds; "
                     f"it replaced the one of block {FIRST + 11:,}, which agrees with them",
                     "MEDIUM: The contract's log has no registration of a validator (1)", f"(blocks {FIRST:,} to {chain.block + 5:,}): a.json, request 2",
                     "1 of 3 validator(s) and builder(s) are registered as these files say", f"0x{ME:040x} for 1",
                     "What the consensus layer made of it is in the beacon state", "what the chain has taken since the log was saved are not in this report"):
            self.assertIn(text, out)
        self.assertNotIn("that is on the chain, not in these files", out)
        for options in ([], ["--json"], ["--counts"]):
            self.assertIsNone(re.search("[0-9a-fA-F]{41}", self.check(*options)[1]), options)  # addresses, but no key
        counts = json.loads(self.check("--counts")[1])
        self.assertEqual([counts[k] for k in ("records_in_registration_logs", "validators_looked_up_in_the_log", "validators_registered_as_these_files_say")],
                         [3, 3, 1])
        self.assertEqual(counts["findings"], {leafcheck.KINDS[kind][1]: 1 for kind in ("other_key", "missing")})

    def test_a_log_as_powershell_saves_it(self):
        chain = Chain((registration(1),))
        self.put(a__json=batch(registration(1), registration(2)))
        (self.top / "log.json").write_text(json.dumps(chain.logs), encoding="utf-16")
        self.assertEqual(self.kinds(), ["missing"])

    def test_a_log_far_into_a_file(self):
        """An answer about many validators can come before the first record, and a log may be larger than what is read at once."""
        chain = Chain((registration(1),), (registration(1, "somebody"),))
        self.put(a__json=batch(registration(1)), log__json=json.dumps({"notes": "-" * 3_000_000, "result": chain.logs}))
        self.assertEqual(self.kinds(), ["other_key"])
        with limits(LOG_ONLY=100_000):
            self.put(log__json=json.dumps({"result": chain.logs, "notes": ["-" * 1000] * 300}))
            self.assertEqual(self.kinds(), ["other_key"])

    def test_leafcheck_itself_opens_no_connection(self):
        names = {(n.module or "") if isinstance(n, ast.ImportFrom) else a.name for n in ast.walk(ast.parse(Path(leafcheck.__file__).read_text(encoding="utf-8")))
                 if isinstance(n, (ast.Import, ast.ImportFrom)) for a in n.names}
        self.assertFalse({n.split(".")[0] for n in names} & {"asyncio", "ftplib", "http", "requests", "smtplib", "socket", "ssl", "subprocess", "urllib"}, names)


class SaveTest(Folder):
    """save_log.py against nodes that limit their answers in different ways."""

    def save(self, node, *options, out="pq-log.json"):
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            code = save_log.main([node if isinstance(node, str) else node.url, str(self.top / out), *options])
        self.assertEqual([p.name for p in self.top.iterdir() if p.name.endswith(".part")], [])
        self.assertNotIn("a-secret-key", err.getvalue())
        return code, err.getvalue()

    def busy(self):
        """Ten validators, most of them in one block, and a builder. The signer needs time for each, so they share it."""
        if not hasattr(SaveTest, "chain"):
            SaveTest.chain = Chain(*((registration(n), ME, VALIDATORS, 3 < n < 9) for n in range(1, 11)), (builder(11), ME, BUILDERS))
        return self.chain

    def everything(self):
        return batch(*(registration(n) for n in range(1, 11)))

    def test_the_saved_log_is_the_contracts_log(self):
        chain = self.busy()
        for name, more in {"no limit": {}, "an error for a long answer": {"most": 6}, "a limit in other words": {"most": 6, "words": "limit exceeded"},
                           "forgets the state": {"forgets": True}}.items():
            with self.subTest(name), Node(chain, **more) as node:
                code, said = self.save(node)
                self.assertEqual((code, "11 record(s)" in said, "was not checked" in said), (0, True, bool(more.get("forgets"))), said)
                saved = json.loads((self.top / "pq-log.json").read_text(encoding="utf-8"))
                self.assertEqual([(r["data"], r["blockNumber"]) for r in saved["logs"]], [(r["data"], r["blockNumber"]) for r in chain.logs])
                self.assertEqual((saved["chainId"], saved["fromBlock"], saved["toBlock"]), (1, FIRST, chain.block + 5))
                self.assertNotIn("a-secret-key", json.dumps(saved))
        self.put(a__json=self.everything())
        self.assertEqual(self.kinds(), [])
        self.assertIn("10 of 10 validator(s) and builder(s) are registered as these files say", self.check()[1])

    def test_a_node_that_cuts_an_answer_off_without_a_word(self):
        """With a limit that is known the script asks for less. With one that is not, the contract's own count shows what is missing."""
        with Node(self.busy(), most=7, silent=True) as node:
            with limits(save_log, MANY=7):
                self.assertEqual(self.save(node)[0], 0)
            self.assertEqual(len(json.loads((self.top / "pq-log.json").read_text(encoding="utf-8"))["logs"]), 11)
            (self.top / "pq-log.json").unlink()
            code, said = self.save(node)
            self.assertEqual((code, list(self.top.iterdir())), (1, []))
            self.assertIn("has counted 10 requests, and the node gave 7 records of them. Nothing was saved.", said)

    def test_a_block_that_the_node_cannot_give(self):
        with limits(save_log, PAUSE=0), Node(self.busy(), breaks=[FIRST + 12]) as node:
            code, said = self.save(node)
        self.assertEqual((code, list(self.top.iterdir())), (1, []))
        self.assertIn(f"the node does not give the log of block {FIRST + 12:,}: header not found", said)

    def test_nothing_but_the_log_is_asked_for(self):
        with Node(self.busy()) as node:
            self.save(node)
        self.assertEqual({m for m, _ in node.asked}, {"eth_chainId", "eth_getBlockByNumber", "eth_getCode", "eth_getStorageAt", "eth_getLogs"})
        self.assertEqual(set(node.paths), {"/v3/a-secret-key"})
        self.assertFalse(any(owner(n).hex() in json.dumps(node.asked) for n in range(1, 12)))

    def test_only_some_blocks(self):
        with Node(self.busy()) as node:
            code, said = self.save(node, "--from", str(FIRST + 14), "--to", str(FIRST + 15))
            self.assertEqual(code, 0)
            self.assertRegex(said, "has counted 10 requests in all: [1-9] of them are not in these blocks")
            self.assertIn("is not final yet", self.save(node, "--to", str(SaveTest.chain.block + 9))[1])
            self.assertEqual(self.save(node, "--from", "9", "--to", "8")[0], 1)

    def test_a_network_without_the_contracts(self):
        with Node(Chain(deployed=())) as node:
            code, said = self.save(node)
            self.assertEqual((code, list(self.top.iterdir())), (1, []))
            self.assertIn("no contract at 0x8b60b223eedaaffd3d87794c0233a8cb540a8483 or 0xfda7e1f25b9142e1e4e3e2b01cf8be40620b8483 on this network (chain ID 1)", said)
        with Node(Chain((registration(1, chain=HOODI),), chain=HOODI, start=save_log.FIRST[HOODI], deployed=("verifier", "validators"))) as node:
            code, said = self.save(node)
            self.assertEqual(code, 0, said)
            self.assertIn("no contract at 0xfda7e1f25b9142e1e4e3e2b01cf8be40620b8483: only the other one is read", said)
            self.assertEqual(self.save(node, "--address", "0x" + VALIDATORS.upper())[0], 0)

    def test_only_its_own_file_is_replaced(self):
        with Node(self.busy()) as node:
            self.put(keys__json='{"my": "notes"}')
            code, said = self.save(node, out="keys.json")
            self.assertEqual((code, (self.top / "keys.json").read_text(encoding="utf-8")), (1, '{"my": "notes"}'))
            self.assertIn("exists and is not a log that this script saved", said)
            self.assertEqual([self.save(node)[0] for _ in range(2)], [0, 0])

    def test_addresses_that_are_no_node(self):
        for url in ("127.0.0.1:8545/a-secret-key", "http://me:a-secret-key@127.0.0.1", "http://127.0.0.1:1/a-secret-key", "file:///etc/a-secret-key"):
            with self.subTest(url):
                code, said = self.save(url)
                self.assertEqual((code, list(self.top.iterdir())), (1, []))
                self.assertRegex(said, "looks like http://127.0.0.1:8545|the node does not answer: ")

    def test_a_node_that_answers_with_something_else(self):
        for name, method, said in (("a page", "eth_chainId", "<html>"), ("another record", "eth_getLogs", [{"address": "0x" + "1" * 40, "data": "0x", "blockNumber": "0x1"}]),
                                   ("no log", "eth_getLogs", {"a": 1}), ("no number", "eth_chainId", "0x" + "f" * 65), ("nothing final", "eth_getBlockByNumber", None)):
            with self.subTest(name), limits(save_log, PAUSE=0), Node(self.busy()) as node:
                real = node.answer
                node.answer = lambda call, real=real, method=method, said=said: {"result": said} if call["method"] == method else real(call)
                self.assertEqual((self.save(node)[0], list(self.top.iterdir())), (1, []))


@contextlib.contextmanager
def limits(module=leafcheck, **values):
    before = {name: getattr(module, name) for name in values}
    vars(module).update(values)
    try:
        yield
    finally:
        vars(module).update(before)


def state(*validators):
    """A beacon node's answer: validator, its withdrawal address (None with 0x00 credentials), its exit epoch."""
    return json.dumps({"data": [{"index": str(n), "validator": {
        "pubkey": "0x" + owner(n).hex(), "withdrawal_credentials": "0x00" + "5" * 62 if to is None else f"0x01{'0' * 22}{to:040x}",
        "exit_epoch": str(leaves)}} for n, to, leaves in validators]})


def keystore(name):
    return json.dumps({**erc8519(1), "pubkey": "0x" + signer(name).key.hex()})


if __name__ == "__main__":
    unittest.main()
