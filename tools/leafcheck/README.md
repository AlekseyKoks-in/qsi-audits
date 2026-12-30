# leafcheck

Is the slashing-protection history in your backup older than the one your validator signs with? Do the copies and
histories of one key contradict each other? Will the request that registers its post-quantum key be accepted, and is the
key on the chain the one your signer holds? `leafcheck` compares the files you point it at and tells you.

It is one Python file with no dependencies. It only reads, asks for no password, decrypts nothing and opens no network
connection, so you can read it before you run it, on an isolated machine if you like. A second file, `save_log.py`, fetches
the contract's log from your own node, on whatever machine can reach it.

## Why

**Today.** A validator client avoids slashing by its own record of what each key has signed. Any copy of that record is
out of date after the next attestation, 6.4 minutes later. A signer restored from an old copy has forgotten the rest and
may sign a second message for the same slot or epoch. `leafcheck` says which copy is behind, and by how much.

**After the change of keys.** Ethereum's post-quantum drafts replace each validator's BLS key with a leanXMSS key. A BLS
key can be copied and restored without harm to the key; running two copies risks slashing. A leanXMSS key signs once at
each leaf of a tree, and two different messages signed at one leaf may let anyone forge the key's signatures. An old
backup, a second copy or a run on a test network becomes a danger to the key itself. RFC 10033 describes this for every
hash-based key with state.

**At the change.** The key is registered by a call from the validator's withdrawal address (EIP-8483). The contract
checks the length and the proof of possession. A key that another validator already has, a sweep threshold with its bytes
swapped or a wrong consolidation target passes, and the consensus layer drops or changes the request without an error.
The proof is also the new key's first signature: it uses up a leaf that the signer has to know about. The draft leaves
all of this to tooling. `leafcheck` reads what [ethstaker-deposit-cli](https://github.com/ethstaker/ethstaker-deposit-cli)
writes for a registration, or the transactions you build yourself, before you send them.

**In Lido's staking modules** the withdrawal address is Lido's, so the operator does not call that contract. LIP-46, a
proposal still in work, gives each module an adapter that takes many registrations in one call and names each validator by
the number of its key. One wrong number or proof stops every registration in the call. `leafcheck` checks such a call
against the list of the operator's keys and says which of them have no request yet. If you build such calls yourself,
[`lido/`](lido/) has test calls for you, with the answer that Lido's contracts give to each.

**After sending.** A transaction that succeeds does not show that a request counts. The last request from the withdrawal
address wins, so a second run of the key tool, a colleague or a relay contract that lets anybody in can replace the right key.
A request from another address, or for a key that another validator already has, is ignored without a word. The beacon chain
holds the result, but no endpoint returns it yet. The contract's log is public and has every request in order: `leafcheck`
replays it by the rules of the consensus layer and says for each of your validators which key was registered last, and whether
it is the one your signer holds.

## Run it

```
python3 leafcheck.py /path/to/validators /path/to/backup /path/to/exports
```

Put everything that belongs to the same keys on the command line: it can only compare what it sees. The full report is
for you. It names files, slots, epochs and the first digits of the keys concerned; a block slot leads to the validator
that proposed there, and some clients put a public key into a file name. Its last section, "Not read", names what was
there and was not compared: look at it before you trust an empty report.

```
python3 leafcheck.py --counts /path/to/validators /path/to/backup
```

prints only numbers and the version of `leafcheck`: no file, key or host name. Share that one if someone asks. `--json`
prints the full report for a script.

Exit code: 0 nothing found, 1 something found, 2 not run. Tested on Python 3.13; the code uses nothing newer than
Python 3.9.

**With Web3Signer**, point it at a text dump of the PostgreSQL database, the copy you would restore from:

```
pg_dump -f web3signer.sql web3signer
```

Text is what `pg_dump` and `pg_dumpall` write by default, and a dump compressed with gzip is read as it is. An archive
(`-Fc`, `-Fd`, `-Ft`) becomes text with `pg_restore -f web3signer.sql ARCHIVE`. Web3Signer removes records older than 250
epochs unless told otherwise, so a dump holds the end of each history. That is enough to say which copy is behind. Two
messages that contradict each other show up only while both records are there.

**After sending registrations**, save the contract's log from your own execution client, and compare it with the same files:

```
python3 save_log.py http://127.0.0.1:8545 pq-log.json
python3 leafcheck.py /path/to/validators /path/to/requests pq-log.json
```

`save_log.py` asks for the log in small steps, because clients limit their answers, and one of them has a mode that cuts a long
answer off without an error. At the end it compares the number of records with the contract's own count of requests, and writes
no file if one is missing. It sends no transaction, needs no key and tells the node nothing about which validators are yours. The addresses are
those of the draft; `--address` names another contract, for example on a developer network.

A record counts only if it came from the validator's withdrawal address, and a validator that has started to exit cannot be
registered. Your beacon node knows both. Put its answer about your validators beside the log; without it the report lists the
senders for you to compare:

```
curl -o validators.json "http://127.0.0.1:5052/eth/v1/beacon/states/finalized/validators?id=INDEX,INDEX,INDEX"
```

The deposit data of the validators also names the withdrawal addresses. Look at the log more than once while registration is
open: a later request replaces an earlier one.

**With a call to Lido**, put the list of the operator's keys beside the call: beside the file of a Safe batch, or the data
your wallet is about to send, saved as text. The call holds numbers and no BLS keys, so its proofs cannot be checked without
the list. Either of these two is that list:

```
cast call --rpc-url RPC MODULE "getSigningKeys(uint256,uint256,uint256)" OPERATOR 0 COUNT > operator-keys.txt
curl "https://KEYS-API/v1/modules/MODULE/operators/keys?operatorIndex=OPERATOR" > operator-keys.json
```

MODULE is the address of the staking module, not of its adapter, and COUNT how many of the operator's keys have a deposit
(`totalDepositedValidators` in the module's `getNodeOperatorSummary`). Ask the module from key 0 on: `leafcheck` counts the
keys of that answer from 0, and a list that begins later gives every key a wrong number. The answer of Lido's
[Keys API](https://github.com/lidofinance/lido-keys-api) carries the numbers itself and says which keys have a deposit.

Files in which each key stands alone, such as deposit data and keystores, tell whose proof it is and not which number the
key has. The validator's own index on the beacon chain is another number, and it is not taken for this one.

## What it finds

In the slashing-protection histories of today's BLS keys, exports and the clients' own records alike:

| Finding | Severity |
|---|---|
| One key has signed two messages that contradict each other: two blocks for a slot, two attestations for an epoch, or one around another | high |
| The histories of one key each lack what another records | medium |
| An older history lies beside a newer one | low |

Two histories that end at the same block and attestation are equal, even if one of them holds only its last entries.

In the keystores and signing histories of leanXMSS keys:

| Finding | Severity |
|---|---|
| Two signing histories of one key each lack leaves that the other records as used | high |
| One key is tied to two networks, for example Hoodi and mainnet | high |
| Leaf ranges reserved for two signers of one key overlap | high |
| A keystore presents itself as the signing state | medium |
| One leanXMSS key is in several keystore files with no range for each | low |
| An older signing history lies beside a newer one | low |
| A version 5 keystore is encrypted with AES-128 | low |

In registration requests, before they are sent:

| Finding | Severity |
|---|---|
| A key has already signed two different proofs at one leaf, for example in a rehearsal on Hoodi | high |
| One key is to be registered for several validators or builders | high |
| A signing history does not know the leaf that a proof used up | high |
| The contract would refuse the request: wrong proof, wrong network, wrong length or layout, ether sent with it, or made for the contracts of an earlier draft | medium |
| The chain would drop the request without an error: a consolidation into itself, into a validator that is consolidated too, or before its target has registered | medium |
| An adapter of Lido would refuse the call and every registration in it: the proof belongs to another key or network, the numbers do not rise, a key has no deposit, a length is wrong, or ether is sent | medium |
| A sweep threshold outside 32 to 8,192 ETH, a VRF root of zero, or a consolidation target without room for what is moved into it | medium |

In the log of the registration contract, after they are sent:

| Finding | Severity |
|---|---|
| The last registration of a validator names a key that no keystore or signing history here holds | high |
| The chain ignores a registration that the contract took: sent from another address than the validator's, to an address that the fork does not read, with a key that another validator already has, or a consolidation whose target had not registered yet | medium |
| The log has no registration of a validator whose keystore, request or place in an operator's list is here | medium |
| A registration carries another VRF root or sweep threshold than the request here | medium |

Notes, not findings: the day each slashing-protection history ends; a Web3Signer watermark set above the last signature,
which keeps a restored signer from signing what it has forgotten; keys that a history lists without a single signature,
for which a signer restored from it refuses nothing; today's BLS keys that are in more than one keystore file, that are
missing from these histories or that have no registration request here; the numbers of an operator's keys at Lido
without a request that would go through; which proofs were verified and for which network, and which could not be; the
sweep thresholds asked for; how many validators are registered as these files say, and which addresses sent their
registrations; leanXMSS keys without a signing history; histories that only one signer can import; keys that run out of
leaves.

Two copies of a leanXMSS key are not reported when the files reserve a separate leaf range for each signer, as EIP-8310
allows.

## Formats

| File | Defined by | Status on 30 December 2026 |
|---|---|---|
| Slashing-protection export, interchange version 5 | EIP-3076 | last call |
| `slashing_protection.sqlite` | the source code of Lighthouse, and of Grandine with tables of its own | in use |
| `slashing_protection.sqlite3` | Nimbus's source code | in use |
| Text dump of Web3Signer's PostgreSQL database, also compressed with gzip | the migrations in Web3Signer's source code | in use |
| `slashprotection/<key>.yml` | Teku's source code | in use |
| `slashing-protection/0x<key>.yaml` | Prysm's source code, minimal store | in use |
| Keystore version 4 (BLS) | ERC-2335 | review |
| Keystore version 5, `"scheme": "leanxmss"` | ERC-8519 | draft |
| Keystore version 5, `scheme` and `state` objects | EIP-8310 | draft |
| Signing history, interchange version 6 | EIP-8559 | draft |
| Handover file of tz-eth-signer, under its own field names | source code of v0.5.0-rc.1, files of v0.5.0-rc.3 and the test files beside v0.5.0-rc.4 | pre-release |
| Registration request: calldata in hexadecimal, in the `pq_registration_data` file of ethstaker-deposit-cli, a Safe batch, a Foundry broadcast, a multiSend or Multicall3 call, JSON, CSV or text | EIP-8483 | draft, last changed on 29 December; its contracts are not on mainnet, Hoodi or Sepolia |
| Call to an adapter of Lido, `registerPQMaterial`, in the same places | LIP-46 and Lido's contracts on mainnet since 30 December | they work only after a vote of the DAO |
| Log of the two registration contracts: the file of `save_log.py`, an answer to `eth_getLogs`, the output of `cast logs` with or without `--json`, an answer of Etherscan's API; receipts of single transactions, for example in a Foundry broadcast, show their own records | EIP-8483 | draft |
| State of validators: the answer of a beacon node to `/eth/v1/beacon/states/{state}/validators` | the Beacon API | in use |
| Keys of an operator: the answer of `getSigningKeys`, or of Lido's Keys API | the source code of Lido's staking modules and Keys API | in use |

Both keystore drafts call themselves version 5. `leafcheck` tells them apart by the type of `scheme`.

There are two versions of the registration contracts. On 26 December 2026 the draft changed their addresses, what a proof
signs, the byte order of the sweep threshold and the largest value it may have, and dropped the fee. Some developer networks
(hegota-devnet-1, orb-devnet-1) have the contracts from before that day. A request shows by its address or its proof which of
them it was made for, and `leafcheck` applies the rules of that one. **Version 0.4.0 knew only the older contracts: it calls
a request for today's draft refused. Use 0.4.1 or newer for registration requests.** Lido's calls are read since 0.5.0; what
0.4.1 found it finds the same way.

On 29 December the draft moved its contracts once more and left the requests as they were. Since 0.5.2 a request sent to an
address of 26 December on mainnet, Hoodi or Sepolia is called refused, because the fork reads nothing from there. These
addresses are not the last ones: the authors expect others once the audits are done. `leafcheck` names an address it does not
know and leaves the verdict to you, so compare the address of your request with the draft on the day you send it. Registration
also ends, by a draft (EIP-8588) at a time still to be set, and a request that waits in the queue then is lost without an error.

## What it cannot do

- See a copy on another host.
- Read a database that a client has open or did not close. It is named and skipped: stop the client, or export the
  history.
- Read the databases of Prysm's full store, Lodestar and Dirk (Badger), or the data folder of a PostgreSQL server. They
  are named under "Not read": export the history (EIP-3076) or, for PostgreSQL, make a text dump.
- Look into a folder that it may not list, or follow a link to another folder. The first is named under "Not read"; put
  the folder a link leads to on the command line.
- Look into an archive, one of `pg_dump` included, an encrypted file or a repository of Borg or restic. They are named
  under "Not read": unpack a copy and compare that.
- Ask the chain. Before sending it cannot tell whether the contract is deployed at the address a request goes to. Whether a
  validator exists, has begun to exit or belongs to the sender of a request, it knows only from a beacon node's answer that
  you put beside the files. Whether a call to Lido comes from the operator's owner address or the registrant named there,
  before the adapter is paused, it cannot tell at all.
- Tell whether a list of keys is the right operator's, or whether it begins with key 0. If every number in a call is called
  wrong, look at the list first.
- Read what the consensus layer has recorded. It works that out from the log. A validator that was slashed or left between
  two requests, and a request that is still in the queue when the contract is switched off, can make a difference.
- Know a record that somebody sends after you saved the log.
- Prove that a leaf was used twice. It shows that the files allow it.
- Promise that tomorrow's files look like today's drafts. ethstaker-deposit-cli writes leanXMSS keystores, signing
  histories and registration requests in the layouts above. One signer, tz-eth-signer, exports used leaves in a
  pre-release, in a layout of its own, which `leafcheck` reads too.

## Tests

```
python3 -m unittest test_leafcheck test_requests test_log test_lido
```

The clients' records are built from the tables and fields in their source code, not taken from a running client. The
leanXMSS files are the test vector ERC-8519 publishes and files built from the drafts and from the source code of
tz-eth-signer and ethstaker-deposit-cli. The draft's registration contracts are not on a public network, so `test_requests`
runs them: a small EVM executes the bytecode the draft prints, before and after its change (`eip8483.json`), and for 40 calls
what `leafcheck` calls refused must be what the contract reverts on. Two proofs of possession come from another
implementation, py-lean-pq (`eip8483_proofs.json`, from the tests of ethstaker-deposit-cli).

`test_log` runs the same contracts and compares what they log with what `leafcheck` makes of it. `save_log.py` is tried
against a node made for the tests, which refuses a long answer, cuts one off without a word or forgets the state of a block;
it has not met a real log yet, because there is none. A log of 100,000 records is read in about two seconds.

Lido's adapters are on mainnet since 30 December but work only after a vote of the DAO, so nobody has a real call yet. The calls in the tests
are built from LIP-46 and Lido's code. For the 31 calls in [`lido/`](lido/) Lido's contracts were asked in a simulation on
mainnet's state, and `test_lido` compares what `leafcheck` says about them. The lists are real: on 29 December the answers of Lido's Community
Staking Module on mainnet for four operators, 127 keys, were read as they are. A call with 400 registrations beside a list
of 2,000 keys takes a second or two, and half a minute where Python's OpenSSL has no Keccak.

The part that reads PostgreSQL dumps was also tried on the real thing: a server of version 16 with the tables that
Web3Signer's migrations define, dumped by `pg_dump` and `pg_dumpall` in 18 forms, among them INSERT commands, quoted
names, rows without tables, several databases, gzip and an archive turned into text. Each dump gave back exactly the
signatures that had been put in. On 29 December 2026 Web3Signer 26.12.0 itself was run too, with eight made-up keys and
without internet access. It signed 360 attestations and 37 blocks. Its database, dumped in four forms, and its own export
gave back exactly these; a dump made after it had removed old records gave back what was left. One of these dumps is in
[`web3signer/`](web3signer/), with the numbers `leafcheck` should find in it. A database from an operator has not been tried. A dump of 10,000 validators over 360 epochs (342 MB) is read in eight seconds on a desktop computer.

The comparison of slashing-protection histories was also run over the 38 shared examples Ethereum clients use to test
their imports (eth-clients/slashing-protection-interchange-tests). It accuses no history that the examples call sound.
Where they let a client refuse to be on the safe side, for want of a signing root for example, it stays silent.

## Licence

MIT, see `LICENSE`. The bytecode in `eip8483.json` is from EIP-8483 and the proofs in `eip8483_proofs.json` are from
ethstaker-deposit-cli; the copyright of both is waived via CC0. The tables and functions in
`web3signer/test-keys-26.12.0.sql` are Web3Signer's, under the Apache License 2.0.
