# Security & Post-Quantum Readiness Audit Report

**Project:** krux @ 9b3a4314a205 · Krux (selfcustody) — public repository (passive review)
| | |
|---|---|
| Organization | QSI |
| Report date | 2026-12-24 20:03 UTC |
| Report version | 1 |
| Audit run | 68b189b7-bb7c-4d17-8805-1cd3668ac9fc (Document audit) |
| Analyzer engine | qsi-engine 1.57.0 |
| Risk profile | Crypto exchange, custodian or wallet |
| Content SHA-256 | `d21056830ba207385f8a067e0a45cf9293a58ad7ce3a904b6930dd3cf01f886a` |
| Signature key (Ed25519 SHA-256 fingerprint, then the ML-DSA-65 one where it co-signs; the signature is the separate file report.sig.json) | `5b3cf9c9bd0fa54447e2b5dfa7a6bab569bd0c666fa46949599e5c348d17083e · ML-DSA-65 dbd4e297b3213d1d7577a565e76de14cc5ad0e409f1dc68291c67266fc95066a · SLH-DSA-SHA2-256s 6d1e94f1a2f2c7ceed060a843da4796a70d77a620ca38ecb63595b344dbfdbe5` |
> This report presents automated and documented analysis results for the stated scope. It is not a legal opinion, a certification or an attestation of compliance with any standard.

## 1. Executive summary

- Critical: **0**
- High: **0**
- Medium: **3**
- Low: **0**
- Info: **10**

- Confirmed technical vulnerability: 0
- Known vulnerable component: 0
- Confirmed configuration error: 0
- Potential cryptographic risk: 5
- Long-term post-quantum risk: 6
- Improvement recommendation: 2
- Insufficient data: 0

Mosca's inequality (x + y > z): x = 10, y = 5, z = 8 → migration would finish too late under this scenario. _z is a planning assumption chosen per risk profile, not a prediction. A cryptographically relevant quantum computer is not publicly known to exist today._

Analyst review: 7 confirmed, 4 not applicable, 0 dismissed as false positives.

**Post-quantum maturity: Level 0 of 4 — no post-quantum cryptography.** Next step: Inventory where classical public-key cryptography protects long-lived data and keys, and choose the first migration: usually a hybrid TLS key exchange and wrapped keys.

## 2. Scope and boundaries

Mode: Document audit

Repository: <https://github.com/selfcustody/krux> @ `9b3a4314a205767606b1ad9fbd1da06ad908f38e` — evidence links open the lines at this commit.

254 files, 2862294 bytes in total, 0 redaction(s); the per-file SHA-256 list is in appendix C.

## 3. Methodology

| Area | Status | Count | Examples |
|---|---|---|---|
| dependencies | checked | 3 | pyproject.toml: 2 dependencies parsed (0 pinned); vendor/embit/poetry.lock: 55 dependencies parsed (55 pinned); vendor/embit/pyproject.toml: 0 dependencies parsed (0 pinned) |
| source_code | checked | 241 | src/boot.py: 182 lines scanned with 34 rule patterns and 547 registry patterns; 2 lines in docstrings ignored; src/krux/auto_shutdown.py: 79 lines scanned with 34 rule patterns and 547 registry patterns; src/krux/baseconv.py: 192 lines scanned with 34 rule patterns and 547 registry patterns |
| tls_key_exchange_groups | Insufficient data | 55 | vendor/embit/poetry.lock line 9: not in the algorithm registry, not assessed: ["main"]; vendor/embit/poetry.lock line 25: not in the algorithm registry, not assessed: ["main"]; vendor/embit/poetry.lock line 46: not in the algorithm registry, not assessed: ["main"] |
| tls_configuration | checked | 1 | vendor/embit/poetry.lock: openssl TLS directives parsed |
| entropy | checked | 1 | random-number generation: 241 code files read with 977 macro definitions from the tree and 10 build file(s); 0 ineffective guard(s), 0 weak random-bytes provider(s), 1 weak key-generation site(s) |
| mpc | checked | 1 | Paillier in 1 file(s), 0 in a multi-party context; modulus proofs absent |
| crediting | checked | 1 | payment crediting: 0 file(s) read incoming transfers on TON, the XRP Ledger (Xaman sign requests included), Tron or an EVM chain, 0 credit from a Tron or EVM node, 0 from fetched Solana transactions; 0 lead(s). A wait for confirmations or finality is recognised by its words, not traced; reorganisations and duplicate crediting are not checked |
| key_storage | checked | 1 | key settings with a fallback in the code: 0; decryption fallbacks: 0; derived nonces: 0; key columns: 0 (no KMS, HSM or vault service found); author warnings: 0 |
| size_limits | checked | 1 | 2 place(s) in 1 of 154 file(s) fix the size of a signature or public key without naming its algorithm |
| osv_advisories | checked | 1 | 55 pinned packages queried at OSV.dev; 8 affected (8 of them only in development or build dependencies) |
| osv_advisories | Insufficient data | 1 | PyPI/filelock@3.25.2: 36 advisories at OSV.dev, the first 20 are listed in the development-only summary (DEP-ADVISORY-DEV), which counts them all; see OSV.dev for the rest |
| bn254 | not checked | 1 | the map of what rests on the BN254 curve is not part of a public report, whether or not the project uses the curve; it is made for the project itself and given to it on request |

_Long lists are grouped here; the full per-file list is in the JSON report, signed with the same key._

## 4. Assets examined and not examined

- tls_key_exchange_groups — Insufficient data: 55 (examples: vendor/embit/poetry.lock line 9: not in the algorithm registry, not assessed: ["main"]; vendor/embit/poetry.lock line 25: not in the algorithm registry, not assessed: ["main"]; vendor/embit/poetry.lock line 46: not in the algorithm registry, not assessed: ["main"])
- osv_advisories — Insufficient data: 1 (examples: PyPI/filelock@3.25.2: 36 advisories at OSV.dev, the first 20 are listed in the development-only summary (DEP-ADVISORY-DEV), which counts them all; see OSV.dev for the rest)
- bn254 — not checked: 1 (examples: the map of what rests on the BN254 curve is not part of a public report, whether or not the project uses the curve; it is made for the project itself and given to it on request)

## 5. Architecture overview

Static review of the source tree krux at 9b3a4314a205767606b1ad9fbd1da06ad908f38e. 254 files analysed; of 437 files, 73 are test, fuzzing, benchmark or example code and were left out, 110 are not read by any analyzer, 0 exceed the per-file limit and 0 did not fit the total limit. The review was restricted to 6 path(s) of the repository: .coveragerc, .gitignore, firmware/Kboot, pyproject.toml, src, vendor; 849 files outside them were not read. Files no analyzer reads include: .coveragerc, .gitignore, vendor/embit/docs/.nojekyll, vendor/embit/docs/api/script.md, vendor/embit/docs/recepies/README.md. 167 files come from directories a .gitmodules pins and are read as shipped source rather than skipped as a dependency cache: vendor/embit/secp256k1/secp256k1-zkp (83), vendor/embit (58), firmware/Kboot (26). No requests were sent to the owner's systems.

## 6. Overall security posture

- Indicative posture index: **92** / 100 — _Derived from findings in scope (confirmed and potential issues weighted by severity). Indicative only; not comparable across differently scoped audits._
- Quantum-vulnerable share of inventory: 67.0%

## 7. Detailed findings

### QSI-2026-71537 — Quantum-vulnerable ECDSA: transaction and message signing (33 file(s))

- Severity: **Medium** · Classification: Long-term post-quantum risk · Confidence: Medium
> **Analyst review (QSI review, 2026-10-29): confirmed by the analyst.** Correct, and this is the finding the audit exists to produce. Krux's own code signs through embit and names no algorithm: src/krux/psbt.py:480 signs every input of a PSBT with self.psbt.sign_with(self.wallet.key.root), src/krux/key.py:212 derives that root with bip32.HDKey.from_seed, and key.py:255 signs messages with secp256k1.ecdsa_sign_recoverable. Underneath, embit dispatches in vendor/embit/src/embit/util/secp256k1.py either to ctypes_secp256k1.py (the C library, vendored again at vendor/embit/secp256k1/secp256k1-zkp/) or to py_secp256k1.py (a pure-Python fallback); those files are embit's, and the report marks them third-party. Every spend this device authorises is a discrete-log signature over secp256k1, so Shor applies to the signing path in full. Forward-only rather than retroactive: a signature already published cannot be made more secret, but a public key that has been seen on chain can be attacked the day a CRQC exists, which is why address reuse is the behaviour worth changing before the scheme does. Rewritten for engine 1.44.2, which reads these embit calls (QSI review, 2026-12-21).
- Affected asset: `source-code:ECDSA:transaction_signing`
- Data source: src/krux/key.py
- Detection method: Regular-expression matching of crypto API patterns; the role comes from words in paths, enclosing function names and the lines around the matches.
- Analyzer: source_code 1.57.0 · 2026-12-24 20:03 UTC
- Priority score: 41.8 / 100
- CVSS v3.1: not applicable

287 reference(s) to ECDSA across 33 file(s), e.g. src/krux/key.py:212. Role, judged from paths, function names and nearby code: transaction and message signing. A CRQC derives the private key from a public key that is already known (on chain after the first spend, in reused addresses): funds and approvals controlled by these keys need a migration path.

**Potential impact.** Long-term risk depends on what the algorithm protects: signatures (authenticity until migration) or key exchange/encryption (retroactive decryption of recorded data).

**Reproduction steps.**

```
Open src/krux/key.py:212 and inspect the quoted lines; the evidence lists further files.
```

**Evidence.**

_file_excerpt · [src/krux/key.py](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/src/krux/key.py#L212) · line 212 · SHA-256 9b754ea8bcdb593a37e321e34bd653853a39f0a24aaea8c48bab6b060b9dbb03_

```
  211 |         """Calculate and return the BIP32 root key based on mnemonic"""
  212 |         return bip32.HDKey.from_seed(
  213 |             bip39.mnemonic_to_seed(mnemonic, passphrase), version=network["xprv"]
```

_file_excerpt · [src/krux/key.py](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/src/krux/key.py#L252) · line 252 · SHA-256 3571a45d6fb4255051dccedca3e72ab1bec1576060e8bce5a1d7dbe6401d2dcf_

```
  251 |         from embit import ec
  252 |         from embit.util import secp256k1
  253 | 
```

_file_excerpt · [src/krux/key.py](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/src/krux/key.py#L255) · line 255 · SHA-256 4b287db1f3538b56bb615d288b4011bc3684c9fbcaae6603726b28e46228b8a7_

```
  254 |         prv = self.root.derive(derivation).key
  255 |         sig = secp256k1.ecdsa_sign_recoverable(
  256 |             message_hash, prv._secret  # pylint: disable=W0212
```

_file_excerpt · [src/krux/psbt.py](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/src/krux/psbt.py#L480) · line 480 · SHA-256 bc3215023526c8dfdf894923cc830655797464f4b667783a2800527cd2d9bf23_

```
  479 |         self.check_sighash()
  480 |         sigs_added = self.psbt.sign_with(self.wallet.key.root)
  481 |         if sigs_added == 0:
```

_file_excerpt · [vendor/embit/secp256k1/secp256k1-zkp/contrib/lax_der_parsing.c](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/secp256k1/secp256k1-zkp/contrib/lax_der_parsing.c#L11) · line 11 · SHA-256 9197354c850cb53bbc475b348c0f97bb3f550706fcced8bf483336d626575330_

```
   10 | 
   11 | int ecdsa_signature_parse_der_lax(const secp256k1_context* ctx, secp256k1_ecdsa_signature* sig, const unsigned char *input, size_t inputlen) {
   12 |     size_t rpos, rlen, spos, slen;
```

_file_excerpt · [vendor/embit/secp256k1/secp256k1-zkp/contrib/lax_der_parsing.c](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/secp256k1/secp256k1-zkp/contrib/lax_der_parsing.c#L19) · line 19 · SHA-256 234aeaaf6b28e1d2ff43854e60a3119e3c3f55229e18841e2dc766404eab65d0_

```
   18 |     /* Hack to initialize sig with a correctly-parsed but invalid signature. */
   19 |     secp256k1_ecdsa_signature_parse_compact(ctx, sig, tmpsig);
   20 | 
```

_file_excerpt · [vendor/embit/secp256k1/secp256k1-zkp/contrib/lax_der_parsing.c](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/secp256k1/secp256k1-zkp/contrib/lax_der_parsing.c#L140) · line 140 · SHA-256 75ad5d0cba25ca64adb6d971da937879704b4abc8845c17dc1da9fa1eb773e5e_

```
  139 |     if (!overflow) {
  140 |         overflow = !secp256k1_ecdsa_signature_parse_compact(ctx, sig, tmpsig);
  141 |     }
```

_file_excerpt · [vendor/embit/secp256k1/secp256k1-zkp/contrib/lax_der_parsing.h](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/secp256k1/secp256k1-zkp/contrib/lax_der_parsing.h#L57) · line 57 · SHA-256 25af7e242d92af0d3c46ae8d8a48030e247c4bfdeba65068030e64eb4c88c912_

```
   56 |    files (such as tests.c) without the need to set an explicit -I flag,
   57 |    which would be necessary to locate secp256k1.h. */
   58 | #ifndef SECP256K1_H
```

_file_excerpt · [vendor/embit/secp256k1/secp256k1-zkp/contrib/lax_der_parsing.h](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/secp256k1/secp256k1-zkp/contrib/lax_der_parsing.h#L59) · line 59 · SHA-256 4c35a81e99a7eaf5ea7315346f3b8cacb0832f7c4a3b1a3d003ff0bd3b6a82c1_

```
   58 | #ifndef SECP256K1_H
   59 | #include <secp256k1.h>
   60 | #endif
```

_file_excerpt · [vendor/embit/secp256k1/secp256k1-zkp/contrib/lax_der_parsing.h](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/secp256k1/secp256k1-zkp/contrib/lax_der_parsing.h#L88) · line 88 · SHA-256 85efcade66268dd4d0b42e8f31b634ea4cd93d9d55cdc2e036715108d8697665_

```
   87 |     const secp256k1_context* ctx,
   88 |     secp256k1_ecdsa_signature* sig,
   89 |     const unsigned char *input,
```

**Limitations of the check.** This is a forward-looking risk that depends on the arrival of a cryptographically relevant quantum computer (CRQC). No such computer is publicly known to exist today; the timeline is uncertain. It is not a present-day exploitable vulnerability. Heuristic pattern match on source text without data-flow analysis. The usage context (security-relevant or not) must be confirmed manually; treat as preliminary.

**Recommendation.** Follow each chain's post-quantum roadmap, avoid public-key reuse, and keep signers ready to add post-quantum signature schemes as chains adopt them.

**Retest procedure.** Re-run the inventory after refactoring.

### QSI-2026-71536 — ECB block-cipher mode used in src/krux/kef.py

- Severity: **Medium** · Classification: Potential cryptographic risk · Confidence: Medium
> **Analyst review (QSI review, 2026-10-29): confirmed by the analyst.** Real and deliberate: src/krux/kef.py defines the Krux Encrypted Format, and of its eleven versions four are ECB — version 0 "AES-ECB v1" (released 2023.08 for BIP-39 entropy), 5 "AES-ECB", 6 "AES-ECB +p" and 7 "AES-ECB +c". So a user can store an encrypted mnemonic under ECB, and old backups already are. Reported at medium rather than high, because the usual reasons for calling ECB high do not all hold here and saying so is the point of a review. Every version carries an `auth` field sizing an authentication tag, so integrity is not left to the mode; GCM versions 20 and 21 exist in the same table; and the maintainers document the actual hazard themselves, version 6 reading "safe padding: for mid-sized plaintext w/o duplicate blocks" and 7 "may compact otherwise duplicate blocks". For the intended payload — one or two blocks of high-entropy mnemonic — ECB's block-repetition leak has little to bite on. What remains true, and is the actionable half: versions 6 and 7 exist precisely for larger plaintext, which is where duplicate blocks become possible, and ECB there leaks structure that CTR or GCM would not. The recommendation is not "remove ECB" (that would orphan 2023 backups) but to keep the ECB versions for decryption of old backups and stop offering them for new ones. _automated severity: High._
- Affected asset: `file:src/krux/kef.py`
- Data source: src/krux/kef.py
- Detection method: Regular-expression matching of language-specific API patterns.
- Analyzer: source_code 1.57.0 · 2026-12-24 20:03 UTC
- Priority score: 39.6 / 100
- CVSS v3.1: not applicable

8 usage(s) of ECB mode (first at line 30).

**Potential impact.** ECB reveals patterns in encrypted data and provides no integrity.

**Reproduction steps.**

```
Open line 30 in the supplied file src/krux/kef.py and inspect the quoted lines (see evidence).
```

**Evidence.**

_file_excerpt · [src/krux/kef.py](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/src/krux/kef.py#L30) · line 30 · SHA-256 983f2cc48989ecc4a9f6c09815c088adaee8547eabd249ae4291e761a3cb33b7_

```
   28 | #  to disable a VERSION: set its value to None
   29 | AES = ucryptolib.aes
   30 | MODE_ECB = ucryptolib.MODE_ECB
   31 | MODE_CBC = ucryptolib.MODE_CBC
   32 | MODE_CTR = ucryptolib.MODE_CTR
```

_file_excerpt · [src/krux/kef.py](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/src/krux/kef.py#L38) · line 38 · SHA-256 e840c4c38d9dd0654dfd9922ecb81f4c117f1e3137ec29e256a5d470ec2b6d29_

```
   36 |     0: {
   37 |         "name": "AES-ECB v1",
   38 |         "mode": MODE_ECB,
   39 |         "auth": -16,
   40 |     },
```

_file_excerpt · [src/krux/kef.py](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/src/krux/kef.py#L50) · line 50 · SHA-256 4102c93b1240502843f64f9563a027599f489a8e989673c7958b2c3b9ddc385c_

```
   48 |         # smallest ECB ciphertext, w/ unsafe padding: for high entropy mnemonics, passphrases, etc
   49 |         "name": "AES-ECB",
   50 |         "mode": MODE_ECB,
   51 |         "auth": 3,
   52 |     },
```

_file_excerpt · [src/krux/kef.py](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/src/krux/kef.py#L56) · line 56 · SHA-256 2b53d9a1ca1d33e5ab513ca4295be4bc013ab6569b4107406722600a5c330e4e_

```
   54 |         # safe padding: for mid-sized plaintext w/o duplicate blocks
   55 |         "name": "AES-ECB +p",
   56 |         "mode": MODE_ECB,
   57 |         "pkcs_pad": True,
   58 |         "auth": -4,
```

_file_excerpt · [src/krux/kef.py](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/src/krux/kef.py#L63) · line 63 · SHA-256 dbd2e22444870467bd8df2254c9813892fb16fa3782ccda465b67e7dc8463821_

```
   61 |         # compressed, w/ safe padding: for larger plaintext; may compact otherwise duplicate blocks
   62 |         "name": "AES-ECB +c",
   63 |         "mode": MODE_ECB,
   64 |         "pkcs_pad": True,
   65 |         "auth": -4,
```

**Limitations of the check.** Heuristic pattern match on source text without data-flow analysis. The usage context (security-relevant or not) must be confirmed manually; treat as preliminary.

**Recommendation.** Use an AEAD mode (GCM) with unique nonces.

**Retest procedure.** Re-scan the source and review the call sites listed in the evidence.

### QSI-2026-71539 — Constant initialization vector in firmware/Kboot/build/ktool.py

- Severity: **Medium** · Classification: Potential cryptographic risk · Confidence: Medium · _preliminary — requires further verification_
- Affected asset: `file:firmware/Kboot/build/ktool.py`
- Data source: firmware/Kboot/build/ktool.py
- Detection method: Constant values followed through variables, fields, class constants and method parameters of the Java and Kotlin files to the cryptographic call. In the other languages the value is followed through the variables and constants of its own file to the call of the cipher, or read where it is written under the name of an IV.
- Analyzer: source_code 1.57.0 · 2026-12-24 20:03 UTC
- Priority score: 33.7 / 100
- CVSS v3.1: not applicable

At line 1168 (1 place(s)) a cipher receives an IV that is the same on every run: bytes written in the code, a value made only from such bytes, a zero-filled array, or none at all where the library then takes zeros. The evidence shows the call and where the value is written.

**Potential impact.** With CBC, equal plaintexts under one key give equal ciphertexts and equal leading blocks give equal leading blocks, so an observer learns which messages or records repeat; an IV known in advance also opens CBC to chosen-plaintext attacks. With CTR or GCM a repeated IV is a reused nonce, which is worse.

**Reproduction steps.**

```
Open line 1168 in the supplied file firmware/Kboot/build/ktool.py and inspect the quoted lines (see evidence).
```

**Evidence.**

_file_excerpt · [firmware/Kboot/build/ktool.py](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/firmware/Kboot/build/ktool.py#L1168) · line 1168 · SHA-256 aa063e89f0dd0a377db9538ad0f77584c5f7cba06f097c5249f9929502f450c7_

```
 1166 |                     # Encryption
 1167 |                     if aes_key:
 1168 |                         enc = AES_128_CBC(aes_key, iv=b'\x00'*16).encrypt
 1169 |                         padded = firmware_bin + b'\x00'*15 # zero pad
 1170 |                         firmware_bin = b''.join([enc(padded[i*16:i*16+16]) for i in range(len(padded)//16)])
```

**Limitations of the check.** Data flow without branches: the last assignment written before a use is taken as the value, and a parameter takes the values that some caller in the tree passes. Values built at run time from settings, files or the network are not followed. Confirm on the evidence that the value reaches this call in production code. A key that is used for one message only needs no fresh IV, and some protocols prescribe a zero IV with such a key (ICAO 9303 for passport chips): keys drawn at random beside the call are left out, others are not recognised.

**Recommendation.** Generate a new random IV for every encryption (SecureRandom, os.urandom, crypto.randomBytes, random_bytes) and store or send it with the ciphertext; better, move to AES-GCM with a random 96-bit nonce and keep its tag.

**Retest procedure.** Re-scan the source and review the call sites listed in the evidence.

### QSI-2026-71541 — In bundled third-party code: Quantum-vulnerable Pedersen commitment: threshold signing and MPC protocols (6 file(s))

- Severity: **Info** · Classification: Long-term post-quantum risk · Confidence: Medium
> **Analyst review (QSI review, 2026-10-29): confirmed by the analyst.** Correct but narrow, and embit's: worth recording so nobody reads these six rows as spending exposure. All of them are Liquid, not Bitcoin: vendor/embit/src/embit/liquid/pset.py:101 and liquid/transaction.py:90 call secp256k1.pedersen_commit for confidential-transaction value commitments, via util/secp256k1.py and ctypes_secp256k1.py, and the vendored secp256k1-zkp defines them in its rangeproof module. The property at risk is the commitment's *binding*, which rests on the discrete log, so a CRQC could forge a value commitment; the *hiding* property is information-theoretic and no quantum computer touches it. A post-quantum signature standard does not fix this — it needs a different commitment scheme — and it only matters to users who spend Liquid assets (QSI review, 2026-12-21).
- Affected asset: `source-code:Pedersen commitment:threshold_mpc`
- Data source: vendor/embit/secp256k1/secp256k1-zkp/include/secp256k1_rangeproof.h
- Detection method: Regular-expression matching of crypto API patterns; the role comes from words in paths, enclosing function names and the lines around the matches.
- Analyzer: source_code 1.57.0 · 2026-12-24 20:03 UTC
- Priority score: 32.8 / 100
- CVSS v3.1: not applicable

54 reference(s) to Pedersen commitment across 6 file(s), e.g. vendor/embit/secp256k1/secp256k1-zkp/include/secp256k1_rangeproof.h:24. Role, judged from paths, function names and nearby code: threshold signing and MPC protocols. Paillier, Pedersen commitments and the discrete-logarithm proofs inside threshold ECDSA and EdDSA protocols all fall to Shor's algorithm; a post-quantum threshold scheme is a protocol change, not a parameter change.

**Potential impact.** Long-term risk depends on what the algorithm protects: signatures (authenticity until migration) or key exchange/encryption (retroactive decryption of recorded data).

**Reproduction steps.**

```
Open vendor/embit/secp256k1/secp256k1-zkp/include/secp256k1_rangeproof.h:24 and inspect the quoted lines; the evidence lists further files.
```

**Evidence.**

_file_excerpt · [vendor/embit/secp256k1/secp256k1-zkp/include/secp256k1_rangeproof.h](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/secp256k1/secp256k1-zkp/include/secp256k1_rangeproof.h#L24) · line 24 · SHA-256 2023d3da8059005e50b47d478224877deb73ce5636ec5d599c4d0f6c6d5a5d8d_

```
   23 |     unsigned char data[64];
   24 | } secp256k1_pedersen_commitment;
   25 | 
```

_file_excerpt · [vendor/embit/secp256k1/secp256k1-zkp/include/secp256k1_rangeproof.h](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/secp256k1/secp256k1-zkp/include/secp256k1_rangeproof.h#L38) · line 38 · SHA-256 b7a582123c7d358c63d1c2fb5724cd261d0d20de15003f79bf0d6ebbefa47051_

```
   37 |  */
   38 | SECP256K1_API SECP256K1_WARN_UNUSED_RESULT int secp256k1_pedersen_commitment_parse(
   39 |     const secp256k1_context* ctx,
```

_file_excerpt · [vendor/embit/secp256k1/secp256k1-zkp/include/secp256k1_rangeproof.h](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/secp256k1/secp256k1-zkp/include/secp256k1_rangeproof.h#L40) · line 40 · SHA-256 381032e4f3873c90fbd2824edf6d613d5f35ae502ebd91c4e0d3ac93b87cf3dd_

```
   39 |     const secp256k1_context* ctx,
   40 |     secp256k1_pedersen_commitment* commit,
   41 |     const unsigned char *input
```

_file_excerpt · [vendor/embit/secp256k1/secp256k1-zkp/src/modules/rangeproof/main_impl.h](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/secp256k1/secp256k1-zkp/src/modules/rangeproof/main_impl.h#L36) · line 36 · SHA-256 5235e44c85b81c0845238cf76dbe4fb2c70f85d19e8ed1bac59bf92acda95084_

```
   35 | 
   36 | static void secp256k1_pedersen_commitment_load(secp256k1_ge* ge, const secp256k1_pedersen_commitment* commit) {
   37 |     secp256k1_fe fe;
```

_file_excerpt · [vendor/embit/secp256k1/secp256k1-zkp/src/modules/rangeproof/main_impl.h](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/secp256k1/secp256k1-zkp/src/modules/rangeproof/main_impl.h#L45) · line 45 · SHA-256 a8cf65c0512c821bd666a593b4015bd84cf4ad791fa3b2b916b0a62d870a18c7_

```
   44 | 
   45 | static void secp256k1_pedersen_commitment_save(secp256k1_pedersen_commitment* commit, secp256k1_ge* ge) {
   46 |     secp256k1_fe_normalize(&ge->x);
```

_file_excerpt · [vendor/embit/secp256k1/secp256k1-zkp/src/modules/rangeproof/main_impl.h](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/secp256k1/secp256k1-zkp/src/modules/rangeproof/main_impl.h#L51) · line 51 · SHA-256 8b24a0443d89eb0cbb3d9513e9d82887b6e87699e8d2caf6cb62e8b312b03f1d_

```
   50 | 
   51 | int secp256k1_pedersen_commitment_parse(const secp256k1_context* ctx, secp256k1_pedersen_commitment* commit, const unsigned char *input) {
   52 |     secp256k1_fe x;
```

_file_excerpt · [vendor/embit/src/embit/liquid/pset.py](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/src/embit/liquid/pset.py#L101) · line 101 · SHA-256 b66b1e583d90306b059a9fd44ead20cf204eaa731e5f490ea219c83b49b2b806_

```
  100 |             raise PSBTError("Invalid asset commitment")
  101 |         cmt = secp256k1.pedersen_commit(vbf, value, gen)
  102 |         if cmt != secp256k1.pedersen_commitment_parse(self.utxo.value):
```

_file_excerpt · [vendor/embit/src/embit/liquid/pset.py](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/src/embit/liquid/pset.py#L102) · line 102 · SHA-256 06f441e13a3c4ee80a5e7bc1c367c410548b47089185765cf11a4af021382bbc_

```
  101 |         cmt = secp256k1.pedersen_commit(vbf, value, gen)
  102 |         if cmt != secp256k1.pedersen_commitment_parse(self.utxo.value):
  103 |             raise PSBTError("Invalid value commitment")
```

_file_excerpt · [vendor/embit/src/embit/liquid/pset.py](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/src/embit/liquid/pset.py#L300) · line 300 · SHA-256 e13d6f4ff6fe3bd7adcceae1d254128bfd231d1754548bed4173819fd6551f55_

```
  299 |             if self.value_blinding_factor:
  300 |                 value_commitment = secp256k1.pedersen_commit(
  301 |                     self.value_blinding_factor, self.value, gen
```

_file_excerpt · [vendor/embit/src/embit/liquid/transaction.py](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/src/embit/liquid/transaction.py#L90) · line 90 · SHA-256 ffe62aaa23ace0fd2936ab3f4a57b541efac76f5ce1fdc493f53d8712547af75_

```
   89 | 
   90 |     commit = secp256k1.pedersen_commitment_parse(value_commitment)
   91 |     gen = secp256k1.generator_parse(asset_commitment)
```

**Limitations of the check.** This is a forward-looking risk that depends on the arrival of a cryptographically relevant quantum computer (CRQC). No such computer is publicly known to exist today; the timeline is uncertain. It is not a present-day exploitable vulnerability. Heuristic pattern match on source text without data-flow analysis. The usage context (security-relevant or not) must be confirmed manually; treat as preliminary.

**Recommendation.** Track post-quantum threshold signatures (NIST IR 8214C) and keep the protocol layer ready to swap the signature scheme; record which keys and shares must stay valid for how long.

**Retest procedure.** Re-run the inventory after refactoring.

### QSI-2026-71542 — In bundled third-party code: Quantum-vulnerable Schnorr (BIP-340): transaction and message signing (10 file(s))

- Severity: **Info** · Classification: Long-term post-quantum risk · Confidence: Medium
> **Analyst review (QSI review, 2026-10-29): confirmed by the analyst.** Correct, and embit's rather than krux's. The twelve Schnorr rows, ten filed under transaction signing and two whose role the classifier cannot tell, are all in vendor/embit: the Taproot branch of its PSBT signers (psbt.py:961, psbtview.py:693), the key methods of ec.py and bip32.py, the bindings in util/secp256k1.py, ctypes_secp256k1.py and py_secp256k1.py, Bitcoin Core's test key code in util/key.py, and the vendored library's schnorrsig and musig modules. Krux's own code calls none of them by name: a Taproot input it signs goes through the same psbt.sign_with call as any other, which the report files under ECDSA because the library chooses the scheme per input. Either way, Taproot spends sit in the same class as ECDSA ones: BIP-340 changes the signature's shape, not the hardness assumption it rests on (QSI review, 2026-12-21).
- Affected asset: `source-code:Schnorr (BIP-340):transaction_signing`
- Data source: vendor/embit/secp256k1/secp256k1-zkp/include/secp256k1_schnorrsig.h
- Detection method: Regular-expression matching of crypto API patterns; the role comes from words in paths, enclosing function names and the lines around the matches.
- Analyzer: source_code 1.57.0 · 2026-12-24 20:03 UTC
- Priority score: 32.8 / 100
- CVSS v3.1: not applicable

31 reference(s) to Schnorr (BIP-340) across 10 file(s), e.g. vendor/embit/secp256k1/secp256k1-zkp/include/secp256k1_schnorrsig.h:82. Role, judged from paths, function names and nearby code: transaction and message signing. A CRQC derives the private key from a public key that is already known (on chain after the first spend, in reused addresses): funds and approvals controlled by these keys need a migration path.

**Potential impact.** Long-term risk depends on what the algorithm protects: signatures (authenticity until migration) or key exchange/encryption (retroactive decryption of recorded data).

**Reproduction steps.**

```
Open vendor/embit/secp256k1/secp256k1-zkp/include/secp256k1_schnorrsig.h:82 and inspect the quoted lines; the evidence lists further files.
```

**Evidence.**

_file_excerpt · [vendor/embit/secp256k1/secp256k1-zkp/include/secp256k1_schnorrsig.h](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/secp256k1/secp256k1-zkp/include/secp256k1_schnorrsig.h#L82) · line 82 · SHA-256 44a2365db81547948644f36130e817fe690091caa187560ab468f34585def2d5_

```
   81 |  */
   82 | SECP256K1_API int secp256k1_schnorrsig_sign(
   83 |     const secp256k1_context* ctx,
```

_file_excerpt · [vendor/embit/secp256k1/secp256k1-zkp/include/secp256k1_schnorrsig.h](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/secp256k1/secp256k1-zkp/include/secp256k1_schnorrsig.h#L100) · line 100 · SHA-256 72dc7958413515e7228437fe19dec8a24a240083981c855296f98cdf0e8262f2_

```
   99 |  */
  100 | SECP256K1_API SECP256K1_WARN_UNUSED_RESULT int secp256k1_schnorrsig_verify(
  101 |     const secp256k1_context* ctx,
```

_file_excerpt · [vendor/embit/secp256k1/secp256k1-zkp/src/modules/musig/example.c](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/secp256k1/secp256k1-zkp/src/modules/musig/example.c#L160) · line 160 · SHA-256 e6ab7181c8dbb6504611247b2678ae83985acb1cf70e10429645f5d869e047bd_

```
  159 |     printf("Verifying signature.....");
  160 |     if (!secp256k1_schnorrsig_verify(ctx, sig, msg, &combined_pk)) {
  161 |         printf("FAILED\n");
```

_file_excerpt · [vendor/embit/secp256k1/secp256k1-zkp/src/modules/musig/main_impl.h](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/secp256k1/secp256k1-zkp/src/modules/musig/main_impl.h#L460) · line 460 · SHA-256 8347c1cd3e521a8ba5e1c0b465436477efc94e0749e2b6314e1928dcfbe9a321_

```
  459 | 
  460 |     secp256k1_schnorrsig_sha256_tagged(&sha);
  461 |     secp256k1_xonly_pubkey_load(ctx, &rp, &session->combined_nonce);
```

_file_excerpt · [vendor/embit/secp256k1/secp256k1-zkp/src/modules/schnorrsig/main_impl.h](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/secp256k1/secp256k1-zkp/src/modules/schnorrsig/main_impl.h#L98) · line 98 · SHA-256 e73ca8d800b70a374cf5e3972e2d153290a93d2d12334ada5196282ceec4cede_

```
   97 |  * SHA256 to SHA256("BIP0340/challenge")||SHA256("BIP0340/challenge"). */
   98 | static void secp256k1_schnorrsig_sha256_tagged(secp256k1_sha256 *sha) {
   99 |     secp256k1_sha256_initialize(sha);
```

_file_excerpt · [vendor/embit/secp256k1/secp256k1-zkp/src/modules/schnorrsig/main_impl.h](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/secp256k1/secp256k1-zkp/src/modules/schnorrsig/main_impl.h#L111) · line 111 · SHA-256 0dd4fa6557933bdf32a316d69c6f05a1a458a5fd3f056f03a250c6cee3636b68_

```
  110 | 
  111 | static void secp256k1_schnorrsig_challenge(secp256k1_scalar* e, const unsigned char *r32, const unsigned char *msg32, const unsigned char *pubkey32)
  112 | {
```

_file_excerpt · [vendor/embit/secp256k1/secp256k1-zkp/src/modules/schnorrsig/main_impl.h](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/secp256k1/secp256k1-zkp/src/modules/schnorrsig/main_impl.h#L117) · line 117 · SHA-256 d433a64049d5b15ad012fcc92d25efe3f9c0faef114da2cfbe07f26c8e3c3e2f_

```
  116 |     /* tagged hash(r.x, pk.x, msg32) */
  117 |     secp256k1_schnorrsig_sha256_tagged(&sha);
  118 |     secp256k1_sha256_write(&sha, r32, 32);
```

_file_excerpt · [vendor/embit/src/embit/bip32.py](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/src/embit/bip32.py#L241) · line 241 · SHA-256 24c5563c349c326634615a56873184216dc1cc3d693048cdaeb22208ea1b3ba8_

```
  240 |             raise HDError("HD public key can't sign")
  241 |         return self.key.schnorr_sign(msg_hash)
  242 | 
```

_file_excerpt · [vendor/embit/src/embit/bip32.py](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/src/embit/bip32.py#L247) · line 247 · SHA-256 6243293f29f0b5ac60c0ed24e3dcc2f062631f2963795cacd70e8fa5a77337f2_

```
  246 |     def schnorr_verify(self, sig, msg_hash) -> bool:
  247 |         return self.key.schnorr_verify(sig, msg_hash)
  248 | 
```

_file_excerpt · [vendor/embit/src/embit/psbt.py](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/src/embit/psbt.py#L961) · line 961 · SHA-256 81d14af501c72ebf0c8c91ea6ee7b390bfebe38e84318c383c9e6a2fc6be5061_

```
  960 |             )
  961 |             sig = pk.schnorr_sign(h)
  962 |             sigdata = sig.serialize()
```

**Limitations of the check.** This is a forward-looking risk that depends on the arrival of a cryptographically relevant quantum computer (CRQC). No such computer is publicly known to exist today; the timeline is uncertain. It is not a present-day exploitable vulnerability. Heuristic pattern match on source text without data-flow analysis. The usage context (security-relevant or not) must be confirmed manually; treat as preliminary.

**Recommendation.** Follow each chain's post-quantum roadmap, avoid public-key reuse, and keep signers ready to add post-quantum signature schemes as chains adopt them.

**Retest procedure.** Re-run the inventory after refactoring.

### QSI-2026-71540 — In bundled third-party code: Quantum-vulnerable ECDH: role not determined (4 file(s))

- Severity: **Info** · Classification: Long-term post-quantum risk · Confidence: Medium
> **Analyst review (QSI review, 2026-10-29): confirmed by the analyst.** Correct as an inventory of embit's bindings, and informational: the four rows are the vendored secp256k1-zkp's ECDH header and module and the tables that expose it in util/ctypes_secp256k1.py and util/secp256k1.py. embit's PrivateKey.ecdh (ec.py:247) wraps that function, and Liquid's PSET derives its range-proof nonce from a shared point computed the same way (ec_pubkey_tweak_mul in liquid/pset.py). Krux's own code calls neither. A CRQC that recovered a blinding key from its public half would unblind Liquid amounts: a loss of confidentiality for Liquid users, not of spending authority (QSI review, 2026-12-21).
- Affected asset: `source-code:ECDH:general`
- Data source: vendor/embit/secp256k1/secp256k1-zkp/include/secp256k1_ecdh.h
- Detection method: Regular-expression matching of crypto API patterns; the role comes from words in paths, enclosing function names and the lines around the matches.
- Analyzer: source_code 1.57.0 · 2026-12-24 20:03 UTC
- Priority score: 31.2 / 100
- CVSS v3.1: not applicable

9 reference(s) to ECDH across 4 file(s), e.g. vendor/embit/secp256k1/secp256k1-zkp/include/secp256k1_ecdh.h:49. Role, judged from paths, function names and nearby code: role not determined. The code does not show what the keys protect; review decides the priority.

**Potential impact.** Long-term risk depends on what the algorithm protects: signatures (authenticity until migration) or key exchange/encryption (retroactive decryption of recorded data).

**Reproduction steps.**

```
Open vendor/embit/secp256k1/secp256k1-zkp/include/secp256k1_ecdh.h:49 and inspect the quoted lines; the evidence lists further files.
```

**Evidence.**

_file_excerpt · [vendor/embit/secp256k1/secp256k1-zkp/include/secp256k1_ecdh.h](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/secp256k1/secp256k1-zkp/include/secp256k1_ecdh.h#L49) · line 49 · SHA-256 72841f4795f99327f8d386d48f812972ad9b9c93c2aaa26a78a395894af2edb0_

```
   48 |  */
   49 | SECP256K1_API SECP256K1_WARN_UNUSED_RESULT int secp256k1_ecdh(
   50 |   const secp256k1_context* ctx,
```

_file_excerpt · [vendor/embit/secp256k1/secp256k1-zkp/src/modules/ecdh/main_impl.h](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/secp256k1/secp256k1-zkp/src/modules/ecdh/main_impl.h#L10) · line 10 · SHA-256 65d8983e01c7b44d6401a1272abfba2e129f3af0eaaa88497c0a871435e4b134_

```
    9 | 
   10 | #include "../../../include/secp256k1_ecdh.h"
   11 | #include "../../ecmult_const_impl.h"
```

_file_excerpt · [vendor/embit/secp256k1/secp256k1-zkp/src/modules/ecdh/main_impl.h](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/secp256k1/secp256k1-zkp/src/modules/ecdh/main_impl.h#L29) · line 29 · SHA-256 99bef9ddb51d26be8ad1c573044618a7a1801ccdcb8c468cbce745d4dbedb6bf_

```
   28 | 
   29 | int secp256k1_ecdh(const secp256k1_context* ctx, unsigned char *output, const secp256k1_pubkey *point, const unsigned char *scalar, secp256k1_ecdh_hash_function hashfp, void *data) {
   30 |     int ret = 0;
```

_file_excerpt · [vendor/embit/src/embit/util/ctypes_secp256k1.py](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/src/embit/util/ctypes_secp256k1.py#L131) · line 131 · SHA-256 25ed92dcf661ed2360a198512a0006c9e51c0e8a86d6e1e6cb0b64dc880c0d3f_

```
  130 |     preferred_symbols = (
  131 |         "secp256k1_ecdh",
  132 |         "secp256k1_xonly_pubkey_from_pubkey",
```

_file_excerpt · [vendor/embit/src/embit/util/ctypes_secp256k1.py](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/src/embit/util/ctypes_secp256k1.py#L265) · line 265 · SHA-256 de340041c8677f93a6eb25e7cd23f166d2c5a072a02c006e4f7b8610957dd194_

```
  264 |     try:
  265 |         secp256k1.secp256k1_ecdh.argtypes = [
  266 |             c_void_p,  # ctx
```

_file_excerpt · [vendor/embit/src/embit/util/ctypes_secp256k1.py](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/src/embit/util/ctypes_secp256k1.py#L273) · line 273 · SHA-256 9d8302f1aac7f738489ca0a9b1da65674b762df2abcb1df8bf0ba178bd170608_

```
  272 |         ]
  273 |         secp256k1.secp256k1_ecdh.restype = c_int
  274 |     except Exception:  # noqa: S110
```

_file_excerpt · [vendor/embit/src/embit/util/secp256k1.py](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/src/embit/util/secp256k1.py#L31) · line 31 · SHA-256 4be965210b8e21d1911d60c3f2f6fcb51b6f14257125a3509ed6f700a5d8ed9a_

```
   30 |         _OPTIONAL_SYMBOLS = {
   31 |             "ecdh": "secp256k1_ecdh",
   32 |             "xonly_pubkey_from_pubkey": "secp256k1_xonly_pubkey_from_pubkey",
```

**Limitations of the check.** This is a forward-looking risk that depends on the arrival of a cryptographically relevant quantum computer (CRQC). No such computer is publicly known to exist today; the timeline is uncertain. It is not a present-day exploitable vulnerability. Heuristic pattern match on source text without data-flow analysis. The usage context (security-relevant or not) must be confirmed manually; treat as preliminary.

**Recommendation.** Classify each usage, record data lifetimes, and plan migration to hybrid key establishment with ML-KEM (FIPS 203), e.g. X25519MLKEM768 in TLS 1.3 or mlkem768x25519-sha256 in SSH; introduce an abstraction layer for crypto-agility.

**Retest procedure.** Re-run the inventory after refactoring.

### QSI-2026-71543 — In bundled third-party code: Quantum-vulnerable ECDSA: role not determined (6 file(s))

- Severity: **Info** · Classification: Long-term post-quantum risk · Confidence: Medium
> **Analyst review (QSI review, 2026-10-29): confirmed by the analyst.** embit's own key code, and informational because none of it is krux's: six files of vendor/embit, among them ec.py (DER signatures over the secp256k1 bindings), bip85.py (child keys from BIP-85 entropy) and liquid/blip32.py (Liquid blinding keys). The classifier cannot tell their role, and it need not: krux's own calls into this code — the HD root in src/krux/key.py and the PSBT signature in src/krux/psbt.py — are in the transaction-signing finding, which carries the decision below (QSI review, 2026-12-21).
- Affected asset: `source-code:ECDSA:general`
- Data source: vendor/embit/src/embit/bip85.py
- Detection method: Regular-expression matching of crypto API patterns; the role comes from words in paths, enclosing function names and the lines around the matches.
- Analyzer: source_code 1.57.0 · 2026-12-24 20:03 UTC
- Priority score: 31.2 / 100
- CVSS v3.1: not applicable

34 reference(s) to ECDSA across 6 file(s), e.g. vendor/embit/src/embit/bip85.py:43. Role, judged from paths, function names and nearby code: role not determined. The code does not show what the keys protect; review decides the priority.

**Potential impact.** Long-term risk depends on what the algorithm protects: signatures (authenticity until migration) or key exchange/encryption (retroactive decryption of recorded data).

**Reproduction steps.**

```
Open vendor/embit/src/embit/bip85.py:43 and inspect the quoted lines; the evidence lists further files.
```

**Evidence.**

_file_excerpt · [vendor/embit/src/embit/bip85.py](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/src/embit/bip85.py#L43) · line 43 · SHA-256 595d0539fc36903a71166a492d26dfd949ee206d3710bd828d7fb46d7ca721ac_

```
   42 |     entropy = derive_entropy(root, 2, [index])
   43 |     return ec.PrivateKey(entropy[:32])
   44 | 
```

_file_excerpt · [vendor/embit/src/embit/bip85.py](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/src/embit/bip85.py#L49) · line 49 · SHA-256 d762fd1d0299650cac8214ac2a270ccae577a80b2f3261da8eed19dd09816f39_

```
   48 |     entropy = derive_entropy(root, 32, [index])
   49 |     return bip32.HDKey(ec.PrivateKey(entropy[32:]), entropy[:32])
   50 | 
```

_file_excerpt · [vendor/embit/src/embit/ec.py](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/src/embit/ec.py#L3) · line 3 · SHA-256 2da5ac4f0aac6b95a77ebbf62d29881b49cb5b77b6b6b0e545c568d12aeab1d0_

```
    2 | from . import hashes
    3 | from .misc import secp256k1
    4 | from .networks import NETWORKS
```

_file_excerpt · [vendor/embit/src/embit/ec.py](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/src/embit/ec.py#L18) · line 18 · SHA-256 22af8149d1de86bdaa2f37e9a1ee21d18db2b64fbb9fcd55610a17ea2df854d2_

```
   17 |     def write_to(self, stream) -> int:
   18 |         return stream.write(secp256k1.ecdsa_signature_serialize_der(self._sig))
   19 | 
```

_file_excerpt · [vendor/embit/src/embit/ec.py](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/src/embit/ec.py#L24) · line 24 · SHA-256 91eebf765cedecb0508205d819b8bdf939b5d9534e0cb94aab17156c7e3b5641_

```
   23 |         der += stream.read(der[1])
   24 |         return cls(secp256k1.ecdsa_signature_parse_der(der))
   25 | 
```

_file_excerpt · [vendor/embit/src/embit/liquid/blip32.py](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/src/embit/liquid/blip32.py#L12) · line 12 · SHA-256 9ed5b0c73cfb2f22a2bcb1e6e5cf6a7d872a8c29864e01405a8bd26c8abb52d6_

```
   11 |         raw = hmac.new(b"Elements blinding seed", seed, digestmod="sha512").digest()
   12 |         private_key = ec.PrivateKey(raw[:32])
   13 |         chain_code = raw[32:]
```

_file_excerpt · [vendor/embit/src/embit/misc.py](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/src/embit/misc.py#L7) · line 7 · SHA-256 05b74d409d6158636eb6487a7526851bab9bc6f71ec1c6983c7c03cd2cc94eec_

```
    6 |     from micropython import const
    7 |     import secp256k1
    8 | else:
```

_file_excerpt · [vendor/embit/src/embit/misc.py](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/src/embit/misc.py#L9) · line 9 · SHA-256 ff45e726cacf161b9a430429e3241edb8cf6b0a3b38b7970dee8086c42c5c030_

```
    8 | else:
    9 |     from .util import secp256k1
   10 | 
```

_file_excerpt · [vendor/embit/src/embit/util/__init__.py](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/src/embit/util/__init__.py#L1) · line 1 · SHA-256 00860f29eecbf17fef97f8df024ac6a0e1c1e9cbbe9369e049e938eacbea33e9_

```
    1 | from . import secp256k1
    2 | 
```

_file_excerpt · [vendor/embit/src/embit/util/key.py](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/src/embit/util/key.py#L3) · line 3 · SHA-256 fb27cc95d202f1f9be5c94d5caf6544118c775bffd007789a844330fdfa96171_

```
    2 | Copy-paste from key.py in bitcoin test_framework.
    3 | This is a fallback option if the library can't do ctypes bindings to secp256k1 library.
    4 | """
```

**Limitations of the check.** This is a forward-looking risk that depends on the arrival of a cryptographically relevant quantum computer (CRQC). No such computer is publicly known to exist today; the timeline is uncertain. It is not a present-day exploitable vulnerability. Heuristic pattern match on source text without data-flow analysis. The usage context (security-relevant or not) must be confirmed manually; treat as preliminary.

**Recommendation.** Classify each usage, record data lifetimes, and plan migration to ML-DSA (FIPS 204) or SLH-DSA (FIPS 205), in a hybrid/composite form where the ecosystem supports it; introduce an abstraction layer for crypto-agility.

**Retest procedure.** Re-run the inventory after refactoring.

### QSI-2026-71544 — In bundled third-party code: Quantum-vulnerable Schnorr (BIP-340): role not determined (2 file(s))

- Severity: **Info** · Classification: Long-term post-quantum risk · Confidence: Medium
> **Analyst review (QSI review, 2026-10-29): confirmed by the analyst.** Correct, and embit's rather than krux's. The twelve Schnorr rows, ten filed under transaction signing and two whose role the classifier cannot tell, are all in vendor/embit: the Taproot branch of its PSBT signers (psbt.py:961, psbtview.py:693), the key methods of ec.py and bip32.py, the bindings in util/secp256k1.py, ctypes_secp256k1.py and py_secp256k1.py, Bitcoin Core's test key code in util/key.py, and the vendored library's schnorrsig and musig modules. Krux's own code calls none of them by name: a Taproot input it signs goes through the same psbt.sign_with call as any other, which the report files under ECDSA because the library chooses the scheme per input. Either way, Taproot spends sit in the same class as ECDSA ones: BIP-340 changes the signature's shape, not the hardness assumption it rests on (QSI review, 2026-12-21).
- Affected asset: `source-code:Schnorr (BIP-340):general`
- Data source: vendor/embit/src/embit/ec.py
- Detection method: Regular-expression matching of crypto API patterns; the role comes from words in paths, enclosing function names and the lines around the matches.
- Analyzer: source_code 1.57.0 · 2026-12-24 20:03 UTC
- Priority score: 31.2 / 100
- CVSS v3.1: not applicable

5 reference(s) to Schnorr (BIP-340) across 2 file(s), e.g. vendor/embit/src/embit/ec.py:102. Role, judged from paths, function names and nearby code: role not determined. The code does not show what the keys protect; review decides the priority.

**Potential impact.** Long-term risk depends on what the algorithm protects: signatures (authenticity until migration) or key exchange/encryption (retroactive decryption of recorded data).

**Reproduction steps.**

```
Open vendor/embit/src/embit/ec.py:102 and inspect the quoted lines; the evidence lists further files.
```

**Evidence.**

_file_excerpt · [vendor/embit/src/embit/ec.py](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/src/embit/ec.py#L102) · line 102 · SHA-256 ed35626b8f1928c45fab175b32ad73e88cead42358474d5ccd6e6ebdb93807c6_

```
  101 |     def schnorr_verify(self, sig, msg_hash) -> bool:
  102 |         return bool(secp256k1.schnorrsig_verify(sig._sig, msg_hash, self._xonly()))
  103 | 
```

_file_excerpt · [vendor/embit/src/embit/ec.py](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/src/embit/ec.py#L235) · line 235 · SHA-256 1e01e36e2b5beb94fb6ba9f8ae0c44e404d666ac64b7901cc20ba87562c759bd_

```
  234 |     def schnorr_sign(self, msg_hash) -> SchnorrSig:
  235 |         return SchnorrSig(secp256k1.schnorrsig_sign(msg_hash, self._secret))
  236 | 
```

_file_excerpt · [vendor/embit/src/embit/ec.py](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/src/embit/ec.py#L241) · line 241 · SHA-256 96c3d74849f742b5aa52152b870ec018804875a4ee98b6c5931a09e0a0b11ce1_

```
  240 |     def schnorr_verify(self, sig, msg_hash) -> bool:
  241 |         return self.get_public_key().schnorr_verify(sig, msg_hash)
  242 | 
```

_file_excerpt · [vendor/embit/src/embit/util/key.py](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/src/embit/util/key.py#L535) · line 535 · SHA-256 0597a48161191ebf461aaedda31f2a87a429eaaa13531cee7adae7137e912a39_

```
  534 | 
  535 | def verify_schnorr(key, sig, msg):
  536 |     """Verify a Schnorr signature (see BIP 340).
```

_file_excerpt · [vendor/embit/src/embit/util/key.py](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/src/embit/util/key.py#L572) · line 572 · SHA-256 f0e6c6749e812b18bfc62efa05381551783c523260a6d2f23ec1e1f80d12e644_

```
  571 | 
  572 | def sign_schnorr(key, msg, aux=None, flip_p=False, flip_r=False):
  573 |     """Create a Schnorr signature (see BIP 340)."""
```

**Limitations of the check.** This is a forward-looking risk that depends on the arrival of a cryptographically relevant quantum computer (CRQC). No such computer is publicly known to exist today; the timeline is uncertain. It is not a present-day exploitable vulnerability. Heuristic pattern match on source text without data-flow analysis. The usage context (security-relevant or not) must be confirmed manually; treat as preliminary.

**Recommendation.** Classify each usage, record data lifetimes, and plan migration to the post-quantum signature scheme that the network or protocol adopts; introduce an abstraction layer for crypto-agility.

**Retest procedure.** Re-run the inventory after refactoring.

### QSI-2026-71538 — ECB block-cipher mode used in src/krux/krux_settings.py

- Severity: **Info** · Classification: Potential cryptographic risk · Confidence: Medium
> **Analyst review (QSI review, 2026-10-29): not applicable to this code.** Not a use of the mode. src/krux/krux_settings.py:425 defines MODE_NAMES = {ucryptolib.MODE_ECB: "AES-ECB", ...}, a mapping from mode constant to the label shown in the settings menu, so the device can print which format a user picked. No key, no plaintext and no call to ucryptolib.aes appears here. The design decision this finding is really about is in src/krux/kef.py and is decided separately below; counting it twice would report one choice as two problems. _automated severity: High._
- Affected asset: `file:src/krux/krux_settings.py`
- Data source: src/krux/krux_settings.py
- Detection method: Regular-expression matching of language-specific API patterns.
- Analyzer: source_code 1.57.0 · 2026-12-24 20:03 UTC
- Priority score: 30.6 / 100
- CVSS v3.1: not applicable

1 usage(s) of ECB mode (first at line 426).

**Potential impact.** ECB reveals patterns in encrypted data and provides no integrity.

**Reproduction steps.**

```
Open line 426 in the supplied file src/krux/krux_settings.py and inspect the quoted lines (see evidence).
```

**Evidence.**

_file_excerpt · [src/krux/krux_settings.py](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/src/krux/krux_settings.py#L426) · line 426 · SHA-256 ed4728795604753e57fcefec111b007f9f44c8bdc96aba7efd7e3380ed0704d6_

```
  424 |     # defined in krux.encryption.VERSIONS
  425 |     MODE_NAMES = {
  426 |         ucryptolib.MODE_ECB: "AES-ECB",
  427 |         ucryptolib.MODE_CBC: "AES-CBC",
  428 |         ucryptolib.MODE_CTR: "AES-CTR",
```

**Limitations of the check.** Heuristic pattern match on source text without data-flow analysis. The usage context (security-relevant or not) must be confirmed manually; treat as preliminary.

**Recommendation.** Use an AEAD mode (GCM) with unique nonces.

**Retest procedure.** Re-scan the source and review the call sites listed in the evidence.

### QSI-2026-71545 — In bundled third-party code: Low PBKDF2 iteration count (2500) in vendor/embit/src/embit/slip39.py

- Severity: **Info** · Classification: Potential cryptographic risk · Confidence: Medium
> **Analyst review (QSI review, 2026-10-29): not applicable to this code.** The iteration count is a protocol constant, not a hardening parameter. vendor/embit/src/embit/slip39.py:51 calls hashlib.pbkdf2_hmac("sha256", i + passphrase, salt + right, 2500 << exponent, half) inside _crypt, which is SLIP-39's four-round Feistel construction: 2500 per round times four rounds is the specification's base iteration count of 10000, and `exponent` is SLIP-39's own iteration-exponent field, which a share carries so that any implementation can reproduce it. Raising it to OWASP's 600,000 — the rule's recommendation, which is correct guidance for password storage — would produce shares that no other SLIP-39 implementation could read, and would therefore destroy the interoperability that makes a backup standard worth using. The rule is right that 2500 is low for a password; it is the wrong question for a protocol constant. Worth separating from a real concern: SLIP-39's security rests on the share secret, not on the passphrase being hard to guess, so the iteration count is not what protects a strong share.
- Affected asset: `file:vendor/embit/src/embit/slip39.py`
- Data source: vendor/embit/src/embit/slip39.py
- Detection method: Regular-expression matching of language-specific API patterns.
- Analyzer: source_code 1.57.0 · 2026-12-24 20:03 UTC
- Priority score: 30.6 / 100
- CVSS v3.1: not applicable

PBKDF2 with 2500 iterations at line 51.

**Potential impact.** Low iteration counts make offline password guessing cheaper.

**Reproduction steps.**

```
Open line 51 in the supplied file vendor/embit/src/embit/slip39.py and inspect the quoted lines (see evidence).
```

**Evidence.**

_file_excerpt · [vendor/embit/src/embit/slip39.py](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/src/embit/slip39.py#L51) · line 51 · SHA-256 e0acab3c3d0997f0fb4255d3150bb54b2560dd0c4f85952ae27123e588883358_

```
   49 |     salt = b"shamir" + id.to_bytes(2, "big")
   50 |     for i in indices:
   51 |         f = hashlib.pbkdf2_hmac(
   52 |             "sha256",
   53 |             i + passphrase,
```

**Limitations of the check.** Heuristic pattern match on source text without data-flow analysis. The usage context (security-relevant or not) must be confirmed manually; treat as preliminary.

**Recommendation.** Follow current OWASP Password Storage guidance (e.g. 600,000 iterations for PBKDF2-HMAC-SHA256) or use Argon2id.

**Retest procedure.** Re-scan the source and review the call sites listed in the evidence.

### QSI-2026-71546 — In bundled third-party code: Non-cryptographic generator next to key or seed generation in vendor/embit/src/embit/util/key.py

- Severity: **Info** · Classification: Potential cryptographic risk · Confidence: Medium
> **Analyst review (QSI review, 2026-10-29): not applicable to this code.** The vendored copy of embit's util/key.py (Bitcoin Core's test_framework key.py, whose ECKey.generate() uses Python's random module). Krux never calls it: none of its source files under src/ imports embit.util.key, and on the device keys come from the C secp256k1 module. The finding belongs to embit, where it is recorded (QSI review, 2026-11-23).
- Affected asset: `vendor/embit/src/embit/util/key.py:keygen`
- Data source: vendor/embit/src/embit/util/key.py
- Detection method: Regular-expression matching of language-specific API patterns.
- Analyzer: entropy 1.57.0 · 2026-12-24 20:03 UTC
- Priority score: 30.6 / 100
- CVSS v3.1: not applicable

'random.randrange(' at line 374, within a few lines of 'generate_privkey' (1 occurrence(s)).

**Potential impact.** Mnemonics, seeds or private keys drawn from such a generator can be enumerated from its small internal state: Milk Sad (CVE-2023-39910, mt19937 behind 'bx seed') and Trust Wallet (CVE-2023-31290) lost funds this way.

**Reproduction steps.**

```
Open line 374 in the supplied file vendor/embit/src/embit/util/key.py and inspect the quoted lines (see evidence).
```

**Evidence.**

_file_excerpt · [vendor/embit/src/embit/util/key.py](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/vendor/embit/src/embit/util/key.py#L374) · line 374 · SHA-256 6a16bf61b745add23af0bcc22cb0758b1719a6aead17b725bb75597ba4738788_

```
  372 | def generate_privkey():
  373 |     """Generate a valid random 32-byte private key."""
  374 |     return random.randrange(1, SECP256K1_ORDER).to_bytes(32, "big")
  375 | 
  376 | 
```

**Limitations of the check.** Heuristic pattern match on source text without data-flow analysis. The usage context (security-relevant or not) must be confirmed manually; treat as preliminary.

**Recommendation.** Use the platform CSPRNG (secrets, os.urandom, crypto.getRandomValues, crypto/rand, SecureRandom, OsRng) or a hardware TRNG for every key, seed and mnemonic.

**Retest procedure.** Re-scan the source and review the call sites listed in the evidence.

### QSI-2026-71547 — Signature and key sizes fixed without naming the algorithm: 2 place(s)

- Severity: **Info** · Classification: Improvement recommendation · Confidence: Medium
- Affected asset: `source code`
- Data source: src/krux/sats_vb.py
- Detection method: A classical size next to the name of a signature or public key, in a comparison, a fixed array, a constant, a column, a schema or a (v, r, s) parameter list; a size that names its algorithm, hashes, HMAC and webhook signatures, tests, generated and third-party code are left out.
- Analyzer: size_limits 1.57.0 · 2026-12-24 20:03 UTC
- Priority score: 30.4 / 100
- CVSS v3.1: not applicable

2 place(s) in 1 file(s) hold a signature or a public key of a fixed classical size (64 or 65 bytes for a signature, 32 to 65 for a key) and name no algorithm: code. The first is src/krux/sats_vb.py:43.

**Potential impact.** An ML-DSA-65 signature is 3,309 bytes and its public key 1,952 (FIPS 204); an SLH-DSA-128s signature is 7,856 bytes (FIPS 205). Each of these places refuses them, so the library underneath can be ready while the product is not. Contracts, databases and interfaces take longest: a deployed contract cannot learn a new length, and other systems depend on the others. This is work for the migration plan, not a weakness today.

**Reproduction steps.**

```
Open src/krux/sats_vb.py:43 and inspect the quoted lines; the evidence lists further files.
```

**Evidence.**

_file_excerpt · [src/krux/sats_vb.py](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/src/krux/sats_vb.py#L43) · line 43 · SHA-256 1e1cfb05025c17b74f555fd86c563a6c3ef12e3aed89f31e6e502a7e717ccdb9_

```
   43 |     PUBKEY_SIZE = 33
```

_file_excerpt · [src/krux/sats_vb.py](https://github.com/selfcustody/krux/blob/9b3a4314a205767606b1ad9fbd1da06ad908f38e/src/krux/sats_vb.py#L44) · line 44 · SHA-256 bfcf6fe3aa6f451d7e56f999f40444ce42513cb60003fd33f76a44f8eff69d34_

```
   44 |     SIGNATURE_SIZE = 72
```

**Limitations of the check.** A size computed at run time or kept in a configuration is not seen. Sizes that a network's own protocol fixes change with that protocol, not with the project.

**Recommendation.** In contracts take the signature as one bytes value and leave its check to the account or to a registered verifier (ERC-1271, ERC-7913). In databases and interfaces keep the algorithm's name next to every signature and key and set the limit for the largest scheme you may accept. In code take the length from the algorithm's identifier. Circle's readiness targets of December 2026 ask the same of systems that handle USDC: verification that accepts any approved algorithm, keys and signatures tagged with their scheme.

**Retest procedure.** Re-scan the source and review the call sites listed in the evidence.

### QSI-2026-71548 — 68 advisories in 8 development or build-only PyPI package(s)

- Severity: **Info** · Classification: Improvement recommendation · Confidence: Medium
> **Analyst review (QSI review, 2026-10-29): not applicable to this code.** Correct as a single non-runtime summary, and it is the one thing in this audit that the submodule fix made worse before a second fix made it right. vendor/embit/poetry.lock pins 55 packages and every one of them is `optional = true` behind `markers = 'extra == "dev"'`, so embit has no unconditional runtime dependencies at all: the lock file describes how embit is developed and documented, not what it ships. Read by Poetry groups alone they all appeared to be runtime — Poetry 2 files extras under the main group — and this repository briefly reported one critical and sixteen high advisories, eleven of them virtualenv, for a device that runs MicroPython on a K210 and pip-installs nothing. The parser now treats an optional package gated behind a development-shaped extra as non-runtime. Nothing in this group reaches the firmware.
- Affected asset: `dependencies:PyPI:non-runtime`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch lookup of exact versions; scope from devDependencies, package-lock.json dev flags, pnpm importers sections, the Cargo.lock graph rooted at the Cargo.toml tables, and — for yarn.lock, which records no scope — the lock graph walked from package.json. Where a runtime requirement cannot be resolved in a lock, that lock is left unclassified rather than risking a package being set aside wrongly.
- Analyzer: dependencies 1.57.0 · 2026-12-24 20:03 UTC
- Priority score: 18.3 / 100
- CVSS v3.1: not applicable

OSV.dev lists 68 advisories (17 rated high or critical) for 8 PyPI package(s) that only development or build tooling pulls in (vendor/embit/poetry.lock): e.g. black@26.3.1 [dev]: GHSA-cg8m-r9f2-5wm2; certifi@2026.2.25 [dev]: GHSA-6q48-6c7w-9gw2; filelock@3.25.2 [dev]: GHSA-22wc-j8c9-7gxg, GHSA-386w-3w6q-9c53, GHSA-567q-5qvw-pf92, GHSA-57mc-wxv7-332q, GHSA-5qxg-3g64-7g62, GHSA-69hj-f68j-2879, GHSA-6hxh-7x44-pwfg, GHSA-6w8w-m5rc-xhvp, GHSA-7mx6-8qvh-pvc4, GHSA-8f2v-28m2-26xx, GHSA-8gxc-gmm5-cjc4, GHSA-8mx5-7m5m-r77g, GHSA-9vhv-jxww-xfm5, GHSA-c7vg-7rqj-fjhq, GHSA-cwqr-hh33-gh44, GHSA-cx2x-xp53-fq3w, GHSA-f37p-fqrx-f498, GHSA-f65c-c2qh-wf3m, GHSA-fff3-xpx8-wvvv, GHSA-fmp2-7mgr-gp5h (20 of 36 listed; see OSV.dev for the rest); idna@3.11 [dev]: GHSA-65pc-fj4g-8rjx; mkdocs-material@9.7.6 [dev]: GHSA-xvg9-69gf-fjrf. The evidence lists 52 of them: a report lists at most 20 advisories per package, and OSV.dev has 36 for filelock@3.25.2. The manifests mark them as such (devDependencies, "dev": true in package-lock.json, pnpm importers sections, [dev-dependencies]/[build-dependencies] reached through Cargo.lock, or — for yarn.lock, which records no scope at all — package.json reached through the lock graph), so they are not part of what ships.

**Potential impact.** They do not reach users of the product. They can affect developer machines and CI (supply chain): a compromised or vulnerable tool can tamper with builds.

**Reproduction steps.**

```
Look the packages listed in the evidence up at https://osv.dev and check their scope in vendor/embit/poetry.lock.
```

**Evidence.**

_tool_output · [OSV.dev (PyPI)](https://osv.dev/) · vendor/embit/poetry.lock · SHA-256 a71a4d9753127bf6130ba4bbe6d88e218d9ad1de7d6c42972664ab37911fb8f7_

```
black@26.3.1 [dev]: GHSA-cg8m-r9f2-5wm2
certifi@2026.2.25 [dev]: GHSA-6q48-6c7w-9gw2
filelock@3.25.2 [dev]: GHSA-22wc-j8c9-7gxg, GHSA-386w-3w6q-9c53, GHSA-567q-5qvw-pf92, GHSA-57mc-wxv7-332q, GHSA-5qxg-3g64-7g62, GHSA-69hj-f68j-2879, GHSA-6hxh-7x44-pwfg, GHSA-6w8w-m5rc-xhvp, GHSA-7mx6-8qvh-pvc4, GHSA-8f2v-28m2-26xx, GHSA-8gxc-gmm5-cjc4, GHSA-8mx5-7m5m-r77g, GHSA-9vhv-jxww-xfm5, GHSA-c7vg-7rqj-fjhq, GHSA-cwqr-hh33-gh44, GHSA-cx2x-xp53-fq3w, GHSA-f37p-fqrx-f498, GHSA-f65c-c2qh-wf3m, GHSA-fff3-xpx8-wvvv, GHSA-fmp2-7mgr-gp5h (20 of 36 listed; see OSV.dev for the rest)
idna@3.11 [dev]: GHSA-65pc-fj4g-8rjx
mkdocs-material@9.7.6 [dev]: GHSA-xvg9-69gf-fjrf
pymdown-extensions@10.21 [dev]: GHSA-62q4-447f-wv8h, GHSA-9xwg-3r6f-jcx2, GHSA-gm37-52c6-37mw
urllib3@2.6.3 [dev]: GHSA-8988-9cw3-xx77, GHSA-gh4c-6fx4-qh6g, GHSA-mf9v-mfxr-j63j, GHSA-qccp-gfcp-xxvc, GHSA-vxq7-64xx-v4gw
virtualenv@21.2.0 [dev]: GHSA-394h-qwmc-48pf, GHSA-43mp-35q3-x3fq, GHSA-494p-63j8-28p3, GHSA-558c-9hv2-4prj, GHSA-5vjq-rrrf-7h2q, GHSA-6w3r-xr62-4xcp, GHSA-8rjx-v5ww-45pp, GHSA-94p9-xgh2-xp45, GHSA-9h9j-4vrj-gf7g, GHSA-c947-3pg5-gm8q, GHSA-c978-59m8-c77v, GHSA-cw65-gx24-rc82, GHSA-cx28-75q4-x26q, GHSA-fc2g-4w5p-6whm, GHSA-hhxq-47xx-j5xx, GHSA-p58f-9548-mpm2, GHSA-qmx5-4p3x-wvqf, GHSA-vxj4-q4g9-crj7, GHSA-x78j-v8h9-3j2q, PYSEC-2026-4372
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time. Scopes come from the manifests; a registry crate's own build dependencies cannot be told apart in Cargo.lock, so the runtime set may be larger than reality, never smaller.

**Recommendation.** Update the tooling during routine maintenance; prioritise packages that run in CI with secrets or that produce release artefacts.

**Retest procedure.** Re-run the dependency scan after updating.


## 8. Post-quantum assessment

| | Key establishment (x = how long data must stay confidential; harvest now, decrypt later) | Signatures (x = how long signatures/keys must stay trusted) |
|---|---|---|
| Data/key lifetime x | 10 | 10 |
| Migration time y | 5 | 5 |
| Assumed years to CRQC z | 8 (early) | 8 |
| x + y − z | 7 → migration would finish too late under this scenario | 7 → migration would finish too late under this scenario |
#### Where z comes from

Averaged expert likelihood that a CRQC exists within each horizon, from the annual survey published by the author of this inequality. Likelihood estimates, not predictions of a date.

| Within | Likelihood | The report's wording |
|---|---|---|
| 5 years | ~15% | averaged estimate |
| 10 years | 28-49% | quite possible |
| 15 years | 51-70% | likely |

**Why this scenario (early, z = 8):** Inside the 10-year horizon the survey puts at 28-49% ('quite possible'), and consistent with the BSI estimate of 15 years that 'could shrink to 10 or even less'. Use it for data that must stay confidential for decades, where being wrong is expensive.
_Planning assumptions: x for key establishment, x for signatures, y are the defaults of the risk profile “Crypto exchange, custodian or wallet”, not the client's figures; with the client's actual lifetimes the verdict can change._

### Post-quantum maturity: Level 0 of 4 — no post-quantum cryptography

- Classical only — threshold signing and MPC protocols: Pedersen commitment (6 file(s))

**Next step:** Inventory where classical public-key cryptography protects long-lived data and keys, and choose the first migration: usually a hybrid TLS key exchange and wrapped keys.

_Levels: 0 none; 1 present, not wired; 2 in use outside the critical paths; 3 hybrid in a critical path; 4 post-quantum by default in the critical paths (root of trust, key wrapping, channel key exchange). Judged from code and manifests._

### What the quantum-vulnerable algorithms do

| Role | Algorithms (files) | ID | First step |
|---|---|---|---|
| **transaction and message signing** | ECDSA (33) | QSI-2026-71537 | Follow each chain's post-quantum roadmap, avoid public-key reuse, and keep signers ready to add post-quantum signature schemes as chains adopt them |

_Roles are judged from file paths, function names and the code around each match; review confirms them. Root-of-trust keys and wrapped keys come first: they are hard to replace or can be recorded today._
No readiness questionnaire was completed for this project.

### Quantum algorithms relevant to this inventory

| Quantum algorithm | Effect | Attack model | Inventoried algorithms (rows) | What it means for this audit |
|---|---|---|---|---|
| Shor's algorithm — elliptic-curve discrete logarithms | breaks | Q1 | ECDH (4), ECDSA (51), Pedersen commitment (6), Schnorr (BIP-340) (12) | Elliptic-curve keys are expected to fall before RSA keys of comparable classical strength. On blockchains, coins whose public key is already on chain (reused addresses, pay-to-public-key and Taproot outputs) are exposed first; plan the move to post-quantum signatures and avoid key reuse in the meantime. |
| Grover's algorithm — key search and preimages | weakens (larger keys restore the margin) | Q1 | AES (size set by the key) (1), HMAC (6), PBKDF2 (4), RIPEMD-160 (2), SHA-2 (18) | Not a break. 256-bit keys (AES-256, ChaCha20) keep a comfortable margin; AES-128 meets NIST category 1, while some authorities ask for 256-bit keys in quantum-resistant contexts (see the AES-128 entry). Prefer 256-bit keys for long-lived data; 256-bit hashes need no change for preimage resistance. |
| Brassard–Høyer–Tapp — collision search | weakens (larger keys restore the margin) | Q1 | RIPEMD-160 (2), SHA-2 (18) | 256-bit hashes (SHA-256, SHA3-256) remain adequate for collision resistance; 160-bit hashes are already weak classically (SHA-1 collisions are practical). Use 384/512-bit hashes where NIST categories 4–5 are required. |
| Simon's algorithm — superposition attacks on symmetric constructions | only with superposition queries | Q2 | GCM mode (2) | No action for ordinary deployments of AES-GCM or CBC-MAC — the attack model does not apply. Record it as a model assumption; see the offline variant for Even–Mansour-type designs. |

_Effects: breaks — replace the algorithm; weakens — larger keys or outputs restore the margin; included in standard parameters — no action at standard parameter sets; only with superposition queries — not applicable to ordinary deployments._


### NSA's CNSA 2.0 and this inventory

**Not CNSA 2.0 yet. Inventory rows: outside the suite — 66; parameter set to check — 28.**

| Algorithm (parameter set) | Rows | CNSA 2.0 expects |
|---|---|---|
| **Not in CNSA 2.0** | | |
| ECDSA (secp256k1) | 34 | ML-DSA-87 (LMS or XMSS for software and firmware signing) |
| SHA-2 (SHA-256) | 18 | SHA-384 or SHA-512 |
| Schnorr (BIP-340) | 12 | ML-DSA-87 (LMS or XMSS for software and firmware signing) |
| RIPEMD-160 | 2 | SHA-384 or SHA-512 |
| **Depends on the parameter set** | | |
| ECDSA | 17 | P-384: CNSA 1.0 only; CNSA 2.0: ML-DSA-87 (LMS or XMSS for software and firmware signing) |
| HMAC | 6 | HMAC over SHA-384 or SHA-512 |
| ECDH | 4 | P-384: CNSA 1.0 only; CNSA 2.0: ML-KEM-1024 |
| AES (size set by the key) | 1 | AES-256 |

_Not judged: 15 row(s) of kinds the suite lists no algorithm for (modes, password hashing, protocols, formats, proof systems); 0 library row(s), since CNSA 2.0 judges algorithms, not packages; 0 row(s) not resolved to the registry._

**Named in NSA's advisory of 2 December 2026.** The advisory asks to record, in particular, DSA, elliptic curves other than P-384 or P-521 for ECDH or ECDSA, EdDSA, deprecated Diffie-Hellman groups and pairing-based cryptography. Inventory rows of those kinds: 34.

| Algorithm (parameter set) | Rows |
|---|---|
| ECDSA (secp256k1) — ECDH or ECDSA on a curve other than P-384 or P-521 | 34 |

_NSA names no broken algorithm. Specialists read the list as a warning about 256-bit elliptic curves (P-256, Curve25519/Ed25519); the advisory keeps RSA of 3072 bits or more and P-384 as the interim and allows hybrids per RFC 10024. Other schemes on the same curves (Schnorr BIP-340, FROST, sr25519) are not named and not counted here, though they rest on the same discrete logarithm._

**NSA's timeline**

| When | What | Sources |
|---|---|---|
| 2025 | Software and firmware signing; web browsers, servers and cloud services: support and prefer CNSA 2.0 (2022 advisory). | CNSA2 |
| 2026 | Traditional networking equipment (VPNs, routers): support and prefer CNSA 2.0 (2022 advisory). | CNSA2 |
| 13 Oct 2026 | CNSA 2.0 FAQ v2.2: restates CNSS Policy 15's dates; hash-based signatures narrowed to single-tree LMS and XMSS; SLH-DSA, HashML-DSA and general-purpose SHA-3 not allowed; FN-DSA not to be added. | CNSA2-FAQ |
| 2 Dec 2026 | Advisory «Immediate Actions to Push Toward Post-Quantum»: accelerate now; flag DSA, curves other than P-384/P-521, EdDSA, deprecated Diffie-Hellman groups and pairing-based cryptography; a hybrid per RFC 10024 where needed; RSA 3072+ or P-384 for roots; CNSA 1.0 as the interim. | NSA-CSA-PQC-2026 |
| 1 Jan 2027 | New National Security System acquisitions CNSA 2.0 compliant unless otherwise noted; no new NSS product with a burned-in root of trust on a quantum-vulnerable primitive; NIAP evaluates only products at least CNSA 1.0 compliant. | CNSSP15, CNSA2-FAQ, NIAP-PL33 |
| 2027 | Operating systems: support and prefer CNSA 2.0 (2022 advisory). | CNSA2 |
| late 2027 | NIAP expected to start archiving the certificates of partially quantum-resistant and quantum-vulnerable products; products with archived certificates no longer fit NSS. | CNSA2-FAQ |
| 1 Jan 2028 | NIAP evaluates only products CNSA 2.0 compliant for every cryptographic function. | NIAP-PL33 |
| 2030 | Software and firmware signing, networking equipment: CNSA 2.0 exclusively; niche equipment: support and prefer (2022 advisory). | CNSA2 |
| 31 Dec 2030 | NSS equipment and services that cannot support CNSA 2.0 phased out unless granted an exception; NSA expects encryption broadly quantum-resistant by default. Executive Order 14412: post-quantum key establishment for directed federal civilian systems. | CNSSP15, CNSA2-FAQ |
| 31 Dec 2031 | CNSA 2.0 mandated for use unless otherwise noted: full quantum resistance for NSS. Executive Order 14412: full quantum resistance, signatures included, for directed federal civilian systems. | CNSSP15, CNSA2-FAQ |
| 2033 | 2022 advisory: browsers, servers, cloud services, operating systems and niche equipment CNSA 2.0 exclusively; custom applications and legacy equipment updated or replaced. CNSS Policy 15 now asks for full CNSA 2.0 by 31 Dec 2031. | CNSA2, CNSA2-FAQ |
| 2035 | All National Security Systems quantum-resistant (NSM-10); NSA intends to get there well ahead of it. | CNSA2, CNSA2-FAQ |

_CNSA 2.0 is binding on US National Security Systems and, through NIAP, on the products evaluated for them; elsewhere it is the strictest public profile. Its list is closed, so an algorithm the suite does not name is outside it. This is an inventory view, not an attestation: whether a TLS or SSH configuration meets NSA's profiles (TLS 1.3 only, ML-KEM-1024 as the only group, ML-DSA-87, no early data; mlkem1024-sha384 and ssh-mldsa-87 for SSH) and whether implementations are validated are separate checks. NSA's FAQ adds that cryptocurrencies are typically not National Security Systems: their communities make their own risk determinations and 'may choose whether to follow NSA public guidance'._


## 9. Limitations and assumptions

- This report presents automated and documented analysis results for the stated scope. It is not a legal opinion, a certification or an attestation of compliance with any standard.
- z is a planning assumption chosen per risk profile, not a prediction. A cryptographically relevant quantum computer is not publicly known to exist today.
- tls_key_exchange_groups: 55 (examples: vendor/embit/poetry.lock line 9: not in the algorithm registry, not assessed: ["main"]; vendor/embit/poetry.lock line 25: not in the algorithm registry, not assessed: ["main"]; vendor/embit/poetry.lock line 46: not in the algorithm registry, not assessed: ["main"])
- osv_advisories: 1 (examples: PyPI/filelock@3.25.2: 36 advisories at OSV.dev, the first 20 are listed in the development-only summary (DEP-ADVISORY-DEV), which counts them all; see OSV.dev for the rest)
- bn254: 1 (examples: the map of what rests on the BN254 curve is not part of a public report, whether or not the project uses the curve; it is made for the project itself and given to it on request)

## 10. Remediation plan / Priorities for 30, 60 and 90 days

### 30 days

| Priority | ID | Action | Type | Closure criteria |
|---|---|---|---|---|
### 60 days

| Priority | ID | Action | Type | Closure criteria |
|---|---|---|---|---|
| P2 | QSI-2026-71536 | Use an AEAD mode (GCM) with unique nonces. | root-cause fix | Re-scan the source and review the call sites listed in the evidence. |
| P2 | QSI-2026-71539 | Generate a random IV for every encryption at the calls in firmware/Kboot/build/ktool.py. | root-cause fix | Every encryption in firmware/Kboot/build/ktool.py receives a freshly generated IV. |
### 90 days

| Priority | ID | Action | Type | Closure criteria |
|---|---|---|---|---|
| P3 | QSI-2026-71537 | Add ECDSA (source code) to the cryptographic inventory with an owner and a data-lifetime estimate; design for crypto-agility (algorithm identifiers, configurable providers). | short-term risk reduction | Inventory entry with owner, lifetime and target algorithm exists. |
| P3 | QSI-2026-71541 | Add Pedersen commitment (source code) to the cryptographic inventory with an owner and a data-lifetime estimate; design for crypto-agility (algorithm identifiers, configurable providers). | short-term risk reduction | Inventory entry with owner, lifetime and target algorithm exists. |
| P3 | QSI-2026-71542 | Add Schnorr (BIP-340) (source code) to the cryptographic inventory with an owner and a data-lifetime estimate; design for crypto-agility (algorithm identifiers, configurable providers). | short-term risk reduction | Inventory entry with owner, lifetime and target algorithm exists. |
| P3 | QSI-2026-71540 | Add ECDH (source code) to the cryptographic inventory with an owner and a data-lifetime estimate; design for crypto-agility (algorithm identifiers, configurable providers). | short-term risk reduction | Inventory entry with owner, lifetime and target algorithm exists. |
| P3 | QSI-2026-71543 | Add ECDSA (source code) to the cryptographic inventory with an owner and a data-lifetime estimate; design for crypto-agility (algorithm identifiers, configurable providers). | short-term risk reduction | Inventory entry with owner, lifetime and target algorithm exists. |
| P3 | QSI-2026-71544 | Add Schnorr (BIP-340) (source code) to the cryptographic inventory with an owner and a data-lifetime estimate; design for crypto-agility (algorithm identifiers, configurable providers). | short-term risk reduction | Inventory entry with owner, lifetime and target algorithm exists. |
| P4 | QSI-2026-71537 | Plan the move from ECDSA to ML-DSA (FIPS 204) or SLH-DSA (FIPS 205), in a hybrid/composite form where the ecosystem supports it; the date depends on support in your libraries and protocols and at your counterparties. | root-cause fix | A re-audit finds ECDSA here only together with a post-quantum algorithm, or not at all. |
| P4 | QSI-2026-71541 | Plan the move from Pedersen commitment to a proof system that rests on hashes, once the protocol supports one; the date depends on support in your libraries and protocols and at your counterparties. | root-cause fix | A re-audit finds Pedersen commitment here only together with a post-quantum algorithm, or not at all. |
| P4 | QSI-2026-71542 | Plan the move from Schnorr (BIP-340) to the post-quantum signature scheme that the network or protocol adopts; the date depends on support in your libraries and protocols and at your counterparties. | root-cause fix | A re-audit finds Schnorr (BIP-340) here only together with a post-quantum algorithm, or not at all. |
| P4 | QSI-2026-71540 | Plan the move from ECDH to hybrid key establishment with ML-KEM (FIPS 203), e.g. X25519MLKEM768 in TLS 1.3 or mlkem768x25519-sha256 in SSH; the date depends on support in your libraries and protocols and at your counterparties. | root-cause fix | A re-audit finds ECDH here only together with a post-quantum algorithm, or not at all. |
| P4 | QSI-2026-71543 | Plan the move from ECDSA to ML-DSA (FIPS 204) or SLH-DSA (FIPS 205), in a hybrid/composite form where the ecosystem supports it; the date depends on support in your libraries and protocols and at your counterparties. | root-cause fix | A re-audit finds ECDSA here only together with a post-quantum algorithm, or not at all. |
| P4 | QSI-2026-71544 | Plan the move from Schnorr (BIP-340) to the post-quantum signature scheme that the network or protocol adopts; the date depends on support in your libraries and protocols and at your counterparties. | root-cause fix | A re-audit finds Schnorr (BIP-340) here only together with a post-quantum algorithm, or not at all. |
| P4 | QSI-2026-71538 | Use an AEAD mode (GCM) with unique nonces. | root-cause fix | Re-scan the source and review the call sites listed in the evidence. |
| P4 | QSI-2026-71545 | Follow current OWASP Password Storage guidance (e.g. 600,000 iterations for PBKDF2-HMAC-SHA256) or use Argon2id. | root-cause fix | Re-scan the source and review the call sites listed in the evidence. |
| P4 | QSI-2026-71546 | Use the platform CSPRNG (secrets, os.urandom, crypto.getRandomValues, crypto/rand, SecureRandom, OsRng) or a hardware TRNG for every key, seed and mnemonic. | root-cause fix | Re-scan the source and review the call sites listed in the evidence. |
| P4 | QSI-2026-71547 | In contracts take the signature as one bytes value and leave its check to the account or to a registered verifier (ERC-1271, ERC-7913). In databases and interfaces keep the algorithm's name next to every signature and key and set the limit for the largest scheme you may accept. In code take the length from the algorithm's identifier. Circle's readiness targets of December 2026 ask the same of systems that handle USDC: verification that accepts any approved algorithm, keys and signatures tagged with their scheme. | root-cause fix | Re-scan the source and review the call sites listed in the evidence. |
| P4 | QSI-2026-71548 | Update the development and build dependencies listed in the evidence. | root-cause fix | The dependency scan reports no advisories for tooling packages, or the remaining ones are recorded. |

## 11. Tools used

- blockchain 1.0.1
- bn254 1.0.2
- certificates 1.4.0
- chain_map 1.2.5
- configs 1.3.0
- crediting 1.5.2
- dependencies 1.7.0
- ebics 1.1.0
- hndl 1.1.1
- inventory_document 1.2.1
- jvm_crypto 1.1.0
- key_storage 1.0.0
- mpc 1.0.0
- pq_diversity 1.1.0
- reserve_keys 1.0.0
- size_limits 1.1.0
- solidity 1.12.3
- source_code 1.27.0
- tls_code 1.2.0
- tls_live 1.1.0
- token_control 1.1.0
- ton_contracts 1.0.1
- validator_keys 1.5.0
- wallet_login 1.0.0
- withdrawal_contracts 1.0.0
- zk_params 1.0.0
- qsi-engine 1.57.0
- OSV.dev API v1

## 12. Sources and normative documents

1. A. Becker et al. — Commercial National Security Algorithm (CNSA) Suite 2.0 Profile for SSH (draft-becker-cnsa2-ssh-profile-08) — IETF Internet-Draft by NSA's Center for Cybersecurity Standards. <https://datatracker.ietf.org/doc/draft-becker-cnsa2-ssh-profile/> (Informational draft, revision 08 of 2026-12-03; read 2026-12-04. Key exchange mlkem1024-sha384 (exchange hash SHA-384 or SHA-512), host and user keys ssh-mldsa-87, AEAD_AES_256_GCM or aes256-gcm@openssh.com, and no other algorithm negotiated; no trust on first use; no host-based, keyboard-interactive or 'none' authentication.)
2. A. Becker, M. Jenkins — Commercial National Security Algorithm (CNSA) Suite 2.0 Profile for TLS 1.3 (draft-becker-cnsa2-tls-profile-06) — IETF Internet-Draft by NSA's Center for Cybersecurity Standards. <https://datatracker.ietf.org/doc/draft-becker-cnsa2-tls-profile/> (Informational draft, revision 06 of 2026-10-30, not an IETF standard; read 2026-12-04. TLS 1.3 or DTLS 1.3 only; TLS_AES_256_GCM_SHA384 first; ML-KEM-1024 (0x0202) the only key exchange a CNSA-compliant server accepts; ML-DSA-87 (0x0906) the only signature, HashML-DSA not permitted; HKDF with SHA-384; no early data; external PSKs only alongside certificates. A connection at TLS 1.2 or lower cannot be CNSA 2.0 compliant.)
3. A. Chailloux, M. Naya-Plasencia, A. Schrottenloher — An Efficient Quantum Collision Search Algorithm and Implications on Symmetric Cryptography (ASIACRYPT 2017; IACR ePrint 2017/847) — IACR ePrint. <https://eprint.iacr.org/2017/847> (peer-reviewed article: Õ(2^{2n/5}) time, O(n) qubits, Õ(2^{n/5}) classical memory)
4. C. Chevignard, P.-A. Fouque, A. Schrottenloher — Reducing the Number of Qubits in Quantum Discrete Logarithms on Elliptic Curves (IACR ePrint 2026/280) — IACR ePrint. <https://eprint.iacr.org/2026/280> (revision of a EUROCRYPT 2026 paper: 3.12n + o(n) qubits; for n = 256, 1193 qubits and 22 runs of 2^38.98 Toffoli gates)
5. C. Zalka — Grover's quantum searching algorithm is optimal (Phys. Rev. A 60, 2746, 1999; arXiv:quant-ph/9711070) — APS. <https://doi.org/10.1103/PhysRevA.60.2746> (peer-reviewed article: optimal for any success probability; parallel search gains no more than splitting the space)
6. CNSS Policy 15: Use of Public Standards for Secure Information Sharing (March 2025) — Committee on National Security Systems. <https://www.cnss.gov/CNSS/issuances/Policies.cfm> (national policy that makes CNSA binding on National Security Systems, released 2025-03-04 (date from nsa.gov's Post-Quantum Cybersecurity Resources page). As NSA's FAQ v2.2 and its advisory of 2026-12-02 restate it: CNSA 2.0 in new NSS acquisitions from 2027-01-01 unless otherwise noted, equipment that cannot support CNSA 2.0 phased out by 2030-12-31, CNSA 2.0 mandated by 2031-12-31; earlier waivers revoked. The policy text itself was not read by QSI.)
7. CVE-2023-31290 — Trust Wallet Core: 32 bits of mnemonic entropy (mt19937 seeded with one 32-bit value) — NIST NVD. <https://nvd.nist.gov/vuln/detail/CVE-2023-31290> (published 2023-04-27; Trust Wallet Core before 3.1.1 (browser extension 0.0.172-0.0.182), exploited in the wild in December 2022 and March 2023: only about four billion possible mnemonics)
8. CVE-2023-39910 — Libbitcoin Explorer 'bx seed' entropy (Milk Sad): mt19937 limits it to 32 bits — NIST NVD. <https://nvd.nist.gov/vuln/detail/CVE-2023-39910> (published 2023-08-09; Libbitcoin Explorer 3.0.0-3.6.0, exploited in the wild in 2023)
9. CWE-329 — Generation of Predictable IV with CBC Mode — MITRE. <https://cwe.mitre.org/data/definitions/329.html> (weakness catalogue entry: an IV that repeats or can be predicted lets CBC show which plaintexts repeat and opens it to chosen-plaintext attacks)
10. CWE-338 — Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG) — MITRE. <https://cwe.mitre.org/data/definitions/338.html> (weakness catalogue entry: the consequence is predictable values where unpredictability was assumed, which is what makes a token or key guessable)
11. Circle — Post-Quantum Readiness Targets: 31 March 2027 for its most sensitive keys; verification that accepts any approved algorithm instead of a single hard-coded one, keys and signatures tagged with the scheme they use, a controlled way to add verifiers — Circle. <https://www.circle.com/blog/circles-post-quantum-readiness-targets> (published 2026-12-14; asks the ecosystem to aim for the same date)
12. Common Vulnerability Scoring System v3.1: Specification Document — FIRST. <https://www.first.org/cvss/v3.1/specification-document> (final)
13. D. J. Bernstein — Cost analysis of hash collisions: Will quantum computers make SHARCS obsolete? (2009) — cr.yp.to. <https://cr.yp.to/hash/collisioncost-20090823.pdf> (paper dated 2009-08-23)
14. D. Litinski — How to compute a 256-bit elliptic curve private key with only 50 million Toffoli gates (arXiv:2306.08585) — arXiv. <https://arxiv.org/abs/2306.08585> (preprint (2023-06-14): 6000 modules × 1152 physical qubits, one key per 10 minutes under its architecture assumptions)
15. D. R. Simon — On the Power of Quantum Computation (SIAM J. Comput. 26, 1997) — SIAM. <https://doi.org/10.1137/S0097539796298637> (peer-reviewed article)
16. ERC-1271 — Standard Signature Validation Method for Contracts — Ethereum Improvement Proposals. <https://eips.ethereum.org/EIPS/eip-1271> (Final)
17. ERC-7913 — Signature Verifiers (keys of any length without an address, verifier || key) — Ethereum Improvement Proposals. <https://eips.ethereum.org/EIPS/eip-7913> (Final)
18. F. Valsorda — What to Make of the NSA Advisory — words.filippo.io. <https://words.filippo.io/nsa-advisory/> (expert reading of 2026-12-02 (re-affirmed 2026-12-04) that quotes the advisory: 256-bit elliptic curves (P-256, Curve25519/X25519/Ed25519) are likely broken or much weaker than thought; RSA and P-384 an interim; ML-KEM and ML-DSA fine. An interpretation: NSA has not named the affected algorithms)
19. FIPS 203 — Module-Lattice-Based Key-Encapsulation Mechanism Standard (ML-KEM) — NIST. <https://csrc.nist.gov/pubs/fips/203/final> (final (August 2024))
20. FIPS 204 — Module-Lattice-Based Digital Signature Standard (ML-DSA) — NIST. <https://csrc.nist.gov/pubs/fips/204/final> (final (August 2024))
21. FIPS 205 — Stateless Hash-Based Digital Signature Standard (SLH-DSA) — NIST. <https://csrc.nist.gov/pubs/fips/205/final> (final (August 2024))
22. G. Brassard, P. Høyer, A. Tapp — Quantum Algorithm for the Collision Problem (LATIN '98; arXiv:quant-ph/9705002) — Springer / arXiv. <https://arxiv.org/abs/quant-ph/9705002> (peer-reviewed article: collisions of r-to-one functions in O((N/r)^{1/3}) expected evaluations)
23. H. Kuwakado, M. Morii — Quantum distinguisher between the 3-round Feistel cipher and the random permutation (IEEE ISIT 2010) — IEEE. <https://ieeexplore.ieee.org/document/5513654> (peer-reviewed conference paper)
24. J. Proos, C. Zalka — Shor's discrete logarithm quantum algorithm for elliptic curves (Quantum Inf. Comput. 3(4), 2003; arXiv:quant-ph/0301141) — Quantum Information & Computation. <https://doi.org/10.26421/QIC3.4-3> (peer-reviewed article)
25. L. K. Grover — A fast quantum mechanical algorithm for database search (STOC 1996) — ACM. <https://doi.org/10.1145/237814.237866> (peer-reviewed article)
26. M. Amy et al. — Estimating the cost of generic quantum pre-image attacks on SHA-2 and SHA-3 (SAC 2016; arXiv:1603.09383) — Springer / arXiv. <https://arxiv.org/abs/1603.09383> (peer-reviewed article: SHA-256 about 2^153.8 surface-code cycles on 2^12.6 logical qubits; SHA3-256 about 2^146.5 cycles on 2^20)
27. M. Cain et al. — Shor's algorithm is possible with as few as 10,000 reconfigurable atomic qubits (arXiv:2603.28627) — arXiv. <https://arxiv.org/abs/2603.28627> (preprint (2026-03-30): P-256 in a few days with 26,000 physical neutral-atom qubits; RSA-2048 one to two orders of magnitude longer)
28. M. Jenkins, A. Becker — CNSA Suite 2.0 Profile for Certificates and Certificate Revocation Lists (draft-jenkins-cnsa2-pkix-profile-08) — IETF Internet-Draft by NSA's Center for Cybersecurity Standards. <https://datatracker.ietf.org/doc/draft-jenkins-cnsa2-pkix-profile/> (Informational draft, revision 08 of 2026-12-02; read 2026-12-04. NSA selected ML-DSA-87 and ML-KEM-1024 from NIST's post-quantum standards; with SHA-384 (preferred) or SHA-512, AES-256 and LMS/XMSS they make up CNSA 2.0. Certificates are signed with ML-DSA-87; HashML-DSA is not permitted.)
29. M. Kaplan, G. Leurent, A. Leverrier, M. Naya-Plasencia — Breaking Symmetric Cryptosystems using Quantum Period Finding (CRYPTO 2016; arXiv:1602.05973) — Springer / arXiv. <https://arxiv.org/abs/1602.05973> (peer-reviewed article: superposition-query forgeries on CBC-MAC, PMAC, GMAC, GCM, OCB)
30. M. Mosca — Cybersecurity in an Era with Quantum Computers: Will We Be Ready? (IEEE Security & Privacy, 2018) — IEEE. <https://doi.org/10.1109/MSP.2018.3761723> (peer-reviewed article; source of the x + y > z migration inequality)
31. M. Roetteler, M. Naehrig, K. Svore, K. Lauter — Quantum resource estimates for computing elliptic curve discrete logarithms (ASIACRYPT 2017) — IACR / arXiv. <https://arxiv.org/abs/1706.06752> (peer-reviewed article: at most 9n + 2⌈log2 n⌉ + 10 qubits and 448 n^3 log2 n + 4090 n^3 Toffoli gates)
32. NIAP Policy Letter #33 — CNSA transition for Common Criteria evaluations — National Information Assurance Partnership (NIAP). <https://www.niap-ccevs.org/Policy/policy-ltr-33.pdf> (as summarised by atsec on 2026-09-04 (QSI could not fetch the letter): from 2027-01-01 NIAP accepts into evaluation only products at least CNSA 1.0 compliant (non-compliant ones not posted after 2027-07-01); from 2028-01-01 only products CNSA 2.0 compliant for every cryptographic function (non-compliant ones not posted after 2029-01-01))
33. NIST IR 8547 — Transition to Post-Quantum Cryptography Standards — NIST. <https://csrc.nist.gov/pubs/ir/8547/final> (final (2026-10-27; the initial public draft of November 2024 is obsoleted). Tables 2 and 4: ECDSA, EdDSA and RSA signatures, finite-field and elliptic-curve DH and MQV, and RSA key establishment are deprecated after 2030 and disallowed after 2035 at every key size — the draft deprecated only the 112-bit level. A composite (hybrid) key establishment stays FIPS 140-validatable while one input comes from an approved scheme. Repeats the federal deadlines of OMB M-26-15: post-quantum key establishment by 2030-12-31 and signatures by 2031-12-31 for high value assets and high impact systems)
34. NIST SP 800-131A Rev. 2 — Transitioning the Use of Cryptographic Algorithms and Key Lengths — NIST. <https://csrc.nist.gov/pubs/sp/800/131/a/r2/final> (final (2019))
35. NIST SP 800-132 — Recommendation for Password-Based Key Derivation — NIST. <https://csrc.nist.gov/pubs/sp/800/132/final> (final (2010))
36. NIST — Post-Quantum Cryptography Standardization: Evaluation Criteria, Security (Call for Proposals, Section 4.A.5) — NIST. <https://csrc.nist.gov/Projects/Post-Quantum-Cryptography/Post-Quantum-Cryptography-Standardization/Evaluation-Criteria/Security-(Evaluation-Criteria)> (security categories: AES-128 key search 2^170/MAXDEPTH quantum gates, AES-192 2^233/MAXDEPTH, AES-256 2^298/MAXDEPTH; MAXDEPTH 2^40–2^96)
37. NSA — Announcing the Commercial National Security Algorithm Suite 2.0 (U/OO/194427-22, PP-22-1338, Ver. 1.0) — NSA. <https://media.defense.gov/2025/May/30/2003728741/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS.PDF> (cybersecurity advisory for U.S. National Security Systems; the file at this 2025 address carries the September 2022 Ver. 1.0 text (PP-22-1338). Read in full on 2026-12-07 from a copy the owner saved (automated download is refused). Table IV: AES-256, CRYSTALS-Kyber and -Dilithium at Level V (now ML-KEM-1024 and ML-DSA-87), SHA-384 or SHA-512, and LMS and XMSS for signing firmware and software ('All parameters approved for all classification levels', LMS 'SHA256/192 recommended'; 'all NIST SP 800-208 algorithms are approved for this use case', with SP 800-208's state management and signing in hardware; the FAQ v2.2 of October 2026 narrows this: 'The multi-tree algorithms HSS and XMSSMT are not allowed'). Table V, CNSA 1.0: AES-256, ECDH and ECDSA over P-384, SHA-384, DH and RSA with a 3072-bit minimum modulus. Per-category transition dates (signing 2025/2030; browsers, servers and cloud 2025/2033; networking 2026/2030; operating systems 2027/2033; niche equipment 2030/2033; custom and legacy replaced by 2033; complete by 2035), which CNSS Policy 15 of 2025 overtakes: CNSA 2.0 mandated by 31 December 2031 (FAQ v2.2). Footnote 1: hybrid solutions 'may be allowed or required due to protocol standards, product availability, or interoperability requirements', but CNSA 2.0 algorithms become mandatory to select. 'Using any cryptographic algorithms the National Manager did not approve is generally not allowed, and requires a waiver.')
38. NSA — Immediate Actions to Push Toward Post-Quantum (Cybersecurity Advisory PP-26-4956) — NSA. <https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF> (cybersecurity advisory of 2026-12-02 for National Security Systems, the Department of War and the Defense Industrial Base, cleared for broad release. Six actions: inventory; TLS 1.3 with post-quantum settings ('If needing a hybrid key exchange, configure according to IETF RFC 10024'); CAs and roots for the new algorithms ('RSA 3K or P-384 as the base size for roots', 2K only for legacy support); re-issued certificates, PKI and code signing; vendor updates; isolation and traffic monitoring, with CNSA 1.0 as the interim where CNSA 2.0 cannot run yet. The inventory is to flag 'algorithms not approved in CNSA 2.0 or CNSA 1.0 (e.g., DSA, elliptic curves other than P-384 or P-521 for ECDH or ECDSA, EdDSA, deprecated Diffie-Hellman groups, pairing-based cryptography)', and weaker curves and 'deprecated DH options (e.g., IKE groups 22-24)' are to be removed from preferences. Names no affected algorithm. Its appendix repeats CNSS Policy 15's tables: CNSA 2.0 (ML-DSA-87 'in any use case, including signing firmware and software'; LMS and XMSS; SHA3-384 or SHA3-512 'for internal hardware functionality only') and CNSA 1.0 (ECDH and ECDSA over P-384 only). Read in full on 2026-12-07 from a copy the owner saved (automated download is refused).)
39. NSA — NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems — NSA. <https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/> (press release of 2026-12-02, read 2026-12-07: 'Frontier SI companies have engaged with the U.S. government to responsibly disclose recent discoveries that impact the security of some cryptographic systems currently in use'; firmware signatures and hardware roots of trust first; CNSA 2.0 in acquisitions; inventory, assess risk, triage and implement)
40. NSA — The Commercial National Security Algorithm Suite 2.0 and Quantum Computing FAQ (Ver. 2.2, U/OO/6072712-26, PP-26-3194) — NSA. <https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0__FAQ_v2.2.PDF> (October 2026 (PDF dated 2026-10-13), the version NSA's advisory of 2026-12-02 cites; read in full on 2026-12-07 from a copy the owner saved (automated download is refused). Only single-tree LMS and XMSS ('The multi-tree algorithms HSS and XMSSMT are not allowed'), LMS SHA-256/192 preferred, signers CMVP-validated, verifiers CAVP; SLH-DSA 'not approved for any use in NSS'; validated ML-DSA for all signing uses, HashML-DSA not allowed, external mu fine; SHA3-384/512 only for integrity checks inside hardware, SHA-3 and SHAKE not general-purpose; no FN-DSA, no Ascon; hybrids not required, and NSS PKI without composite certificates. CNSS Policy 15's dates: new acquisitions CNSA 2.0 from 1 January 2027, no new product with a non-quantum-resistant burned-in root of trust from 2027, NIAP archiving from late 2027, equipment that cannot support CNSA 2.0 phased out by 31 December 2030, CNSA 2.0 mandated by 31 December 2031. Cryptocurrencies are 'typically not considered NSS' and 'may choose whether to follow NSA public guidance'.)
41. OSV.dev — open-source vulnerability database and API — Open Source Security Foundation. <https://osv.dev/> (the database QSI queries for each exactly pinned version; every advisory id in a finding resolves at https://osv.dev/vulnerability/<id>)
42. P. W. Shor — Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer (SIAM J. Comput., 1997) — SIAM. <https://doi.org/10.1137/S0097539795293172> (peer-reviewed article)
43. R. Babbush et al. — Securing Elliptic Curve Cryptocurrencies against Quantum Vulnerabilities: Resource Estimates and Mitigations (arXiv:2603.28846) — arXiv. <https://arxiv.org/abs/2603.28846> (preprint (2026-03-30, v2 2026-04-15): 256-bit ECDLP with < 1200 logical qubits and < 90 M Toffoli gates (or < 1450 and < 70 M); < 500,000 physical qubits at 10^-3 error, minutes)
44. S. Jaques, M. Naehrig, M. Roetteler, F. Virdia — Implementing Grover oracles for quantum key search on AES and LowMC (EUROCRYPT 2020; arXiv:1910.01700) — Springer / arXiv. <https://arxiv.org/abs/1910.01700> (peer-reviewed article: lower cost estimates for the AES key searches that define the NIST categories)

## Appendices: Cryptographic inventory

By origin: own code 16 (2 Shor-breakable) · third-party code in the tree 93 (71 Shor-breakable).

| Algorithm | Parameter | Library | Quantum status | Classical status | Count | Locations | Examples |
|---|---|---|---|---|---|---|---|
| RIPEMD-160 | RIPEMD-160 |  | weak classically | legacy | 2 | 2 | vendor/embit/src/embit/descriptor/miniscript.py:245; vendor/embit/src/embit/hashes.py:6 |
| AES (size set by the key) |  |  | reduced margin (Grover), approved | acceptable | 1 | 1 | firmware/Kboot/build/ktool.py:107 |
| HMAC |  |  | reduced margin (Grover), approved | acceptable | 6 | 6 | vendor/embit/src/embit/bip32.py:53; vendor/embit/src/embit/bip85.py:26; vendor/embit/src/embit/liquid/blip32.py:11 |
| PBKDF2 |  |  | reduced margin (Grover), approved | acceptable | 3 | 3 | src/krux/encryption.py:70; vendor/embit/src/embit/bip39.py:81; vendor/embit/src/embit/slip39.py:51 |
| PBKDF2 | 2500 iterations |  | reduced margin (Grover), approved | legacy | 1 | 1 | vendor/embit/src/embit/slip39.py:51 |
| SHA-2 | SHA-256 |  | Grover: acceptable to NIST, below ECCG/ANSSI guidance | acceptable | 18 | 18 | firmware/Kboot/build/ktool.py:1176; firmware/Kboot/src/bootloader_hi/include/sha256.h; firmware/Kboot/src/bootloader_hi/sha256.c |
| CBC mode |  |  | n/a | acceptable | 3 | 3 | src/krux/encryption.py:77; src/krux/kef.py:71; src/krux/krux_settings.py:427 |
| GCM mode |  |  | n/a | acceptable | 2 | 2 | src/krux/kef.py:109; src/krux/krux_settings.py:429 |
| ECDH |  |  | vulnerable (Shor) | acceptable | 4 | 4 | vendor/embit/secp256k1/secp256k1-zkp/include/secp256k1_ecdh.h:49; vendor/embit/secp256k1/secp256k1-zkp/src/modules/ecdh/main_impl.h:10; vendor/embit/src/embit/util/ctypes_secp256k1.py:131 |
| ECDSA | secp256k1 |  | vulnerable (Shor) | acceptable | 34 | 34 | src/krux/key.py:212; src/krux/psbt.py:480; vendor/embit/secp256k1/secp256k1-zkp/contrib/lax_der_parsing.h:57 |
| ECDSA |  |  | vulnerable (Shor) | acceptable | 17 | 17 | vendor/embit/secp256k1/secp256k1-zkp/contrib/lax_der_parsing.c:11; vendor/embit/secp256k1/secp256k1-zkp/contrib/lax_der_parsing.h:88; vendor/embit/secp256k1/secp256k1-zkp/contrib/lax_der_privatekey_parsing.c:69 |
| Pedersen commitment |  |  | vulnerable (Shor) | acceptable | 6 | 6 | vendor/embit/secp256k1/secp256k1-zkp/include/secp256k1_rangeproof.h:24; vendor/embit/secp256k1/secp256k1-zkp/src/modules/rangeproof/main_impl.h:36; vendor/embit/src/embit/liquid/pset.py:101 |
| Schnorr (BIP-340) |  |  | vulnerable (Shor) | acceptable | 12 | 12 | vendor/embit/secp256k1/secp256k1-zkp/include/secp256k1_schnorrsig.h:82; vendor/embit/secp256k1/secp256k1-zkp/src/modules/musig/example.c:160; vendor/embit/secp256k1/secp256k1-zkp/src/modules/musig/main_impl.h:460 |

_Long lists are grouped here; the full per-file list is in the JSON report, signed with the same key._

## Appendices: Input files

| File | Size | SHA-256 | Redactions |
|---|---|---|---|
| pyproject.toml | 7270 | `4f53081e2daf3738eb1ef71229589f7f607558490ab8aa21d13546864235f28d` | 0 |
| src/boot.py | 5126 | `ed6dd67981fd1f63c25b8c07b1311f1cbeac1f922403c5c665c2eac6f8cc6574` | 0 |
| src/krux/auto_shutdown.py | 2856 | `9cfffddc948166eb37ac504492279c0ce68ad4d541c21cb5ccb3d9c8f49dc2e2` | 0 |
| src/krux/baseconv.py | 6175 | `4218468691f5c3be2e19c828cc6ed349e3ec477f4ec508f6647be5e4e276e472` | 0 |
| src/krux/bbqr.py | 7978 | `76a0f655f208a2b02dd5999e60795c140f31e065ce53efce96fc0e0416bb644e` | 0 |
| src/krux/bip39.py | 1883 | `0b86c027dc511730270af88bc74064e5f928b079468e556e39466fc21c04b05f` | 0 |
| src/krux/buttons.py | 4865 | `905bf1cbb512328a0c0b5c1e5efe2a4b5153bbc42cb2142ff72eb72d1ee904bd` | 0 |
| src/krux/camera.py | 13002 | `c713cbf864edc7a580fd9b25046c0cf4086ff5b50bcfdde23c6f9150ff2dc588` | 0 |
| src/krux/context.py | 2132 | `abda7f6810dc2e3f93b223326e987949ea4d22bb1ef81bf6a29e2ece2254d119` | 0 |
| src/krux/display.py | 21334 | `1e4ae96199b713a6678328e599f87cea50e2c493f0b26fbe72aad994a4b80d7c` | 0 |
| src/krux/encryption.py | 8360 | `9de6eb5e72c65b8e84d501f59326d23ff05e59a7847f045f25e3ec7fa95ec0d4` | 0 |
| src/krux/firmware.py | 15012 | `ff909ff9614bb23fd7500d5929a59a79579200f08e92ef49732744eb5928c5eb` | 0 |
| src/krux/format.py | 2954 | `748b715d23a6bbf16002ff22877afba7794fde3b5b4323791acaf0ab9f9ecf04` | 0 |
| src/krux/i2c.py | 1643 | `c18036b1cffb270c8566353473e61eb86e85af7fd145c4faf4305f381a480dd0` | 0 |
| src/krux/input.py | 13205 | `cfdabc6b75617b814d9ee66adfe2911c89268ab09ec07182ffa6cd564c23ffa6` | 0 |
| src/krux/kboard.py | 2517 | `edfd764d80ff8a6aa2ed485559b962046000f025bddcfc1232226fd01d26e9c3` | 0 |
| src/krux/kef.py | 19790 | `deb09c47bf20998696f11ed9b9fcc95bcb856b2def8428190c1044c1cf119a59` | 0 |
| src/krux/key.py | 12792 | `f9176b1f127dae2264bd8c084b341118c3b3ff8d789d29d3bb2081339c005f85` | 0 |
| src/krux/krux_settings.py | 17893 | `70dd0a40cb8768fd8a3b572ffe5ec1619a56858561efd4a94ffcf8ef4f9d453c` | 0 |
| src/krux/light.py | 2079 | `6098e9cd0468fb22abbd504e48bd2a0d21b30ab93eb38e94972be09cf57172b4` | 0 |
| src/krux/metadata.py | 1228 | `59201e56c54ad8aa1a418cd32d54d871c26041ce84f03625543ecb916360eafd` | 0 |
| src/krux/pages/__init__.py | 40646 | `7c2c51b227a5229a873ea69ecced11f645e2881c59dbb3024bbc26b9678a2671` | 0 |
| src/krux/pages/capture_entropy.py | 9406 | `cf4d595def6df6cf17c40c32cf283061722605af432c8322447b5812a1bc190e` | 0 |
| src/krux/pages/datum_tool.py | 30091 | `8011b6911b152f929ab04e0f5be01c5cd6e1477a511a6584ef4a1235c49fb5ef` | 0 |
| src/krux/pages/disclaimer.py | 5343 | `b931361060f361aa58f42e7eb03f0f4aecaaf32a4e81cccf1b1d82472ee65cdf` | 0 |
| src/krux/pages/encryption_ui.py | 28227 | `44ac4d6083386928b86f53c64b086abead14cc8377240c4781a15974e45fd73f` | 0 |
| src/krux/pages/file_manager.py | 8442 | `204ef3c46822679683d0506e3f443d7930684cd980a57ec88452ee9d88b795da` | 0 |
| src/krux/pages/file_operations.py | 5852 | `c4c212f195a601edbfa96d63a931fd5e9557604bb0523f1ccce5d9b9c4ae88cf` | 0 |
| src/krux/pages/fill_flash.py | 5157 | `5a9f1d5571eceb508f453f1dc443b7edc6eabb79146884de1033607be2752b98` | 0 |
| src/krux/pages/flash_tools.py | 12273 | `b539f22cd817332f5b8f7f2622dcb6c854fd405f8e37ef1e94e7a5e4dc1378f3` | 0 |
| src/krux/pages/home_pages/__init__.py | 1123 | `fe6beb85bc737f351cfb0031249e1c00f411fa722976ec2b5ba4e6dbdaefdc2a` | 0 |
| src/krux/pages/home_pages/addresses.py | 13882 | `dafe11805481132e269e11c9e76d63cfb396dcbeef2d34352026ec4b8f136448` | 0 |
| src/krux/pages/home_pages/bip85.py | 6156 | `45f983d3794d1e9f0f1a03f5888d5ccf99d2b3236b5f6004d2bba0321c897539` | 0 |
| src/krux/pages/home_pages/home.py | 18392 | `94b5d0c9a79b2e58fa1af91e4dcf3efc2bb50951d7676535fe6da595ae646781` | 0 |
| src/krux/pages/home_pages/miniscript_indenter.py | 7637 | `f89b326d6f84b99a4a195db4cdc16b353bcb4c5c67d31828dc2fbefd418d10a5` | 0 |
| src/krux/pages/home_pages/mnemonic_backup.py | 10419 | `f3f4acc818492f725a842bda4ab56118dc0999325c84e38ef0879a5a208130d6` | 0 |
| src/krux/pages/home_pages/mnemonic_xor.py | 7188 | `8cf5b6485b2fc6d95c7da4eca635f204148d7487669fc737e95020e515fcb348` | 0 |
| src/krux/pages/home_pages/pub_key_view.py | 5115 | `ff2d5750a184821cd9e03adc7dd65b482605550847d06c6f2409304bbbed64b7` | 0 |
| src/krux/pages/home_pages/sign_message_ui.py | 14457 | `72872068089939c3d0035ecd5d30b3355ec163000b338f68ab19af83b6861fd3` | 0 |
| src/krux/pages/home_pages/wallet_descriptor.py | 19232 | `06cbba09db29ce5d9b9d4a5d5cbd4ca4f6d204a96c4c683bee05616d0f6e4bb0` | 0 |
| src/krux/pages/keypads.py | 11940 | `499e7d0ccd87debdeeb9800195436a61d093696e1ac0acd72fab41a9911b0413` | 0 |
| src/krux/pages/login.py | 15936 | `8751e4fef68a6ccc7fc77576fde623fb727c1332869fdd549e3d8a22cf465889` | 0 |
| src/krux/pages/mnemonic_editor.py | 13796 | `abec17903df27f8be3ddab01d5c22d359196b6dea96643e087c3324159eca531` | 0 |
| src/krux/pages/mnemonic_loader.py | 17572 | `87c347f44333b4fb316f371622f38da0c953d4599ccc7dc362e11c69a88911e3` | 0 |
| src/krux/pages/new_mnemonic/__init__.py | 1123 | `fe6beb85bc737f351cfb0031249e1c00f411fa722976ec2b5ba4e6dbdaefdc2a` | 0 |
| src/krux/pages/new_mnemonic/dice_rolls.py | 13401 | `a30f5a5c6aaea2aa0ac0474bd5626109b869d4e7213a19219a64ff4a7e73d04b` | 0 |
| src/krux/pages/print_page.py | 3843 | `342853fdb1f3644852041e1267853fba9850385c25369cbadaf0724f7fbd9fbf` | 0 |
| src/krux/pages/qr_capture.py | 10880 | `15f93bb5f3cf36b2187ba5d81e8e5d245378b1fec62b8c7c1f2265d0353e9530` | 0 |
| src/krux/pages/qr_view.py | 22614 | `2d9a9a2005e73d0f6245644e470d7e9ee1c25acb38541c6e60b8a1f6196cc25b` | 0 |
| src/krux/pages/screensaver.py | 2524 | `b80cdd7734a2ae10e3952c8fe9531fc3be315c8ca9e7d9305497aa3fc1337fce` | 0 |
| src/krux/pages/settings_page.py | 20427 | `9e27f78fa83898cd3b692cd27ef05fb69382ca843955b9a6b622191ae2b93858` | 0 |
| src/krux/pages/stack_1248.py | 26071 | `b5030fbb14b38d358294832ee044a752025efa267290d93080c406960010815f` | 0 |
| src/krux/pages/tc_code_verification.py | 2805 | `6fa947fe4b5ad2d579151983c886118dfcaa888c0481eea0884eacd818c4ffd5` | 0 |
| src/krux/pages/tiny_seed.py | 33522 | `7dbb6f0bb6f735b15da24842945c134243cf8bfc0a57bf83cfba706391bea3c2` | 0 |
| src/krux/pages/tools.py | 4596 | `746f4b1bdba84b00df3e1b556b9e23b2e4a90ab85724ee2a048e09512f24ecef` | 0 |
| src/krux/pages/utils.py | 7276 | `e3c3da9baf689eaf63905f7aa222454b75c605493deebdb32033053281046e5e` | 0 |
| src/krux/pages/wallet_settings.py | 17567 | `61fea7327078b81bab4eb9b90ace3cb6dbb9c51d3e047fb67de329f76f9f4f47` | 0 |
| src/krux/power.py | 4043 | `b485193950130c7ca527329f4ff2ee95c2d698e3a0c50f0aed52a471011f1d16` | 0 |
| src/krux/printers/__init__.py | 2364 | `7939c1d5fe5fc2556dec8692c4a7c0bdcd9170d241a4b6938dfba08b7e21aa03` | 0 |
| src/krux/printers/cnc.py | 16890 | `b947fbe16cd96f01e80bef00e113c6f840f533dcd65ff85bc3910fd7fb727b20` | 0 |
| src/krux/printers/thermal.py | 7255 | `636cdc0d7b33e575006e7c3e3a16e2eaec668e90fa6591ed4592f02be002e0c4` | 0 |
| src/krux/psbt.py | 34012 | `f1c6d32a97d52a9aa6f4b748b6a2e57e4a995f70d34152003ff9256c42d7cf51` | 0 |
| src/krux/qr.py | 15165 | `e448e374e13dc81126fea500760d3285a07682eca8895005fef8e2dc73ed9ddc` | 0 |
| src/krux/rotary.py | 4005 | `32810d66b4c66537bcb1854137f551174b2fb70cd0ac7067d308d77df40881e6` | 0 |
| src/krux/sats_vb.py | 7690 | `02444ea87eb2769a97a969f6eebe581a748296a6b3585f743a3e2b9d6866da30` | 0 |
| src/krux/sd_card.py | 3436 | `2a96900f4740cc7607e4a5a70830c731f7315a2780accc51daf0010bc6b2c57b` | 0 |
| src/krux/settings.py | 11296 | `e970473ef04dcffd0162cf65559df92004360a7ce12aec10a33ea05b58e9ab2f` | 0 |
| src/krux/themes.py | 4474 | `4e3be110e0b747a991d84cc8ed71c93684ef009a1676209cb714e74dbe8ede40` | 0 |
| src/krux/touch.py | 10768 | `ff7e560c1bbf20ad03b14a4575ac026a1b0f42dd48990f3d25a6c48ff3585274` | 0 |
| src/krux/touchscreens/__init__.py | 1486 | `e571db078cbae903fa36f7b49b5a4ed8afbeb143f12bedc94ca879e9c6efc8f3` | 0 |
| src/krux/touchscreens/cst816.py | 5022 | `2262ca063871a3d815b5c13502395b911e36df0314a8dc9fc71940f165ef5f1f` | 0 |
| src/krux/touchscreens/ft6x36.py | 4079 | `9449387057ba70354d17eb5f17b9b1c9f8e5035da02c0b806c6c16c1a50ab0b2` | 0 |
| src/krux/touchscreens/gt911.py | 6832 | `5663e3195bb7d5ac486bb93010c8f4663a84c332f3f0e5f7cad272fb4c5f8c79` | 0 |
| src/krux/translations/__init__.py | 7463 | `43909e8d9788dd7a234843b218b16850422235c9a3d4827906ab039a22da4c92` | 0 |
| src/krux/translations/de.py | 12666 | `d9b99c4d81346055f922e8279e42537ad62a8be47e546967fb4a071398f9bf2d` | 0 |
| src/krux/translations/es.py | 12799 | `5883f2ea41fd5df350c6b90fc456181626f06f1f18eaf72f539e7131da1f16f3` | 0 |
| src/krux/translations/fr.py | 13585 | `9786bcee093df7393a413ed8a98e59a42645486633be858a8ce0c8e6d93900a4` | 0 |
| src/krux/translations/ja.py | 15357 | `6c359877fd74d165a5087f7eadb85c667634cc5a31cc1ec0812cae45cc5eaad2` | 0 |
| src/krux/translations/ko.py | 13997 | `ddb6ecc9dff600402f1f4284add7dd344a0c5a298df85663efcd3218dee4d3f3` | 0 |
| src/krux/translations/nl.py | 12421 | `536187ea00a2dbd2316bfa52bc3d6f1fe3711c299498e4e77afc05dae74043ee` | 0 |
| src/krux/translations/pt.py | 12661 | `9f5815a259ad88a5ab3554175f078d2b25db30f32bf62241bb023427a683dda1` | 0 |
| src/krux/translations/ru.py | 19120 | `583d5dc3331c9d37c03949150c9c568556f172361990edc6d0fd182997801201` | 0 |
| src/krux/translations/tr.py | 12665 | `42198615f8d2d7b700253f599b473911247eb14e8f1f2c6805603618d4adc6c4` | 0 |
| src/krux/translations/vi.py | 14132 | `e48e7f574e44366e2693c71397b377054d84a28ef60e4ea47616aab55bfe6b95` | 0 |
| src/krux/translations/zh.py | 10840 | `cbe33b1cdc21aeb196b0da9bc2db5d318156e81607e6af3f5fb48453fb628d0a` | 0 |
| src/krux/wallet.py | 21233 | `810d6df697e709814bb9d650ecf51e737ff61c0f20133d40dbc644cebd6403cd` | 0 |
| src/krux/wdt.py | 1277 | `63372e251d26ccea92c2c8d235f06bacd5f52c611267a71a5ec457c6cb8055c0` | 0 |
| firmware/Kboot/build/ktool.py | 135603 | `800794f7d621f44e393400d31b291c2f087d0cabf986dd35ae727eb33729dca5` | 0 |
| firmware/Kboot/cmake/common.cmake | 1305 | `ff13de395e6d27d14384161fbd5655fba46701785fc5d6f8a015972d09a5dc5a` | 0 |
| firmware/Kboot/cmake/compile-flags.cmake | 1789 | `0d7d1dd62780d948c8e375c5b0420add577823645ce7d3b53c5dd0840a144e15` | 0 |
| firmware/Kboot/cmake/dump-config.cmake | 806 | `026e2318f77cfcb6a040452c850709d543f9706f56f6cba4596e04428bff261b` | 0 |
| firmware/Kboot/cmake/executable.cmake | 1406 | `8fbaa1aeb850d0038e3c92d6d7036286a6ee6352c8e149b491335d021154fe2a` | 0 |
| firmware/Kboot/cmake/fix-9985.cmake | 258 | `9c07b5d4c3224ba9e22df35e541564a8f879cf4b459e9f2eee2c289232fcc163` | 0 |
| firmware/Kboot/cmake/ide.cmake | 284 | `f5a92cb45d44cc8978f3a74bcc1382084fc366a904e90595243c52813eccde06` | 0 |
| firmware/Kboot/cmake/macros.cmake | 2404 | `e050aacd442c9bd37dd1dc40641dcb89d81c1b96885d461e99528aa7458822e8` | 0 |
| firmware/Kboot/cmake/macros.internal.cmake | 365 | `a2e06d66afcf18f1860202acedd76496d8f1283f8367f3892403eecf41640e00` | 0 |
| firmware/Kboot/cmake/toolchain.cmake | 2535 | `602b0da0f89a93d0d5a7eaf6c18440f404389566ddcd7df435b3dcd20c6d6981` | 0 |
| firmware/Kboot/src/bootloader_hi/fpioa.c | 108140 | `fe9bdd25e4404c6d37767038773edff55cdabf46c17fa35935685afb00c76023` | 0 |
| firmware/Kboot/src/bootloader_hi/gpiohs.c | 2838 | `e7b45f7d005b0220bcd48604745b9c0b7a2d675071721abb59a1a9713e167789` | 0 |
| firmware/Kboot/src/bootloader_hi/include/encoding.h | 46554 | `3ced07bdbd1389c035aed5422b64db521e17fee41e9a0796dd428a48ced0c88d` | 0 |
| firmware/Kboot/src/bootloader_hi/include/fpioa.h | 51938 | `8ed1e43f8c801d3f4e74d6b80b9ceece944b2f9520831326f0ff08b3175730a4` | 0 |
| firmware/Kboot/src/bootloader_hi/include/gpiohs.h | 6815 | `43f2758481477f89bc6c080f812f821435af0bf780304e275a697b7ae16984fb` | 0 |
| firmware/Kboot/src/bootloader_hi/include/platform.h | 2910 | `fbfc117bb58ad42e75560896a8d44bbf1b946a931e2ccc4ea82b19561081206e` | 0 |
| firmware/Kboot/src/bootloader_hi/include/sha256.h | 3597 | `ffa02fcca2254789838ad39c713a113e9643e3a6be80b7a0f3a159c64ac92234` | 0 |
| firmware/Kboot/src/bootloader_hi/include/spi.h | 4864 | `48dbd2d371dff0a68c2a79634a051f88af3b57004519ff7f6a6f211a6a24768d` | 0 |
| firmware/Kboot/src/bootloader_hi/include/sysctl.h | 24408 | `917554ed51202e48b82f6118ab03cb1abff881e163322e3e39fdf65dfd220383` | 0 |
| firmware/Kboot/src/bootloader_hi/main.c | 17753 | `e595d8d4a431bb6cf24e584ba4c75363916ed918efd78657a63eb6443ae3148e` | 0 |
| firmware/Kboot/src/bootloader_hi/sha256.c | 4381 | `faafd74ad01e75cf4fbace5b5db360fa6b2e13755a5c1eb729662756df495870` | 0 |
| firmware/Kboot/src/bootloader_lo/include/encoding.h | 46554 | `3ced07bdbd1389c035aed5422b64db521e17fee41e9a0796dd428a48ced0c88d` | 0 |
| firmware/Kboot/src/bootloader_lo/include/platform.h | 2910 | `fbfc117bb58ad42e75560896a8d44bbf1b946a931e2ccc4ea82b19561081206e` | 0 |
| firmware/Kboot/src/bootloader_lo/include/spi.h | 4864 | `48dbd2d371dff0a68c2a79634a051f88af3b57004519ff7f6a6f211a6a24768d` | 0 |
| firmware/Kboot/src/bootloader_lo/include/sysctl.h | 24408 | `917554ed51202e48b82f6118ab03cb1abff881e163322e3e39fdf65dfd220383` | 0 |
| firmware/Kboot/src/bootloader_lo/main.c | 7501 | `873afe5fe11e294dfa040fff18dbe8fbc74e59aeb8ecdd8834477b7b8d0740c3` | 0 |
| vendor/embit/poetry.lock | 141384 | `2cb04f5c9e548a06fd72f23071379937898e90680cf8323c9ad76b732067b4c9` | 0 |
| vendor/embit/pyproject.toml | 2272 | `13dbd4a607f5ab89d185fd59084e095ec07f61aff41ae796593140fe510f0e86` | 0 |
| vendor/embit/secp256k1/Makefile | 1716 | `2f13f3b6b936165065cd725a72508ed8fd471f35e4c1a107af6de49afce2e927` | 0 |
| vendor/embit/secp256k1/config/libsecp256k1-config.h | 1049 | `b89383e0d2b44a0ee82a1047507425812039ba509d5ef6c670b48bac2bfc5ddc` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/contrib/lax_der_parsing.c | 3575 | `14225148538be5587db2304dcb6ba6340b2f195352ada8de78da53ba9ca7eec1` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/contrib/lax_der_parsing.h | 4234 | `79c479a9e6f51a5ad1e83b9efcde9df4e3431c2a3e894d37de8e9c9bc4538fb2` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/contrib/lax_der_privatekey_parsing.c | 5096 | `53acbaf3ab72f97855a87d936bfb32e288745de9d2311da8750e9ff842f905ee` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/contrib/lax_der_privatekey_parsing.h | 4048 | `3dcaf6d98270a20ef1455f67479191ff31747af1e66cec979b01a2be41a968f2` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/include/secp256k1.h | 36956 | `524e48b39a62c9f54f203dca9b8a5a69946028fe7adeadeb60a81e590eb5c78a` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/include/secp256k1_ecdh.h | 2508 | `7950343b5eea7112a491850ad20fd0862ae965f84ae0e8e74ea404cf83e6d12a` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/include/secp256k1_ecdsa_adaptor.h | 7473 | `e2961621b8bd190b7c4426d10203876d33c2ab0c6a16adcb5f016da47fa36c70` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/include/secp256k1_ecdsa_s2c.h | 12308 | `981e83c3d35e25dcb292b0e9d7d07fa4093173a431d87c3efb5e587a9f75c449` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/include/secp256k1_extrakeys.h | 12104 | `d134316cf706bdbce101a8225d24c07c4d1774d4d64815fd6a8e743e0c2bba60` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/include/secp256k1_generator.h | 3430 | `05d5b4b7b8ff0954a3bfe50025093bbf9fd1aad6ecd0886b2042c9a671efd934` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/include/secp256k1_musig.h | 24450 | `b492db382be02ae4423f796c6f3a051d355009ea6dcc1948d50359232a30bdd5` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/include/secp256k1_preallocated.h | 5689 | `a398cf3eeb4d8041825e8798770447efcd3118771f4f58c1477877e01555ed0d` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/include/secp256k1_rangeproof.h | 15139 | `2a1e6b3ae4c44f3f453b1d53c996e617a4af1f38acd3b5e7635d4eb369aa0041` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/include/secp256k1_recovery.h | 4742 | `92b8b66ad249ca92a4dd41fed8ee56cfaf34bf29f1ac12398324f87157baf1e5` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/include/secp256k1_schnorrsig.h | 4941 | `4c06e835211e9426c0a1af5a6e7ba8a9b7a0849eb6c60adb9f9309902266b9b4` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/include/secp256k1_surjectionproof.h | 12419 | `a7003623b033602fff8abd1dbd8084a6c0e3c0f30a3fa3e2604d36a8b9945d1b` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/include/secp256k1_whitelist.h | 6507 | `2cb891357e7113721542c6cf61f7c32796f70a68589ef1103b691223b3f5231d` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/assumptions.h | 4366 | `1a7f40ea5b62146fa1809da4799e3315743195950b494b12ce2d0c81e8c76024` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/basic-config.h | 590 | `5af274e93a0de7a51f1111f356d249262b1934976d0e537c072ddbbbec2ae7b6` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/eccommit.h | 2162 | `b9336fd346fcde5886597c7c8b34e0fa9769519774c093695341e1d60a7d4431` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/eccommit_impl.h | 3117 | `7cb79dcac87f70f59664dd0599e6f79f1f5f5b779e1ca3e4c599d1eb16309dad` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/ecdsa.h | 1201 | `812552ffa5a48b516a7dea910a15278739cf1376dbcc650ccb3d4dc29269d824` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/ecdsa_impl.h | 10686 | `475d3dd3d6d4338201468465b88c08f8cf8cc7ff6c610d7cd3a03721bc01c9f7` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/eckey.h | 1237 | `4638e4e797460ede9b9dd78b1306cfa17a8a9ba5828433325773722acc80ccaa` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/eckey_impl.h | 3464 | `2a6e70bc9b74cd0c10236a17c1dc35a72f0dddbc33906ad945aae4a9fe364627` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/ecmult.h | 2487 | `7fe6bd0b0752025015e54982125d655893c465b4e93a1f8eeaee169f3dd6756d` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/ecmult_const.h | 853 | `2d4839089f63eb4993987262b9bf9455f6c2b660789ce1fadf37867bd283bfcb` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/ecmult_const_impl.h | 10274 | `e9b3796ea1fdd731a9b1d80f5d9ae9d9e8784560f705ea13ad7ce47eb737f77a` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/ecmult_gen.h | 2708 | `a7c4ae33d19fe563377c5eace565555fd8bb9b183c52e39072f84f6f5cabe831` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/ecmult_gen_impl.h | 8857 | `e7e3d7fb0881bd5f511eea4ba90ccc8ad54c357505dedadd2100a1ab428841dc` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/ecmult_impl.h | 44043 | `f4dc1435edb6dad53ab4f0f5706855db45e45a6baafd48cffef3e17952f219e7` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/field.h | 6213 | `d499ca2108b4271a81896140d1490df9b825291311eeb2e99d103ced939189c6` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/field_10x26.h | 1987 | `ef897ddfc9b1c3e15eb08700808222b4cfdb5c6596c7e954df1fb24fb6ebe33f` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/field_10x26_impl.h | 50619 | `3cf50cb54d0f4b4db0cbeb4266a3d9333f5219203aa18449e9f9276088688930` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/field_5x52.h | 2030 | `4c016d20cc779b03d46413ecfdadb4cab06bba412aa365648e48c8c4b57737c3` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/field_5x52_asm_impl.h | 13167 | `c1e68e895926261022aeb7bc08eb4794231149b50a0cc79b37033cbc77cd1174` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/field_5x52_impl.h | 19115 | `7cb7c821d7f63658c2310e0366e38b9f078a88220704b75a713d6103fbdedc27` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/field_5x52_int128_impl.h | 9349 | `0d7f1365e76aec0af251f8e6a99cf59cc81b02e0b565a35e73ce8a4097e668ca` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/field_impl.h | 4176 | `98391a3485187a4ca2af56661412f1329bc764cd131985a177cb8b6801009e4e` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/gen_context.c | 3515 | `475071487ef772208fd3bee8cdce40ca536fb34c90b093f091285d87d27d88bb` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/group.h | 8502 | `3c12f857092bf57c103479a5c49b4b59eedbc3bc61682bbd526d9722dd82dfff` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/group_impl.h | 27300 | `cc9fdd12aa8cffb17cf96d2ac0faa1213b1a746c69afa42239bb6b46bba6834a` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/hash.h | 1714 | `038dcdfcc50e4a99ecf9aabde34494f218a4e791405c233c59119bdd5b7ce756` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/hash_impl.h | 13381 | `dcaccfbbf8001e28f728237e09cf2064518e66d3de848ee7697d834d5ef98251` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/modinv32.h | 1590 | `547dc92e3d8d5d66748d2de4b1dc1559d33c3ce8de62ed4be5b6dbaad29c43d4` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/modinv32_impl.h | 26705 | `0a74faf781c312e93b58d7f00f2b2a8a76882794b029609f52b1d1eb8d2bb095` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/modinv64.h | 1694 | `d5fb8ac55ef964df7cd9d03c48b07e39bf25d6c5be01f2aefe7e5bbdb893607c` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/modinv64_impl.h | 27997 | `4cd24aa3b4a59b96fe5a2be212b4ec9ac511b6bf49af7532aec529f79593ceb2` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/modules/ecdh/main_impl.h | 2361 | `b88931b1b2f71adb0ef917064910601240f5a380b45defc0759b75e8e878279d` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/modules/ecdsa_adaptor/dleq_impl.h | 5642 | `7d5652b63ec268bf08486b01ef0ce3de6ada5629937da1b4bfa7213b76064671` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/modules/ecdsa_adaptor/main_impl.h | 14327 | `177349a8e2d98112868ebb4eb0d9a5c883a4ce09d8ef4866e78f4059bddaeec6` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/modules/ecdsa_s2c/main_impl.h | 8616 | `723bdad7d125439572a67341d0bde2275ecd94f23f7bbf8c543274956ae5f22d` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/modules/extrakeys/main_impl.h | 10189 | `0c88a343e58e38a909be3a62f0a7023b4231e24071d8df50ee0cd2dde2d930cd` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/modules/generator/main_impl.h | 8233 | `0ad192c8973c4da4c9980a573c415c78ea54404c3fa8200839cd20e43f03f50c` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/modules/musig/example.c | 6918 | `7568f0ec3778da013a98fd5e3133c2a640e3eb3f3cff59290cee43de7cdf856a` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/modules/musig/main_impl.h | 26302 | `f5b1e1cb467ee05a70006c55efe00cbc54962adf5a5446f74438f0b282aa1d75` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/modules/rangeproof/borromean.h | 1143 | `668ad333886c5a7db3f518cdc9acf88fc78eaad04e6d280fcb0ee58a571b94ee` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/modules/rangeproof/borromean_impl.h | 7996 | `970fe56254e3e90c7bc14aff93c181ea96c35b22465a1ae15b8bc389d5174cf5` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/modules/rangeproof/main_impl.h | 12799 | `6c46c3678bdc43b3f85275e27b7e05dad3c757069443068e8d56080d3f9fd8c4` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/modules/rangeproof/pedersen.h | 890 | `ba1740c13e0e28450fdc7c2222b4dcb535979a632ca418ab3b7499c459f827e0` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/modules/rangeproof/pedersen_impl.h | 1677 | `241097c4cd4bf909821b34e6d0da590f3409f0703f061734ea19fdfdbc67c6ae` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/modules/rangeproof/rangeproof.h | 981 | `f136150e8e7347ff0bfac863581d9d0506bf1d4f528bf29750a7db4d2d4a8b54` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/modules/rangeproof/rangeproof_impl.h | 25672 | `02ac85491617607e7f38e073d1f4769ddbcfd74603b460fc1598d61aff2feb51` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/modules/recovery/main_impl.h | 6227 | `d130fb409ac92c96a2ec3d368998cc6de277bbdb7e11e5ab1234d8aaca17834e` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/modules/schnorrsig/main_impl.h | 8187 | `eb51e55a0617e6145afed8ccdd2be86d3fc640a0a996f421a1caa5eb3f34e935` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/modules/surjection/main_impl.h | 15987 | `44294734be933d3236040e7f690de0a28783ba7747a729ba4b9d3c88c141aeca` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/modules/surjection/surjection.h | 1058 | `33eb9735803f1dbcb20ad42370f011f3d876e49e5d0d5998013fd644ec466fc0` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/modules/surjection/surjection_impl.h | 3448 | `fa0a740afca1ef6a9bfd5776166692a885b67272bcdc46bb3b46f9555de7d574` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/modules/whitelist/main_impl.h | 6489 | `7c4ddad42f296606dd12d2ae683345f300e9a3c846dfe60265ab9c0661332e69` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/modules/whitelist/whitelist_impl.h | 4527 | `3a673bb954f54cf5c0a511efc6628e4e5512047b7d2580efd58e31d81df7ed62` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/scalar.h | 5430 | `41f80a5baf85ef8ad70fced31d3001b6c82ccd6400835c352de8277db2eb21e1` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/scalar_4x64.h | 801 | `42aed583b28bda7982c54a6f63e50c0ae5f9c27d5f66d92ec6bf6c90e765735a` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/scalar_4x64_impl.h | 31469 | `0ab498d00f7f0cb2b7d5afb350e1d571425c5be56e6c124144084bfe4d41a5ac` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/scalar_8x32.h | 725 | `0614cea113aea88a47ef3b2ba8167722e850d7b2a696a4f16b03ec9a320ef1d6` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/scalar_8x32_impl.h | 30373 | `9cc6e80eaeb189290f07ea2aa115426b5337e8cfa96bb9d5157acc842691a328` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/scalar_impl.h | 11302 | `f930431bd0739551cb40949e4816cde21880cf33c4d7c0d2e68466b00ddb9010` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/scalar_low.h | 658 | `f0427de1e87d0f4e06f5dc1d23d036056afab26e809cfdec5b16e45d946be477` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/scalar_low_impl.h | 5047 | `344191609736ed83d118b6343c881c94e8883fa340f6b9d9270cce4ab34e84eb` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/scratch.h | 2152 | `0301e4ae76f1090462b1e798bc0b4f25359c0ee38dd3e10f06f2fd491e2ffb9e` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/scratch_impl.h | 3677 | `b7ef71c35713908ea32aab65ed5a42a2be13bc7b5a0fc2115d891dce7fef9125` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/secp256k1.c | 31640 | `c206ee81472c00de7c947edbb1178e22bb3bdcbff71439a0440f3d8072b6e9f1` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/selftest.h | 1264 | `4deb00dd293926cc8a52aab5f59351c6fd25d72dd26c448dcc3ec6d16d370a55` | 0 |
| vendor/embit/secp256k1/secp256k1-zkp/src/util.h | 13326 | `c987ae9066b447e16c102767b8cd58b2555b5db4a0cd966e9bf4a58ac4c983d1` | 0 |
| vendor/embit/setup.py | 63 | `cac35ae0415825d9140c994aac5cf0e4178f180bf32cbc86d8be4913a00937b4` | 0 |
| vendor/embit/src/embit/__init__.py | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | 0 |
| vendor/embit/src/embit/base.py | 3472 | `7c0b75fa140abce6663fc879f811c69bc231099b962f968ed362ac1bfbe10461` | 0 |
| vendor/embit/src/embit/base58.py | 1978 | `9166fd6cec484bf1c14a4ca1dabc05a9cff1613a35598737945da0b5dec81d5f` | 0 |
| vendor/embit/src/embit/bech32.py | 5165 | `9ad80ea66ef64f7e2c8906175fdd5bc3ba19952fea6a356edd15cf693736ba3f` | 0 |
| vendor/embit/src/embit/bip32.py | 10157 | `44cbc51b66db1ee9651545d899da381b11da778c5c8f63f03de03bc1075726bf` | 0 |
| vendor/embit/src/embit/bip39.py | 4140 | `630534f8fb4a6559eb8492c124f581a8530dae40137cd53ec74047e192a83429` | 0 |
| vendor/embit/src/embit/bip85.py | 1910 | `9ebb91c3a22f5f10de08456d83927fea9be2191bee833782c63d90c91d91310b` | 0 |
| vendor/embit/src/embit/compact.py | 1135 | `558255ead2d0c05c8c2241de6906717cee946a31ee35a1c8d99d4a3e1bb50cd8` | 0 |
| vendor/embit/src/embit/descriptor/__init__.py | 87 | `4aa84fc0a3ed296e6dc2da33d5363444b1a5999883a0a8724caaf4acc16abe29` | 0 |
| vendor/embit/src/embit/descriptor/arguments.py | 16154 | `c6bfb0a18831955fc2718e0657ac9cef966572abf37fc588e4d977268b73ca99` | 0 |
| vendor/embit/src/embit/descriptor/base.py | 606 | `28f0a4f67943598e5cec7e108bb173c09dbc549828cfc4f5b448aaf5fbc9b8a1` | 0 |
| vendor/embit/src/embit/descriptor/checksum.py | 1424 | `ce2f12172291964693395525bcff945ca2c13703e19343dc5a102765c75f8ef3` | 0 |
| vendor/embit/src/embit/descriptor/descriptor.py | 12227 | `e5083d56f2c6aa5158b6491df835bcc706b08c911ce5e978007b6eb420246f53` | 0 |
| vendor/embit/src/embit/descriptor/errors.py | 218 | `b168765207c4248fbe3abfca5c1117871f988452255b2d7d01db3fd73d84e589` | 0 |
| vendor/embit/src/embit/descriptor/miniscript.py | 27644 | `7ed80636da6dc861b1ec703fbbaca4bf58acaa2f5a71b012b2881018e56cfe77` | 0 |
| vendor/embit/src/embit/descriptor/taptree.py | 4775 | `1a5dc80eedaaf07d3de85417e320de529cf9283aadc752f8b7d5874b38dea826` | 0 |
| vendor/embit/src/embit/ec.py | 8332 | `1c2b11a8e397a903473962ff0baa2b3de02e81c211b6df300fe828f1249a533b` | 0 |
| vendor/embit/src/embit/finalizer.py | 3339 | `0a1b2be13e3c9e41ca7aa78ab7c5b67dc81f6571fe8e849252d25be261853520` | 0 |
| vendor/embit/src/embit/hashes.py | 1222 | `a0fbfa6dfd9c2db718a706e20b09bbf29d0ff120d8381f2db0477f8f169b9505` | 0 |
| vendor/embit/src/embit/liquid/__init__.py | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | 0 |
| vendor/embit/src/embit/liquid/addresses.py | 3182 | `7560dad8a486ba99ef94507ce0b2598ffdcce7e3ac94f76dda7b227f18d946fa` | 0 |
| vendor/embit/src/embit/liquid/blech32.py | 4555 | `f86db4a16f3aae7b21bccd084f228dc3b8964aecbcf314195a4aca61cc0591d6` | 0 |
| vendor/embit/src/embit/liquid/blip32.py | 481 | `62d971910564b0174001a5bd0669733d5c8ef8459ce1b8cbe959ff0bce454437` | 0 |
| vendor/embit/src/embit/liquid/descriptor.py | 8775 | `faeaf423b09b7889ce4e47e93cd3563358f7cfa39230af015ea4ef7a1b47bafd` | 0 |
| vendor/embit/src/embit/liquid/finalizer.py | 2009 | `8977b650b2cfcba3222ddc8b01a1279faf5b398064168c733f5d03ac9d9c7d9f` | 0 |
| vendor/embit/src/embit/liquid/networks.py | 2145 | `ffb9ded28c4dd810cffa57fde65f742d0c6deb5dba9ff757d92e0156aa5e814a` | 0 |
| vendor/embit/src/embit/liquid/pset.py | 25766 | `b9bd8b713c6395282122052daeb4e95540d556abcaf40e055cb9c597d618738b` | 0 |
| vendor/embit/src/embit/liquid/psetview.py | 9114 | `ca4aaf43aa5e241e807ec47ec2b3d166c4aff1479a533de03319073e24c46b15` | 0 |
| vendor/embit/src/embit/liquid/slip77.py | 453 | `0e797e76b309e09b7323ee71e86e490bbbbad3695318c732308cd27561b44aeb` | 0 |
| vendor/embit/src/embit/liquid/transaction.py | 18550 | `601e672e0ae53c08780b307a0b231215d31c8325b0fe18b97bb45a3e2892cb16` | 0 |
| vendor/embit/src/embit/misc.py | 1820 | `fc544d7dcb476386b4a2c1b47ea6c6da553e3471d916e8b2c24ea6328769ef9d` | 0 |
| vendor/embit/src/embit/networks.py | 2256 | `d1ba1531c9bb5fb67e838b092a2f30153a8a3b135c61c4819ab20ea1339bd94b` | 0 |
| vendor/embit/src/embit/psbt.py | 42662 | `fdd1fee6816ec082b0cc61ef8d772406c4f5f41f06c8f58ac5adfcc83e53fa1a` | 0 |
| vendor/embit/src/embit/psbtview.py | 35129 | `e6eb9fc726c801fcb157a15d8328dc6dabe816cca28b43bc8a34be10c3ced0b8` | 0 |
| vendor/embit/src/embit/script.py | 6354 | `f35827d59a038ba9b0d11ab80697ae3f5913f6bf16d7c078b627180f5ef651e3` | 0 |
| vendor/embit/src/embit/slip39.py | 13751 | `363e0dbd9282b7d6bd0e6aecaf04b58a3d86dd69df05eaaa1cf7df82870add79` | 0 |
| vendor/embit/src/embit/transaction.py | 14415 | `b43f0974608332268ef5fc61467fd5918f2b5015e0bc2baa7e842dbd08d05653` | 0 |
| vendor/embit/src/embit/util/__init__.py | 96 | `23cccc8f03e645102b5d2722758ac955edda2a2b14b7d24eec17a28b71595c79` | 0 |
| vendor/embit/src/embit/util/ctypes_secp256k1.py | 39495 | `76695a82303a769942a1d9edab23aaa9380af577ebae6ddf2eae04acc6b5d43b` | 0 |
| vendor/embit/src/embit/util/key.py | 20166 | `0850b1637dafc13c7c2e0d1e4afbbcbc655890dc142da543c340ac8e494a5dd9` | 0 |
| vendor/embit/src/embit/util/py_ripemd160.py | 5397 | `44d730f6ced0ee5d4ffaa9662420779f8797bf5ba3a1927dd11b6af2639a08d3` | 0 |
| vendor/embit/src/embit/util/py_secp256k1.py | 13341 | `cd71a7d933635ba82eea52e9af59854ab03392e9eb866ff1072f581c3de716ba` | 0 |
| vendor/embit/src/embit/util/secp256k1.py | 3751 | `3f0dfccabac80a6c83c0d2318582d296d0fa9cf88ab347418ba7e27af5e333c6` | 0 |
| vendor/embit/src/embit/wordlists/__init__.py | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | 0 |
| vendor/embit/src/embit/wordlists/base.py | 897 | `c4e144c64cbc7e46e8c9e66ad625cc4e2a04f3a13d71ae2c197413973e79ace1` | 0 |
| vendor/embit/src/embit/wordlists/bip39.py | 27467 | `c7398e797b743901822741e5a2c6010cb1ac09f7ea1bc562d6da0d8bf4d164e2` | 0 |
| vendor/embit/src/embit/wordlists/slip39.py | 14418 | `9141a27eb0a1c62be940660318966ae9965358a5a517317ac67b75ef47e1f502` | 0 |
| vendor/embit/src/embit/wordlists/ubip39.py | 124 | `5bb74513560d9643773b3e4c6016094414c2c6bbc7bfe97944e66dfbf27300be` | 0 |
| vendor/embit/src/embit/wordlists/uslip39.py | 129 | `368d0994125fd8124c26b6009042dbdb153b9da011cbc6bd509df7b6cb9e4241` | 0 |
| vendor/embit/tools/generate_release_sbom.py | 5351 | `abe044b870fa5b5b86be6eeff07e9ff1abffc969644cf9093ddc4c9f2b7f0ee9` | 0 |
| vendor/embit/tools/package_inspect.py | 856 | `30e1e125db2ab21d39b6b93bc2f216c28eb948472aaec61f69443c33748d60fd` | 0 |
| vendor/embit/tools/verify_github_actions_pins.py | 6600 | `79f0b6469a0c964f7699b477939a8abfc6831fa545f9d149b0b17e769c234eed` | 0 |
| vendor/embit/tools/verify_package_artifacts.py | 12821 | `f57fa3c5279910e6d63944a55b6b40f80d12869ed85d0e4931ccb87ded2d17d6` | 0 |
