# The database of a real Web3Signer, made for a test

`test-keys-26.12.0.sql` is the slashing-protection database of Web3Signer 26.12.0, dumped by `pg_dump` 16.15 on
29 December 2026. It is here so that anybody can try `leafcheck` on a dump that Web3Signer itself has filled.

**This is test data.** The eight keys were made up for the trial and belong to no validator. The file holds their public
halves only, no private key and no password. Web3Signer ran without internet access and signed what the trial asked it to,
for slots and epochs chosen for the trial. The file names Ethereum mainnet as its network because Web3Signer was set to
mainnet. Do not restore it into a signer that is in use.

| | |
|---|---:|
| keys | 8 |
| of them without a single signature | 1 |
| attestations, 60 for each of six keys, the last at epoch 427,059 | 360 |
| blocks of four keys | 37 |

From the folder above, `python3 leafcheck.py web3signer/test-keys-26.12.0.sql` should find no contradiction and print these
notes:

```
  last attestation in each slashing-protection history: test-keys-26.12.0.sql: epoch 427,059 (2026-02-11). A signer restored from one knows nothing its keys signed later
  keys listed without a single signature: test-keys-26.12.0.sql: 1. A signer restored from such a file refuses nothing for them, which is right only for a key that has never signed
```

With `--counts` it should say `"bls_keys_in_histories": 8`. `test_the_database_of_a_real_web3signer` in `test_leafcheck.py`
compares the number of signatures key by key.

The tables and functions at the top of the dump are part of [Web3Signer](https://github.com/Consensys-Incorporated/web3signer)
by Consensys and stand under the Apache License 2.0 (`LICENSE-APACHE-2.0.txt`). Nothing in them was changed; three lines of
comment were put in front. The records are ours and stand under the licence of `leafcheck`.
