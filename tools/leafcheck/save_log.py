#!/usr/bin/env python3
"""save_log: the log of the registration contracts (EIP-8483) from your own node, in one file for leafcheck.

    python3 save_log.py http://127.0.0.1:8545 pq-log.json

Every registration request that the contract takes leaves a record in its log: who sent it, for which validator, and which
key it names. leafcheck compares these records with your files. This script is the only part of leafcheck that opens a
connection, and only to the address you give it, which should be your own execution client. It asks for the chain ID, the
last final block, the two contracts' code, count and log, and nothing that would tell which validators are yours. It needs
no key and sends no transaction.

Clients limit an answer in different ways, and one has a mode that cuts a long one off without a word. So the log is asked for
in small steps, and at the end the number of records is compared with the contract's own count of requests. The file is written
only if nothing is missing.

    --address 0x...  the contracts of a developer network or of a later draft (may be given twice)
    --from BLOCK     the first block; without it, one from before the contracts existed
    --to BLOCK       the last block; without it, the last final one

The log does not say which address may register a validator, nor which validators have started to exit. Your beacon node
does. Put its answer beside the log:

    curl -o validators.json http://127.0.0.1:5052/eth/v1/beacon/states/finalized/validators

One file, Python 3.9 or later, standard library only.

SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import argparse
import http.client
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from collections import Counter
from typing import Any

__version__ = "0.6.0"
# For validators and for builders, as EIP-8483 named them on 29 December 2026. They are provisional: with the audits of the
# contracts they are expected to change once more.
CONTRACTS = ("0x8b60b223eedaaffd3d87794c0233a8cb540a8483", "0xfda7e1f25b9142e1e4e3e2b01cf8be40620b8483")
FIRST = {1: 26_741_352, 560048: 4_316_329, 11155111: 12_441_382}  # mainnet, Hoodi and Sepolia had no such contract at these blocks
STEP, STEP_MAX = 250, 1_000  # blocks to ask for at once: at first, and at most
MANY = 5_000  # records in one answer: a longer one is asked for again in halves, because it may have been cut off
ANSWER_MAX = 64 * 1024 * 1024  # bytes
PAUSE = 2.0  # seconds before the same question is asked again
KEPT = ("address", "topics", "data", "blockNumber", "transactionHash", "logIndex")
COUNT = "0x3"  # the storage slot with the number of requests so far; the fork sets it back when it has worked off the queue
NO_NODE = "this is not the address of a node, which looks like http://127.0.0.1:8545"
LENGTHS = (302, 218)  # of a record for validators and for builders, in characters


class _Straight(urllib.request.HTTPRedirectHandler):
    """The answer has to come from the address that was given, not from one that it names."""

    def redirect_request(self, *_: Any) -> None:
        return None


CONNECT = urllib.request.build_opener(urllib.request.ProxyHandler({}), _Straight())


class Refused(Exception):
    """The node gave an error or no answer."""


class Stopped(Exception):
    """The log cannot be saved."""


def ask(node: str, method: str, *params: Any) -> Any:
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode()
    try:
        request = urllib.request.Request(node, body, {"Content-Type": "application/json", "User-Agent": f"save_log/{__version__}"})
        with CONNECT.open(request, timeout=120) as answer:
            raw = answer.read(ANSWER_MAX + 1)
        status = ""
    except urllib.error.HTTPError as e:  # some nodes explain themselves in the body
        raw, status = e.read(10_000), f"HTTP status {e.code}"
    except (ValueError, http.client.InvalidURL):
        raise Refused(NO_NODE) from None
    except (OSError, http.client.HTTPException) as e:
        raise Refused(str(getattr(e, "reason", "") or e) or "no answer") from None
    if len(raw) > ANSWER_MAX:
        raise Refused(f"an answer of more than {ANSWER_MAX // 1024 ** 2} MB")
    try:
        said = json.loads(raw)
    except ValueError:
        raise Refused(status or "an answer that is not JSON") from None
    if not isinstance(said, dict) or "result" not in said or said.get("error"):
        error = said.get("error") if isinstance(said, dict) else None
        text = str(error.get("message") if isinstance(error, dict) else error or status or "an answer without a result")
        raise Refused("".join(c for c in text if c.isprintable())[:300])
    return said["result"]


def number(value: Any) -> int:
    if not isinstance(value, str) or not re.fullmatch("0x[0-9a-fA-F]{1,64}", value):
        raise Refused("an answer without the number that was asked for")
    return int(value, 16)


def records(node: str, contracts: list[str], first: int, last: int) -> list[dict[str, Any]]:
    """The records of these blocks in their order."""
    found = ask(node, "eth_getLogs", {"address": contracts, "fromBlock": hex(first), "toBlock": hex(last)})
    if not isinstance(found, list) or not all(isinstance(r, dict) for r in found):
        raise Refused("an answer that is not a log")
    for r in found:
        if str(r.get("address")).lower() not in contracts or not first <= number(r.get("blockNumber")) <= last or not isinstance(r.get("data"), str):
            raise Refused("a record that was not asked for")
    return sorted((r for r in found if not r.get("removed")), key=lambda r: (number(r["blockNumber"]), number(r.get("logIndex"))))


def requests_so_far(node: str, contract: str, block: int) -> int | None:
    """How many requests the contract had counted at this block, or None if the node has forgotten."""
    try:
        return number(ask(node, "eth_getStorageAt", contract, COUNT, hex(block)))
    except Refused:
        return None


def save(node: str, out: str, contracts: list[str], first: int | None = None, last: int | None = None) -> None:
    if not node.startswith(("http://", "https://")):
        raise Stopped(NO_NODE)
    if os.path.exists(out):
        with open(out, "rb") as fh:
            if b'"savedBy": "save_log.py' not in fh.read(200):
                raise Stopped(f"{out} exists and is not a log that this script saved. Name another file")
    try:
        chain = number(ask(node, "eth_chainId"))
        final = ask(node, "eth_getBlockByNumber", "finalized", False)
        there = [c for c in contracts if ask(node, "eth_getCode", c, "latest") not in ("0x", "", None)]
        newest = number(final["number"]) if isinstance(final, dict) else None
    except Refused as e:
        raise Stopped(f"the node does not answer: {e}") from None
    if last is None and newest is None:
        raise Stopped("the node knows no final block yet. Let it finish syncing, or name the last block with --to")
    if not there:
        raise Stopped(f"no contract at {' or '.join(contracts)} on this network (chain ID {chain}). The addresses change with the draft: "
                      "look them up in EIP-8483, or for a developer network in its own documentation, and give them with --address")
    for c in contracts:
        if c not in there:
            say(f"no contract at {c}: only the other one is read")
    end = newest if last is None else last
    assert end is not None
    if newest is None or end > newest:
        say(f"block {end:,} is not final yet: what is saved here may still change")
    start = FIRST.get(chain, 0) if first is None else first
    if start > end:
        raise Stopped(f"block {start:,} comes after block {end:,}")
    counted = {c: requests_so_far(node, c, end) for c in there}  # first, because a node soon forgets the state of a block
    part = out + ".part"
    try:
        with open(part, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(f'{{"savedBy": "save_log.py {__version__}", "chainId": {chain}, "fromBlock": {start}, "toBlock": {end}, "logs": [\n')
            saved, unknown = _write(node, there, start, end, fh)
            fh.write("\n]}\n")
        for c in there:
            n = counted[c]
            if n is not None and n > saved[c] and first is None:
                raise Stopped(f"{c} has counted {n:,} requests, and the node gave {saved[c]:,} records of them. Nothing was saved. Ask again, or "
                              f"another node; if the contract is older than block {start:,}, name an earlier one with --from")
        os.replace(part, out)
    finally:
        if os.path.exists(part):
            os.remove(part)
    say(f"saved {out}: {sum(saved.values()):,} record(s), blocks {start:,} to {end:,}, chain ID {chain}")
    for c in there:
        n = counted[c]
        if n is None:
            say(f"{c}: the node could not say how many requests it has counted, so whether records are missing was not checked")
        elif n > saved[c]:
            say(f"{c} has counted {n:,} requests in all: {n - saved[c]:,} of them are not in these blocks")
        elif n < saved[c]:
            say(f"{c} has begun its count anew, so whether records are missing was not checked")
    if unknown:
        say(f"{unknown:,} record(s) have a form that this version does not know. Look for a newer leafcheck")


def _write(node: str, contracts: list[str], first: int, last: int, fh: Any) -> tuple[Counter[str], int]:
    saved: Counter[str] = Counter()
    at, step, tries, unknown, told = first, STEP, 0, 0, time.monotonic()
    while at <= last:
        end = min(at + step - 1, last)
        try:
            found = records(node, contracts, at, end)
            if len(found) >= MANY and end > at:
                raise Refused("a long answer")
        except Refused as e:
            if end > at:
                step = (end - at + 1) // 2
                continue
            tries += 1
            if tries == 3:
                raise Stopped(f"the node does not give the log of block {at:,}: {e}") from None
            time.sleep(PAUSE)
            continue
        for r in found:
            fh.write((",\n" if saved else "") + json.dumps({k: r[k] for k in KEPT if k in r}, separators=(",", ":")))
            saved[r["address"].lower()] += 1
            unknown += r.get("topics") != [] or len(r["data"]) not in LENGTHS
        at, tries, step = end + 1, 0, min(2 * step, STEP_MAX) if len(found) < MANY // 4 else step
        if time.monotonic() - told > 5:
            say(f"block {end:,} of {last:,}: {sum(saved.values()):,} record(s)")
            told = time.monotonic()
    return saved, unknown


def say(text: str) -> None:
    print(text, file=sys.stderr, flush=True)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="save_log", description="Save the log of the registration contracts (EIP-8483) from your own node, for leafcheck.",
                                 epilog="Opens one connection, to the node you name. Needs no key and sends no transaction.")
    ap.add_argument("node", help="your execution client, such as http://127.0.0.1:8545")
    ap.add_argument("out", help="the file to write, such as pq-log.json")
    ap.add_argument("--address", action="append", metavar="0x...", help="a contract of a developer network or of a later draft (may be given twice)")
    ap.add_argument("--from", dest="first", type=int, metavar="BLOCK", help="the first block")
    ap.add_argument("--to", dest="last", type=int, metavar="BLOCK", help="the last block")
    ap.add_argument("--version", action="version", version=__version__)
    args = ap.parse_args(argv)
    contracts = [a.lower() for a in args.address or CONTRACTS]
    if wrong := [a for a in contracts if not re.fullmatch("0x[0-9a-f]{40}", a)]:
        ap.error(f"not an address: {', '.join(wrong)}")
    if min(args.first or 0, args.last or 0) < 0:
        ap.error("a block number is not negative")
    try:
        save(args.node, args.out, contracts, args.first, args.last)
    except (Stopped, OSError) as e:
        say(f"save_log: {e}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
