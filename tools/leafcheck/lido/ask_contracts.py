#!/usr/bin/env python3
"""Asks Lido's contracts on mainnet for their answer to every call of calls.json and compares it with the answer written there.

    python3 ask_contracts.py https://your-ethereum-node

Read only: the node plays the calls through with eth_simulateV1 and forgets them, nothing is sent. Geth and Reth offer that method.
Made up for the simulation: the operators. A stub takes the place of their staking module and answers the adapter's questions. As long
as the DAO has not switched the vault to its new code and named the contract of EIP-8483, the script puts in both: the code that Lido
deployed on 30 December 2026 and the contract printed in the draft of 29 December 2026 (../eip8483.json). Later it takes what is there.
"""

from __future__ import annotations

import json
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from leafcheck import keccak256  # noqa: E402

DATA = json.loads((HERE / "calls.json").read_text(encoding="utf-8"))
DRAFT = json.loads((HERE.parent / "eip8483.json").read_text(encoding="utf-8"))
VAULT, NEW_CODE = DATA["vault"], "0x0FdaA49fa1EE9718B37f0573BA37c90B0b2bEE2f"
CODE_SLOT = "0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc"  # EIP-1967
CONTRACT_SLOT = "0x" + keccak256(b"lido.WithdrawalVaultEIP7685.pqRegistrationRequest").hex()
PAUSE_SLOT = "0x" + keccak256(b"lido.PausableUntil.resumeSinceTimestamp").hex()
SYSTEM = "0xfffffffffffffffffffffffffffffffffffffffe"  # the sender of the call with which the chain closes the contract of EIP-8483
STUB = ("0x365f5f37365f20805480601057"  # h = keccak(question), length = storage[h]; go on if there is one
        "5f5ffd"  # else revert
        "5b5f5b81811015602c57"  # for i = 0; i < length; i += 32
        "8060051c60010183015481526020016012565b505ff3")  # memory[i] = storage[h + 1 + i / 32]; then return the memory


def word(n: int) -> bytes:
    return n.to_bytes(32, "big")


def raw(text: str) -> bytes:
    return bytes.fromhex(text.removeprefix("0x"))


def question(function: str, *numbers: int) -> bytes:
    return keccak256(function.encode())[:4] + b"".join(map(word, numbers))


def module(operator: dict[str, Any]) -> dict[str, Any]:
    """The stub, with the answers for one operator in its storage."""
    number = int(operator["nodeOperatorId"])
    answers = {question("getNodeOperatorOwner(uint256)", number): bytes(12) + raw(operator["owner"]),
               question("getNodeOperatorSummary(uint256)", number): b"".join(map(word, (0, 0, 0, 0, 0, 0, operator["depositedKeys"], 0)))}
    for i, key in enumerate(operator["keys"]):
        answers[question("getSigningKeys(uint256,uint256,uint256)", number, i, 1)] = word(32) + word(48) + raw(key) + bytes(16)
    storage = {}
    for asked, answer in answers.items():
        at = int.from_bytes(keccak256(asked), "big")
        for i, value in enumerate([word(len(answer)), *(answer[j:j + 32] for j in range(0, len(answer), 32))]):
            storage["0x" + word((at + i) % 2**256).hex()] = "0x" + value.hex()
    return {"code": STUB, "stateDiff": storage}


class Node:
    def __init__(self, url: str) -> None:
        self.url = url
        self.block = self.ask("eth_blockNumber")
        named = self.ask("eth_getStorageAt", VAULT, CONTRACT_SLOT, self.block)
        self.voted = int(named, 16) != 0
        self.contract = "0x" + named[-40:] if self.voted else DRAFT["validators"]["address"].lower()

    def ask(self, method: str, *params: Any) -> Any:
        body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode()
        wanted = urllib.request.Request(self.url, body, {"Content-Type": "application/json", "User-Agent": "leafcheck"})
        for wait in (1, 3, None):
            try:
                with urllib.request.urlopen(wanted, timeout=30) as got:
                    answer = json.load(got)
                break
            except (OSError, ValueError) as error:  # the address of the node may hold a password, so it is not printed
                if wait is None:
                    raise SystemExit(f"The node did not answer {method}: {type(error).__name__}") from None
                time.sleep(wait)
        if "result" not in answer:
            raise SystemExit(f"The node refused {method}: {json.dumps(answer.get('error'))[:300]}")
        return answer["result"]

    def play(self, call: dict[str, Any]) -> dict[str, Any]:
        """The result of one call, on the state of mainnet with the made-up operator."""
        operator = DATA["operators"][call["operator"]]
        own = DATA["modules"][operator["module"]]
        state: dict[str, Any] = {own["address"]: module(operator), call["from"]: {"balance": hex(10**18)}}
        before = []
        if not self.voted:
            state[VAULT] = {"stateDiff": {CODE_SLOT: "0x" + (bytes(12) + raw(NEW_CODE)).hex(), CONTRACT_SLOT: "0x" + (bytes(12) + raw(self.contract)).hex()}}
            before = [{"from": operator["owner"], "to": DRAFT["factory"], "data": "0x" + (word(DRAFT[n]["salt"]) + raw(DRAFT[n]["initcode"])).hex()}
                      for n in ("verifier", "validators")]
        if call["to"] == own["adapter"] and call.get("state") != "paused":
            named = question("setRegistrant(uint256,address)", int(operator["nodeOperatorId"]), int(operator["registrant"], 16))
            before.append({"from": operator["owner"], "to": call["to"], "data": "0x" + named.hex()})
        if call.get("state") == "paused":
            state[call["to"]] = {"stateDiff": {PAUSE_SLOT: "0x" + "ff" * 32}}
        if call.get("state") == "ended":
            before.append({"from": SYSTEM, "to": self.contract, "data": "0x01"})
        asked = {"from": call["from"], "to": call["to"], "data": call["data"], "value": hex(int(call["value"]))}
        results = self.ask("eth_simulateV1", {"blockStateCalls": [{"stateOverrides": state, "calls": [*before, asked]}], "validation": False}, self.block)[0]["calls"]
        if any(r["status"] != "0x1" for r in results[:-1]):
            raise SystemExit("The simulation could not be set up: " + json.dumps(results[:-1])[:300])
        return results[-1]

    def differences(self, call: dict[str, Any], got: dict[str, Any]) -> list[str]:
        want = call["answer"]
        returned = (got.get("error") or {}).get("data") or got["returnData"]
        if want["sent"] != (got["status"] == "0x1"):
            return ["it went through" if got["status"] == "0x1" else f"it failed with {returned[:74]}"]
        if not want["sent"]:
            return [] if returned == want["returndata"] else [f"it failed with {returned[:74]}"]
        number, wrong = int(DATA["operators"][call["operator"]]["nodeOperatorId"]), []
        requests = [raw(new["validator"]) + raw(r["pqData"]) + new["sweepThreshold"].to_bytes(2, "big") + raw(r["signature"])
                    for new, r in zip(want["registers"], call["registrations"])]
        name = lambda event: "0x" + keccak256(event.encode()).hex()  # noqa: E731
        expected = {
            "the adapter's events": (call["to"], [name("PQRegistrationRequested(uint256,uint256)"), "0x" + word(number).hex()], [word(int(r["keyIndex"])) for r in call["registrations"]]),
            "the vault's events": (VAULT, [name("PQRegistrationRequestAdded(bytes)")], [word(32) + word(len(r)) + r + bytes(-len(r) % 32) for r in requests]),
            "the contract's records": (self.contract, [], [raw(VAULT) + r[:130] for r in requests])}
        for what, (address, topics, data) in expected.items():
            if [log["data"] for log in got["logs"] if (log["address"].lower(), log["topics"]) == (address.lower(), topics)] != ["0x" + d.hex() for d in data]:
                wrong.append(what)
        return wrong


def main(argv: list[str]) -> int:
    if len(argv) != 1 or not argv[0].startswith(("http://", "https://")):
        print(__doc__)
        return 2
    node, bad = Node(argv[0]), 0
    with ThreadPoolExecutor(4) as pool:
        results = list(pool.map(node.play, DATA["calls"]))
    for call, got in zip(DATA["calls"], results):
        wrong = node.differences(call, got)
        bad += bool(wrong)
        print(f"{'DIFFERENT' if wrong else 'the same':11}{call['name']:50}{int(got['gasUsed'], 16):>10,} gas  {', '.join(wrong)}".rstrip())
    print(f"block {int(node.block, 16):,}, {'as the chain is' if node.voted else 'with the vote put in'}: {len(results) - bad} of {len(results)} answers are the same")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
