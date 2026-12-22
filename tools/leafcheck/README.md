# leafcheck

Do the copies, backups and signing histories of one validator key contradict each other? `leafcheck` compares the files
you point it at and tells you.

It is one Python file with no dependencies. It only reads, asks for no password, decrypts nothing and opens no network
connection, so you can read it in ten minutes and run it on an isolated machine.

## Why

Ethereum's post-quantum drafts replace each validator's BLS key with a leanXMSS key. A BLS key can be copied and restored
freely; running two copies risks slashing. A leanXMSS key signs once at each leaf of a tree, and two different messages
signed at one leaf may let anyone forge the key's signatures. An old backup, a second copy or a run on a test network
becomes a danger to the key itself. RFC 10033 describes this for every hash-based key with state.

A signer guards its own record of used leaves. It cannot see a keystore on another host or an old export in a backup.
That part stays with the operator.

## Run it

```
python3 leafcheck.py /path/to/keys /path/to/backups /path/to/exports
```

Put everything that belongs to the same keys on the command line: it can only compare what it sees. The full report names
files, never keys, and is meant for you.

```
python3 leafcheck.py --counts /path/to/keys /path/to/backups
```

prints only numbers: no file, key or host name. Share that one if someone asks. `--json` prints the full report for a script.

Exit code: 0 nothing found, 1 something found, 2 not run. Tested on Python 3.12 and 3.13; the code uses nothing newer than
Python 3.9.

## What it finds

| Finding | Severity |
|---|---|
| Two signing histories of one key each lack leaves that the other records as used | high |
| One key is tied to two networks, for example Hoodi and mainnet | high |
| Leaf ranges reserved for two signers of one key overlap | high |
| A keystore presents itself as the signing state | medium |
| One leanXMSS key is in several keystore files with no range for each | low |
| An older signing history lies beside a newer one | low |
| A version 5 keystore is encrypted with AES-128 | low |

Notes, not findings: leanXMSS keys without a signing history, histories that only one signer can import, keys that run
out of leaves, and today's BLS keys that are in more than one keystore file or missing from the slashing-protection
export.

Two copies are not reported when the files reserve a separate leaf range for each signer, as EIP-8310 allows.

## Formats

| File | Specification | Status on 22 December 2026 |
|---|---|---|
| Keystore version 5, `"scheme": "leanxmss"` | ERC-8519 | draft |
| Keystore version 5, `scheme` and `state` objects | EIP-8310 | draft |
| Signing history, interchange version 6 | EIP-8559 | draft |
| Handover file of tz-eth-signer, under its own field names | source of v0.5.0-rc.1 | pre-release |
| Signing history, interchange version 5 (BLS) | EIP-3076 | last call |
| Keystore version 4 (BLS) | ERC-2335 | review |

Both keystore drafts call themselves version 5. `leafcheck` tells them apart by the type of `scheme`.

## What it cannot do

- See a copy on another host, or look into the database of a running client.
- Prove that a leaf was used twice. It shows that the files allow it.
- Promise that tomorrow's files look like today's drafts. No client is known to write these files yet. One signer,
  tz-eth-signer, exports used leaves in a pre-release, in a layout of its own, which `leafcheck` reads too. The tests use
  the test vector ERC-8519 publishes and files built from the drafts and from that signer's source code.

## Tests

```
python3 -m unittest test_leafcheck
```

## Licence

MIT, see `LICENSE`.
