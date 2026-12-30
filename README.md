# Cryptographic inventories of open-source code, signed and reproducible

61 audit bundles over **53 codebases**: a machine-readable inventory of every cryptographic
primitive the scanner found, what it is used for, and what a quantum computer does to it. Across those codebases
**4,570 inventory rows**, of which **2,318 fall to Shor's algorithm**, **30 are post-quantum** and
**17 are hybrid** (post-quantum combined with classical), from **31,370 parsed files**. Those last two
are kept apart on purpose: write-ups of mine dated before 2026-10-30 quote a single "29 post-quantum", which was
the two added together.

### What those rows rest on

A single "inventory rows" total mixes evidence of very different strength, so here it is split. This is the one
table to read before quoting any other number in this repository.

| what the row rests on | rows | Shor-breakable |
|---|---:|---:|
| a line of source code | 2,621 | 1,722 |
| name of a dependency in a manifest | 886 | 0 |
| name of a source file (low confidence) | 402 | 149 |
| the chain a wallet supports | 214 | 214 |
| a deployed smart contract | 121 | 3 |
| OpenPGP key committed to the repository | 119 | 119 |
| other | 104 | 59 |
| a certificate or key file | 103 | 52 |

Two things in that table are worth saying out loud rather than leaving for a careful reader to notice.

**149 of the 2,318 Shor-breakable rows rest on the name of a source file**, not on a line of
code. That signal exists because `trezor-firmware/crypto/pbkdf2.c` *defines* PBKDF2 instead of calling it, so no
call-site pattern reaches it and the inventory missed it entirely — a file named after an algorithm is the project
telling you what is in it. It is still weaker evidence than a call, the reports mark it `confidence: low`, and a
headline figure silently promotes it to the same standing as the rest. Now it does not.

**119 rows are cryptography the projects did not write**: OpenPGP primary keys and subkeys committed to the
repositories — maintainers' release-signing keys, in `bitbox02-firmware`, `jade`, `libwally-core`, `monero`, `seedsigner`, `zcash-android-wallet-sdk`, `zcash-swift-wallet-sdk`, `zebra`. They belong in an
inventory, because a quantum computer forges a release signature as readily as a transaction one, but a reader who
saw only the Shor total would take them for implemented cryptography. Every one carries `usage: OpenPGP primary
key` or `OpenPGP subkey`, so one filter removes them from any figure here.

The 886 manifest rows carry no quantum status at all —
a dependency's name is not an algorithm — which is why they add to the row count and nothing to the Shor count.

Every bundle is pinned to an upstream commit, carries an Ed25519 signature and a CycloneDX CBOM ([what it
holds](#the-cbom-files)), and was produced before anyone paid for it. The point of publishing them is that you do not
have to believe any of the numbers above.

## Check it yourself

No dependencies, no network, nothing to install:

```
python3 verify.py --self-test     # test the verifier before trusting what it says
python3 verify.py                 # verify all 61 bundles
python3 verify.py audits/secp256k1
```

`verify.py` re-hashes every file named in each signature, verifies the Ed25519 signature over the signed payload,
and checks that the key which signed each bundle is the one in `PUBLIC-KEY.pem` at the root — so substituting a
key in one bundle does not go unnoticed. Ed25519 is implemented twice in that file, once self-contained and once
through the `cryptography` package when it is installed, and **both must agree**; `--self-test` demonstrates that
a real signature passes, that the two implementations agree, and that flipping a single byte of the payload, the
signature or a file is caught.

Bundles signed from 13 November 2026 on also carry a post-quantum co-signature: ML-DSA-65 (FIPS 204) over the same
payload, with the payload's schema as the context string, by a key the Ed25519-signed payload names (`pq_key_id`).
`verify.py` checks it as well, again twice where it can: with an ML-DSA-65 verifier written into the file (pure
Python, no dependencies) and with `cryptography` 48 or later when that is installed with OpenSSL 3.5. A payload that
names a key whose signature is missing, a signature for another context, a key other than the named one or a
`public_key_mldsa.pem` that differs from it all fail. `--self-test` runs the built-in verifier on five of NIST's own
ML-DSA-65 test vectors from the ACVP server (`mldsa65-kat.json`: one valid signature, and ones with a modified
`z`, hint, commitment and message), and the full set of NIST's ML-DSA-65 verification vectors (30) gives the
expected answer. Every bundle here has carried it since 25 December 2026, when all of them were
signed anew with their CBOMs (below). In `audits/lottery-demo` it covers the bundle, and so every file in it,
while the older signature file of the report itself has Ed25519 alone; `verify.py` does not count that one as co-signed. The publisher ML-DSA-65 key is
`PUBLIC-KEY-MLDSA.pem` at the root, and a bundle co-signed by any other key fails.

On Windows, Git for Windows turns LF into CRLF on checkout by default (`core.autocrlf`). The signatures are over
the exact bytes, so this repository's `.gitattributes` switches that off for every file; a clone made before it
existed, or with the setting forced, has CRLF line endings, and `verify.py` then names the cause instead of
reporting a bare hash mismatch. Clone again, or `git clone -c core.autocrlf=false`.

Signing key `5b3cf9c9bd0fa544`, fingerprint
`5b3cf9c9bd0fa54447e2b5dfa7a6bab569bd0c666fa46949599e5c348d17083e`; ML-DSA-65 key `dbd4e297b3213d1d`, fingerprint
`dbd4e297b3213d1d7577a565e76de14cc5ad0e409f1dc68291c67266fc95066a`.

## What BIP-360 and BIP-361 require of wallet code, and what is actually there

Read from `bitcoin/bips` on 2026-10-29 rather than from secondary write-ups, which disagree even about the name.
**BIP-360 is now titled Pay-to-Merkle-Root (P2MR)**, version 0.12.1, Status: Draft: P2TR with the key-path spend
removed, defending against long exposure only, and saying in terms that post-quantum signatures are not in it and
are deferred to "a separate proposal … upon further research" that is not yet written. **BIP-361, Post Quantum
Migration and Legacy Signature Sunset** (Draft, Informational, assigned 2026-02-11) "follows the implementation
of any post-quantum (PQ) output type", and at its Phase A non-upgraded wallets "can no longer receive from any
other wallets".

Both therefore turn on wallets being upgraded, and neither says what that means in code. `readiness.py` answers
the part that is measurable from these bundles:

```
python3 readiness.py          # the self-custody slice
python3 readiness.py --all    # every audited codebase
python3 readiness.py --json
```

Schnorr/BIP-340 primitives are present in 8 of the 10 self-custody codebases, and **exactly 1 of
the ten holds any post-quantum primitive** — Trezor, with ML-DSA and SLH-DSA, the latter in its boot header beside Ed25519.
The zeros are the interesting part and are not a statement about what those wallets can do. `seedsigner`
delegates to a hash-locked `embit` release; `rust-bitcoin` holds taproot types while the Schnorr signatures live
in `rust-secp256k1`; and **`bdk` is not a wallet at all** — at the audited commit `bitcoindevkit/bdk` is the
chain and indexer layer, with no wallet, keys, signer or descriptor crate in the tree. The wallet is the separate
repository `bitcoindevkit/bdk_wallet`, audited here as `bdk-wallet` on 2026-10-29: 10 inventory rows, 7 of them
ECDSA, named in `src/wallet/signer.rs`, `src/keys/mod.rs` and the descriptor modules — and no Schnorr there
either, so for BDK the signing primitive sits two repositories away from the wallet.

**The same question, asked of SeedSigner, produced the sharpest number in this repository.** Its own tree is 7
inventory rows with 1 Shor-breakable, which is correct — and its signing path is `embit`, pinned as
`embit==0.8.0` with a sha256 hash lock in `requirements.txt`, verified at the audited commit. `embit` is audited
here too, at `2b375a33bd89`: **77 inventory rows, 55 of them Shor-breakable**, including its own
pinned `secp256k1-zkp` submodule, and **7 Schnorr (BIP-340) rows** — so SeedSigner does hold taproot primitives,
one repository away. **1 versus 55 is the cost of auditing the repository with the wallet's name on it.** Those are
the figures of 29 October. Calls into `embit` are read since engine 1.44.2, so the bundles here now show
14 rows with 8 Shor-breakable for `seedsigner`, and 95 with 72 for `embit`.
`readiness.py` now resolves each zero to the audited destination and prints its measured figures, so the chain
`bdk` → `bdk_wallet` → `rust-secp256k1` and `seedsigner` → `embit` is traceable rather than asserted.

**An earlier version of this page said `bdk` "delegates signing to rust-bitcoin and rust-secp256k1".** That was
the right direction attached to the wrong repository, and it was corrected by auditing the wallet rather than by
rewording the sentence. It is recorded here because a page arguing that thin results deserve suspicion has no
business hiding one of its own. **Readiness for a consensus change cannot be read off a single repository** — which is the same defect that once made a Bitcoin
signer measure 13 inventory rows instead of 98. Presence of a primitive is necessary and not sufficient: P2MR
also needs address encoding, descriptors and PSBT support. The full argument, with the primary quotations, is in
`reports/BIP-360-361-READINESS-2026-10-29.md`.

## Correction, 2026-10-29: benchmark files were counted as deployed exposure

Triaging `embit` surfaced a defect in the runner, not in any audited project. The test-and-example filter checked
*directories* for benchmark patterns but had **no rule for benchmark file names**, and C and Rust put `bench.h`
and `bench_sign.c` directly in `src/` — which is exactly what libsecp256k1 and secp256k1-zkp do. Across the
portfolio **61 inventory rows in nine codebases came from `bench*` files**: a timing harness counted as shipped
cryptography. The rule is fixed, deliberately strict past the whole word so `benchmarking_utils.rs` stays
production code, and covered by eleven new tests.

Five codebases were re-audited at their original commits with their analyst decisions preserved:

| codebase | rows before | after | Shor before | after | why |
|---|---:|---:|---:|---:|---|
| `secp256k1` | 38 | **32** | 38 | **32** | six `bench*.c` rows removed |
| `rust-secp256k1` | 36 | **32** | 36 | **32** | four removed |
| `libwally-core` | 81 | **77** | 60 | **56** | four removed |
| `embit` | 89 | **77** | 67 | **55** | twelve removed |
| `jade` | 93 | **110** | 66 | **74** | fourteen removed, and 183 of Jade's own bootloader, pinserver and tools files read for the first time |

**`bitcoin-core/secp256k1` is therefore 32 of 32, not 38 of 38.** The ratio and the argument are untouched —
still every row, still zero post-quantum — and the count is smaller and truer. Figures quoted in letters and
write-ups dated before 2026-10-29 use the earlier numbers, including a ten-codebase slice of 629 rows and 440
Shor-breakable. The same ten measured 632 and 434 after the benchmark fix — the small net difference being Jade's
own code arriving as the benchmarks left — then 695 and 448 once `bitbox02-firmware` was
read to 2,645 files instead of 721. Every letter that quotes 629/440 carries a link to this
repository, so the figure is checkable here; it moved upward each time, and the reason for each move is in this
section.

**The byte-budget defect described in earlier versions of this file is now fixed.** It read: when the limit
binds, the order of dropping must prefer the project's own tree, and the report must name what it dropped.
`krux` and `bitbox02-firmware` pin large vendored dependencies — MaixPy, lvgl, optiga-trust-m, cryptoauthlib — and
with those materialised the tree exceeded the runner's total-size limit, dropping **1,749 and 556 files
respectively**, among them the projects' own source: `src/boot.py` and `src/krux/auto_shutdown.py` for Krux,
`src/rust/bitbox-aes` for BitBox02. Both halves are now done: the budget is spent on the project's own tree before
the directories a `.gitmodules` pins, the report names the files that did not fit and the ones no analyzer reads,
and it attributes the files it did read to the submodules they came from. When a project's own source is dropped
the description says so as an explicit warning rather than leaving a reader to infer it from a count.

**`bitbox02-firmware` is therefore re-audited here**, at the same commit as before. It reads
2,645 files where it previously read 721 — of 8,952 files in the tree, after setting
aside test, fuzzing, benchmark and example code and the files no analyzer reads, that is 84% of what
could be read — and the 518 that still did not fit are named in the report and are every one of them
`optiga-trust-m`'s vendored mbedtls headers. The bundle goes from 136 rows and 90
Shor-breakable to **202 and 113**. 44 of the added rows are committed OpenPGP keys rather than
implemented cryptography, which the breakdown above separates, so the honest statement of the improvement is
136 → 158 rows of cryptography this project actually contains.

**`krux` is still left at its earlier bundle**, and the reason is narrower than a size limit. Re-read at full
depth it yields 248 inventory rows — but **230 of them come from `firmware/MaixPy` and 11 from `src/krux`**, with
1,677 files still not fitting. That is a 23% sample of the tree whose composition depends on the order files are
visited, presented as an inventory of a hardware wallet. The 99-row bundle published here covers Krux's own code
and the `embit` it pins, within the budget, and answers the question a reader actually has. The full run is kept
as evidence rather than published as a measurement.

## Re-measure, 2026-11-05: every bundle again, with the current engine

Every bundle published here except `nitro` was re-audited on 5 November at its recorded commit, tree, language
and analyst decisions, with the engine as it stands after the corrections of 2 to 5 November. `nitro` keeps its
earlier bundle: its scope was never recorded, and the reconstructed one parses 1,036 files where the published
bundle parsed 1,038, so a re-run would be a different measurement presented as a correction. The portfolio now
holds **3,982 inventory rows, 1,944 Shor-breakable**, and the ten-codebase Bitcoin slice
**808 and 555** (695 and 448 before). `bitcoin-core/secp256k1` has **39 Shor-breakable rows of 40**: its ECDH
module was not recognised before. Most of the movement is the scanner learning words it lacked — ECDH on secp256k1,
BIP-340 in Rust and C, Ed25519 implementations — and some is false rows leaving. Every codebase that moved:

| codebase | rows before | after | Shor before | after | why |
|---|---:|---:|---:|---:|---|
| `agave` | 200 | **212** | 103 | **115** | references to Solana's Ed25519 verify program (`ed25519_program::id()`) |
| `bdk-wallet` | 10 | **14** | 7 | **11** | BIP-340 rows added; one test helper (`persist_test_utils.rs`) no longer counted |
| `bitbox02-firmware` | 199 | **202** | 104 | **113** | ECDH/BIP-340 rows added; false rows removed: `i2c_ecc.c` as ECDSA, LVGL `lv_os_none.c` as JWS "none" |
| `bitgo-mpc` | 91 | **93** | 66 | **68** | pattern corrections of 2026-11-02 to 2026-11-05 (ECDH/BIP-340/Ed25519 vocabulary, Jubjub traits, benchmarks) |
| `bitwarden-sdk` | 119 | **120** | 12 | **13** | pattern corrections of 2026-11-02 to 2026-11-05 (ECDH/BIP-340/Ed25519 vocabulary, Jubjub traits, benchmarks) |
| `coinbase-cb-mpc` | 103 | **108** | 88 | **93** | ECDSA/ECDH call sites; the one file fewer is a file no analyzer reads; second pass: `base_ecc_secp256k1.h` no longer an ECDSA row by file name alone (tree 182 → 181 files) |
| `embit` | 77 | **87** | 55 | **64** | ECDH and BIP-340 rows of its secp256k1-zkp and Python key code |
| `ethers-js` | 100 | **114** | 29 | **43** | pattern corrections of 2026-11-02 to 2026-11-05 (ECDH/BIP-340/Ed25519 vocabulary, Jubjub traits, benchmarks) |
| `foundry` | 103 | **100** | 16 | **17** | pattern corrections of 2026-11-02 to 2026-11-05 (ECDH/BIP-340/Ed25519 vocabulary, Jubjub traits, benchmarks) |
| `frost` | 59 | **57** | 33 | **33** | pattern corrections of 2026-11-02 to 2026-11-05 (ECDH/BIP-340/Ed25519 vocabulary, Jubjub traits, benchmarks) |
| `halo2` | 74 | **63** | 46 | **45** | `halo2_gadgets/src/ecc.rs` no longer read as ECDSA; generic field/group traits no longer Jubjub |
| `jade` | 110 | **144** | 74 | **107** | the libwally-core it pins, as above |
| `krux` | 98 | **99** | 64 | **64** | eleven `bench*.c` rows of the vendored secp256k1-zkp removed; ECDH and BIP-340 rows added |
| `librustzcash` | 156 | **147** | 23 | **26** | pattern corrections of 2026-11-02 to 2026-11-05 (ECDH/BIP-340/Ed25519 vocabulary, Jubjub traits, benchmarks) |
| `libwally-core` | 77 | **103** | 56 | **81** | the C++ wrapper `wally.hpp` and `wally_crypto.h` declarations: ECDH, ECDSA, BIP-340 |
| `monero` | 116 | **137** | 79 | **99** | the Ed25519 implementation in `external/supercop` now recognised; second pass: XSalsa20-Poly1305 (libsodium header) and AES-CFB key wrapping in `gen_ssl_cert.cpp` |
| `noir` | 73 | **71** | 9 | **9** | pattern corrections of 2026-11-02 to 2026-11-05 (ECDH/BIP-340/Ed25519 vocabulary, Jubjub traits, benchmarks) |
| `openpgpjs` | 65 | **64** | 35 | **32** | `ecc_kem.js` no longer ECDSA, `ecc_dsa.js` no longer classical DSA; second pass: Twofish (`cipher/twofish.js`) and CFB mode |
| `orchard` | 70 | **66** | 42 | **42** | pattern corrections of 2026-11-02 to 2026-11-05 (ECDH/BIP-340/Ed25519 vocabulary, Jubjub traits, benchmarks) |
| `pasta-curves` | 9 | **5** | 5 | **5** | pattern corrections of 2026-11-02 to 2026-11-05 (ECDH/BIP-340/Ed25519 vocabulary, Jubjub traits, benchmarks) |
| `rage` | 45 | **43** | 13 | **13** | pattern corrections of 2026-11-02 to 2026-11-05 (ECDH/BIP-340/Ed25519 vocabulary, Jubjub traits, benchmarks) |
| `reddsa` | 12 | **9** | 4 | **4** | pattern corrections of 2026-11-02 to 2026-11-05 (ECDH/BIP-340/Ed25519 vocabulary, Jubjub traits, benchmarks) |
| `rust-bitcoin` | 28 | **48** | 11 | **25** | BIP-340 (`XOnlyPublicKey`, taproot) and ECDSA call sites now recognised |
| `rust-secp256k1` | 32 | **49** | 32 | **48** | ECDH and BIP-340 forms of the Rust bindings now recognised (`XOnlyPublicKey`, `sign_schnorr*`) |
| `sapling-crypto` | 58 | **53** | 37 | **36** | `circuit/ecc.rs` no longer read as ECDSA; generic traits no longer Jubjub |
| `scroll` | 92 | **89** | 7 | **7** | pattern corrections of 2026-11-02 to 2026-11-05 (ECDH/BIP-340/Ed25519 vocabulary, Jubjub traits, benchmarks) |
| `secp256k1` | 32 | **40** | 32 | **39** | ECDH module (`secp256k1_ecdh`, ElligatorSwift XDH) now recognised |
| `seedsigner` | 7 | **9** | 1 | **3** | whole tree read: the release-signing OpenPGP key and BIP-340 rows (tree 166 → 373 files) |
| `tachyon` | 29 | **25** | 10 | **10** | pattern corrections of 2026-11-02 to 2026-11-05 (ECDH/BIP-340/Ed25519 vocabulary, Jubjub traits, benchmarks) |
| `trezor-firmware` | 111 | **113** | 73 | **74** | one ECDH row (`zkp_ecdsa.c`); the one file fewer is a file no analyzer reads (tree 888 → 887 files) |
| `trustwallet-wallet-core` | 355 | **396** | 254 | **294** | BIP-340 (Babylon), Ed25519 variants (Cardano, Waves) and ECDSA call sites now recognised (tree 2,105 → 2,104 files) |
| `zcash-android-wallet-sdk` | 51 | **48** | 7 | **7** | pattern corrections of 2026-11-02 to 2026-11-05 (ECDH/BIP-340/Ed25519 vocabulary, Jubjub traits, benchmarks) |
| `zcash-swift-wallet-sdk` | 46 | **43** | 3 | **3** | pattern corrections of 2026-11-02 to 2026-11-05 (ECDH/BIP-340/Ed25519 vocabulary, Jubjub traits, benchmarks) |
| `zebra` | 148 | **146** | 65 | **68** | pattern corrections of 2026-11-02 to 2026-11-05 (ECDH/BIP-340/Ed25519 vocabulary, Jubjub traits, benchmarks) |
| `zingolib` | 86 | **82** | 3 | **3** | pattern corrections of 2026-11-02 to 2026-11-05 (ECDH/BIP-340/Ed25519 vocabulary, Jubjub traits, benchmarks) |

Where the tree changed, the reason is in the row. The English twins (`*-en`) now face the same tree as their base
bundle, which for `bitbox02-firmware-en` and `trezor-firmware-en` means the whole tree instead of an older, smaller
one. The before-state of every bundle is kept, with the logs of this run, so each row above can be traced.

A second pass the same day, after the scanner's vocabulary was compared with the rule sets of three other open
scanners (Go and cloudflare/circl APIs, BouncyCastle classes, NaCl secretbox, NTRU/SABER/Twofish/Serpent/RC2/
Whirlpool entries, common MD5/SHA-1/DES spellings), re-audited all 60 bundles again. 56 did not move; the four that
did are `coinbase-cb-mpc` and its twin (one false row gone), `monero` and `openpgpjs` (two real rows each), as
the table states.

## Third pass, 2026-11-06: constants, toolchain defaults, test vectors

All 60 bundles again, after three engine changes. (1) An implementation is now recognised by the standard constants
it has to contain — a curve's prime and order, a hash's round constants — whatever its functions are called; this
adds real rows to every codebase that carries its own secp256k1, SHA-2 or Ed25519 code (`libwally-core`, `jade`,
`krux`, `embit`, `rust-secp256k1`, `rust-bitcoin`, `ethers-js` and others). (2) A Go `tls.Config` that leaves
`CurvePreferences` unset is inventoried as the hybrid X25519MLKEM768 that Go 1.24+ offers by default (`lightwalletd`,
`scroll`), at low confidence because the file does not show the Go version. (3) libsecp256k1's test vectors and test
helpers (`vectors.h`, `testutil.h`, `testrand*.h`) are test code; the first run of this pass counted them as
implementations and was corrected before publication. Totals moved from 3,924 / 1,899 to **3,988 / 1,946**,
hybrid rows from 12 to **14**. `nitro` again keeps its published bundle (different tree). Before-states and
logs are in the archive of this run.

## Re-audit, 2026-11-17: dependency advisories past the first 1,000 packages

Until 12 November the dependency check sent OSV.dev at most the first 1,000 pinned packages of a codebase, and its
coverage line said "1000 pinned packages queried" without saying that more existed. The limit is now 5,000, and
anything beyond it is named in the coverage as not checked. 9 bundles in `audits/` were re-audited on
17 November at their recorded commit, tree, language and analyst decisions; each now queries every package it pins
and carries the ML-DSA-65 co-signature.

| codebase | packages queried before | after | affected before | after | advisory findings before | after | all findings before | after |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `agave` | 1,000 | **1,970** | 60 | **133** | 55 | **240** | 111 | **305** |
| `foundry` | 1,000 | **1,566** | 8 | **26** | 2 | **4** | 19 | **53** |
| `lido-core` | 1,000 | **1,365** | 45 | **72** | 47 | **77** | 78 | **108** |
| `metamask-extension` | 1,000 | **4,643** | 10 | **56** | 1 | **96** | 7 | **104** |
| `noir` | 1,000 | **3,708** | 8 | **84** | 3 | **125** | 12 | **136** |
| `rabby` | 1,000 | **2,477** | 21 | **86** | 152 | **344** | 159 | **350** |
| `reown-appkit` | 1,000 | **3,535** | 32 | **108** | 101 | **395** | 105 | **400** |
| `scroll` | 1,000 | **2,634** | 47 | **173** | 63 | **134** | 179 | **279** |
| `signal-desktop` | 1,000 | **2,291** | 6 | **23** | 9 | **39** | 11 | **41** |

Advisory findings (`DEP-KNOWN-ADVISORY`: a pinned version that an OSV.dev advisory names) went from 433 to
**1,454** across them. All findings moved for a second reason as well: a re-audit runs the current engine, so it
includes rules added since a bundle was published (payment crediting, TON contracts and TON Connect sign-in,
stablecoin integrations). The inventory, which is what the totals on this page count, did not move except in
`metamask-extension`: one ECDH row, its `eciesjs` import (ECIES on secp256k1) in
`app/scripts/controllers/qr-sync/key-manager.ts`, recognised since JavaScript ECIES libraries were added to the
registry on 8 November, which moved the totals from 3,988 / 1,946 to
**3,989 / 1,947**; the other eight inventories are identical row for row. `agave` parses six files fewer:
the minified KaTeX bundles under `docs/static/katex/`, third-party code that the scanner sets aside since
12 November, none of which held a row. A lookup that fails on the network is now retried, three attempts, and if
it still fails the coverage says so and why; the first run of this re-audit lost the lookups of three bundles to
transient DNS failures, which is how the retry came to exist, and those three were run again. The same re-audit replaced `arc-node`, one bundle published in both studies (`studies/institutional/arc-node`, `studies/l1/arc-node`), which hit the same limit: packages queried 1,000 → **1,993**, advisory findings 30 → **37**, and the 37 own-code rows and 12 Shor-breakable the studies quote were left as they were (the correction of 19 November, below, moves them). `python3 verify.py studies/institutional/arc-node` checks it.

Still stopping at 1,000 packages, as their coverage lines say: `audits/nitro`. `nitro` keeps its published bundle
for the reason given above (its scope was never recorded, so a re-run would face a different tree).

## Correction, 2026-11-18: NIST's post-quantum signature API is not Ed25519

NIST's post-quantum standardisation adopted the NaCl/SUPERCOP API for every submission, so `crypto_sign_keypair` and
`crypto_sign_seed_keypair` name Ed25519 in libsodium, TweetNaCl and ref10, and SPHINCS+ or ML-DSA in a reference
implementation. The scanner read all of them as Ed25519, and in `trezor-vendored-crypto` that put 5
Shor-breakable Ed25519 rows into exactly the post-quantum code: `vendor/sphincsplus/ref/api.h`, `sign.c` and
`PQCgenKAT_sign.c`, and `vendor/mldsa-native/mldsa/mldsa_native.h` and `mldsa_native.c`. Such a match is now not Ed25519
when the file shows a post-quantum signature scheme — in its path, as the NIST API's `CRYPTO_ALGNAME`, or as the
scheme's own identifiers (`SPX_`, `MLD_`, `PQCLEAN_`) — and names neither Ed25519 nor libsodium or TweetNaCl. The
upper-case `CRYPTO_BYTES` is no signal, because SUPERCOP's ref10 Ed25519 defines it too. Measured on every file of the
portfolio whose Ed25519 row came from these names (11 files in 4 bundles): the five post-quantum files lose the row and
keep their ML-DSA and SLH-DSA rows; TweetNaCl in `libnunchuk`, ref10 in `monero` and libsodium in `stellar-core` keep
theirs.

`trezor-vendored-crypto` was re-audited at its recorded commit and scope, on the same tree: **143 inventory rows,
36 Shor-breakable** (148 and 41 before), its 102 post-quantum rows unchanged. Every version
of it published here carried the same five rows, so the 38 Shor-breakable rows that
[reports/PQ-ADOPTION-2026-10-28.md](reports/PQ-ADOPTION-2026-10-28.md) quotes for it were 33. The sub-audit
is outside the totals on this page, which therefore do not move.

The same day, a source file that is a table of test vectors (Wycheproof, FIPS 186-4) became test code when its name,
its own description and its body agree. Measured on the 579 analysed files with a test word in their name that 112
bundles' audited commits still serve, it changes no bundle published here.

## Correction, 2026-11-19: test-support files the path rules missed

Five kinds of test-support file were read as shipped code. Each was checked upstream at the audited commit before a
rule was written for it:

- Soroban's `testutils.rs`, `builtin_contracts/testutils.rs` and `e2e_testutils.rs`, which soroban-env-host compiles
  only under `#[cfg(any(test, feature = "testutils"))]` — in `rs-soroban-env` and in the four protocol versions that
  `stellar-core` vendors;
- arc-node's `pq_test_vectors.rs`, gated the same way behind `test-utils`, and the tool that generates them;
- `*_unittest.*` files, and NIST's `PQCgenKAT_*.c` known-answer-test generators;
- the cheat codes for symbolic tests with Halmos that OpenZeppelin pins beside forge-std, whose `SymTest.sol` derives
  a cheat-code address with Keccak-256 as forge-std does;
- Certora Prover harnesses under `certora/` (symbolic lending pools, dummy tokens, transfer-strategy harnesses),
  which the prover checks the contracts against and which are never deployed.

Measured with the old and new rules over every analysed input of the 130 bundles kept here: 183 files become test
code, carrying 30 inventory rows, in 12 bundles. The bundles published here that moved were re-audited at their
recorded commit and scope, each on the same tree:

| bundle | rows before | after | Shor before | after | own-code rows before | after | own Shor before | after |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `audits/aave-v3-origin` | 89 | **85** | 2 | **1** | 61 | **57** | 2 | **1** |
| `audits/safe-smart-account` | 33 | **30** | 5 | **3** | 13 | **10** | 5 | **3** |
| `studies/l1/arc-node` | 194 | **188** | 14 | **14** | 37 | **34** | 12 | **12** |
| `studies/l1/rs-soroban-env` | 76 | **73** | 38 | **36** | 58 | **55** | 38 | **36** |
| `studies/l1/stellar-core` | 419 | **408** | 176 | **169** | 186 | **175** | 143 | **136** |

The two in `audits/` move the totals on this page from 3,989 / 1,947 to
**3,982 / 1,944**. The studies quote own-code rows: Stellar's 58 + 186 (38 + 143 Shor-breakable) are now
**55 + 175** (36 + 136), and Arc's 37 (12) are **34** (12): its three
SLH-DSA rows from the test-vector generator are gone, and the SLH-DSA verification precompile the study names
remains. Both study reports carry a dated note. `zingolib` and `trezor-vendored-crypto` each had one such file with no
row in it, so their bundles stand.

Findings moved too. Harness code no longer produces them (`SOL-ADMIN-FUNCTIONS`, `SOL-FLOATING-PRAGMA` and
`SOL-ECRECOVER` in the Certora and Halmos harnesses), and a re-audit runs the current engine: `aave-v3-origin` gains
four findings from Solidity rules added since 6 November — `SOL-ORACLE-STALE` for `AaveOracle` and the two UI data
providers, which read `latestAnswer()` without a freshness check, and `SOL-ERC20-UNSAFE-CALL` for one `approve`
outside SafeERC20 — each preliminary, and each read against the source before publication. That reading found two
more false findings, now fixed: `require(feed.latestAnswer() > 0, ...)`, which Aave runs before storing a feed, reads
no price. The two Stellar bundles also carry advisory data as of 19 November (unrated and informational advisories).

## Re-issue, 2026-11-22: every bundle again, and whose code a finding is in

Every bundle published here that has an upstream commit, 59 in `audits/` and 20 in `studies/`, was
re-audited at its recorded commit, tree, language, risk profile and analyst decisions, with engine 1.16.2, and
each now carries the ML-DSA-65 co-signature. `audits/nitro` keeps its published bundle: its scope was never recorded, and the whole tree is a different measurement (5,714 parsed files where the published bundle parsed 1,038); `audits/lottery-demo` keeps its published bundle: it has no upstream repository. Before publication every re-issued bundle was compared
with the one it replaces, input by input, inventory row by row and finding by finding, and passed `bundle-qa`, the
quality gate added on 22 November. The comparison was run first on 22 November with engine 1.16.1; what it found
wrong in the engine was fixed, as 1.16.2, and every bundle was re-issued again on 23 November: those are the bundles
published. Every bundle, before and after, is in [reports/REISSUE-2026-11-22.md](reports/REISSUE-2026-11-22.md).

**The inventory** moves from 3,982 / 1,944 to **4,065 / 2,000**, post-quantum rows stay at 28 and hybrid rows at 14 (`openpgpjs` −2, `signal-desktop` +2), and the
Bitcoin slice from 808 / 555 to **823 / 570**. What moved it:

- a Solidity contract that verifies a signature through a library (OpenZeppelin's `ECDSA.recover` and
  `SignatureChecker`, `P256`, `WebAuthn`, `RSA.pkcs1Sha256`) now has a row, where only the `ecrecover` precompile was
  read before;
- a line that one pattern files under a parameter set (ECDSA on P-256) is no longer counted a second time as a bare
  ECDSA row because a broader pattern of the same entry matched it too;
- Cairo is read, PKCS#11 key types and mechanisms are recognised, Starknet's and Sapling's Pedersen is a hash rather
  than a commitment, EC-ElGamal and Falcon have rows of their own, and libsignal-client's key records and key
  agreement are Curve25519, of which Signal Desktop had no row at all;
- files that are not shipped code are set aside: Foundry tests (`*.t.sol`), minified bundles, a documentation
  generator's search index.

| codebase | rows before | after | Shor before | after | own-code rows before | after | why |
|---|---:|---:|---:|---:|---:|---:|---|
| `aave-v3-origin` | 85 | **95** | 1 | **11** | 57 | **28** | OpenZeppelin's `ECDSA.recover` and `SignatureChecker` in `AToken`, `DebtTokenBase` and `BaseDelegation` (permit and delegation by signature) and in the OpenZeppelin it pins |
| `bitbox02-firmware` | 202 | **206** | 113 | **117** | 91 | **89** | PKCS#11 mechanisms in cryptoauthlib's PKCS#11 layer (ECDSA, ECDH, finite-field DH, MQV); two duplicate bare ECDSA rows gone |
| `bitgo-mpc` | 93 | **97** | 68 | **71** | 88 | **92** | Ed25519 in the EdDSA and RedPallas MPS utilities and in the MPCv2 EdDSA module; PBKDF2 with 200,000 iterations |
| `cairo` | 38 | **61** | 14 | **25** | 33 | **54** | the Cairo files of the core library are read; Starknet's Pedersen is a hash, not a commitment; two cryptographic crates in `Cargo.lock` (tree 563 → 673 files) |
| `embit` | 87 | **89** | 64 | **66** | 44 | **44** | Pedersen commitments of secp256k1-zkp's range proofs |
| `ethers-js` | 114 | **116** | 43 | **43** | 110 | **112** | PBKDF2 of the 2014 presale wallet format in `json-crowdsale`, kept at info by an analyst decision |
| `fireblocks-mpc-lib` | 90 | **91** | 88 | **89** | 90 | **91** | a Pedersen commitment in the range proofs |
| `foundry` | 100 | **100** | 17 | **18** | 78 | **78** | ECDSA on secp256k1 in the Tempo session policy; Foundry's template tests (`*.t.sol`) set aside (tree 760 → 757 files) |
| `jade` | 144 | **149** | 107 | **112** | 33 | **33** | Pedersen commitments of the libwally-core and secp256k1-zkp it carries (generator, range proofs) |
| `krux` | 99 | **101** | 64 | **66** | 11 | **14** | Pedersen commitments of the secp256k1-zkp range proofs in the embit it pins |
| `librustzcash` | 147 | **144** | 26 | **23** | 35 | **32** | three duplicate bare ECDSA rows gone (PCZT signer, transparent builder and signer) |
| `libwally-core` | 103 | **108** | 81 | **86** | 45 | **46** | Pedersen commitments (Elements' generator and range proofs) |
| `lido-core` | 69 | **70** | 7 | **8** | 42 | **43** | an OpenZeppelin signature-library call in `SignatureUtils.sol` |
| `metamask-extension` | 51 | **53** | 13 | **13** | 17 | **17** | two cryptographic libraries in `yarn.lock` the registry now knows |
| `noir` | 71 | **68** | 9 | **7** | 44 | **41** | Pedersen hash in the CLI's build script; the documentation search index set aside (tree 783 → 782 files) |
| `openpgpjs` | 64 | **62** | 32 | **32** | 58 | **56** | ML-KEM and ML-DSA were each counted twice in `noble_post_quantum.ts`, with the parameter set and without it: post-quantum rows 8 → 6 |
| `rabby` | 66 | **72** | 29 | **30** | 34 | **38** | the sample keystore `wallet.json` is read (key, scrypt, AES-128-CTR) and two cryptographic libraries (tree 1,694 → 1,695 files) |
| `reown-appkit` | 67 | **71** | 16 | **20** | 19 | **23** | ECDSA in the browser-extension and laboratory apps |
| `rust-bitcoin` | 48 | **47** | 25 | **24** | 43 | **42** | one duplicate bare ECDSA row gone |
| `sapling-crypto` | 53 | **56** | 36 | **39** | 37 | **40** | Sapling's Pedersen is a hash, not a commitment: seven hash rows where there were four commitment rows |
| `scroll` | 89 | **98** | 7 | **12** | 56 | **60** | the test keystore and Web3Signer key configuration under `common/testcontainers`, which the path rules do not yet treat as test support (key files are read since 20 November); ECDSA in the relayer and its transaction signer; a signature-library call in `L2WstETHToken.sol`; a cryptographic Go module (tree 387 → 389 files) |
| `signal-desktop` | 22 | **29** | 0 | **5** | 20 | **27** | libsignal-client's Curve25519 identity and pre-keys, X25519 agreement and Kyber pre-keys: X25519 in five files (`ts/Curve.node.ts`, the protocol store, message sending and receiving, pre-key lookup), ML-KEM in two |
| `trustwallet-wallet-core` | 396 | **398** | 294 | **293** | 348 | **295** | ECDSA on the STARK curve (StarkEx keys) and three cryptographic crates; three duplicate bare ECDSA rows gone |

**Whose code** a row is in moved as well. A submodule that another project's submodule pins (OpenZeppelin under
`lib/solidity-utils` in `aave-v3-origin`) and a known library copied into the tree (`trezor-crypto/` in
`trustwallet-wallet-core`) count as third-party code now. That changes own-code figures, not the totals above.

**The findings** of the deduplicated codebases move from 2,526 to **2,316**, the critical and high
ones from 706 to **537**, for four reasons.

1. A finding whose every source lies in bundled third-party code (a vendored directory, a known library inside a
   dependency directory, a submodule another project's submodule pins) is informational and titled "In bundled
   third-party code": 38 findings.
2. Advisories on packages that only development or build tooling pulls in, a documentation site's included, are one
   informational `DEP-ADVISORY-DEV` finding per ecosystem; `agave`'s Docusaurus site alone held 194. Advisory findings
   move from 1,595 to **1,297**, with advisory data as of 23 November.
3. False findings were fixed in the engine first. All 9 high-severity "unprotected initializer" findings
   are gone: one was an internal library function in Aave's `ReserveLogic`, which no outside caller can reach and an
   earlier engine already passed over, and the comparison exposed the rest (Lido's Aragon `onlyInit` and contract
   versions, Scroll's owner-only predeploys, the OpenZeppelin 2.x proxies Aave vendors). It also exposed delegatecalls
   whose target no caller chooses (Aave), an example key from a manual page in `rage`, OBP-API's example tokens, which
   all expired between 2016 and 2022, and the placeholders of its configuration template, a counter
   nonce in Aptos's Noise implementation read as a fixed one, and an ECDSA signer in OpenPGP.js read as an Ed25519 one.
   Fixes made since a bundle's engine apply as well, such as Java's one-block `RSA/ECB/OAEP…` transform, which is not
   the ECB mode of a block cipher (OBP-API).
4. 74 findings are new, and none of them is critical or high: 19 post-quantum findings for the rows
   added above; 50 dependency findings from OSV.dev's data of 23 November, 32 of them advisories
   without a severity rating, which stay low or informational until triaged, and most of the rest informational
   notices; and 5 from rules added since a bundle's engine, each with an analyst decision (below). The
   other rules added since then (payment crediting, ERC-4626 inflation and more) run on every bundle now and report
   nothing new in these codebases.

Three analyst decisions were added, each with its reason in the report: ethers.js's `json-crowdsale` derives its key
with PBKDF2 at 2,000 iterations because the 2014 presale wallet format fixes that count, and ethers.js only decrypts
such wallets (`not_applicable`); OpenPGP.js's Ed25519 `sign()` takes the public key as an argument, but `decryptKey`
validates a key's parameters before the key can sign (`not_applicable`); and Rabby's `wallet.json` is a sample keystore
committed with its test set-up (`not_applicable`). The decision files as committed on 2 November carry severities
that their notes state and the published bundles did not, and the re-issue applies them: Krux's ECB formats in
`kef.py` are medium rather than high, crypto-bigint's timing advisory (RUSTSEC-2026-0387) in `bitbox02-firmware` and
`trustwallet-wallet-core` is medium rather than low, and the ECDSA finding of undetermined role in `libwally-core` and
`secp256k1` is informational. `embit`'s decisions of 29 October, signed in its bundle, had no file the runner could
read and were restored from the evidence archive.

**The studies** quote own-code rows. Every study bundle whose own-code or post-quantum figures moved:

| bundle | own-code rows before | after | own Shor before | after | post-quantum before | after | why |
|---|---:|---:|---:|---:|---:|---:|---|
| `studies/institutional/canton` | 74 | **73** | 35 | **35** | 2 | **2** | a false `IDEA` row in a CI script (`scripts/ci/todo_refs.py`) is gone |
| `studies/institutional/corda` | 23 | **22** | 16 | **15** | 0 | **0** | one ECDSA row in `DefaultCryptoService.kt` was counted twice, with its curve and without it |
| `studies/l1/aptos-core` | 82 | **79** | 58 | **55** | 4 | **4** | rows counted twice are gone (bare ECDSA rows beside the secp256r1 ones, a second Ed25519 row of the signing traits) and BLS12-381 is read from the code rather than from file names |
| `studies/l1/go-algorand` | 93 | **97** | 26 | **27** | 3 | **6** | Falcon-512 is now recognised in `crypto/falconWrapper.go`, the generated codec and `cmd/algokey`, beside the state-proof keys already counted, and Ed25519 in the p2p peer identity |
| `studies/l1/rs-soroban-env` | 55 | **50** | 36 | **31** | 6 | **6** | a line that names its curve (ECDSA on secp256k1 or P-256, in `crypto/mod.rs` and the cost runners) was also counted as a bare ECDSA row |
| `studies/l1/stellar-core` | 175 | **155** | 136 | **116** | 1 | **1** | the same double count, in the four protocol versions of Soroban it vendors (`src/rust/soroban/p21` to `p24`) |

The three study reports carry a dated note. The bundles as they were, the logs of both runs and both comparisons are
kept with this run.

## Re-issue, 2026-11-24: which advisories reach the code, and key storage

Every bundle published here that has an upstream commit, 59 in `audits/` and 20 in `studies/`, was
re-audited on 24 November at its recorded commit, tree, language, risk profile and analyst decisions, with engine 1.20.0;
`audits/lottery-demo` and `audits/nitro` keep their published bundles, for the reasons given under 22 November. The comparison prompted engine 1.20.1, with which `trezor-firmware`, `trustwallet-wallet-core` and `go-algorand` ran again (with the English bundles of `trezor-firmware` and `trustwallet-wallet-core`): it reports Go modules that hold only tests or samples as nothing to scan rather than as a failed scan, and retries a scan with cgo when a cgo wrapper's types are missing. Every re-issued
bundle was compared with the one it replaces, input by input, row by row and finding by
finding, and passed `bundle-qa`; each, before and after, is in
[reports/REISSUE-2026-11-24.md](reports/REISSUE-2026-11-24.md). What the engine gained since 1.16.2:

- **Whether a dependency advisory reaches the code.** Every advisory finding now carries a verdict. For Go, govulncheck
  builds the call graph from the product's own packages, tests and tools left out, through every dependency to the
  functions the Go vulnerability database names: a traced call keeps the advisory's severity with high confidence, and
  no call path makes it informational. It runs on every tree that holds a Go module, and the reports of 9 codebases,
  the studies included, record its result: 44 advisories with a traced call, 120 without one. Elsewhere the
  check is by imports and names: a module only tests use, affected
  functions the code does not name, a Cargo feature that is off or a platform not built make an advisory unlikely to
  apply, and a package that only other dependencies bring in stays open for review, marked as such, because without a
  call graph it can be neither confirmed nor set aside. Of 1,802 advisory findings, with OSV.dev's data of 24 November,
  295 are marked unlikely to apply. Each brief now lists first the code's own findings and the advisories whose affected functions the code
  names or calls, one row per package.
- **Key storage in backends** (`KEYMGMT-*`: a key with a fallback value in code or configuration, decryption that falls
  back to a constant key, a nonce derived from data, private keys in a database column the service decrypts without a
  KMS, an author's warning on key code), **Solana crediting** (a payment read from a failed transaction, a token
  payment without its mint) and **Go's `Sum`** on a fresh hasher, which hashes nothing. In the codebases here, which are wallets, libraries and nodes rather than the backends these rules were written for, they report one finding: Corda's node keeps the private keys of its confidential identities in its database unencrypted (`node_our_key_pairs`) and signs with them there, which the analyst decision confirms at medium.
- **Test support the path rules missed**: BoringSSL's BoGo suite (`bogo/`), test-container helpers
  (`testcontainers/`) and Storybook (`.storybook/`); and seven false-finding shapes found when every high finding of the
  portfolio was read against its source on 23 November: a C declaration of `random`, a value that repeats its own
  name, a header name, a Kotlin `$CONST` template, an SMT-LIB keyword compared with a token, a register-field
  `#define`, and a `verify=False` that belongs to no HTTP client.

**The inventory** moves from 4,065 / 2,000 to **4,045 / 1,991**, post-quantum rows stay at 28 and hybrid rows move from 14 to **13** (`rustls` −1), and the
Bitcoin slice stays at 823 / 570. Every codebase whose inventory moved:

| codebase | rows before | after | Shor before | after | own-code rows before | after | why |
|---|---:|---:|---:|---:|---:|---:|---|
| `rustls` | 111 | **97** | 29 | **22** | 88 | **87** | BoringSSL's test suite (BoGo) under `bogo/` is test code: its runner, key files and certificates (tree 137 → 120 files) |
| `scroll` | 98 | **93** | 12 | **10** | 60 | **55** | the test-container helpers under `common/testcontainers/` are test support, which the section of 22 November said the path rules did not yet treat as such: the test keystore and the Web3Signer key configuration (tree 389 → 385 files) |
| `signal-desktop` | 29 | **28** | 5 | **5** | 27 | **26** | Storybook's configuration under `.storybook/` is test code: a SHA-256 row in its test runner (tree 2,202 → 2,198 files) |

**The findings** of the deduplicated codebases move from 2,316 to **2,278**, the critical and high ones from
537 to **508**: 28 to **2** in the code itself and 509 to **506** advisories. Across the codebases
and the studies 21 more findings carry an analyst decision, from the decision files written on 23 and
24 November after the high findings without one were read against their source; each decision states its reason in
the report. In the study bundles the critical and high findings move from 48 to **24** by the same
decisions and fixes (Canton's and Corda's test certificates and keys, OBP-API's documentation examples, the SQLite that
stellar-core vendors). Every codebase whose critical and high findings moved:

| codebase | critical + high before | after | why |
|---|---:|---:|---|
| `bitbox02-firmware` | 11 | **9** | a register-field `#define` in the vendored SAMD51 headers was read as ECB mode, and the `verify=False` of the version script's own GPG check as disabled TLS: both shapes are fixed in the engine |
| `embit` | 1 | **0** | `ECKey.generate()` in `util/key.py`, Bitcoin Core's test-framework key code, draws the secret with Python's `random`; nothing in embit calls it, so the decision records it as a latent hazard at low |
| `foundry` | 5 | **3** | Anvil's `--mnemonic-seed-unsafe` derives the test accounts of a local development node from a seed the user passes (`not_applicable`), and an SMT-LIB keyword compared with a token in the symbolic solver was read as a secret: a shape fixed in the engine |
| `jade` | 2 | **0** | the keys of Jade's "fakeprod" mode under `tools/`, committed on purpose for development builds (`not_applicable`) |
| `krux` | 1 | **0** | Krux never calls the vendored copy of embit's `util/key.py` (`not_applicable`; the finding is embit's) |
| `lido-core` | 44 | **43** | `lib/pdg.ts` is a Hardhat test helper whose BLS keys come from the public test mnemonic (`not_applicable`) |
| `metamask-extension` | 33 | **32** | a crediting finding in Storybook's test data: `.storybook/` is test code |
| `rabby` | 171 | **170** | the Google Analytics 4 API secret in `src/utils/ga4.ts`, which ships in every copy of the extension and opens nothing (`not_applicable`) |
| `reown-appkit` | 155 | **154** | the fund-wallet view preselects a token from a list keyed by contract address; nothing there credits a payment (`not_applicable`) |
| `rustls` | 6 | **0** | the BoGo test keys and certificates, now test code |
| `scroll` | 38 | **31** | three Solidity findings in the cross-domain messengers are the detector reading a messenger's purpose as a defect (`false_positive`, each with the guard that makes it safe), and govulncheck decides the Go advisories: a traced call raises two to critical, no call path lowers others to informational |
| `seedsigner` | 2 | **0** | the decoy words of the "Verify Word" quiz are not key generation (`false_positive`), and `tools/mnemonic.py` is a developer helper outside the device image (`not_applicable`) |
| `signal-desktop` | 19 | **18** | the Giphy API key of the GIF picker, a client key that ships with the app by design (`not_applicable`) |
| `sigstore-js` | 10 | **9** | the certificate in `DEMO.md` is an example of the CLI's output, a ten-minute Fulcio certificate long expired (`false_positive`) |

**The studies** quote own-code rows, and no study bundle's own-code or post-quantum figures moved, so the three study reports stand as written. The bundles as they were and the logs of this run are kept with it.

## Correction, 2026-11-24: level 4 needs a hybrid the code configures

Every brief names a post-quantum maturity level. Level 4, "post-quantum by default in the critical paths", was given to
4 bundles, `foundry`, `lightwalletd`, `scroll` and `hyperledger-fabric`, whose only protection of a critical path was a hybrid TLS key exchange inferred
from a default: Go's `crypto/tls` with `CurvePreferences` unset (X25519MLKEM768 since Go 1.24) or rustls with the
aws-lc-rs provider and no `prefer-post-quantum`. Neither shows in the code which Go version or rustls release it gets.
Engine 1.21.0 gives such a hybrid level 3 at most, says in the report that the hybrid is a default, and names pinning
the toolchain and setting the TLS groups in the code as the next step; level 4 needs the hybrid configured in the code.
The 4 bundles were re-audited the same evening at their recorded commits with it. Their inventories and the
findings of their own code are unchanged, and no bundle here is at level 4 now.

| bundle | level before | after | findings before | after | critical + high before | after |
|---|---:|---:|---:|---:|---:|---:|
| `audits/foundry` | 4 | **3** | 52 | **52** | 3 | **3** |
| `audits/lightwalletd` | 4 | **3** | 13 | **13** | 0 | **0** |
| `audits/scroll` | 4 | **3** | 271 | **271** | 31 | **31** |
| `studies/institutional/hyperledger-fabric` | 4 | **3** | 30 | **30** | 0 | **0** |

## Re-issue, 2026-12-09: which chains already accept post-quantum account signatures

The wallet code of 5 codebases here signs transactions for named chains, and their bundles carry the finding
`CHAINMAP-QV`: `agave`, `bitbox02-firmware`, `monero`, `trezor-firmware` and `trustwallet-wallet-core`. It said that a wallet cannot move a chain to post-quantum signatures on its own.
Engine 1.38.0 adds what each chain has done about post-quantum account signatures, as QSI read the chains' releases
and published plans on 9 December 2026, each source among the finding's references. Of the chains these wallets sign for, Algorand and NEAR accept them on mainnet; Cosmos SDK chains have them in their software, for each chain to switch on; Tron has them on a test network only; Aptos, Bitcoin, Ethereum and EVM chains, Solana, Stellar, Sui, and XRP Ledger have plans or drafts. `trustwallet-wallet-core` signs for Algorand and NEAR, so its recommendation now adds: offer such accounts to its users, as each chain allows. The review covers none of the chains of `monero`, so that finding reads as before.

The 8 bundles (5 codebases and 3 English twins) were re-audited on 9 December at their recorded
commit, tree, language, risk profile and analyst decisions; every other bundle is the one published on 24 November.
Each, before and after, is in [reports/REISSUE-2026-12-09.md](reports/REISSUE-2026-12-09.md). Their inventories are unchanged, row for row, although `bitbox02-firmware`, read as a sample under the input-size limit, now samples 2,646 files instead of 2,645. Their findings move from 269 to **279**, the critical and high ones from 13 to **13** (0 to **0** in the code itself). New since 24 November are advisories that OSV.dev published between 29 November and 6 December: RUSTSEC-2026-0620 (curve25519-dalek: `agave`, `bitbox02-firmware`, `monero` and `trustwallet-wallet-core`); RUSTSEC-2026-0649 (serde_json: `trustwallet-wallet-core`); RUSTSEC-2026-0650 and RUSTSEC-2026-0659 (serde_json: `agave` and `trustwallet-wallet-core`); how far each could be traced to the code is in its finding. `DEP-ADVISORY-DEV` rolls up, as one informational finding per ecosystem, the advisories of packages that only development or build tooling pulls in; it is new in `bitbox02-firmware`, where serde_json (RUSTSEC-2026-0650 and RUSTSEC-2026-0659) is needed only to build it; in `agave` it lists 5 more, for cross-spawn, glob, http-proxy-middleware, and node-forge.

| codebase | engine before | findings before | after | critical + high before | after | chains on mainnet | in the chain software | test network only | planned |
|---|---|---:|---:|---:|---:|---|---|---|---|
| `agave` | 1.20.0 | 113 | **116** | 4 | **4** | — | — | — | Solana |
| `bitbox02-firmware` | 1.20.0 | 78 | **80** | 9 | **9** | — | — | — | Bitcoin; Ethereum and EVM chains |
| `monero` | 1.20.0 | 42 | **43** | 0 | **0** | — | — | — | — |
| `trezor-firmware` | 1.20.1 | 11 | **11** | 0 | **0** | — | — | Tron | Bitcoin; Ethereum and EVM chains; Solana; Stellar; XRP Ledger |
| `trustwallet-wallet-core` | 1.20.1 | 25 | **29** | 0 | **0** | Algorand; NEAR | Cosmos SDK chains | Tron | Aptos; Bitcoin; Ethereum and EVM chains; Solana; Stellar; Sui; XRP Ledger |

Their reports also carry what later engines add to every report and the other bundles here, made by earlier engines, lack: a CNSA 2.0 section (the suite NSA requires for national security systems) that counts the inventory rows of the kinds NSA's advisory of 2 December 2026 asks to record, 438 in these 5 codebases; the Canadian Cyber Centre's grades of TLS, SSH and IPsec settings under ITSP.40.062 (the code read sets none); and, in the CBOM, each component's CNSA 2.0 and ITSP.40.111 status.

Engine 1.38.0 signs a bundle three times: with Ed25519 and ML-DSA-65, the keys above, and with SLH-DSA-SHA2-256s, a
hash-based signature that rests on neither a lattice nor a curve. `verify.py` checks the first two in these bundles as in
every other; the third key is `public_key_slhdsa.pem` in each of the 8.

## Correction, 2026-12-09: the chains a wallet signs for, read from its code as well

`CHAINMAP-QV` names the chains whose transactions a wallet's code signs, and the inventory holds a row for each chain,
scheme and place in the code that shows it. Engine 1.38.0 read them from message definitions alone (`.proto` files
and their packages), so it missed chains a wallet implements in code of its own and counted packages that are not a
wallet's. Engine 1.39.0 also reads per-chain code directories (one module per chain, such as `packages/coin-bitcoin`
or `rust/apps/ethereum`), and no longer counts the packages of a chain's own node or of a protocol, copies of
third-party code bundled in the tree, or the chains of a copied hardware-wallet protocol that the wallet's own code does
not use. Rows read from a per-chain module carry `confidence: medium`, rows read from a message file `high`.
`agave` is Solana's validator: its 4 rows came from the node's own message files (`solana.storage.ConfirmedBlock`, `solana.storage.Entries`, `solana.storage.TransactionByAddr` and `solana.wen_restart_proto`: ledger storage and the restart protocol), not from transactions a wallet signs, so it has neither those rows nor `CHAINMAP-QV` now. `bitbox02-firmware` names the same 3 chains, and its per-chain modules in `src/rust/bitbox02-rust/src/hww/api/` add 4 rows. `trustwallet-wallet-core` implements its chains in per-chain modules in `rust/chains/`, `rust/wallet_core_rs/src/ffi/` and `src/`, which give 84 rows; among them is Bitcoin Cash, which has no message file of its own, so it now names 44 chains instead of 43. Of the Cosmos SDK's message files only those of transactions and keys count now (`cosmos.tx`, `cosmos.crypto`), so the 8 rows read from the messages of its modules (authz, bank, base, distribution, gov, multisig, signing, and staking) go, as does the row of Greenfield's bridge messages (`greenfield.bridge`); both chains are still named. The engine matches 28 directories there to no chain in QSI's table, `Groestlcoin`, `THORChain`, `Waves` and `Zilliqa` among them; the report's coverage lists them, and they are not counted. `monero` and `trezor-firmware` read the same chains from the same rows as before.

The 8 bundles of the re-issue above (5 codebases and 3 English twins) were re-audited with it
later the same day, at their recorded commit, tree, language, risk profile and analyst decisions; every other bundle is
the one published on 24 November. Every inventory row that is not a chain's is as it was, and so is every finding of the
code itself but `CHAINMAP-QV`. The portfolio's figures move from 4,045 rows and 1,991 Shor-breakable to **4,120** and **2,066**, and those of the Bitcoin self-custody slice from 823 and 570 to **827** and **574**. Their advisory findings are as they were.

| codebase | chains before | after | inventory rows before | after | Shor-breakable before | after | findings before | after |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `agave` | 1 | **0** | 212 | **208** | 115 | **111** | 116 | **115** |
| `bitbox02-firmware` | 3 | **3** | 206 | **210** | 117 | **121** | 80 | **80** |
| `monero` | 1 | **1** | 137 | **137** | 99 | **99** | 43 | **43** |
| `trezor-firmware` | 11 | **11** | 113 | **113** | 74 | **74** | 11 | **11** |
| `trustwallet-wallet-core` | 43 | **44** | 398 | **473** | 293 | **368** | 29 | **29** |

## Re-issue, 2026-12-21: whose code a finding is in

Engine 1.44.1 recognises more of the code a repository pins from another project: a submodule whose relative URL
names another owner (`krux` pins embit as `../../diybitcoinhardware/embit`), dependency directories inside a declared
scope, the scripts Sphinx copies into `_static/`. As before, a finding whose every file is such code is informational,
its title beginning *In bundled third-party code*. Engine 1.44.2 reads the calls a wallet makes into embit
(`psbt.sign_with`, `HDKey.from_seed`, `ec.PrivateKey`, the BIP-340 methods), so the signing a wallet's own code does
through it stays a finding of that code, and engine 1.44.3 counts every advisory OSV.dev has in the summary of
development-only packages, not only the twenty a report lists for one package. The 3 bundles below
(2 codebases and 1 English twin) were re-audited with engine 1.44.3 on 21 December at their
recorded commit, tree, language and risk profile; every other bundle
is byte for byte the one published before. Each, before and after, is in
[reports/REISSUE-2026-12-21.md](reports/REISSUE-2026-12-21.md).

**`krux`** had 7 medium findings and has **2**: transaction signing in its own code (ECDSA: `src/krux/psbt.py` signs every input of a PSBT through embit, `src/krux/key.py` derives the HD root and signs messages) and the ECB versions of its encrypted backup format in `src/krux/kef.py`. The other 5 post-quantum findings (BIP-340 Schnorr in two roles, ECDH, ECDSA whose role the code does not show, and Liquid's Pedersen commitments) are all in embit and now informational, and the 2 findings in embit that analyst decisions had made informational before carry the same prefix now. Its analyst decisions were rewritten for this re-issue, because the notes of 29 October counted embit's rows as krux's, and the bundle's `triage.yaml` is the new file. The inventory gains 7 rows (101 → 108, all Shor-breakable): krux's own PSBT signature and, in embit, 2 ECDSA and 4 BIP-340 call sites; the 10 more parsed files are CMake and Make files, which repository audits read for the random-number check only since engine 1.41.3. Its development-only advisory roll-up counts **68** advisories (17 rated high or critical) where it said 41: filelock 3.25.2 has 36 at OSV.dev now and had 9 when the bundle was issued, and since engine 1.44.3 the roll-up counts the advisories a report does not list as well. A report lists 20 for one package, as its coverage section says: 15 of filelock's listed now were published by OSV.dev on 4 December, and 4 listed before are among those the list leaves out.

**`bitbox02-firmware`** had one medium finding that was not its own: the jQuery that lvgl's documentation ships in `_static/`, read as a non-cryptographic random-number generator. It is lvgl's, and now informational. The re-issue also reads more of the tree: since engine 1.41.1 the input limit, still spent on the project's own files before the pinned ones, takes the smallest files first, so the files that did not fit go from 512 to **21** and the parsed ones from 2,646 to **3,180**: 552 more, among them the mbedtls that `optiga-trust-m` vendors and the fork of secp256k1-zkp that `src/rust/bitbox-secp256k1` pins, and 18 of lvgl's largest files fewer, mostly fonts: the files the limit leaves out are now the largest ones, as the report says. No row went, and every one of the 157 it adds (100 Shor-breakable) is in code the project pins: 93 in mbedtls, 61 in secp256k1-zkp and 3 in the OpenSSL glue of `optiga-trust-m` and `cryptoauthlib`; the rows of its own code are as they were (93, 49 Shor-breakable). The 15 findings it adds are in that pinned code too, every one informational: ECB in mbedtls (8), 5 post-quantum findings of the pinned libraries, and 2 private-key blocks in mbedtls's `library/certs.c`, the library's test keys, masked in the report as every key is. Its critical and high findings are the 9 advisories of certifi, jinja2, and urllib3, as before, and the English twin reads the same.

The portfolio's figures move from 4,120 rows and 2,066 Shor-breakable to **4,284** and **2,173**, and those of the Bitcoin self-custody slice from 827 and 574 to **991** and **681**.

| codebase | engine before | parsed files | inventory rows | Shor-breakable | own-code rows | findings | medium | in bundled third-party code |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `bitbox02-firmware` | 1.39.0 | 2,646 → **3,180** | 210 → **367** | 121 → **221** | 93 | 80 → **95** | 54 → **53** | 7 → **23** |
| `krux` | 1.20.0 | 244 → **254** | 101 → **108** | 66 → **73** | 14 → **15** | 11 | 7 → **2** | 0 → **7** |

## Re-issue, 2026-12-22: development-only summaries in full

Engine 1.44.4 writes the summary of advisories in packages needed only for development or build in parts of at most
5,000 characters and names every package in it, and since engine 1.44.3 its count includes the advisories past the
twenty a report lists for one package version. Before 1.44.4 the engine kept the first 5,000 characters of a piece of
evidence and dropped the rest without a mark, so the SHA-256 the report showed was not the hash of the text it showed,
and the summary named at most 60 packages, then *… N more*. As published, the summary was cut that way in
`aave-v3-origin` and `arc-node`, stopped at 60 packages in `agave` and `noir`, and was whole but counted only the advisories it
listed in `lido-core` and `safe-smart-account`. These 6 codebases (7 bundles: `arc-node` is one bundle in both
studies) were re-audited with engine 1.44.4 on 22 December at their recorded commit, tree, language and risk profile;
every other bundle is byte for byte the one published before. Each, before and after, with every advisory that came or
went and the day OSV.dev published or changed it, is in [reports/REISSUE-2026-12-22.md](reports/REISSUE-2026-12-22.md).

The findings of the code itself are the same in all 6: the same rules on the same assets, with the same
severities. The summaries now list 1,251 advisory ids where the published ones showed 990, and count
1,322 where they said 1,129. Advisory findings rise in `lido-core` (79 → **98**), `noir` (39 → **46**), and `arc-node` (98 → **103**): OSV.dev published every advisory they gained
after the bundle was issued, between 29 November and 16 December, except one it published on
18 September and changed on 21 December; among them are critical advisories in cross-spawn 7.0.6 (`lido-core`) and vite 8.3.4 (`noir`). In
`lido-core`, 3 advisories of tar 6.2.1 that it listed are now among those its list
leaves out: OSV.dev has 25 for that version, and a report lists the first 20, as its coverage section says.

10 more inventory rows name noble-ciphers (`@noble/ciphers`), which the library registry knows since engine
1.30.0, in lock files of `lido-core`, `noir`, `safe-smart-account`, and `arc-node`. In `arc-node`, the 4 rows that named the Rust crate
`jsonwebtoken` after the Node library of that name are gone: since engine 1.40.0 a package is looked up among the
libraries of its own ecosystem first, and for the same reason the crate `ecdsa` is RustCrypto ecdsa, not the Python
package python-ecdsa, in 3 rows of `noir` and `arc-node`. None of these rows is Shor-breakable or the
codebase's own code. The parsed files gain build files (Makefiles, `*.mk` files, a `justfile`) in
`aave-v3-origin`, `agave`, `noir`, and `arc-node`, which repository audits read since engine 1.41.3 for the random-number check only. All
7 bundles are now signed three times: with Ed25519 and ML-DSA-65, which `verify.py` checks, and with
SLH-DSA-SHA2-256s, whose key is the bundle's `public_key_slhdsa.pem`; 6 of them carried only the first two.

The portfolio's figures move from 4,284 rows to **4,290**; the Shor-breakable stay 2,173, the Bitcoin
self-custody slice is as it was, and `arc-node`'s rows are too, so the figures the studies quote do not move.

| codebase | engine before | parsed files | inventory rows | findings | critical and high | advisory findings | development-only advisories counted | listed |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `aave-v3-origin` | 1.20.0 | 569 → **571** | 95 | 46 | 0 | 1 | 200 → **230** | 187 → **218** |
| `agave` | 1.39.0 | 1,287 → **1,290** | 208 | 115 | 4 | 104 | 216 → **241** | 159 → **223** |
| `lido-core` | 1.20.0 | 267 | 70 → **72** | 104 → **123** | 43 → **58** | 79 → **98** | 117 → **124** | 117 → **122** |
| `noir` | 1.20.0 | 782 → **783** | 68 → **71** | 44 → **51** | 12 → **14** | 39 → **46** | 175 → **239** | 166 → **237** |
| `safe-smart-account` | 1.20.0 | 74 | 30 → **31** | 6 | 0 | 1 | 176 → **208** | 176 → **190** |
| `arc-node` | 1.20.0 | 1,067 → **1,068** | 223 | 163 → **168** | 16 | 98 → **103** | 245 → **280** | 185 → **261** |

## Re-issue, 2026-12-24: work plans that named no target

Every report carries a work plan: what to move, to which algorithm, in what order. In 62 of the bundles that stood
here that plan was faulty. In 49 of them a step named no target at all, as in "Plan migration of Schnorr (BIP-340)
to  (or a hybrid scheme)", in 206 places; in the rest a sentence was broken in the middle, or RSA was sent to a signature
algorithm where it may just as well encrypt. The engine had done this since its first versions and 1.53.1 corrected it. No
finding and no inventory row depended on it. The 62 bundles were made again with engine 1.57.0 at the same
commit, tree, language and risk profile, and are signed three times (Ed25519, ML-DSA-65 and SLH-DSA-SHA2-256s). The other
19 are unchanged, byte for byte.

**Rows that were wrong.** Every inventory row that had not stood here before was read against its source (the protocol hosts
of `stellar-core` by comparison with `rs-soroban-env`, whose code they are), and then two random samples of the projects' own
rows, 516 in total. That also found errors in rows that stood here, and the engine was corrected before these
bundles were made. Of the 209 rows in the second sample, drawn from these bundles, none was wrong.

- Test contracts, benchmarks and modules that are built only for tests had been counted as product code: 151
  rows in `stellar-core` (93), `rs-soroban-env` (29), `zebra` (11), `aptos-core` (5), `orchard` (3), `besu` (3), `canton` (3), `trezor-firmware` (2), `halo2` (1), and `corda` (1).
- ElGamal over an elliptic curve had been filed as the ElGamal of OpenPGP, and so called deprecated, in
  `agave`, `coinbase-cb-mpc`, `aptos-core`, `xrpl-go`, and `xrpl-py`. It is EC-ElGamal; a quantum computer breaks both.
- libsodium's XChaCha20-Poly1305 files had been filed as XSalsa20-Poly1305 in `go-algorand` and `stellar-core`.

**What moved.** The portfolio goes from 4,290 inventory rows to **4,431** and from 2,173 Shor-breakable to
**2,239**, the ten-codebase slice from 991 and 681 to **1,081** and **710**. Most of what came is
code that was there all along and is read now: the secp256k1 keys behind alloy's signer crates (`foundry`, 18 to 47
Shor-breakable), the signing calls of `ripple-keypairs` and the algorithm they name (`xrpl-js`, 29 to 48), mbedtls's own names for AES, RSA
and ECDH (`bitbox02-firmware`, 367 to 430 rows), calls into `embit` (`seedsigner`, 3 to 8), and
the Soroban hosts of protocols 21 to 30 instead of 21 to 24 (`stellar-core`, 388 to 509 rows).

No critical or high finding in the projects' own code came. A rule rates the constant IV of `besu`'s RLPx frames high; the
analyst's decision makes it medium, because the protocol prescribes it and lists it among its known issues. One high finding
went: the private key in `sigstore-js` that was reported to the project in November. The project answered that nothing uses
the key and has removed the file; the report now records that. The one that remains is in `scroll`, as before. Medium findings
go from 356 to 370. Library advisories are OSV.dev's of 24 December, 1,197 instead of 1,121, the largest
part of the difference in `scroll`. `besu`, `hyperledger-fabric`, and `aptos-core` carry an analyst's decisions for the first
time; each is signed with its report and gives its reason.

**What is left out on purpose.** The engine can also map everything in a project that rests on the BN254 curve. That map is not
part of a public report, whether or not the project uses the curve; it is made for the project itself and given to it on
request. All 62 reports say so under what was not checked. Their inventories still name the curve where the code uses it.

The codebases whose inventory moved by five rows or more; before and after for all 62 bundles, with every finding that
came or went, are in [reports/REISSUE-2026-12-24.md](reports/REISSUE-2026-12-24.md):

| codebase | engine before | parsed files | inventory rows | Shor-breakable | findings of the code: critical / high / medium / low / info | advisory findings |
|---|---|---:|---:|---:|---|---:|
| `stellar-core` | 1.20.0 | 3,401 → **3,829** | 388 → **509** | 149 → **145** | 0 / 0 / 8 / 0 / 2 → **0 / 0 / 7 / 0 / 5** | 57 → **58** |
| `bitbox02-firmware` | 1.44.3 | 3,180 | 367 → **430** | 221 → **242** | 0 / 0 / 35 / 0 / 24 → **0 / 0 / 35 / 1 / 26** | 36 → **38** |
| `rs-soroban-env` | 1.20.0 | 252 → **129** | 68 → **39** | 31 → **11** | 0 / 0 / 7 / 0 / 0 → **0 / 0 / 5 / 0 / 1** | 30 → **21** |
| `foundry` | 1.21.0 | 757 → **759** | 100 → **128** | 18 → **47** | 0 / 0 / 6 / 2 / 1 → **0 / 0 / 6 / 2 / 2** | 43 → **49** |
| `xrpl-js` | 1.20.0 | 377 | 44 → **66** | 29 → **48** | 0 / 0 / 4 / 3 / 1 → **0 / 0 / 5 / 3 / 2** | 1 |
| `zebra` | 1.20.0 | 437 → **411** | 146 → **136** | 68 → **58** | 0 / 0 / 13 / 0 / 1 → **0 / 0 / 13 / 1 / 1** | 21 → **25** |
| `trezor-firmware` | 1.39.0 | 411 → **413** | 113 → **122** | 74 → **72** | 0 / 0 / 11 / 0 / 0 → **0 / 0 / 11 / 0 / 1** | 0 |
| `jade` | 1.20.0 | 733 → **747** | 149 → **157** | 112 → **115** | 0 / 0 / 16 / 0 / 6 → **0 / 0 / 18 / 0 / 7** | 1 |
| `scroll` | 1.21.0 | 385 → **401** | 93 → **101** | 10 → **15** | 0 / 1 / 6 / 3 / 33 | 228 → **243** |
| `embit` | 1.20.0 | 140 → **141** | 89 → **95** | 66 → **72** | 0 / 0 / 6 / 1 / 0 | 1 |
| `monero` | 1.39.0 | 1,117 → **1,169** | 137 → **143** | 99 | 0 / 0 / 39 / 0 / 2 → **0 / 0 / 39 / 1 / 2** | 2 |
| `trustwallet-wallet-core` | 1.39.0 | 1,695 | 473 → **479** | 368 → **371** | 0 / 0 / 10 / 0 / 2 → **0 / 0 / 10 / 0 / 3** | 17 |
| `xrpl-py` | 1.20.0 | 295 → **296** | 38 → **44** | 32 → **38** | 0 / 0 / 3 / 4 / 1 → **0 / 0 / 5 / 2 / 2** | 0 → **1** |
| `seedsigner` | 1.20.0 | 76 | 9 → **14** | 3 → **8** | 0 / 0 / 2 / 0 / 1 → **0 / 0 / 3 / 0 / 1** | 0 |
| `canton` | 1.20.0 | 3,315 → **3,310** | 77 → **82** | 37 → **42** | 0 / 0 / 9 / 4 / 4 → **0 / 0 / 10 / 4 / 6** | 0 |

## Correction, 2026-12-25: packages that three reports had not looked up

A report asks the OSV.dev database about every package that the project pins to one version. Three reports here missed some of
them. The dependency reader took a version that is followed by the hashes of its files (`Pillow==10.3.0` with `--hash=` lines
below it) for an open range, and it asked about a package that a project installs under a name of its own
(`npm:@openzeppelin/contracts@4.4.1`) by that name, which the database does not know. Engine 1.58.1 reads both. The three
bundles were made again with it, at the same commit, language and risk profile, and signed three times. Their inventories
are the same; only the version of PyCryptodome in `jade` lost a stray backslash that the old reader had left in it.

| codebase | packages asked about, before | after | new advisories | what the code shows |
|---|---:|---:|---:|---|
| `jade` | 156 | 187 | 10 | 7 do not apply. 3 concern the tools on the user's computer, not the device: the certificate list of `certifi` 2026.4.22 (medium) and two ways to stall `urllib3` 2.7.0 (low) |
| `lido-core` | 1,365 | 1,357 | 11 | none applies: the affected parts of OpenZeppelin Contracts 4.4.1 and 5.2.0 are not imported, or the fault ends in the same revert that the contract would make itself |
| `seedsigner` | 5 | 10 | 56 | none applies: 55 are about Pillow 10.3.0, which here opens only the device's own pictures, camera frames and QR images |

The count for `lido-core` fell because a package that its lock file lists a second time, as a patched copy, is now counted
once. Each advisory was read next to the code, and the decision stands in the signed report with its reason. In `lido-core`
the 5 findings about OpenZeppelin Contracts 3.4.0 and openzeppelin-solidity 2.0.0 were read the same way, one of them critical;
they do not apply either. For Pillow the report lists the 20 most severe advisories and names the total.

The new engine also chooses better which 20 it lists for a package that has more. Until 1.58.1 it took the first ones by
their id; now the most severe come first. In `lido-core` this concerns `tar` 6.2.1 with its 25 advisories: one rated high
is now listed instead of a lesser one.

The requirement and npm files of all reports here, 152 in number, were then read with the old and the new reader. In nine
other codebases the new one names a few more packages. OSV.dev had no advisory for any of them on 25 December, so those
reports stand as they are.

## Correction, 2026-12-25: developers' tools listed as vulnerable packages of a product

A report lists the published advisories of every package that ships with a product one by one. Packages that only the
developers run, such as test runners and linters, go into one summary. Eight reports here mixed the two:
**459 of the 1,248 advisories** they listed for the products, 13 rated critical and 190 high, belong to tools and test projects
that no user receives. In `matrix-js-sdk` that was all 5.

The fault was in the reading of two kinds of lock files. A `yarn.lock` lost the distinction as a whole when the project had
replaced one version through `resolutions`, and in its older format for everything that a package requires as optional, as in
`scroll`. A `pnpm-lock.yaml` kept it only for the packages that a manifest names. Engine 1.59.1 follows both files from
every package of the project. It also looks at what a bundler packs: a library that `package.json` files under
`devDependencies` stays in the product's list when the project's own code imports it. Two such libraries had been put into the
summary and are listed now: `i18next` 23.4.1 in `rabby` and `fabric` 4.6.0 in `signal-desktop`.

| codebase | advisories listed for the product, before | of them, of tools | after | set aside with a reason | open: critical | high | medium | low |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `lido-core` | 107 | 46 | 61 | 61 | 0 | 0 | 0 | 0 |
| `matrix-js-sdk` | 5 | 5 | 0 | 0 | 0 | 0 | 0 | 0 |
| `metamask-extension` | 94 | 83 | 34 | 19 | 0 | 2 | 11 | 2 |
| `noir` | 43 | 26 | 17 | 8 | 0 | 0 | 1 | 8 |
| `rabby` | 341 | 97 | 268 | 163 | 0 | 42 | 59 | 4 |
| `reown-appkit` | 393 | 117 | 335 | 302 | 0 | 13 | 18 | 2 |
| `scroll` | 228 | 52 | 176 | 106 | 0 | 2 | 11 | 57 |
| `signal-desktop` | 37 | 33 | 30 | 29 | 0 | 1 | 0 | 0 |

*Set aside* means that the advisory was read next to the code at the audited commit and does not apply, or, for the Go programs
of `scroll`, that they do not call the vulnerable function or are not built for the platform it concerns. The reason stands in
the signed report. An *open* one says that a version in the lock file has a published advisory and that nothing written here
rules it out. It does not say that the product can be attacked. Advisories without a rating count as low. The data are those
of OSV.dev on 25 December, so some advisories are newer than the reports they replace.

All reports here were compared with the lock files of their commits. No other one mixes the two.

## Update, 2026-12-28: `jade` after Blockstream's fix

The report of 25 December named three open advisories in the programs that Jade's users run on a computer. Blockstream
updated both packages on master the next day, in `64f351ba71de`: `certifi` 2026.4.22 to 2026.11.20 and `urllib3` 2.7.0 to
2.8.1. The reference PIN server got the same versions. The bundle is now made from master of 27 December, `2e8bb010d910`,
with engine 1.61.0, in the same language and risk profile, and signed three times.

The three advisories are gone and no other is open. The 6 that the report still names concern 4 packages of the PIN
server (Flask, Werkzeug, python-dotenv, setuptools). None applies to the way it uses them, and the signed report says why.
What a quantum computer would break has not changed: 18 findings on RSA, ECDSA, ECDH and Schnorr. The inventory went from
157 to 160 rows with the code that came in between the two commits.

It is the first report here with a section on what breaking the listed keys would take: published estimates of qubits and
time, each with its paper and its assumptions. The section names no year in which such a machine might exist.

## Re-issue, 2026-12-29: `nitro`, and seven serious findings that do not hold

The report on `nitro` that stood here from 28 October came from engine 1.2.0. Seven of its nine critical and
high findings do not hold. Four were wrong as they stood:

- **critical:** the notice that the crate `wee_alloc` may no longer be maintained. It reports no vulnerability, only that
  the crate has open issues, memory leaks among them. GitHub's advisory database rates it critical all the same, and
  engine 1.2.0 took that rating over. It is informational now.
- **high:** a TLS certificate check switched off in `arbnode/dataposter/config/config.go`. The line belongs to
  `TestDataPosterConfig`, which tests use; the default configuration in the same file keeps the check on.
- **high, twice:** two denial-of-service advisories of go-ethereum 1.16.2, fixed in 1.16.8. `go.mod` names that version
  and replaces it with the fork in the submodule `go-ethereum`, which is at 1.17.4 there, so 1.16.2 is never built.
  A medium and two informational findings were wrong for the same reason.

Three more name a version that does stand in a lock file, in code that is not compiled or not run:

- **high, twice:** denial of service in `quinn-proto` 0.11.14. Only `reqwest` asks for it, and only with its HTTP/3 feature,
  which would bring the crate `h3` into the same lock file. No `h3` is there: Cargo writes such a crate into the lock file
  without building it.
- **high:** an advisory of `tar` 0.4.44. The crate is a build dependency of the wasmer fork, used in one function that unpacks
  V8, and the feature that function belongs to is off.

Whoever quoted that report should take this one instead. The other two, in `ruzstd` 0.8.2 and `p3-challenger`, are in it
with the same severity. The bundle is a new audit of the same commit with engine 1.62.1. Earlier re-issues had left `nitro` out because
its scope was never recorded; it is known now and in the report: 103 paths of the repository, without its 14 submodules.
Of the 1,038 files parsed in October, 1,004 are parsed again, byte for byte the same; 34 test helpers and
benchmarks no longer count as product code, and 4 Makefiles are read for the random-number check.

Advisory findings rise from 62 to **273**: OSV.dev is asked about all 2,426 pinned packages, where the old
report stopped at the first 1,000, and two months of advisories have come in. 155 of them are informational by analyst
decision, each with its reason in the bundle's `triage.yaml`: 87 are in npm packages of the documentation site, 26 name
Go packages the node does not compile in (17 of them SSH and OpenPGP in `golang.org/x/crypto`), 7 concern DTLS and
4 gRPC servers, neither of which the node starts, 15 are in `quinn` and 4 in `tar` as above, and 12 need DNSSEC
validation, which `hickory` is built without here. Four high findings remain: `klauspost/compress` 1.17.8, `ruzstd` 0.8.2 and 0.8.3,
and `p3-challenger`. For these the report names the version and says that it is not known whether the code is reached.

The inventory knows more names than in October: 13 more ECDSA rows and 47 more Keccak-256 rows, mostly calls into
go-ethereum's `crypto` package, and 4 hybrid rows, TLS configurations that leave the key exchange to Go's default,
X25519MLKEM768 since Go 1.24. The portfolio's figures move from 4,503 rows and 2,290 Shor-breakable to **4,565** and
**2,303**, and hybrid rows from 13 to **17**; the Bitcoin self-custody slice and the studies do not move. Every
finding that came or went is in [reports/REISSUE-2026-12-29.md](reports/REISSUE-2026-12-29.md); this re-issue changed no other
bundle.

| codebase | engine before | parsed files | inventory rows | Shor-breakable | findings | critical | high | advisory findings |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `nitro` | 1.2.0 | 1,038 → **1,008** | 108 → **170** | 13 → **26** | 70 → **282** | 1 → **0** | 8 → **4** | 62 → **273** |

## Correction, 2026-12-29: serious advisories that do not apply, and the wrong commit of `agave`

A report lists the published advisories of every package version in the lock files, with the rating the advisory database
gives them. Whether they concern the project is another question, and eight reports on Rust projects left it open for 40 of
their 42 advisories rated critical or high. Each of the 42 has now been read next to the code of the audited commit, and
**36 of the 42 do not apply**, all 5 critical ones among them:

| codebase | rated critical or high | in no build | not used that way | open |
|---|---:|---:|---:|---:|
| `arc-node` | 16 | 0 | 12 | 4 |
| `cairo` | 8 (2 critical) | 2 | 6 | 0 |
| `foundry` | 3 (1 critical) | 0 | 3 | 0 |
| `librustzcash` | 2 | 0 | 2 | 0 |
| `rage` | 6 (2 critical) | 0 | 6 | 0 |
| `scroll` | 2 | 0 | 0 | 2 |
| `zebra` | 2 | 2 | 0 | 0 |
| `zingolib` | 3 | 0 | 3 | 0 |

*In no build:* Cargo also writes an optional package into `Cargo.lock` when nothing but a weak feature names it
([rust-lang/cargo#10801](https://github.com/rust-lang/cargo/issues/10801)), and then no build compiles it. `reqwest` brings
`quinn-proto` into the lock files of `cairo`, `scroll` and `zebra` like that. Engine 1.62.3 follows the features through the
crates.io index and marks such advisories. *Not used that way:* the advisories on `zip` are about unpacking an archive to
disk, which `cairo` and `rage` never do, and about its stream reader, which `foundry` does not use; the DNSSEC code of `hickory` is not
compiled into `arc-node`; the TLS clients of `librustzcash` and `zingolib` check no revocation lists. The reason stands under each advisory in the
signed report, and all of them are in [reports/CORRECTION-2026-12-29.md](reports/CORRECTION-2026-12-29.md). Another 39 advisories
with a medium, low or missing rating were set aside for the same reasons.

The other 6 stay open. In `arc-node` they are `libp2p-quic` 0.13.0, `quinn-proto` 0.11.15 and two in `yamux` 0.13.8; its version 0.9.0
of 3 December has moved past all of them. In `scroll` they are `klauspost/compress` 1.17.9 and `golang-jwt` 4.5.0, and its programs call
the affected functions. *Open* means that the version in the lock file is affected and that nothing read here rules it out.
It does not say that the project can be attacked. These bundles were made again at the same commits, in the same language and
risk profile, and their inventories did not change by a row.

**`agave`.** The bundle on Solana's validator named commit `7700cb3128c1` of `anza-xyz/agave`. That is the last commit of
`solana-labs/solana`, the archived repository `agave` was forked from, and the code in it is that of 22 March 2024. GitHub shows
the commit under both names, because a fork shares its commits with the original. The mistake was made here on 25 October and
every re-issue kept it. The bundle is now made from `agave`'s master of 24 December 2026:

| | commit | parsed files | inventory rows | Shor-breakable | post-quantum | findings | critical and high |
|---|---|---:|---:|---:|---:|---:|---:|
| until now | `7700cb3128c1` | 1,288 | 211 | 113 | 0 | 116 | 4 |
| now | `f38fae587587` | 1,336 | 216 | 128 | 0 | 35 | 0 |

The four high advisories left with the package versions they named. That the validator has no post-quantum algorithm was
true of the old code and is true of today's. Every other figure for `agave` in texts here dated before 29 December 2026 belongs
to the code of March 2024. The commits behind the other bundles were checked as well: each is on a branch or a tag of its project.
The portfolio's figures move from 4,565 rows and 2,303 Shor-breakable to **4,570** and **2,318**.

## Institutional ledgers and bank-facing platforms

A separate study, kept out of the totals above: Canton, Arc, Hyperledger Fabric and Besu, Corda and the Open Bank
Project, seven signed bundles in `studies/institutional/`. Canton already signs with ML-DSA-65 and Arc verifies
SLH-DSA, but none of the seven encrypts with ML-KEM in its own code; Fabric gets hybrid TLS only from the Go
toolchain's default. See [reports/INSTITUTIONAL-LEDGERS-2026-11-06.md](reports/INSTITUTIONAL-LEDGERS-2026-11-06.md).

A second study compares five layer-1 networks' announced post-quantum plans with their code (Algorand, Aptos,
Stellar, Arc, Solana; bundles in `studies/l1/`): Falcon, SLH-DSA and ML-DSA verifiers and opt-in accounts exist, and
every consensus key set is still classical. See [reports/L1-PQ-PLANS-VS-CODE-2026-11-06.md](reports/L1-PQ-PLANS-VS-CODE-2026-11-06.md).

A third study reads the XRP Ledger stack for XRPL-Standards discussion 295, which proposes ML-DSA-44 under a
`Quantum` amendment: rippled (`develop` and `xrplf/quantum`), xrpl.js, xrpl-py, xrpl4j, xrpl-go, validator-keys-tool
and Ledger's XRP app, eight bundles in `studies/xrpl/`, each also co-signed with ML-DSA-65 (`python3 verify.py
studies/xrpl/*`). 241 inventory rows, 190 Shor-breakable; the 13 post-quantum rows are all on rippled's
`xrplf/quantum` branch. Two things the proposal does not cover yet: Confidential MPT balances (XLS-0096) sit on the
ledger as EC-ElGamal ciphertexts on secp256k1, readable by whoever first breaks the key with a quantum computer, and
validator-keys-tool has no post-quantum key type. See [reports/XRPL-PQ-INVENTORY-2026-11-21.md](reports/XRPL-PQ-INVENTORY-2026-11-21.md).

## A federal mandate now describes this method

OMB **M-26-15** of 24 June 2026 asks agencies to build "a dynamic, continuously updated inventory of all
cryptographic assets" using "Software Composition Analysis (SCA) to analyze Software Bills of Materials (SBOMs),
Static/Dynamic Application Security Testing (SAST/DAST) to find cryptographic functions in code, and network
scanners to detect protocols and cipher suites", feeding "a central Cryptographic Bill of Materials (CBOM)".
These bundles use two of those three methods and **declare the third**: live network probing is listed under
`not_checked` in every report, because each audit runs offline. Every bundle carries a CycloneDX `cbom.cdx.json`
— while noting that the *minimum elements* of a CBOM are still unpublished, due from CISA and NIST around
19 March 2027, so nobody can claim conformance to them yet.

The memorandum's algorithm table names seven quantum-vulnerable algorithms and then adds "Other non-PQC
Asymmetric Algorithms". Measured here, **38% of the 2,318 Shor-breakable rows fall only under
that catch-all**, across 19 distinct algorithms, the largest being Ed25519 — which the memorandum never
names. A tool built from the seven named algorithms finds RSA and ECDSA and misses the cryptography modern
systems are actually built from. The full mapping, and the one gap this exercise found in my own registry (MQV,
the seventh named algorithm, which had no entry), are in
[reports/FEDERAL-CBOM-2026-10-30.md](reports/FEDERAL-CBOM-2026-10-30.md) (also
[in English](reports/FEDERAL-CBOM-2026-10-30.en.md)).

On 27 October 2026 NIST published **IR 8547 in final form**, stricter than its 2024 draft: ECDSA, EdDSA, RSA and
Diffie-Hellman are now deprecated after 2030 at every key size, not only at 112 bits. Measured here, that puts a
2030 milestone on **413 rows the draft left alone until 2035** — standard Ed25519, P-256, P-384, RSA-3072
and up — and says nothing at all about the 623 secp256k1 rows, a curve NIST never approved; with the
513 rows in families no NIST standard covers, about half of the exposure here (1,136 of 2,318 rows) sits outside NIST's dates.
The split is section 3 of the same report.

## The CBOM files

Every bundle has a `cbom.cdx.json`: the cryptographic inventory of that audit as a CycloneDX 1.7 CBOM. There are
**81 files** here, with 2,101 components and 6,883 places in the code.

One component stands for one thing:

- an algorithm with its parameter set (`ECDSA-secp256k1`, `SHA-256`), a protocol, a certificate or a public key, as a
  `cryptographic-asset`;
- a crypto library, as a `library` with its package URL. It has a version only when a file pins one.

`evidence.occurrences` lists the places: path, line and what was found there. `metadata.component` names the repository
and the audited commit. `dependencies` links a certificate to its key, and a key to its algorithm.

Two limits apply. A component means that the code names the algorithm, not that a running program uses it. And
`compositions` says `unknown`, because a static scan cannot promise a complete list; what a report left out is in its
`not_checked`.

The engine that reads the code is not published. The CBOM files are, under the MIT licence, and `bundle.sig.json`
covers each of them.

All of them were written again on 25 December 2026 from the stored inventories, and the bundles were signed anew. This
changed no report; 10 were
corrected since for other reasons (see below). Until then every inventory row was a component of its own, and libraries, certificates and
keys were typed as algorithms: the file of `trustwallet-wallet-core` listed ECDSA 192 times.

## A check any project can run: does your scanner have a word for this cryptography?

An inventory can fail in a way that looks exactly like a clean result. Not a crash and not a parse error: the
scanner opens every file, recognises nothing, and reports that the code holds no quantum-vulnerable cryptography.

That happened here, on the worst possible target. `zcash/orchard` — the protocol whose Balance property rests
entirely on discrete logarithms in the Pallas group — measured **one inventory row (AES-256) and zero
Shor-breakable rows**. The registry had no entry for Sinsemilla, RedDSA, Halo 2 or Poseidon, so there was no word
in the vocabulary for any of it. With four entries added the same commit measures 69 rows and 41.

`zk-vocabulary.py` is the generalisable half, carrying that vocabulary and nothing else of this project. No
dependencies, no network, no `git`.

```
python3 zk-vocabulary.py --repo /path/to/checkout     # what is actually in this tree
python3 zk-vocabulary.py --against results.sarif      # ...and what your scanner failed to report
python3 zk-vocabulary.py --self-test                  # check the patterns before trusting their silence
```

It is careful about two things that a grep is not. It says **what** a quantum adversary breaks: for a commitment
that is *binding*, not hiding — a Pedersen commitment hides amounts information-theoretically, so committed values
stay secret against any computer, while a quantum adversary can open one to a different value, which is forged
supply rather than lost privacy. For a proof system it is *soundness*: accepted proofs of false statements. And it
reports **Poseidon as not Shor-breakable**, because its hardness is not group hardness; filing it under Shor would
overstate the risk as badly as missing Sinsemilla understated it.

Exit status 1 when the tree holds a primitive your tool did not report. `test-zk-vocabulary.sh` runs 14 cases,
four against freshly cloned real repositories, including the one that matters: fed the literal output this
scanner produced for `zcash/orchard` — `["AES-256"]` — it names all five primitives that were missed.

The defects behind every figure in this file, with the before-state archived, are in
[reports/FIXES-2026-10-30.md](reports/FIXES-2026-10-30.md) (also
[in English](reports/FIXES-2026-10-30.en.md)).

## A check any project can run: do your pinned submodules reach your tools?

`submodule-scope.py` is the generalisable half of the defect described above, written so it has nothing to do
with this repository or its scanner. No dependencies, no network, no `git` subprocess — it parses `.gitmodules`
itself, so it works on an exported tree too. Exit status 0 when nothing is wrong and 1 when something is.

```
python3 submodule-scope.py                           # are the pinned submodules even populated?
python3 submodule-scope.py --against results.sarif   # and did your tool actually read them?
python3 submodule-scope.py --against parsed.txt --scope src include
python3 submodule-scope.py --json
```

It catches two silent failures, both of which make a security tool report a clean result for code it never
opened. **A shallow clone leaves submodules empty** — `git clone --depth 1` without `--recurse-submodules` gives
you empty directories, a scanner finds nothing in them and says nothing about it, and CI is where this happens
because CI is where shallow clones live. **And a skip list can override a declared scope**: a scanner whose
directory-skip list contains `vendor` will skip `vendor/embit` even when the scope named it, and if it skips
before counting, the report never mentions what it declined. The first cost this project a reading of 7
inventory rows instead of 93; the second, 13 instead of 98.

`--against` takes a SARIF file, a JSON array or object with a `files`/`inputs` list, or one path per line — so
it works with whatever your tool already emits. In GitHub Actions:

```yaml
- uses: actions/checkout@v4
  with:
    submodules: recursive          # without this the next step tells you why it matters
- run: python3 submodule-scope.py
# after your scanner has run:
- run: python3 submodule-scope.py --against results.sarif
```

One exception, which the first published version got wrong: a submodule the project declares `update = none`
is one git itself leaves out of a default checkout — `git clone --recurse-submodules` skips it — so an empty one
is reported but is not a failure. Until 2026-11-02 the tool called SeedSigner's `seedsigner-screenshots` EMPTY
and would have failed CI for a checkout that was exactly as its maintainers intended. Only the empty case is
excused: once such a submodule is checked out, it gets the same checks as any other.

`test-submodule-scope.sh` is its test suite, 19 cases, and six of them are not synthetic. Two clone `embit` the
way CI clones — shallow, no submodules — and require the tool to catch the empty `secp256k1-zkp`, then
materialise the submodules and require it to pass. Four build a superproject with real git, offline, and hold
the tool to what git actually does with `update = none`.

## A check any validator operator can run: is the signing history in your backup older than the one in use?

`tools/leafcheck/leafcheck.py` compares the files of validator keys that an operator points it at.

- **Today's BLS keys.** A client avoids slashing by its own record of what a key has signed. Any copy of that record is
  out of date after the next attestation, and a signer restored from it may sign a second message for the same slot or
  epoch. The tool says which copy is behind and by how much, and shows signatures that contradict each other. It reads
  the exports all clients make (EIP-3076) and the own records of Lighthouse, Nimbus, Teku, Grandine and
  Prysm's minimal store, and text dumps (`pg_dump`) of the PostgreSQL database behind Web3Signer (tried on the real
  Web3Signer 26.12.0 with made-up keys).
- **The leanXMSS keys drafted to replace them.** Such a key signs once at each leaf of a tree; two different messages on
  one leaf can make its signatures forgeable. The tool finds a second keystore, an old export or a run on a test network
  that a signer cannot see by itself.
- **The request that registers the new key (EIP-8483), before it is sent.** Its proof is verified the way the contract
  will do it, and the mistakes the contract does not catch are reported.
- **The call to a staking module of Lido (LIP-46, still in work), before it is sent.** It names each validator by the number of
  its key, and one wrong number or proof stops every registration in the call. The tool checks it against the list of the
  operator's keys, says what would be refused and why, and which keys have no request yet.
  For those who build such calls, [`tools/leafcheck/lido/`](tools/leafcheck/lido/) has test calls with the answer that Lido's
  contracts give to each.
- **The contract's log, after the request is sent.** A transaction that succeeds does not show that a request counts: the last
  one from the validator's withdrawal address does. `save_log.py` saves the log from the operator's own node. The tool says for
  each validator whether the key registered last is one that its signer holds, and which validators have none.

```
python3 tools/leafcheck/leafcheck.py /path/to/validators /path/to/backup /path/to/exports
python3 tools/leafcheck/leafcheck.py --counts /path/to/validators /path/to/backup   # numbers only, safe to share
python3 tools/leafcheck/save_log.py http://127.0.0.1:8545 pq-log.json   # the contract's log, after sending
```

One file, no dependencies, no network, no password: it only reads. `save_log.py` is a second file and asks nobody but the
node you name. The files of leanXMSS keys follow drafts (ERC-8519,
EIP-8310, EIP-8559); ethstaker-deposit-cli writes them for development networks. Requests are read for the EIP-8483 draft of
29 December 2026 and for the version of 18 December, which some development networks still run. The addresses of the
contracts are provisional: the authors of the draft say that they will choose the final ones when the audits are complete.
On 30 December no version was found on mainnet, Hoodi or Sepolia. Lido's adapters are on mainnet since that day, but they
work only after a vote of the DAO.
Versions before 0.5.2 know older addresses only. The full list and the
limits are in [tools/leafcheck/README.md](tools/leafcheck/README.md).

## Layout

```
PUBLIC-KEY.pem     the one key that signed every bundle
PUBLIC-KEY-MLDSA.pem  the ML-DSA-65 key of the post-quantum co-signatures (from 13 November 2026)
verify.py          standalone verifier (Ed25519 and ML-DSA-65)
mldsa65-kat.json   NIST ACVP test vectors for verify.py --self-test
readiness.py       BIP-360 / BIP-361 readiness, measured from the bundles
submodule-scope.py are your pinned submodules populated, and did your tools read them?
test-submodule-scope.sh  its tests, including two against a real repository and four against git
tools/leafcheck/   do the copies, backups and signing histories of one validator key contradict each other?
audits/<name>/     report.json · report.md · report.html · report.pdf · cbom.cdx.json
                   report.sarif.json · bundle.sig.json · report.sig.json · public_key.pem
                   (+ public_key_mldsa.pem where co-signed)
                   brief.en.md · brief.ru.md (+ pdf)
studies/<study>/<name>/  bundles of the separate studies (institutional, l1, xrpl), same layout,
                   kept out of the totals on this page
reports/           the write-ups: re-audits, triage, adoption survey, scope-and-recall study,
                   the BIP-360/361 readiness analysis and the studies
```

`audits/` holds 61 directories but **53 distinct codebases**: 7 of them
(`bitbox02-firmware-en`, `bitgo-mpc-en`, `coinbase-cb-mpc-en`, `fireblocks-mpc-lib-en`, `librustzcash-en`, `trezor-firmware-en`, `trustwallet-wallet-core-en`) are English renderings of an audit also present in Russian, and
`trezor-vendored-crypto` is a sub-audit of a vendored directory inside `trezor-firmware`. Totals on this page
exclude all 8 so nothing is counted twice.

## The Bitcoin self-custody slice

Ten codebases, **1,084 inventory rows, 712 Shor-breakable**. This is the slice cited in grant
applications, so it is here in full.

| codebase | upstream | commit | files | inventory rows | Shor-breakable | post-quantum |
|---|---|---|---:|---:|---:|---:|
| `bitbox02-firmware` | BitBox (Shift Crypto) | `ae548ef4e40f` | 3180 | 430 | 242 | 0 |
| `jade` | Blockstream (Jade) | `2e8bb010d910` | 759 | 160 | 117 | 0 |
| `libwally-core` | Blockstream (libwally) | `374df231d054` | 256 | 110 | 86 | 0 |
| `krux` | Krux (selfcustody) | `9b3a4314a205` | 254 | 109 | 73 | 0 |
| `trezor-firmware` | SatoshiLabs (Trezor) | `72489948b3c4` | 413 | 122 | 72 | 9 |
| `rust-secp256k1` | rust-secp256k1 | `fe8b3bec962f` | 124 | 49 | 48 | 0 |
| `secp256k1` | Bitcoin Core (libsecp256k1) | `1b4181f93f7a` | 96 | 40 | 39 | 0 |
| `rust-bitcoin` | rust-bitcoin | `f127ba2ae14e` | 125 | 49 | 26 | 0 |
| `seedsigner` | SeedSigner | `ada81cde050e` | 76 | 14 | 8 | 0 |
| `bdk` | Bitcoin Dev Kit | `f2528da88b10` | 44 | 1 | 1 | 0 |

Two things this slice shows that no single-repository audit does. **The same cryptography lives in three
different places**: Jade vendors libwally's C source in-tree, Krux pins `embit` as a git submodule, and
SeedSigner pins the same `embit` as a hash-locked PyPI release — so an audit that does not follow the pin reports
a Bitcoin signer as clean. And **the three most-recommended hardware signers have diverged**: Trezor ships
working post-quantum code, including SLH-DSA in its boot header beside Ed25519, while BitBox02 and Jade ship
none.

## Everything, by inventory size

| codebase | upstream | commit | files | inventory rows | Shor-breakable | post-quantum |
|---|---|---|---:|---:|---:|---:|
| `trustwallet-wallet-core` | Trust Wallet | `adf80f8bac98` | 1695 | 479 | 371 | 0 |
| `bitbox02-firmware` | BitBox (Shift Crypto) | `ae548ef4e40f` | 3180 | 430 | 242 | 0 |
| `agave` | Anza (Solana) | `f38fae587587` | 1336 | 216 | 128 | 0 |
| `nitro` | Offchain Labs (Arbitrum) | `ccc5c828d9ea` | 1008 | 170 | 26 | 0 |
| `jade` | Blockstream (Jade) | `2e8bb010d910` | 759 | 160 | 117 | 0 |
| `librustzcash` | Electric Coin Company (Zcash) | `8672a4b2d60f` | 333 | 144 | 23 | 0 |
| `monero` | Monero | `3fd0f88c20f5` | 1169 | 143 | 99 | 0 |
| `zebra` | Zcash Foundation | `147a6a8bf7d3` | 411 | 136 | 58 | 0 |
| `foundry` | Foundry (Paradigm) | `7f0a409a5c20` | 759 | 128 | 47 | 0 |
| `trezor-firmware` | SatoshiLabs (Trezor) | `72489948b3c4` | 413 | 122 | 72 | 9 |
| `bitwarden-sdk` | Bitwarden | `25b6c8c3860a` | 1625 | 120 | 13 | 5 |
| `reown-appkit` | Reown (ex-WalletConnect) | `8f9f39f1dfe0` | 1246 | 117 | 61 | 0 |
| `ethers-js` | ethers.js project | `3ea4c226dd0b` | 759 | 116 | 43 | 0 |
| `libwally-core` | Blockstream (libwally) | `374df231d054` | 256 | 110 | 86 | 0 |
| `coinbase-cb-mpc` | Coinbase | `0b716706f998` | 174 | 109 | 94 | 2 |
| `krux` | Krux (selfcustody) | `9b3a4314a205` | 254 | 109 | 73 | 0 |
| `scroll` | scroll | `3046bbd18a6a` | 401 | 101 | 15 | 0 |
| `bitgo-mpc` | BitGo | `3c892fd6a388` | 271 | 99 | 73 | 0 |
| `rustls` | rustls project | `84bf9eaa9857` | 120 | 97 | 22 | 0 |
| `aave-v3-origin` | Aave DAO | `8305565ae342` | 571 | 95 | 11 | 0 |
| `embit` | embit (SeedSigner, Krux) | `2b375a33bd89` | 141 | 95 | 72 | 0 |
| `fireblocks-mpc-lib` | Fireblocks | `00ae08b7f1bd` | 123 | 93 | 89 | 0 |
| `rabby` | Rabby Wallet (DeBank) | `663c0e80e9f6` | 1696 | 84 | 37 | 0 |
| `zingolib` | Zingo Labs | `81d799775f11` | 201 | 82 | 3 | 1 |
| `lido-core` | Lido | `2bd532298d85` | 267 | 74 | 10 | 0 |
| `noir` | Aztec / Noir | `5c98fecd3fe6` | 782 | 71 | 7 | 0 |
| `orchard` | Electric Coin Company (Zcash) | `616a669df8c9` | 46 | 64 | 40 | 0 |
| `halo2` | Electric Coin Company (Zcash) | `3442dd33754a` | 99 | 62 | 44 | 0 |
| `openpgpjs` | OpenPGP.js project | `8bc35df48879` | 108 | 62 | 32 | 6 |
| `cairo` | StarkWare | `68a61f6c6251` | 672 | 61 | 25 | 0 |
| `metamask-extension` | MetaMask (Consensys) | `d2db7ee9a19b` | 4856 | 60 | 14 | 0 |
| `sapling-crypto` | Electric Coin Company (Zcash) | `88a7946b4a30` | 37 | 56 | 39 | 0 |
| `frost` | Zcash Foundation | `0966bd1529aa` | 60 | 53 | 30 | 0 |
| `rust-bitcoin` | rust-bitcoin | `f127ba2ae14e` | 125 | 49 | 26 | 0 |
| `rust-secp256k1` | rust-secp256k1 | `fe8b3bec962f` | 124 | 49 | 48 | 0 |
| `zcash-android-wallet-sdk` | Electric Coin Company (Zcash) | `a95780ac00e0` | 317 | 48 | 7 | 0 |
| `zcash-swift-wallet-sdk` | Electric Coin Company (Zcash) | `4895ee058da9` | 207 | 44 | 3 | 0 |
| `rage` | str4d (rage / age encryption) | `b5b68c4f4f7e` | 54 | 43 | 13 | 3 |
| `secp256k1` | Bitcoin Core (libsecp256k1) | `1b4181f93f7a` | 96 | 40 | 39 | 0 |
| `safe-smart-account` | Safe | `247b8ce3bdbf` | 74 | 31 | 3 | 0 |
| `signal-desktop` | Signal Messenger | `17502b9d1a9e` | 2199 | 29 | 5 | 4 |
| `tachyon` | Tachyon (Zcash) | `6cdaebccf147` | 58 | 25 | 10 | 0 |
| `bdk-wallet` | Bitcoin Dev Kit (bdk_wallet) | `09c677305139` | 28 | 14 | 11 | 0 |
| `seedsigner` | SeedSigner | `ada81cde050e` | 76 | 14 | 8 | 0 |
| `rustcrypto-rsa` | RustCrypto project | `f96c4b5d629a` | 35 | 11 | 6 | 0 |
| `sigstore-js` | Sigstore project | `769a53d87132` | 181 | 11 | 4 | 0 |
| `lightwalletd` | Electric Coin Company (Zcash) | `4abfe9cd7b9b` | 35 | 9 | 3 | 0 |
| `matrix-js-sdk` | Matrix.org Foundation | `61b08bd037a3` | 240 | 9 | 1 | 0 |
| `reddsa` | Zcash Foundation | `04e973bcf8d4` | 15 | 9 | 4 | 0 |
| `zodl-android` | Zodl (ex-Zashi, ECC) | `229dd3bff749` | 1597 | 8 | 3 | 0 |
| `pasta-curves` | Electric Coin Company (Zcash) | `e3c0f0246f56` | 36 | 7 | 7 | 0 |
| `bdk` | Bitcoin Dev Kit | `f2528da88b10` | 44 | 1 | 1 | 0 |
| `lottery-demo` | Демо-клиент | — | 1 | 1 | 0 | 0 |

One row has no commit and that is not an omission: `lottery-demo` is a single-file demonstration audit of a
529-byte `Lottery.sol` with no upstream repository, kept here because the portfolio totals quoted elsewhere
include it. It is the only entry in this repository that is not an audit of real upstream code.

## What this is not

- **Not a cryptographic review** of any implementation, and not a claim that any of these projects is weak.
- **Not a vulnerability report.** An inventory says a primitive is present and where, not that it is used
  wrongly. Where a finding is a defect rather than an inventory row, the report says which.
- **Not a full reachability analysis.** Since 24 November a dependency advisory in Go code is traced by govulncheck
  from the product's packages to the affected functions; elsewhere it is judged by imports and names, and one that
  cannot be settled that way stays open for review and says so. A finding in the audited code itself is not traced to
  an entry point.
- **Not a migration implementation.** Signature schemes change by consensus and by maintainers, not by a scanner.

## Known limits, and mistakes of mine that these numbers survived

Stated here rather than left for you to find.

**The tool is AI-assisted; the decisions are not.** The scanner proposes candidate rows and every one is decided
against the real source by hand before anything ships — most recently 75 findings across six codebases, each with
a written decision and its reason, 57 confirmed and 18 not applicable. The reports carry their own measured
false-positive history, including a case where **9 of 11 "high" findings proved false and were retracted**.

**Two failures of method, caught by measurement and now pinned by tests.** Blockstream Jade first measured 7
inventory rows and no secp256k1 at all, because a shallow clone leaves git submodules empty and all of Jade's
cryptography lives in one; materialised, it is 110 rows and 74 Shor-breakable. Krux measured 13 rows and a single
ECDSA row, because the scanner's own directory-skip list silently overrode the audit scope that named
`vendor/embit`, and did so before counting anything, so the report never mentioned what it had declined; read
correctly, Krux is 109 rows and 73 Shor-breakable. A census then compared every stored audit's declared
`.gitmodules` paths against the files its own signed bundle says it parsed and found **18 in-scope submodules
that had never reached the scanner at all**. Both rules are now enforced by the runner and pinned by tests.

**Any portfolio total here is a floor,** not a ceiling: at least one audited repository still has unmaterialised
submodules and has not been re-run.

**Key material is never stored.** Where a secret-like string is found, the report records the file, the line, a
SHA-256 of the line and the fact of the match — the value is replaced with `[REDACTED BY QSI]`. You can see this
in `audits/rustls/report.md`, where the findings point at the project's own BoGo test-suite key files: the PEM
header is shown, the key bytes are not, and the report states that the value was not retained.

## Licence

`verify.py` and the repository's own tooling: MIT. The reports may be read, redistributed and quoted freely; if
you quote a figure, please quote the commit beside it, because the figure belongs to that commit.

## Contact

Open an issue here, or reach me as `AlekseyKoks-in`. If you maintain one of these projects and a row looks wrong,
that is the most useful message I can get — the two corrections above both began as a number that looked wrong.

---

# По-русски

Подписанные комплекты аудита (61) по **53 кодовым базам**: машиночитаемая инвентаризация
криптографических примитивов — какой алгоритм, где, для чего, и что с ним делает квантовый компьютер. Всего
**4 570 строк инвентаризации**, из них **2 318 ломает алгоритм Шора**, и **30 уже
постквантовых**; разобрано **31 370 файлов**.

Каждый комплект привязан к коммиту апстрима, несёт подпись Ed25519 и CBOM в формате CycloneDX и сделан до того,
как кто-либо за это заплатил. Смысл публикации в том, что ни одной цифре выше верить не нужно.

**CBOM.** `cbom.cdx.json` в каждом комплекте — инвентарь этого аудита в формате CycloneDX 1.7. Файлов 81, компонентов в
них 2 101, мест в коде 6 883. Один компонент — одна вещь: алгоритм с набором параметров, протокол, сертификат, ключ
или библиотека с адресом пакета. Места лежат в `evidence.occurrences`. Компонент означает, что код называет алгоритм, а
не что программа им пользуется. Движок, который читает код, не опубликован; файлы CBOM открыты под лицензией MIT.
25 декабря 2026 года все они записаны заново из сохранённых инвентарей, а комплекты подписаны заново; отчётов это не
изменило (10 исправлены позже по другим причинам, см. ниже).

**Проверка:** `python3 verify.py --self-test`, затем `python3 verify.py`. Зависимостей нет, сети не требуется.
Проверяльщик заново считает хеши всех файлов, перечисленных в подписи, проверяет подпись Ed25519 над подписанным
payload и сверяет ключ каждого комплекта с `PUBLIC-KEY.pem` в корне. Ed25519 реализован в нём дважды —
самостоятельно и через пакет `cryptography`, если тот установлен, — и **обе реализации должны совпасть**.
Самопроверка показывает, что настоящая подпись проходит, реализации согласны, а перевёрнутый байт payload,
подписи или файла обнаруживается.

**Постквантовая соподпись.** Комплекты, подписанные с 13 ноября 2026 года, несут и подпись ML-DSA-65 (FIPS 204)
над тем же payload; `verify.py` проверяет её встроенной реализацией на чистом Python (сверена со всеми 30 векторами
NIST для ML-DSA-65) и сверяет ключ с `PUBLIC-KEY-MLDSA.pem` в корне (`dbd4e297b3213d1d`). С 25 декабря 2026 года, когда
все комплекты подписаны заново вместе с CBOM, она есть у каждого. У `audits/lottery-demo` она стоит на комплекте
и так покрывает все его файлы, а прежний файл подписи самого отчёта несёт только Ed25519. Проверка зависимостей по OSV.dev до 12 ноября брала
не больше 1000 закреплённых пакетов и не говорила об остальных; теперь до 5000, остаток назван в покрытии. Находок
по бюллетеням в этих комплектах стало 1 454 вместо 433; инвентаризация не изменилась, кроме одной
строки ECDH в `metamask-extension` (импорт `eciesjs`): итог стал таким — строк 3 989, по Шору
1 947 (было 3 988 и 1 946). Тем же переаудитом заменён `arc-node` — один комплект в обоих исследованиях: пакетов 1 000 → 1 993, находок по бюллетеням 30 → 37; 37 строк своего кода и 12 по Шору, которые цитируют исследования, тогда не изменились (их меняет поправка 19 ноября). Последним на прежнем пределе
оставался `audits/nitro`, до перевыпуска 29 декабря.

**Исправление 29 декабря: серьёзные бюллетени, которые не относятся к делу, и неверный коммит `agave`.** Отчёт перечисляет
опубликованные бюллетени каждой версии пакета из lock-файлов с той оценкой, которую дала база. Касаются ли они проекта — отдельный
вопрос, и восемь отчётов по проектам на Rust оставили его открытым для 40 из 42 бюллетеней с оценкой «критическая» или «высокая».
Теперь каждый прочитан рядом с кодом аудированного коммита: **36 из 42 к проекту не относятся**, среди них все 5 критических.
Из этих 36 бюллетеней 4 касаются пакетов, которых нет ни в одной сборке: Cargo записывает в `Cargo.lock` и необязательный пакет, если его называет одна лишь слабая
опция; движок 1.62.3 сверяет опции с индексом crates.io и помечает такие бюллетени. Ещё 32 касаются функций, которые проект не
вызывает или не собирает: `zip` в `cairo`, `rage` и `foundry`, DNSSEC из `hickory` в `arc-node`, списки отзыва сертификатов в
`librustzcash` и `zingolib`. Открытыми остаются 6: четыре в `arc-node` (`libp2p-quic` 0.13.0, `quinn-proto` 0.11.15 и два в `yamux`
0.13.8; в его версии 0.9.0 от 3 декабря их уже нет) и два в `scroll` (`klauspost/compress` 1.17.9 и `golang-jwt` 4.5.0). Открытый
означает, что версия из lock-файла затронута и здесь это ничем не опровергнуто; он не означает, что проект можно атаковать.
Комплекты сделаны заново на тех же коммитах, инвентаризация не изменилась ни на строку.

Отчёт по валидатору Solana называл коммит `7700cb3128c1` репозитория `anza-xyz/agave`. Это последний коммит `solana-labs/solana` —
архивного репозитория, от которого `agave` отделился, и код в нём — от 22 марта 2024 года. GitHub показывает его под обоими именами,
потому что форк делит коммиты с оригиналом. Ошибка сделана здесь 25 октября, и каждый перевыпуск её повторял. Теперь отчёт сделан по
ветке master от 24 декабря 2026 года, `f38fae587587`: строк инвентаризации 211 → **216**, по Шору 113 → **128**, высоких находок 4 → **0**.
Постквантовых алгоритмов в валидаторе нет ни в старом коде, ни в сегодняшнем. Остальные цифры по `agave` в текстах до 29 декабря 2026 года
относятся к коду марта 2024 года. Коммиты остальных отчётов проверены: каждый стоит в ветке или теге своего проекта. Итог портфеля:
строк 4 565 → **4 570**, по Шору 2 303 → **2 318**. Таблицы — в английском разделе, все причины — в
[reports/CORRECTION-2026-12-29.md](reports/CORRECTION-2026-12-29.md).

**Перевыпуск 29 декабря: `nitro` и семь серьёзных находок, которые не подтвердились.** Отчёт по `nitro`, стоявший
здесь с 28 октября, сделан движком 1.2.0. Из 9 его критических и высоких находок не подтвердились 7. Четыре были неверны сами по себе: уведомление о том, что пакет
`wee_alloc`, возможно, больше не поддерживают (критическая: такую оценку ему даёт база GitHub, хотя
об уязвимости в нём не сообщается, только об открытых проблемах, в том числе об утечках памяти);
отключённая проверка TLS-сертификата в `arbnode/dataposter/config/config.go` (высокая: строка стоит в `TestDataPosterConfig` для
тестов, в рабочей настройке проверка включена); два бюллетеня об отказе в обслуживании go-ethereum 1.16.2 (высокие: `go.mod`
заменяет эту версию форком из подмодуля, а он уже 1.17.4). Ещё три (высокие) называют версии, которые в lock-файле есть, но код не
собирается или не выполняется: `quinn-proto` 0.11.14 (два бюллетеня) просит только `reqwest`, и только с HTTP/3, а пакета `h3` в
lock-файлах нет; `tar` 0.4.44 нужен одной функции сборочного скрипта форка wasmer, которая распаковывает V8, а её опция выключена.
Кто ссылался на тот отчёт, пусть возьмёт этот. Остальные две (`ruzstd` 0.8.2 и `p3-challenger`) остались
с той же оценкой. Новый комплект сделан движком 1.62.1 на том же коммите; область аудита теперь
известна и записана. Критических 1 → **0**, высоких 8 → **4**: OSV.dev опрошен обо всех 2 426 закреплённых пакетах, а не о первых
1000. 155 бюллетеней из 273 аналитик отнёс к справочным, причины — в `triage.yaml`. Строк инвентаризации 108 → **170**, по Шору 13 → **26**;
итог портфеля 4 503 → **4 565** и 2 290 → **2 303**. Таблица — в английском разделе, все находки «до и после» — в
[reports/REISSUE-2026-12-29.md](reports/REISSUE-2026-12-29.md).

**Обновление 28 декабря: `jade` после исправления Blockstream.** Отчёт от 25 декабря называл три открытых бюллетеня в
программах, которые пользователь Jade запускает на компьютере. На следующий день Blockstream обновил оба пакета в ветке master
(`64f351ba71de`): `certifi` 2026.4.22 → 2026.11.20, `urllib3` 2.7.0 → 2.8.1; те же версии получил образцовый PIN-сервер. Комплект сделан
заново по состоянию master на 27 декабря, `2e8bb010d910`, движком 1.61.0. Эти бюллетени ушли, других открытых нет. Ещё 6 касаются
4 пакетов PIN-сервера и не применимы, причина стоит в подписанном отчёте. То, что сломает квантовый компьютер, осталось
прежним: 18 находок по RSA, ECDSA, ECDH и Schnorr. Строк инвентаризации 157 → 160: между коммитами добавился код.
Это первый отчёт здесь с разделом о том, сколько стоила бы атака на найденные ключи: опубликованные оценки числа кубитов и времени, у каждой
названы работа и допущения. Год появления такой машины раздел не называет.

**Исправление 25 декабря: инструменты разработчиков среди уязвимых пакетов продукта.** Бюллетени пакетов, которые
поставляются с продуктом, отчёт перечисляет по одному, а бюллетени инструментов разработки — одной сводкой. В восьми отчётах они
были смешаны: 459 из 1248 бюллетеней, перечисленных как проблемы продуктов (13 критических, 190 высоких), относятся к инструментам
и тестовым проектам, которых пользователь не получает. В `matrix-js-sdk` это были все 5. Причина — чтение `yarn.lock` и `pnpm-lock.yaml`; движок
1.59.1 проходит эти файлы от каждого пакета проекта и учитывает, что включает в продукт сборщик: так в список вернулись `i18next`
23.4.1 в `rabby` и `fabric` 4.6.0 в `signal-desktop`. Каждый отчёт сделан на том же коммите. Отложенный бюллетень не применим: он
прочитан рядом с кодом, а программы на Go в `scroll` не вызывают уязвимую функцию или не собираются для её платформы; причина стоит
в подписанном отчёте. Открытый означает, что для версии из lock-файла есть опубликованный бюллетень и здесь он ничем не
опровергнут; он не означает, что продукт можно атаковать. Таблица — в английском разделе. Остальные отчёты сверены с lock-файлами своих коммитов: такого
смешения в них нет.

**Исправление 25 декабря: непроверенные пакеты.** Отчёт спрашивает базу OSV.dev о каждом пакете, версию которого
проект закрепил. В трёх отчётах часть таких пакетов была пропущена: чтение не узнавало версию, за которой идут хеши файлов, и
искало пакет под именем, которое ему дал проект. Комплекты сделаны заново движком 1.58.1 на тех же коммитах, инвентаризации
те же (в `jade` у версии PyCryptodome исчез лишний обратный слеш). `jade`: 156 → 187 пакетов, 10 новых бюллетеней, из них 3 касаются программ на компьютере
пользователя (один средний, два низких), остальные не применимы. `seedsigner`: 5 → 10 пакетов, 56 бюллетеней, ни один не
применим. `lido-core`: добавились OpenZeppelin Contracts 4.4.1 и 5.2.0, 11 бюллетеней, ни один не применим. Каждый
бюллетень прочитан рядом с кодом, решение с причиной стоит в подписанном отчёте. Остальные отчёты проверены: пропущенных
пакетов с бюллетенями в них нет. Если у пакета больше 20 бюллетеней, отчёт теперь называет 20 самых тяжёлых, а не первых по номеру.

**Перевыпуск 24 декабря: планы работ без цели.** Каждый отчёт заканчивается планом работ: что переводить, на
какой алгоритм, в каком порядке. В 62 комплектах этот план был с ошибкой: в
49 из них шаг не называл алгоритма, на который переходить (206 мест), в остальных фраза обрывалась
или RSA отправляли на алгоритм подписи там, где он может и шифровать. Так движок писал с первых версий, исправлено в 1.53.1;
находки и строки инвентаризации от этого не зависели. Комплекты сделаны заново движком 1.57.0 на тех же коммитах,
деревьях, языках и профилях риска и подписаны трижды; остальные 19 не изменились ни на байт. Перед выпуском каждая
новая строка инвентаризации прочитана по исходному коду, затем две случайные выборки строк собственного кода проектов,
516 в сумме; во второй, взятой из этих комплектов, неверных не нашлось. Ошибки были и в строках, которые здесь
стояли, они исправлены: тестовый код и замеры скорости считались кодом продукта (151
строка: `stellar-core`, `rs-soroban-env`, `zebra`, `aptos-core`, `orchard`, `besu`, `canton`, `trezor-firmware`, `halo2` и `corda`), а ElGamal на
эллиптической кривой назывался устаревшим ElGamal из OpenPGP (`agave`, `coinbase-cb-mpc`, `aptos-core`, `xrpl-go` и `xrpl-py`). Строк
инвентаризации 4 290 → **4 431**, уязвимых для алгоритма Шора 2 173 → **2 239**. Критических и
высоких находок в собственном коде не прибавилось (постоянный IV в кадрах RLPx у `besu` предписан протоколом, решением
аналитика это medium); ушла одна: ключ в `sigstore-js`, о котором проекту сообщили в ноябре, — проект ответил, что ключ нигде
не используется, и удалил файл. Намеренно оставлено за рамками одно: карта всего, что держится
на кривой BN254, в публичный отчёт не входит, пользуется ею проект или нет, её получает сам проект по запросу. Об этом сказано
в каждом из 62 отчётов. Таблица — в английском разделе, до и после по каждому комплекту — в
[reports/REISSUE-2026-12-24.md](reports/REISSUE-2026-12-24.md).

**Перевыпуск 22 декабря.** Движок 1.44.4 пишет сводку бюллетеней пакетов, нужных только для
разработки или сборки, частями до 5000 знаков и называет в ней каждый пакет, а с движка 1.44.3 её счёт включает
бюллетени сверх 20, перечисляемых на версию пакета. Раньше доказательство обрезалось на 5000 знаках без пометки
(показанный SHA-256 не был хешем показанного текста), а сводка называла не больше 60 пакетов. В опубликованных комплектах
сводка была обрезана у `aave-v3-origin` и `arc-node`, остановлена на 60 пакетах у `agave` и `noir` и цела, но
считала только перечисленное, у `lido-core` и `safe-smart-account`. Движком 1.44.4 перевыпущены 7 комплектов
(6 кодовых баз: `arc-node` — один комплект в двух исследованиях) на тех же коммитах, деревьях, языках и
профилях риска. Находки самого кода прежние. Сводки перечисляют 1 251
бюллетень вместо 990 и считают 1 322 вместо 1 129;
находок по бюллетеням больше у `lido-core` (79 → 98), `noir` (39 → 46) и `arc-node` (98 → 103): добавившиеся бюллетени OSV.dev опубликовал после выпуска комплекта, с
29 ноября по 16 декабря, один изменил
21 декабря; среди них критические в cross-spawn 7.0.6 (`lido-core`) и vite 8.3.4 (`noir`). Строк инвентаризации 4 284 →
**4 290** (noble-ciphers в lock-файлах), по Шору без изменений; все 7 комплектов подписаны трижды
(Ed25519, ML-DSA-65 и SLH-DSA-SHA2-256s). Таблица — в английском разделе, до и после — в
[reports/REISSUE-2026-12-22.md](reports/REISSUE-2026-12-22.md).

**Перевыпуск 21 декабря.** Движок 1.44.1 узнаёт больше кода, который репозиторий берёт
из другого проекта (подмодуль с относительным адресом другого владельца, каталоги зависимостей внутри заданной области,
скрипты Sphinx в `_static/`); как и прежде, находка, все файлы которой — такой код, информационная, с пометкой «В стороннем
коде в дереве». Движок 1.44.2 читает вызовы, которыми кошелёк подписывает через embit, а движок 1.44.3 считает в
сводке пакетов для разработки все бюллетени OSV.dev, а не только 20 перечисленных на пакет. Движком 1.44.3
перевыпущены 3 комплекта (2 кодовые базы и английская версия) на тех же коммитах, деревьях,
языках и профилях риска.
У `krux` средних находок 7 → **2**: подпись транзакций в собственном коде (`src/krux/psbt.py` подписывает входы PSBT через embit) и версии ECB формата зашифрованных резервных копий в `src/krux/kef.py`; остальные 5 постквантовых находок — код embit, теперь информационные; ещё 2 находки embit, информационные и раньше по решению аналитика, теперь тоже с этой пометкой. Записи аналитика переписаны: прежние считали строки embit строками krux. Строк инвентаризации 101 → 108; сводка бюллетеней пакетов для разработки считает 68 бюллетеней (17 с оценкой high или critical) вместо 41: у filelock 3.25.2 на OSV.dev сейчас 36, при выпуске было 9, и с движка 1.44.3 сводка считает и те, что сверх 20 перечисленных на пакет. У `bitbox02-firmware` средняя находка по jQuery из документации lvgl (`_static/`) стала информационной: это код lvgl. Кроме того, с движка 1.41.1 лимит на объём входа расходуется с самых маленьких файлов, поэтому не поместившихся файлов 512 → 21, а прочитанных 2 646 → 3 180. Все 157 новых строк и 15 новых находок — в стороннем коде (mbedtls из optiga-trust-m, форк secp256k1-zkp, обёртки OpenSSL), находки информационные; строки собственного кода прежние. Итог портфеля: строк 4 120 → **4 284**, по Шору 2 066 → **2 173**; в биткоин-срезе 827 → 991 и 574 → 681. Таблица — в английском разделе, до и после — в
[reports/REISSUE-2026-12-21.md](reports/REISSUE-2026-12-21.md).

**Поправка 9 декабря.** `CHAINMAP-QV` называет сети, транзакции которых подписывает код кошелька, а в
инвентаризации на каждую сеть, схему и место в коде, где это видно, есть строка. Движок 1.38.0 брал сети только из
определений сообщений (`.proto`), поэтому пропускал сети, которые кошелёк реализует своим кодом, и считал пакеты, не
принадлежащие кошельку. Движок 1.39.0 читает и каталоги кода по сетям (модуль на сеть) и не считает пакеты узла
самой сети или протокола, сторонний код в дереве и сети скопированного протокола аппаратного кошелька, если код самого
кошелька этим протоколом не пользуется. Строки из модулей идут с `confidence: medium`, из файлов сообщений — с `high`.
`agave` — валидатор Solana: его 4 строки взяты из файлов сообщений самого узла (`solana.storage.ConfirmedBlock`, `solana.storage.Entries`, `solana.storage.TransactionByAddr` и `solana.wen_restart_proto`: хранение леджера и протокол перезапуска), а не из транзакций, которые подписывает кошелёк, поэтому ни этих строк, ни `CHAINMAP-QV` у него теперь нет. У `bitbox02-firmware` те же 3 сети, а модули по сетям в `src/rust/bitbox02-rust/src/hww/api/` дают ещё 4 строки. `trustwallet-wallet-core` реализует сети в модулях по сетям (`rust/chains/`, `rust/wallet_core_rs/src/ffi/` и `src/`), они дают 84 строки; среди них Bitcoin Cash, для которой отдельного файла сообщений нет, поэтому сетей теперь 44 вместо 43. Из файлов сообщений Cosmos SDK теперь считаются только файлы транзакций и ключей (`cosmos.tx`, `cosmos.crypto`), поэтому ушли 8 строк из сообщений его модулей (authz, bank, base, distribution, gov, multisig, signing и staking) и строка сообщений моста Greenfield (`greenfield.bridge`); обе сети по-прежнему названы. Ещё 28 каталогов там движок не сопоставил ни с одной сетью таблицы QSI (среди них `Groestlcoin`, `THORChain`, `Waves` и `Zilliqa`); они перечислены в покрытии отчёта и не считаются. У `monero` и `trezor-firmware` сети и строки прежние. Комплекты (8 вместе с английскими) переаудированы в тот же день на тех же
коммитах: строки инвентаризации, кроме строк сетей, и находки собственного кода, кроме `CHAINMAP-QV`, прежние.
Итог портфеля: строк 4 045 → **4 120**, по Шору 1 991 → **2 066**; в биткоин-срезе 823 → 827 и 570 → 574. Находки по бюллетеням прежние. Таблица — в английском разделе.

**Перевыпуск 9 декабря.** Код кошельков 5 кодовых баз (`agave`, `bitbox02-firmware`, `monero`, `trezor-firmware` и `trustwallet-wallet-core`) подписывает транзакции
для названных сетей, и в их комплектах есть находка `CHAINMAP-QV`. Движок 1.38.0 добавляет к ней, что каждая сеть
сделала для постквантовых подписей аккаунтов (по выпускам и опубликованным планам сетей, которые QSI прочитал 09.12.2026; источники — в ссылках находки).
Из сетей этих кошельков Algorand и NEAR принимают их в основной сети; в ПО сетей на Cosmos SDK они уже есть, включает каждая сеть сама; Tron — только в тестовой сети; у Aptos, Bitcoin, Ethereum и сетей EVM, Solana, Stellar, Sui и XRP Ledger есть планы или черновики. `trustwallet-wallet-core` подписывает для Algorand и NEAR, поэтому в рекомендации теперь сказано: предложить такие аккаунты пользователям уже сейчас, как позволяет каждая сеть. Сетей `monero` проверка не касается, там текст прежний. Комплекты (8 вместе с английскими) переаудированы 9 декабря на тех же коммитах, деревьях, языках,
профилях риска и решениях аналитика; остальные — опубликованные 24 ноября. Инвентаризация прежняя, строка в строку, хотя в выборке `bitbox02-firmware` (она читается с ограничением на объём входа) теперь 2 646 файлов вместо 2 645; находок 269 → 279, критических и высоких 13 → 13 (в собственном коде 0 → 0). Новое с 24 ноября — бюллетени, опубликованные OSV.dev с 29 ноября по 6 декабря: RUSTSEC-2026-0620 (curve25519-dalek: `agave`, `bitbox02-firmware`, `monero` и `trustwallet-wallet-core`); RUSTSEC-2026-0649 (serde_json: `trustwallet-wallet-core`); RUSTSEC-2026-0650 и RUSTSEC-2026-0659 (serde_json: `agave` и `trustwallet-wallet-core`); насколько каждый удалось проследить до кода, сказано в его находке. `DEP-ADVISORY-DEV` — одна информационная находка на экосистему для бюллетеней пакетов, которые нужны только для разработки или сборки; она появилась в `bitbox02-firmware`, где serde_json (RUSTSEC-2026-0650 и RUSTSEC-2026-0659) нужен только для сборки; в `agave` в ней ещё 5 бюллетеней — для cross-spawn, glob, http-proxy-middleware и node-forge. В отчётах есть и то, что более поздние движки добавляют в каждый отчёт, а в остальных комплектах, сделанных раньше, этого нет: раздел CNSA 2.0 (набора, который АНБ требует для систем национальной безопасности) со строками инвентаризации тех видов, которые просит отметить рекомендация АНБ от 2 декабря 2026 г. (в этих 5 кодовых базах — 438); оценки настроек TLS, SSH и IPsec по ITSP.40.062 канадского Cyber Centre (в прочитанном коде таких настроек нет); в CBOM — статус каждого компонента по CNSA 2.0 и ITSP.40.111.
До и после — в [reports/REISSUE-2026-12-09.md](reports/REISSUE-2026-12-09.md). Эти комплекты подписаны трижды: Ed25519, ML-DSA-65 и
SLH-DSA-SHA2-256s (ключ — `public_key_slhdsa.pem` в каждом); `verify.py` проверяет первые две.

**Поправка 24 ноября (вечер).** Уровень зрелости 4 («постквантовое по умолчанию в критичных путях») стоял у
4 комплектов (`foundry`, `lightwalletd`, `scroll` и `hyperledger-fabric`), где единственной защитой критичного пути был гибридный обмен ключами TLS,
выведенный из умолчания: Go `crypto/tls` без `CurvePreferences` или rustls с aws-lc-rs без `prefer-post-quantum`. Движок
1.21.0 даёт такому гибриду не выше 3-го уровня и советует закрепить тулчейн и задать группы TLS в коде; уровень 4
требует явной настройки. Комплекты переаудированы на тех же коммитах: инвентаризация и находки собственного кода
прежние; уровня 4 сейчас нет ни у одного комплекта.

**Перевыпуск 24 ноября.** Все комплекты с апстримом, 59 в `audits/` и 20 в `studies/`,
переаудированы 24 ноября движком 1.20.0 на записанных коммите, дереве, языке, профиле риска и решениях аналитика;
`audits/lottery-demo` и `audits/nitro` сохраняют опубликованные комплекты (причины — в абзаце о 22–23 ноября ниже). Сверка дала движок 1.20.1, им ещё раз прогнаны `trezor-firmware`, `trustwallet-wallet-core` и `go-algorand` (и английские версии `trezor-firmware` и `trustwallet-wallet-core`): Go-модули, где только тесты или примеры, теперь «сканировать нечего», а не сбой, а скан повторяется с cgo, когда не хватает типов обёртки cgo. Каждый сверен с
прежним и прошёл `bundle-qa`; до и после — в
[reports/REISSUE-2026-11-24.md](reports/REISSUE-2026-11-24.md). Новое: у каждого бюллетеня зависимости есть вердикт
достижимости — для Go граф вызовов govulncheck от пакетов продукта (результат записан в отчётах 9 кодовых баз:
вызов прослежен у 44, нет вызова у 120), для прочих экосистем — по импортам и именам; маловероятными помечены 295 из
1 802. Правила хранения ключей (`KEYMGMT-*`), зачисления на Solana и `Sum` в Go нашли одну находку: узел Corda хранит закрытые ключи конфиденциальных идентичностей в своей базе без шифрования (`node_our_key_pairs`) и подписывает ими там же — решение аналитика подтверждает её со средней важностью. Тестовым
кодом теперь считаются набор BoGo (`bogo/`), помощники testcontainers и Storybook. Итог портфеля: **строк 4 045,
по Шору 1 991** (было 4 065 и 2 000), постквантовых по-прежнему 28, гибридных 13 (было 14); срез биткоина — по-прежнему 823 и 570. Находок
2 278 вместо 2 316, критических и высоких 508 вместо 537: ещё 21 находок получили решение
аналитика после чтения исходников, ложные формы исправлены в движке, а govulncheck поднимает бюллетень с прослеженным
вызовом и опускает до информационного тот, до которого вызов не доходит. Таблицы — в английском разделе.

**Перевыпуск 22–23 ноября.** Все комплекты с апстримом, 59 в `audits/` и 20 в `studies/`,
переаудированы 23 ноября на записанных коммите, дереве, языке, профиле риска и решениях аналитика движком 1.16.2; все
соподписаны ML-DSA-65. `audits/nitro` сохраняет опубликованный комплект: область аудита не была записана, а всё дерево — другое измерение (5 714 разобранных файлов вместо 1 038); `audits/lottery-demo` сохраняет опубликованный комплект: у него нет апстрима. Каждый перевыпущенный комплект сверен с прежним по входам, строкам и находкам и
прошёл `bundle-qa`; ошибки движка, найденные сверкой (первый прогон — движок 1.16.1), исправлены до публикуемого прогона;
каждый комплект до и после — в [reports/REISSUE-2026-11-22.md](reports/REISSUE-2026-11-22.md). Итог портфеля: **строк 4 065, по Шору 2 000** (было 3 982 и 1 944), постквантовых и гибридных по-прежнему 28 и 14 (`openpgpjs` −2, `signal-desktop` +2);
срез биткоина — 823 и 570 (было 808 и 555).
Строки прибавили вызовы библиотек подписи в Solidity, чтение Cairo, PKCS#11, EC-ElGamal, Falcon и словарь libsignal;
убавили дубли «ECDSA без кривой» рядом с «ECDSA P-256» и файлы, которые не являются поставляемым кодом. Находок
2 316 вместо 2 526, критических и высоких 537 вместо 706: находки в стороннем коде
дерева стали информационными (38), бюллетени пакетов только для разработки и сборки сведены в одну находку
на экосистему, ложные находки исправлены в движке (все 9 «незащищённых инициализаторов»,
delegatecall без выбора цели вызывающим, пример ключа из man-страницы rage, истёкшие примерные JWT и шаблон настроек
OBP-API, nonce со счётчиком в Noise у Aptos, ECDSA, принятая за Ed25519, в OpenPGP.js), а правила, добавленные после
выпуска комплекта, теперь применены к нему. Добавлены три решения аналитика (ethers.js, OpenPGP.js, Rabby), а
серьёзности, записанные в файлах решений, теперь действуют: ECB у Krux — средняя вместо высокой, бюллетень
crypto-bigint у BitBox02 и Trust Wallet Core — средняя вместо низкой. Таблицы — в английском разделе.

**Поправка 19 ноября.** Тестовый код, который не ловили правила по путям: `testutils.rs` и `e2e_testutils.rs` в
Soroban (собираются только для тестов), генератор PQ-векторов arc-node, `*_unittest.*`, генераторы KAT от NIST, обвязка
Halmos и Certora. Измерено по всем разобранным файлам 130 комплектов: 183 файла, 30 строк, 12 комплектов. Итог
портфеля: **строк 3 982, по Шору 1 944** (было 3 989 и 1 947). В исследованиях: строк своего
кода у Stellar 55 + 175 вместо 58 + 186 (по Шору 36 + 136 вместо 38 + 143), у Arc
34 вместо 37 (по Шору 12).

**Поправка 18 ноября.** NIST взял для постквантовых подписей API NaCl, поэтому `crypto_sign_keypair` в эталонных
SPHINCS+ и ML-DSA сканер читал как Ed25519: в `trezor-vendored-crypto` было 5 ложных строк Ed25519, ломаемых
Шором, — во всех опубликованных версиях (из 38 строк по Шору в отчёте от 28 октября настоящих
33). После переаудита: строк 143, по Шору 36 (было 148 и 41); подаудит в
итоги не входит. Тем же днём таблицы тестовых векторов (Wycheproof, FIPS 186-4) стали тестовым кодом; опубликованные
комплекты это не меняет.

Каталогов в `audits/` — 61, а разных кодовых баз — **53**: 7 из них — англоязычные
версии тех же аудитов, а `trezor-vendored-crypto` — подаудит вложенного каталога внутри `trezor-firmware`. В
итогах они исключены, иначе портфель считал бы себя дважды.

**Срез самостоятельного хранения биткоина:** десять кодовых баз, **1 084 строки, 712 ломает Шор**. Та же
криптография лежит в трёх разных местах — Jade вносит исходники libwally в своё дерево, Krux подключает `embit`
как git-подмодуль, SeedSigner — тот же `embit` как релиз с PyPI с замком по хешу, — поэтому аудит, не прошедший
по закреплению, объявляет биткоин-подписанта чистым. И три самых рекомендуемых аппаратных кошелька разошлись: у
Trezor постквантовый код работает, включая SLH-DSA в загрузочном заголовке рядом с Ed25519, у BitBox02 и Jade —
ничего.

**XRP Ledger (21 ноября), отдельное исследование вне итогов.** Для обсуждения №295 в XRPL-Standards (ML-DSA-44 под
поправкой `Quantum`) прочитан стек XRP Ledger: rippled (`develop` и `xrplf/quantum`), xrpl.js, xrpl-py, xrpl4j,
xrpl-go, validator-keys-tool и приложение XRP для Ledger — восемь комплектов в `studies/xrpl/`, все с соподписью
ML-DSA-65 (`python3 verify.py studies/xrpl/*`). Строк 241, по Шору 190; все 13 постквантовых — в ветке
`xrplf/quantum` rippled. Чего предложение пока не охватывает: остатки конфиденциальных MPT (XLS-0096) лежат в реестре
как шифротексты EC-ElGamal на secp256k1, и их прочтёт тот, кто первым взломает ключ квантовым компьютером; в
validator-keys-tool нет постквантового типа ключа. Подробно — [reports/XRPL-PQ-INVENTORY-2026-11-21.md](reports/XRPL-PQ-INVENTORY-2026-11-21.md).

**Чем это не является:** не криптографический разбор реализаций и не утверждение, что эти проекты слабы; не отчёт
об уязвимостях — инвентаризация говорит, что примитив присутствует и где, а не что он применён неверно; не полный
анализ достижимости (с 24 ноября бюллетени Go проверяет граф вызовов govulncheck, прочие — импорты и имена, а находки в
самом коде до точки входа не прослеживаются); не реализация миграции.

**Честно об ограничениях.** Инструмент построен при значительной помощи ИИ, но решения принимаются вручную:
сканер предлагает строки-кандидаты, каждая разбирается по реальным исходникам до публикации — в последней партии
75 находок по шести базам, по каждой письменное решение с причиной, 57 подтверждено, 18 неприменимо. Отчёты сами
указывают измеренную историю ложных срабатываний, включая случай, когда **9 из 11 «высоких» оказались ложными и
были отозваны**. Два провала метода, найденные измерением и закрытые тестами: Jade сначала дал 7 строк и ни одного
secp256k1 (поверхностный клон оставляет подмодули пустыми) — после подтягивания 110 строк и 74 Шора; Krux дал 13
строк и одну ECDSA, потому что список пропускаемых каталогов молча переопределил объявленную область с
`vendor/embit`, — прочитанный правильно, 109 строк и 73. Затем перепись сравнила у каждого аудита пути из
`.gitmodules` с файлами, которые его подписанный комплект называет разобранными, и нашла **18 подмодулей в области
аудита, которые до сканера вообще не доходили**. Любая суммарная цифра здесь — **нижняя граница**.

**Ключевой материал не сохраняется.** Там, где найдена строка, похожая на секрет, отчёт фиксирует файл, строку,
SHA-256 строки и сам факт совпадения, а значение заменено на `[REDACTED BY QSI]`. Это видно в
`audits/rustls/report.md`: находки указывают на тестовые ключи самого проекта из набора BoGo — показан заголовок
PEM, байты ключа нет, и отчёт прямо говорит, что значение не сохранялось.

**Лицензия:** `verify.py` и собственный инструментарий — MIT; отчёты можно свободно читать, распространять и
цитировать. Если цитируете цифру, приводите рядом коммит: цифра принадлежит коммиту.

**Связь:** issue в этом репозитории или `AlekseyKoks-in`. Если вы мейнтейнер одного из этих проектов и строка
выглядит неверной — это самое полезное сообщение, какое может прийти: оба исправления выше начались с цифры,
которая выглядела неправильно.
