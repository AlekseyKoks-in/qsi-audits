# Test calls for Lido's registration adapters

For everybody who builds an interface, a script or a signer for the operators of CSM and CMv2: calls to the adapters of
[LIP-46](https://github.com/lidofinance/lido-improvement-proposals/pull/161), right ones and wrong ones, with the answer that Lido's contracts give to
each. The files are plain JSON. You need neither Python nor `leafcheck` to use them. MIT, like the rest of this folder.

**Every key, address and operator number in here is made up. Never use them for anything but tests.**

| File | What is in it |
|---|---|
| `calls.json` | 31 calls: the fields, the calldata and the answer |
| `files.json` | 9 files as `ethstaker-deposit-cli` writes them, each with the call that should come out and the entries that should stay out |
| `keys/operator-*.keys-api.json` | the keys of the three operators in the form of Lido's Keys API. The list is not sorted: the number of a key is its `index`, not its place in the list |
| `keys/operator-*.getSigningKeys.txt` | the same keys as the staking module returns them for `getSigningKeys(operator, 0, count)` |
| `ask_contracts.py` | asks Lido's contracts on mainnet for all answers again, through a node of your choice |

## How to use them

1. **From the file to the call.** Give your code the `file` of a case and the operator's key list. It should build `call`, byte for byte, and tell the user
   about every entry in `left_out`. Where `call` is `null` it should build none.
2. **Before sending.** Give your checks a call from `calls.json`. They should report everything in `wrong` (the contracts will refuse it) and in `ignored`
   (the contracts take it, but the consensus layer registers nothing). The contracts name only the first registration that fails, your interface can name all.
3. **After a call has failed.** Give your error handling `answer.returndata`. It should find the key that failed: the bytes in `RequestAdditionFailed` begin
   with its BLS key.

`position` and `entry` count from 0 and mean the place in the call or in the file, not the number of a key. `made_for` says what a proof was made for. Two calls
need another state of the chain than the rest: `state` is `paused` when Lido has paused the adapter and `ended` when the contract of EIP-8483 takes no more
requests. `abi` has the function, the errors and the event in the notation that viem and Foundry read.

## The calls

| Call | Answer | What it is |
|---|---|---|
| one validator | goes through | One key, one registration. |
| three validators | goes through | Three keys. Their numbers rise, with gaps between them. |
| a proof at leaf 3 | goes through | The proof was made at leaf 3 of the new key. The contract takes a proof at any leaf. The signer must know that this leaf is used. It must never sign another message with it. |
| sent by the registrant | goes through | The address that the owner named with setRegistrant sends the call. |
| another key for the same validator | goes through | Key 0 is registered once more, with another new key. Sent after the first case it replaces that registration. The consensus layer keeps the last one it accepts, so an interface should ask before it sends this. |
| 0x02 module | goes through | Two keys of the CSM 0x02 module. The adapter puts in 2048 ETH. |
| curated module | goes through | One key of CMv2. The adapter puts in 8192 ETH. |
| another threshold in the file | goes through | The key tool's file says 2048 ETH for a CSM key. The call has no field for it, and the adapter puts in 32 ETH. The proof does not cover the threshold. Tell the operator which value will be registered. |
| no registrations | `EmptyPQRegistrations` | An empty list. |
| numbers that fall | `InvalidKeyIndicesSortOrder` | Two right registrations, key 2 before key 0. Sort by keyIndex before encoding. |
| one number twice | `InvalidKeyIndicesSortOrder` | Key 2 stands in the call twice. |
| a key without a deposit | `KeyNotDeposited(900001, 6)` | Key 6 is in the operator's list, but only keys 0 to 5 are deposited. |
| a number past the end of the list | `KeyNotDeposited(900001, 8)` | The operator has keys 0 to 7. The call names key 8. |
| sent by somebody else | `SenderIsNotEligible` | Neither the operator's owner address nor its registrant sends the call. |
| the adapter of another module | `NodeOperatorDoesNotExist` | An operator of CSM sends the call to the adapter of CMv2. Every module numbers its operators itself. If CMv2 has an operator with this number, the answer is SenderIsNotEligible() instead. |
| ether sent with the call | fails without error data | The call carries 1 wei. The function takes no ether, and there has been no fee since the draft of 26 December. |
| while the adapter is paused | `ResumedExpected` | The first call again, while Lido has paused the adapter. LIP-46 plans such a pause before the fork. Ask isPaused() of the adapter before sending. |
| two numbers exchanged | `RequestAdditionFailed` for position 0 | Two right registrations, each with the number of the other. |
| counted from one | `RequestAdditionFailed` for position 0 | Three right registrations, numbered 1, 2, 3 instead of 0, 1, 2. keyIndex starts at 0. |
| a proof for another network | `RequestAdditionFailed` | The proof was made for Hoodi, the call is on mainnet. |
| a proof for an earlier version of the contract | `RequestAdditionFailed` | The message that the proof signs changed on 26 December 2026. |
| a proof for the builders' contract | `RequestAdditionFailed` | The key tool made the registration of a builder, not of a validator. |
| a damaged proof | `RequestAdditionFailed` | One byte of the proof is wrong. |
| one wrong among three | `RequestAdditionFailed` for position 1 | The second of three registrations was made for Hoodi. Nothing is sent, the two right registrations neither. The error returns the first request that failed and gives no reason. |
| only the new key in pqData | `InvalidPQDataLength` | pqData holds the leanXMSS key (40 bytes) and no VRF root. |
| the threshold in pqData | `InvalidPQDataLength` | pqData was cut from the key tool's calldata with the two bytes of the sweep threshold behind it. |
| a proof cut short | `InvalidPQSignatureLength` | The last byte of the proof is missing. |
| after registration has ended | `RequestAdditionFailed` | The first call again, after the contract of EIP-8483 was closed for new requests. The registration is right. The error is the same as for a wrong proof. A closed contract has 2^256 - 1 in its storage slot 0: tell the operator that registration is over. |
| one new key for two validators | goes through, but registers nothing for position 1 | Keys 0 and 2 get the same leanXMSS key. Both proofs are right. |
| a validator that is exiting | goes through, but registers nothing for position 0 | The validator of key 4 has started to exit (beacon node: active_exiting). Neither the adapter nor the contract sees this. Ask a beacon node before sending. The same goes for a validator that the beacon chain does not know yet. |
| a VRF root of zero | goes through | The last 40 bytes of pqData are zero. Contracts and consensus layer take it, because the proof does not cover the VRF root. LIP-46 says so under "Unchecked VRF data". Compare it with the key tool's file. |

## The files of the key tool

| File | What it is | What stays out of the call |
|---|---|---|
| in any order | Three entries, not in the order of the list. | nothing |
| one entry for another network | The second entry was made for Hoodi. Its chain_id says so. | 1: It was made for chain 560048, not for this one. |
| one proof that does not verify | One byte of the second proof is wrong. | 1: Its proof does not verify. |
| an entry made before 26 December | The second entry was made for the contract before 26 December 2026. Only its proof shows that. | 1: Its proof does not verify for today's contract. |
| somebody else's validator | The BLS key of the second entry is not in the operator's list. | 1: Its BLS key is not one of this operator's keys. |
| a key without a deposit | Key 6 has no deposit yet. | 1: Key 6 has no deposit yet. It can be registered once the beacon chain has the validator. |
| another threshold | The file asks for 2048 ETH. The module's adapter registers 32 ETH. | Tell the operator that 32 ETH will be registered. |
| a consolidation and a builder | The key tool writes these into the same kind of file. | 1: A consolidation. In Lido only the curated module's committee sends them, through its own adapter.<br>2: The registration of a builder. It goes to another contract. |
| two new keys for one validator | Two entries for key 0 with different leanXMSS keys, for example from two runs of the key tool. | 0: Key 0 has two entries. Only the operator can say which key the signer holds.<br>1: Key 0 has two entries. Only the operator can say which key the signer holds. |

## How many registrations fit into one call

| Measured on 30 December 2026 | gas for one more registration | a call with 20 | the most in one call |
|---|---:|---:|---|
| mainnet today | 231,000 | 4.6 million | 51 |
| under the gas rules of the Glamsterdam upgrade | 671,000 | 13.4 million | 23 with a gas limit of 16,777,216, 51 with a higher one |

One registration takes 2,560 bytes of calldata, and Geth and Reth pass on transactions of up to 128 KB: that is the 51. New storage gets more expensive with
Glamsterdam ([EIP-8037](https://eips.ethereum.org/EIPS/eip-8037)), which mainnet gets on 26 January 2027. Hoodi has these rules already, so the second line
comes from a simulation there, with the code of Lido's mainnet contracts put in. **Calls with up to 20 registrations stay below all these limits, before and
after the upgrade.**

A call needs a gas limit 3 to 5 % above the gas it uses, because every contract on the way keeps a part back. Take the limit from `eth_estimateGas`. With too
little gas the call fails without any error data or with `RequestAdditionFailed`, the same error as for a wrong proof.

## Where the answers come from

We did not guess them. On 30 December 2026 `ask_contracts.py` played every call through on the state of mainnet with `eth_simulateV1`, at two public nodes.
Nothing was sent. The adapters, the gateway, the locator, the new code of the vault and the module of CMv2 in "the adapter of another module" were Lido's own
contracts. Made up for the simulation were the operators, the result of the DAO's vote (the vault runs its new code and knows the contract of EIP-8483) and
that contract itself, with the bytecode printed in the draft of 29 December 2026. All answers were the same as in `calls.json`, byte for byte.

What stands in `ignored` no contract says. It follows from the
[consensus specification](https://github.com/ethereum/consensus-specs/blob/master/specs/heze/beacon-chain.md), `process_validator_pq_registration_request`.

The proofs do not name the address of the EIP-8483 contract. When only that address changes, all files here stay right.

## What a call does not show

Your interface has to read this from the chain: the operator's owner and its registrant (`getNodeOperatorOwner` of the module, `getRegistrant` of the adapter),
whether the adapter is paused (`isPaused`), whether registration has ended (storage slot 0 of the EIP-8483 contract is then 2^256 - 1), whether a validator is
active and has not started to exit (a beacon node), and which leanXMSS keys are registered already (the log of the EIP-8483 contract).

`python3 -m unittest test_lido` in the folder above checks these files without a network: the encoding, the requests against the draft's bytecode, the way
from the file to the call, and what `leafcheck` reports for each call.
