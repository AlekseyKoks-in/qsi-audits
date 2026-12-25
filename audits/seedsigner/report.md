# Security & Post-Quantum Readiness Audit Report

**Project:** seedsigner @ ada81cde050e · SeedSigner — public repository (passive review)
| | |
|---|---|
| Organization | QSI |
| Report date | 2026-12-25 09:07 UTC |
| Report version | 1 |
| Audit run | c0a275ff-189b-4dcb-bb17-8197105b519b (Document audit) |
| Analyzer engine | qsi-engine 1.58.1 |
| Risk profile | Crypto exchange, custodian or wallet |
| Content SHA-256 | `01f7dc86e71c6f9d85f73677c690d1f655cee5552a077ffb8ab6b56857e63d6f` |
| Signature key (Ed25519 SHA-256 fingerprint, then the ML-DSA-65 one where it co-signs; the signature is the separate file report.sig.json) | `5b3cf9c9bd0fa54447e2b5dfa7a6bab569bd0c666fa46949599e5c348d17083e · ML-DSA-65 dbd4e297b3213d1d7577a565e76de14cc5ad0e409f1dc68291c67266fc95066a · SLH-DSA-SHA2-256s 6d1e94f1a2f2c7ceed060a843da4796a70d77a620ca38ecb63595b344dbfdbe5` |
> This report presents automated and documented analysis results for the stated scope. It is not a legal opinion, a certification or an attestation of compliance with any standard.

## 1. Executive summary

- Critical: **0**
- High: **0**
- Medium: **3**
- Low: **0**
- Info: **22**

- Confirmed technical vulnerability: 0
- Known vulnerable component: 21
- Confirmed configuration error: 0
- Potential cryptographic risk: 1
- Long-term post-quantum risk: 3
- Improvement recommendation: 0
- Insufficient data: 0

Mosca's inequality (x + y > z): x = 10, y = 5, z = 8 → migration would finish too late under this scenario. _z is a planning assumption chosen per risk profile, not a prediction. A cryptographically relevant quantum computer is not publicly known to exist today._

Analyst review: 2 confirmed, 22 not applicable, 0 dismissed as false positives.

**Post-quantum maturity: Level 0 of 4 — no post-quantum cryptography.** Next step: Inventory where classical public-key cryptography protects long-lived data and keys, and choose the first migration: usually a hybrid TLS key exchange and wrapped keys.

## 2. Scope and boundaries

Mode: Document audit

Repository: <https://github.com/SeedSigner/seedsigner> @ `ada81cde050e46c19cb6e3fa73872b73955a138c` — evidence links open the lines at this commit.

76 files, 990213 bytes in total, 0 redaction(s); the per-file SHA-256 list is in appendix C.

## 3. Methodology

| Area | Status | Count | Examples |
|---|---|---|---|
| dependencies | checked | 5 | l10n/requirements-l10n.txt: 2 dependencies parsed (2 pinned); pyproject.toml: 0 dependencies parsed (0 pinned); requirements-raspi.txt: 4 dependencies parsed (4 pinned) |
| certificates_and_keys | checked | 1 | seedsigner_pubkey.gpg: certificates/keys parsed |
| source_code | checked | 70 | setup.py: 8 lines scanned with 34 rule patterns and 547 registry patterns; 5 lines in docstrings ignored; src/main.py: 53 lines scanned with 34 rule patterns and 547 registry patterns; src/seedsigner/__init__.py: 0 lines scanned with 34 rule patterns and 547 registry patterns |
| entropy | checked | 1 | random-number generation: 70 code files read with 0 macro definitions from the tree and 0 build file(s); 0 ineffective guard(s), 0 weak random-bytes provider(s), 1 weak key-generation site(s) |
| key_storage | checked | 1 | key settings with a fallback in the code: 0; decryption fallbacks: 0; derived nonces: 0; key columns: 0 (no KMS, HSM or vault service found); author warnings: 0 |
| osv_advisories | checked | 1 | 10 pinned packages queried at OSV.dev; 2 affected |
| osv_advisories | Insufficient data | 1 | PyPI/pillow@10.3.0: 55 advisories at OSV.dev, the 20 most severe are listed as findings; see OSV.dev for the rest |
| bn254 | not checked | 1 | the map of what rests on the BN254 curve is not part of a public report, whether or not the project uses the curve; it is made for the project itself and given to it on request |

_Long lists are grouped here; the full per-file list is in the JSON report, signed with the same key._

## 4. Assets examined and not examined

- osv_advisories — Insufficient data: PyPI/pillow@10.3.0: 55 advisories at OSV.dev, the 20 most severe are listed as findings; see OSV.dev for the rest
- bn254 — not checked: the map of what rests on the BN254 curve is not part of a public report, whether or not the project uses the curve; it is made for the project itself and given to it on request

## 5. Architecture overview

Static review of the source tree seedsigner at ada81cde050e46c19cb6e3fa73872b73955a138c. 76 files analysed; of 373 files, 70 are test, fuzzing, benchmark or example code and were left out, 226 are not read by any analyzer, 1 exceed the per-file limit and 0 did not fit the total limit. Files no analyzer reads include: docker/setup.sh, src/seedsigner/resources/icons/arrow-down.png, src/seedsigner/resources/icons/arrow-up.png, .gitignore, docker-compose.yml. 123 files in build-output or dependency-cache directories (.git, .hg, .venv, __pycache__, build, dist, node_modules, target, vendor, venv) were not read. 3 files come from directories a .gitmodules pins and are read as shipped source rather than skipped as a dependency cache: src/seedsigner/resources/seedsigner-translations (3). No requests were sent to the owner's systems.

## 6. Overall security posture

- Indicative posture index: **100** / 100 — _Derived from findings in scope (confirmed and potential issues weighted by severity). Indicative only; not comparable across differently scoped audits._
- Quantum-vulnerable share of inventory: 57.1%

## 7. Detailed findings

### QSI-2026-72692 — Quantum-vulnerable RSA key (3072-bit) in seedsigner_pubkey.gpg

- Severity: **Medium** · Classification: Long-term post-quantum risk · Confidence: High
- Affected asset: `file:seedsigner_pubkey.gpg#line 1`
- Data source: seedsigner_pubkey.gpg
- Detection method: Public key parsing.
- Analyzer: certificates 1.58.1 · 2026-12-25 09:07 UTC
- Priority score: 50.3 / 100
- CVSS v3.1: not applicable

A RSA 3072-bit public key was found (line 1).

**Potential impact.** Long-term risk once a CRQC exists; for key exchange, recorded traffic could be decrypted retroactively.

**Reproduction steps.**

```
Open line 1 in the supplied file seedsigner_pubkey.gpg and inspect the quoted lines (see evidence).
```

**Evidence.**

_key · seedsigner_pubkey.gpg · line 1 · SHA-256 315636b2f7e00661811d8d8feee53223db00c9277ae1194dcaf9d4fb25bf6194_

```
OpenPGP primary key: algorithm ID 1 (RSA) 3072-bit
```

_key · seedsigner_pubkey.gpg · line 1 · SHA-256 6ccbdce52e43463e8b282489a66bb4553923cec099cc342f213f584e97c81df4_

```
OpenPGP subkey: algorithm ID 1 (RSA) 3072-bit
```

**Limitations of the check.** This is a forward-looking risk that depends on the arrival of a cryptographically relevant quantum computer (CRQC). No such computer is publicly known to exist today; the timeline is uncertain. It is not a present-day exploitable vulnerability.

**Recommendation.** Inventory and plan migration to ML-DSA (FIPS 204) where it signs or ML-KEM (FIPS 203) where it encrypts, in a hybrid form where the ecosystem supports it.

**Retest procedure.** Re-audit after migration.

### QSI-2026-72693 — Quantum-vulnerable ECDSA: transaction and message signing (5 file(s))

- Severity: **Medium** · Classification: Long-term post-quantum risk · Confidence: Medium
> **Analyst review (QSI review, 2026-10-29 to 2026-12-25): confirmed by the analyst.** Correct, and it is the only row of its kind because it is the only place SeedSigner touches the primitive itself: src/seedsigner/helpers/embit_utils.py:10, the wrapper around embit. Everything that signs is embit's, and embit is not in this tree. Three consequences worth stating rather than leaving implied. First, the honest reading of "1 Shor-breakable row" is "this repository delegates its signing", not "this device is nearly post-quantum". Second, the pin is exact and hash-locked (embit==0.8.0 with a sha256 --hash), so the audited exposure is a specific, reproducible artefact rather than a version range — which is what makes the delegation auditable at all, and is the opposite of a criticism. Third, the migration question for SeedSigner is therefore not "when will SeedSigner adopt a post-quantum signature" but "when will embit", and after that, "how fast can a hash-locked pin be moved" — which is a release away, not a redesign. Compare Krux, which pins the same library as a git submodule and so carries the same code inside its own tree: 98 rows and 64 Shor-breakable for the same cryptography, differing only in where it is kept.
- Affected asset: `source-code:ECDSA:transaction_signing`
- Data source: src/seedsigner/helpers/embit_utils.py
- Detection method: Regular-expression matching of crypto API patterns; the role comes from words in paths, enclosing function names and the lines around the matches.
- Analyzer: source_code 1.58.1 · 2026-12-25 09:07 UTC
- Priority score: 41.8 / 100
- CVSS v3.1: not applicable

11 reference(s) to ECDSA across 5 file(s), e.g. src/seedsigner/helpers/embit_utils.py:10. Role, judged from paths, function names and nearby code: transaction and message signing. A CRQC derives the private key from a public key that is already known (on chain after the first spend, in reused addresses): funds and approvals controlled by these keys need a migration path.

**Potential impact.** Long-term risk depends on what the algorithm protects: signatures (authenticity until migration) or key exchange/encryption (retroactive decryption of recorded data).

**Reproduction steps.**

```
Open src/seedsigner/helpers/embit_utils.py:10 and inspect the quoted lines; the evidence lists further files.
```

**Evidence.**

_file_excerpt · [src/seedsigner/helpers/embit_utils.py](https://github.com/SeedSigner/seedsigner/blob/ada81cde050e46c19cb6e3fa73872b73955a138c/src/seedsigner/helpers/embit_utils.py#L10) · line 10 · SHA-256 1e5604518dfe3ecc40df631b9df1ab8a9e5e838974ac1c814502658edc7d3fd3_

```
    9 | from embit.networks import NETWORKS
   10 | from embit.util import secp256k1
   11 | 
```

_file_excerpt · [src/seedsigner/helpers/embit_utils.py](https://github.com/SeedSigner/seedsigner/blob/ada81cde050e46c19cb6e3fa73872b73955a138c/src/seedsigner/helpers/embit_utils.py#L62) · line 62 · SHA-256 7bccf53ffb52aa1977fd87babb39927a26946315130bffe9dc7959522a36f631_

```
   61 | def get_xpub(seed_bytes, derivation_path: str, embit_network: str = "main") -> HDKey:
   62 |     root = bip32.HDKey.from_seed(seed_bytes, version=NETWORKS[embit_network]["xprv"])
   63 |     xprv = root.derive(derivation_path)
```

_file_excerpt · [src/seedsigner/helpers/embit_utils.py](https://github.com/SeedSigner/seedsigner/blob/ada81cde050e46c19cb6e3fa73872b73955a138c/src/seedsigner/helpers/embit_utils.py#L202) · line 202 · SHA-256 a86b5987f264392ec6f4ca52fd6644e7518363756ad1407b7d9801dc6e8fa086_

```
  201 | 
  202 |     root = bip32.HDKey.from_seed(seed_bytes, version=NETWORKS[embit_network]["xprv"])
  203 |     prv = root.derive(derivation).key
```

_file_excerpt · [src/seedsigner/models/encode_qr.py](https://github.com/SeedSigner/seedsigner/blob/ada81cde050e46c19cb6e3fa73872b73955a138c/src/seedsigner/models/encode_qr.py#L161) · line 161 · SHA-256 cde237f088b2d469f22462d4fb8908da27c2d411a259894888ff0977ec210533_

```
  160 |         version = self.seed.detect_version(self.derivation, self.network, self.sig_type)
  161 |         self.root = bip32.HDKey.from_seed(self.seed.seed_bytes, version=NETWORKS[SettingsConstants.map_network_to_embit(self.network)]["xprv"])
  162 |         self.fingerprint = self.root.child(0).fingerprint
```

_file_excerpt · [src/seedsigner/models/psbt_parser.py](https://github.com/SeedSigner/seedsigner/blob/ada81cde050e46c19cb6e3fa73872b73955a138c/src/seedsigner/models/psbt_parser.py#L314) · line 314 · SHA-256 a8620cc02cd03d32b975980a8254c632a0670028ee0750f453ea0d70556da80b_

```
  313 |     def _set_root(self):
  314 |         self.root = bip32.HDKey.from_seed(self.seed.seed_bytes, version=NETWORKS[SettingsConstants.map_network_to_embit(self.network)]["xprv"])
  315 | 
```

_file_excerpt · [src/seedsigner/models/psbt_parser.py](https://github.com/SeedSigner/seedsigner/blob/ada81cde050e46c19cb6e3fa73872b73955a138c/src/seedsigner/models/psbt_parser.py#L1358) · line 1358 · SHA-256 80bd5d736ba5120c6da65381afa0bb6024e0b8a9bfb77de55b6726cfb4935397_

```
 1357 |             if derivation_path_obj.fingerprint == b"\x00\x00\x00\x00":
 1358 |                 root = bip32.HDKey.from_seed(seed.seed_bytes, version=NETWORKS[SettingsConstants.map_network_to_embit(network)]["xprv"])
 1359 |                 try:
```

_file_excerpt · [src/seedsigner/models/seed.py](https://github.com/SeedSigner/seedsigner/blob/ada81cde050e46c19cb6e3fa73872b73955a138c/src/seedsigner/models/seed.py#L149) · line 149 · SHA-256 0b84f1836e29fdc446510bfea313371d90d2c552d5ff8928c1e7da5b7c70ae6b_

```
  148 |     def get_fingerprint(self, network: str = SettingsConstants.MAINNET) -> str:
  149 |         root = bip32.HDKey.from_seed(self.seed_bytes, version=NETWORKS[SettingsConstants.map_network_to_embit(network)]["xprv"])
  150 |         return hexlify(root.child(0).fingerprint).decode('utf-8')
```

_file_excerpt · [src/seedsigner/models/seed.py](https://github.com/SeedSigner/seedsigner/blob/ada81cde050e46c19cb6e3fa73872b73955a138c/src/seedsigner/models/seed.py#L161) · line 161 · SHA-256 00a109578f5490e424c39819636752bebfe51ed1026c754b2ab79cfee33eae5d_

```
  160 |         """Derives the seed's nth BIP-85 child mnemonic"""
  161 |         root = bip32.HDKey.from_seed(self.seed_bytes, version=NETWORKS[SettingsConstants.map_network_to_embit(network)]["xprv"])
  162 | 
```

_file_excerpt · [src/seedsigner/views/psbt_views.py](https://github.com/SeedSigner/seedsigner/blob/ada81cde050e46c19cb6e3fa73872b73955a138c/src/seedsigner/views/psbt_views.py#L974) · line 974 · SHA-256 4fc0170b4d12a4ad9ad1c8cf98cf70886fbf8d3df9586100b2c8d270fb39cf8a_

```
  973 |             sig_cnt = PSBTParser.sig_count(psbt)
  974 |             psbt.sign_with(psbt_parser.root)
  975 |             trimmed_psbt = PSBTParser.trim(psbt)
```

**Limitations of the check.** This is a forward-looking risk that depends on the arrival of a cryptographically relevant quantum computer (CRQC). No such computer is publicly known to exist today; the timeline is uncertain. It is not a present-day exploitable vulnerability. Heuristic pattern match on source text without data-flow analysis. The usage context (security-relevant or not) must be confirmed manually; treat as preliminary.

**Recommendation.** Follow each chain's post-quantum roadmap, avoid public-key reuse, and keep signers ready to add post-quantum signature schemes as chains adopt them.

**Retest procedure.** Re-run the inventory after refactoring.

### QSI-2026-72694 — Quantum-vulnerable ECDSA: role not determined (1 file(s))

- Severity: **Medium** · Classification: Long-term post-quantum risk · Confidence: Medium
> **Analyst review (QSI review, 2026-10-29 to 2026-12-25): confirmed by the analyst.** Correct, and it is the only row of its kind because it is the only place SeedSigner touches the primitive itself: src/seedsigner/helpers/embit_utils.py:10, the wrapper around embit. Everything that signs is embit's, and embit is not in this tree. Three consequences worth stating rather than leaving implied. First, the honest reading of "1 Shor-breakable row" is "this repository delegates its signing", not "this device is nearly post-quantum". Second, the pin is exact and hash-locked (embit==0.8.0 with a sha256 --hash), so the audited exposure is a specific, reproducible artefact rather than a version range — which is what makes the delegation auditable at all, and is the opposite of a criticism. Third, the migration question for SeedSigner is therefore not "when will SeedSigner adopt a post-quantum signature" but "when will embit", and after that, "how fast can a hash-locked pin be moved" — which is a release away, not a redesign. Compare Krux, which pins the same library as a git submodule and so carries the same code inside its own tree: 98 rows and 64 Shor-breakable for the same cryptography, differing only in where it is kept.
- Affected asset: `source-code:ECDSA:general`
- Data source: src/seedsigner/views/seed_views.py
- Detection method: Regular-expression matching of crypto API patterns; the role comes from words in paths, enclosing function names and the lines around the matches.
- Analyzer: source_code 1.58.1 · 2026-12-25 09:07 UTC
- Priority score: 40.2 / 100
- CVSS v3.1: not applicable

1 reference(s) to ECDSA across 1 file(s), e.g. src/seedsigner/views/seed_views.py:930. Role, judged from paths, function names and nearby code: role not determined. The code does not show what the keys protect; review decides the priority.

**Potential impact.** Long-term risk depends on what the algorithm protects: signatures (authenticity until migration) or key exchange/encryption (retroactive decryption of recorded data).

**Reproduction steps.**

```
Open src/seedsigner/views/seed_views.py:930 and inspect the quoted lines; the evidence lists further files.
```

**Evidence.**

_file_excerpt · [src/seedsigner/views/seed_views.py](https://github.com/SeedSigner/seedsigner/blob/ada81cde050e46c19cb6e3fa73872b73955a138c/src/seedsigner/views/seed_views.py#L930) · line 930 · SHA-256 671fe51eb00a37658e658a0615a2d5802a02c11502f4bbfe488cbe07976e977a_

```
  929 |                 )
  930 |                 root = HDKey.from_seed(
  931 |                     self.seed.seed_bytes,
```

**Limitations of the check.** This is a forward-looking risk that depends on the arrival of a cryptographically relevant quantum computer (CRQC). No such computer is publicly known to exist today; the timeline is uncertain. It is not a present-day exploitable vulnerability. Heuristic pattern match on source text without data-flow analysis. The usage context (security-relevant or not) must be confirmed manually; treat as preliminary.

**Recommendation.** Classify each usage, record data lifetimes, and plan migration to ML-DSA (FIPS 204) or SLH-DSA (FIPS 205), in a hybrid/composite form where the ecosystem supports it; introduce an abstraction layer for crypto-agility.

**Retest procedure.** Re-run the inventory after refactoring.

### QSI-2026-72696 — setuptools 84.0.0 is affected by GHSA-xmj3-9gf7-h52w

- Severity: **Info** · Classification: Known vulnerable component · Confidence: Medium
> **Analyst review (QSI review, 2026-10-29 to 2026-12-25): not applicable to this code.** Pinned in l10n/requirements-l10n.txt, for the translators' tools. The issue needs an old-format wheel installed on Windows; every file installed from this list is locked by its hash (QSI review, 2026-12-25). _automated severity: Low._
- Affected asset: `dependency:PyPI/setuptools@84.0.0`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.58.1 · 2026-12-25 09:07 UTC
- Priority score: 35.2 / 100
- CVSS v3.1: not applicable

OSV.dev reports GHSA-xmj3-9gf7-h52w for PyPI package setuptools at version 84.0.0: setuptools: Windows path escape via namespace_packages.txt during legacy wheel installation  Description. The advisory names no affected functions, so reachability was not determined.

**Potential impact.** Depends on whether the vulnerable code path is reachable in your application.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/GHSA-xmj3-9gf7-h52w
```

**Evidence.**

_tool_output · [OSV.dev GHSA-xmj3-9gf7-h52w](https://osv.dev/vulnerability/GHSA-xmj3-9gf7-h52w) · line 17 · SHA-256 44a6682e9f91141fddf72661e8dee5d4e7d036a4cef5a380ef28d84b2f40c18f_

```
{"id": "GHSA-xmj3-9gf7-h52w", "aliases": [], "modified": "2026-10-23T22:00:03.739009766Z", "summary": "setuptools: Windows path escape via namespace_packages.txt during legacy wheel installation  Description", "severity": [{"type": "CVSS_V4", "score": "CVSS:4.0/AV:L/AC:H/AT:P/PR:L/UI:A/VC:N/VI:L/VA:L/SC:N/SI:N/SA:N"}], "declared_in_manifest": true}
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time. Reachability is judged from names, not a call graph: whether the audited product code imports the package at all (Go import paths, JavaScript import and require, Rust crate names), the affected functions the advisory lists against the identifiers in that code, a Cargo feature it says is off by default against the audited manifests, the platforms it lists against the declared Rust targets. Indirect calls (traits, macros, other dependencies) are not followed.

**Recommendation.** Upgrade to a fixed version (84.1.0).

**Retest procedure.** Re-run the dependency scan after upgrading.

### QSI-2026-72697 — pillow 10.3.0 is affected by GHSA-332p-7hrc-92wf (CVE-2026-112393)

- Severity: **Info** · Classification: Known vulnerable component · Confidence: Medium
> **Analyst review (QSI review, 2026-10-29 to 2026-12-25): not applicable to this code.** Read for all advisories of this version at once. The device opens three kinds of picture: its own files from resources/img, the JPEG frame its camera module has just encoded, and the QR image its own qrencode call wrote. Fonts come from its own resources too. No picture or font reaches Pillow from a card, a cable or a network, and the calls the other advisories need (rank filters, ImageMath, ImageMorph, ImageCms, transform, thumbnail, crop or paste far outside the picture, saving TIFF, PDF, TGA or JPEG) are not made. Version 13.0.0 fixes all but one of them, so moving the pin is still good housekeeping (QSI review, 2026-12-25). _automated severity: Critical._
- Affected asset: `dependency:PyPI/pillow@10.3.0`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.58.1 · 2026-12-25 09:07 UTC
- Priority score: 35.2 / 100
- CVSS v3.1: not applicable

OSV.dev reports GHSA-332p-7hrc-92wf (CVE-2026-112393) for PyPI package pillow at version 10.3.0: Pillow: Heap buffer overflow in _tiffWriteProc when saving TIFF to BytesIO. The advisory names no affected functions, so reachability was not determined.

**Potential impact.** Depends on whether the vulnerable code path is reachable in your application.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/GHSA-332p-7hrc-92wf
```

**Evidence.**

_tool_output · [OSV.dev GHSA-332p-7hrc-92wf](https://osv.dev/vulnerability/GHSA-332p-7hrc-92wf) · line 19 · SHA-256 97ddd6197909cf7a758174887488c54eb4036f69facefa313ddc0090b0247a34_

```
{"id": "GHSA-332p-7hrc-92wf", "aliases": ["BIT-pillow-2026-112393", "CVE-2026-112393"], "modified": "2026-10-26T08:56:07.886625845Z", "summary": "Pillow: Heap buffer overflow in _tiffWriteProc when saving TIFF to BytesIO", "severity": [{"type": "CVSS_V4", "score": "CVSS:4.0/AV:N/AC:H/AT:P/PR:N/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N"}], "declared_in_manifest": true}
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time. Reachability is judged from names, not a call graph: whether the audited product code imports the package at all (Go import paths, JavaScript import and require, Rust crate names), the affected functions the advisory lists against the identifiers in that code, a Cargo feature it says is off by default against the audited manifests, the platforms it lists against the declared Rust targets. Indirect calls (traits, macros, other dependencies) are not followed.

**Recommendation.** Upgrade to a fixed version (13.0.0).

**Retest procedure.** Re-run the dependency scan after upgrading.

### QSI-2026-72698 — pillow 10.3.0 is affected by GHSA-5x8w-8jj5-q52h (CVE-2026-112398)

- Severity: **Info** · Classification: Known vulnerable component · Confidence: Medium
> **Analyst review (QSI review, 2026-10-29 to 2026-12-25): not applicable to this code.** Read for all advisories of this version at once. The device opens three kinds of picture: its own files from resources/img, the JPEG frame its camera module has just encoded, and the QR image its own qrencode call wrote. Fonts come from its own resources too. No picture or font reaches Pillow from a card, a cable or a network, and the calls the other advisories need (rank filters, ImageMath, ImageMorph, ImageCms, transform, thumbnail, crop or paste far outside the picture, saving TIFF, PDF, TGA or JPEG) are not made. Version 13.0.0 fixes all but one of them, so moving the pin is still good housekeeping (QSI review, 2026-12-25). _automated severity: Critical._
- Affected asset: `dependency:PyPI/pillow@10.3.0`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.58.1 · 2026-12-25 09:07 UTC
- Priority score: 35.2 / 100
- CVSS v3.1: not applicable

OSV.dev reports GHSA-5x8w-8jj5-q52h (CVE-2026-112398) for PyPI package pillow at version 10.3.0: Pillow: Heap buffer overflow in FlashPix (FPX) JPEG decoding leads to code execution. The advisory names no affected functions, so reachability was not determined.

**Potential impact.** Depends on whether the vulnerable code path is reachable in your application.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/GHSA-5x8w-8jj5-q52h
```

**Evidence.**

_tool_output · [OSV.dev GHSA-5x8w-8jj5-q52h](https://osv.dev/vulnerability/GHSA-5x8w-8jj5-q52h) · line 19 · SHA-256 4d117df165ed86e6217a66c8f849053173193a86cdb0b08154a88f3cab683ec2_

```
{"id": "GHSA-5x8w-8jj5-q52h", "aliases": ["BIT-pillow-2026-112398", "CVE-2026-112398", "PYSEC-2026-4330"], "modified": "2026-10-28T11:10:48.833199086Z", "summary": "Pillow: Heap buffer overflow in FlashPix (FPX) JPEG decoding leads to code execution", "severity": [{"type": "CVSS_V4", "score": "CVSS:4.0/AV:N/AC:H/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N"}], "declared_in_manifest": true}
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time. Reachability is judged from names, not a call graph: whether the audited product code imports the package at all (Go import paths, JavaScript import and require, Rust crate names), the affected functions the advisory lists against the identifiers in that code, a Cargo feature it says is off by default against the audited manifests, the platforms it lists against the declared Rust targets. Indirect calls (traits, macros, other dependencies) are not followed.

**Recommendation.** Upgrade to a fixed version (13.0.0).

**Retest procedure.** Re-run the dependency scan after upgrading.

### QSI-2026-72699 — pillow 10.3.0 is affected by GHSA-8g5g-8vmr-9782 (CVE-2026-112403)

- Severity: **Info** · Classification: Known vulnerable component · Confidence: Medium
> **Analyst review (QSI review, 2026-10-29 to 2026-12-25): not applicable to this code.** Read for all advisories of this version at once. The device opens three kinds of picture: its own files from resources/img, the JPEG frame its camera module has just encoded, and the QR image its own qrencode call wrote. Fonts come from its own resources too. No picture or font reaches Pillow from a card, a cable or a network, and the calls the other advisories need (rank filters, ImageMath, ImageMorph, ImageCms, transform, thumbnail, crop or paste far outside the picture, saving TIFF, PDF, TGA or JPEG) are not made. Version 13.0.0 fixes all but one of them, so moving the pin is still good housekeeping (QSI review, 2026-12-25). _automated severity: Critical._
- Affected asset: `dependency:PyPI/pillow@10.3.0`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.58.1 · 2026-12-25 09:07 UTC
- Priority score: 35.2 / 100
- CVSS v3.1: not applicable

OSV.dev reports GHSA-8g5g-8vmr-9782 (CVE-2026-112403) for PyPI package pillow at version 10.3.0: Pillow: Heap buffer overflow in ImagingJpegDecode. The advisory names no affected functions, so reachability was not determined.

**Potential impact.** Depends on whether the vulnerable code path is reachable in your application.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/GHSA-8g5g-8vmr-9782
```

**Evidence.**

_tool_output · [OSV.dev GHSA-8g5g-8vmr-9782](https://osv.dev/vulnerability/GHSA-8g5g-8vmr-9782) · line 19 · SHA-256 5967ce18176421075699bb045c9fad3a011b9e4f864cf529451d0297e54c65d9_

```
{"id": "GHSA-8g5g-8vmr-9782", "aliases": ["BIT-pillow-2026-112403", "CVE-2026-112403", "PYSEC-2026-4332"], "modified": "2026-10-28T11:10:51.788355157Z", "summary": "Pillow: Heap buffer overflow in ImagingJpegDecode", "severity": [{"type": "CVSS_V4", "score": "CVSS:4.0/AV:N/AC:H/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N"}], "declared_in_manifest": true}
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time. Reachability is judged from names, not a call graph: whether the audited product code imports the package at all (Go import paths, JavaScript import and require, Rust crate names), the affected functions the advisory lists against the identifiers in that code, a Cargo feature it says is off by default against the audited manifests, the platforms it lists against the declared Rust targets. Indirect calls (traits, macros, other dependencies) are not followed.

**Recommendation.** Upgrade to a fixed version (13.0.0).

**Retest procedure.** Re-run the dependency scan after upgrading.

### QSI-2026-72700 — pillow 10.3.0 is affected by GHSA-w889-685w-c8fh (CVE-2026-112900)

- Severity: **Info** · Classification: Known vulnerable component · Confidence: Medium
> **Analyst review (QSI review, 2026-10-29 to 2026-12-25): not applicable to this code.** Read for all advisories of this version at once. The device opens three kinds of picture: its own files from resources/img, the JPEG frame its camera module has just encoded, and the QR image its own qrencode call wrote. Fonts come from its own resources too. No picture or font reaches Pillow from a card, a cable or a network, and the calls the other advisories need (rank filters, ImageMath, ImageMorph, ImageCms, transform, thumbnail, crop or paste far outside the picture, saving TIFF, PDF, TGA or JPEG) are not made. Version 13.0.0 fixes all but one of them, so moving the pin is still good housekeeping (QSI review, 2026-12-25). _automated severity: Critical._
- Affected asset: `dependency:PyPI/pillow@10.3.0`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.58.1 · 2026-12-25 09:07 UTC
- Priority score: 35.2 / 100
- CVSS v3.1: not applicable

OSV.dev reports GHSA-w889-685w-c8fh (CVE-2026-112900) for PyPI package pillow at version 10.3.0: Pillow: Argument Injection in Ghostscript call, potentially leading into RCE. The advisory names no affected functions, so reachability was not determined.

**Potential impact.** Depends on whether the vulnerable code path is reachable in your application.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/GHSA-w889-685w-c8fh
```

**Evidence.**

_tool_output · [OSV.dev GHSA-w889-685w-c8fh](https://osv.dev/vulnerability/GHSA-w889-685w-c8fh) · line 19 · SHA-256 36ed6fba3431a22eaa06f992190729004f626d829414efe95e84f9f3c9204f8e_

```
{"id": "GHSA-w889-685w-c8fh", "aliases": ["BIT-pillow-2026-112900", "CVE-2026-112900"], "modified": "2026-10-26T08:55:37.091976147Z", "summary": "Pillow: Argument Injection in Ghostscript call, potentially leading into RCE", "severity": [{"type": "CVSS_V4", "score": "CVSS:4.0/AV:N/AC:L/AT:P/PR:N/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N"}], "declared_in_manifest": true}
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time. Reachability is judged from names, not a call graph: whether the audited product code imports the package at all (Go import paths, JavaScript import and require, Rust crate names), the affected functions the advisory lists against the identifiers in that code, a Cargo feature it says is off by default against the audited manifests, the platforms it lists against the declared Rust targets. Indirect calls (traits, macros, other dependencies) are not followed.

**Recommendation.** Upgrade to a fixed version (13.0.0).

**Retest procedure.** Re-run the dependency scan after upgrading.

### QSI-2026-72701 — pillow 10.3.0 is affected by GHSA-22hg-r758-rrw9 (CVE-2026-112390)

- Severity: **Info** · Classification: Known vulnerable component · Confidence: Medium
> **Analyst review (QSI review, 2026-10-29 to 2026-12-25): not applicable to this code.** Read for all advisories of this version at once. The device opens three kinds of picture: its own files from resources/img, the JPEG frame its camera module has just encoded, and the QR image its own qrencode call wrote. Fonts come from its own resources too. No picture or font reaches Pillow from a card, a cable or a network, and the calls the other advisories need (rank filters, ImageMath, ImageMorph, ImageCms, transform, thumbnail, crop or paste far outside the picture, saving TIFF, PDF, TGA or JPEG) are not made. Version 13.0.0 fixes all but one of them, so moving the pin is still good housekeeping (QSI review, 2026-12-25). _automated severity: High._
- Affected asset: `dependency:PyPI/pillow@10.3.0`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.58.1 · 2026-12-25 09:07 UTC
- Priority score: 35.2 / 100
- CVSS v3.1: not applicable

OSV.dev reports GHSA-22hg-r758-rrw9 (CVE-2026-112390) for PyPI package pillow at version 10.3.0: Pillow: Infinite loop in MIC n_frames when the embedded TIFF. The advisory names no affected functions, so reachability was not determined.

**Potential impact.** Depends on whether the vulnerable code path is reachable in your application.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/GHSA-22hg-r758-rrw9
```

**Evidence.**

_tool_output · [OSV.dev GHSA-22hg-r758-rrw9](https://osv.dev/vulnerability/GHSA-22hg-r758-rrw9) · line 19 · SHA-256 68b612810a25829b2619ced6f4fb8c12428191d9ecb33934944a0c16d167c9d2_

```
{"id": "GHSA-22hg-r758-rrw9", "aliases": ["BIT-pillow-2026-112390", "CVE-2026-112390"], "modified": "2026-10-26T08:56:03.565713059Z", "summary": "Pillow: Infinite loop in MIC n_frames when the embedded TIFF", "severity": [{"type": "CVSS_V4", "score": "CVSS:4.0/AV:N/AC:L/AT:P/PR:N/UI:N/VC:N/VI:N/VA:H/SC:N/SI:N/SA:N"}], "declared_in_manifest": true}
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time. Reachability is judged from names, not a call graph: whether the audited product code imports the package at all (Go import paths, JavaScript import and require, Rust crate names), the affected functions the advisory lists against the identifiers in that code, a Cargo feature it says is off by default against the audited manifests, the platforms it lists against the declared Rust targets. Indirect calls (traits, macros, other dependencies) are not followed.

**Recommendation.** Upgrade to a fixed version (13.0.0).

**Retest procedure.** Re-run the dependency scan after upgrading.

### QSI-2026-72702 — pillow 10.3.0 is affected by GHSA-27h8-gf7j-v5hc (CVE-2026-112392)

- Severity: **Info** · Classification: Known vulnerable component · Confidence: Medium
> **Analyst review (QSI review, 2026-10-29 to 2026-12-25): not applicable to this code.** Read for all advisories of this version at once. The device opens three kinds of picture: its own files from resources/img, the JPEG frame its camera module has just encoded, and the QR image its own qrencode call wrote. Fonts come from its own resources too. No picture or font reaches Pillow from a card, a cable or a network, and the calls the other advisories need (rank filters, ImageMath, ImageMorph, ImageCms, transform, thumbnail, crop or paste far outside the picture, saving TIFF, PDF, TGA or JPEG) are not made. Version 13.0.0 fixes all but one of them, so moving the pin is still good housekeeping (QSI review, 2026-12-25). _automated severity: High._
- Affected asset: `dependency:PyPI/pillow@10.3.0`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.58.1 · 2026-12-25 09:07 UTC
- Priority score: 35.2 / 100
- CVSS v3.1: not applicable

OSV.dev reports GHSA-27h8-gf7j-v5hc (CVE-2026-112392) for PyPI package pillow at version 10.3.0: Pillow: NULL dereference in ImagingExpand via rank filters on zero-size images. The advisory names no affected functions, so reachability was not determined.

**Potential impact.** Depends on whether the vulnerable code path is reachable in your application.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/GHSA-27h8-gf7j-v5hc
```

**Evidence.**

_tool_output · [OSV.dev GHSA-27h8-gf7j-v5hc](https://osv.dev/vulnerability/GHSA-27h8-gf7j-v5hc) · line 19 · SHA-256 b7eca3acc20cc5f75918ce662012ebbb995565b85e1424a6c67fdba3229ac6de_

```
{"id": "GHSA-27h8-gf7j-v5hc", "aliases": ["BIT-pillow-2026-112392", "CVE-2026-112392", "PYSEC-2026-4326"], "modified": "2026-10-27T11:10:35.409737764Z", "summary": "Pillow: NULL dereference in ImagingExpand via rank filters on zero-size images", "severity": [{"type": "CVSS_V4", "score": "CVSS:4.0/AV:N/AC:L/AT:P/PR:N/UI:N/VC:N/VI:N/VA:H/SC:N/SI:N/SA:N"}], "declared_in_manifest": true}
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time. Reachability is judged from names, not a call graph: whether the audited product code imports the package at all (Go import paths, JavaScript import and require, Rust crate names), the affected functions the advisory lists against the identifiers in that code, a Cargo feature it says is off by default against the audited manifests, the platforms it lists against the declared Rust targets. Indirect calls (traits, macros, other dependencies) are not followed.

**Recommendation.** Upgrade to a fixed version (13.0.0).

**Retest procedure.** Re-run the dependency scan after upgrading.

### QSI-2026-72703 — pillow 10.3.0 is affected by GHSA-3j72-p6qg-6xp7 (CVE-2026-96642)

- Severity: **Info** · Classification: Known vulnerable component · Confidence: Medium
> **Analyst review (QSI review, 2026-10-29 to 2026-12-25): not applicable to this code.** Read for all advisories of this version at once. The device opens three kinds of picture: its own files from resources/img, the JPEG frame its camera module has just encoded, and the QR image its own qrencode call wrote. Fonts come from its own resources too. No picture or font reaches Pillow from a card, a cable or a network, and the calls the other advisories need (rank filters, ImageMath, ImageMorph, ImageCms, transform, thumbnail, crop or paste far outside the picture, saving TIFF, PDF, TGA or JPEG) are not made. Version 13.0.0 fixes all but one of them, so moving the pin is still good housekeeping (QSI review, 2026-12-25). _automated severity: High._
- Affected asset: `dependency:PyPI/pillow@10.3.0`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.58.1 · 2026-12-25 09:07 UTC
- Priority score: 35.2 / 100
- CVSS v3.1: not applicable

OSV.dev reports GHSA-3j72-p6qg-6xp7 (CVE-2026-96642) for PyPI package pillow at version 10.3.0: Pillow: TarIO negative size field causes infinite CPU-spin loop. The advisory names no affected functions, so reachability was not determined.

**Potential impact.** Depends on whether the vulnerable code path is reachable in your application.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/GHSA-3j72-p6qg-6xp7
```

**Evidence.**

_tool_output · [OSV.dev GHSA-3j72-p6qg-6xp7](https://osv.dev/vulnerability/GHSA-3j72-p6qg-6xp7) · line 19 · SHA-256 d4e6a2d54f7bee4b854a8dd441227099c772d6ec291a783595dc3318d622de2d_

```
{"id": "GHSA-3j72-p6qg-6xp7", "aliases": ["BIT-pillow-2026-96642", "CVE-2026-96642", "PYSEC-2026-4341"], "modified": "2026-10-29T10:55:45.826300321Z", "summary": "Pillow: TarIO negative size field causes infinite CPU-spin loop", "severity": [{"type": "CVSS_V4", "score": "CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:P/VC:N/VI:N/VA:H/SC:N/SI:N/SA:N"}], "declared_in_manifest": true}
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time. Reachability is judged from names, not a call graph: whether the audited product code imports the package at all (Go import paths, JavaScript import and require, Rust crate names), the affected functions the advisory lists against the identifiers in that code, a Cargo feature it says is off by default against the audited manifests, the platforms it lists against the declared Rust targets. Indirect calls (traits, macros, other dependencies) are not followed.

**Recommendation.** Upgrade to a fixed version (13.0.0).

**Retest procedure.** Re-run the dependency scan after upgrading.

### QSI-2026-72704 — pillow 10.3.0 is affected by GHSA-45hq-cxwh-f6vc (CVE-2026-55379)

- Severity: **Info** · Classification: Known vulnerable component · Confidence: Medium
> **Analyst review (QSI review, 2026-10-29 to 2026-12-25): not applicable to this code.** Read for all advisories of this version at once. The device opens three kinds of picture: its own files from resources/img, the JPEG frame its camera module has just encoded, and the QR image its own qrencode call wrote. Fonts come from its own resources too. No picture or font reaches Pillow from a card, a cable or a network, and the calls the other advisories need (rank filters, ImageMath, ImageMorph, ImageCms, transform, thumbnail, crop or paste far outside the picture, saving TIFF, PDF, TGA or JPEG) are not made. Version 13.0.0 fixes all but one of them, so moving the pin is still good housekeeping (QSI review, 2026-12-25). _automated severity: High._
- Affected asset: `dependency:PyPI/pillow@10.3.0`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.58.1 · 2026-12-25 09:07 UTC
- Priority score: 35.2 / 100
- CVSS v3.1: 7.5 (`CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H`)

OSV.dev reports GHSA-45hq-cxwh-f6vc (CVE-2026-55379) for PyPI package pillow at version 10.3.0: Pillow `BdfFontFile`: `Image.new()` called without `_decompression_bomb_check()` — bomb protection bypass via font loading. The advisory names no affected functions, so reachability was not determined.

**Potential impact.** Depends on whether the vulnerable code path is reachable in your application.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/GHSA-45hq-cxwh-f6vc
```

**Evidence.**

_tool_output · [OSV.dev GHSA-45hq-cxwh-f6vc](https://osv.dev/vulnerability/GHSA-45hq-cxwh-f6vc) · line 19 · SHA-256 861e1b8a1aa035e3c83997f5ca2e040c45a8f92076be056c310bf9c218ff0541_

```
{"id": "GHSA-45hq-cxwh-f6vc", "aliases": ["BIT-pillow-2026-55379", "CVE-2026-55379", "PYSEC-2026-2255"], "modified": "2026-09-10T03:50:51.372929814Z", "summary": "Pillow `BdfFontFile`: `Image.new()` called without `_decompression_bomb_check()` — bomb protection bypass via font loading", "severity": [{"type": "CVSS_V3", "score": "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H"}], "declared_in_manifest": true}
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time. Reachability is judged from names, not a call graph: whether the audited product code imports the package at all (Go import paths, JavaScript import and require, Rust crate names), the affected functions the advisory lists against the identifiers in that code, a Cargo feature it says is off by default against the audited manifests, the platforms it lists against the declared Rust targets. Indirect calls (traits, macros, other dependencies) are not followed.

**Recommendation.** Upgrade to a fixed version (12.3.0).

**Retest procedure.** Re-run the dependency scan after upgrading.

### QSI-2026-72705 — pillow 10.3.0 is affected by GHSA-58r4-6rv3-gfh8 (CVE-2026-112397)

- Severity: **Info** · Classification: Known vulnerable component · Confidence: Medium
> **Analyst review (QSI review, 2026-10-29 to 2026-12-25): not applicable to this code.** Read for all advisories of this version at once. The device opens three kinds of picture: its own files from resources/img, the JPEG frame its camera module has just encoded, and the QR image its own qrencode call wrote. Fonts come from its own resources too. No picture or font reaches Pillow from a card, a cable or a network, and the calls the other advisories need (rank filters, ImageMath, ImageMorph, ImageCms, transform, thumbnail, crop or paste far outside the picture, saving TIFF, PDF, TGA or JPEG) are not made. Version 13.0.0 fixes all but one of them, so moving the pin is still good housekeeping (QSI review, 2026-12-25). _automated severity: High._
- Affected asset: `dependency:PyPI/pillow@10.3.0`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.58.1 · 2026-12-25 09:07 UTC
- Priority score: 35.2 / 100
- CVSS v3.1: not applicable

OSV.dev reports GHSA-58r4-6rv3-gfh8 (CVE-2026-112397) for PyPI package pillow at version 10.3.0: Pillow: Out-of-bounds access in _imagingmorph on a zero-width image. The advisory names no affected functions, so reachability was not determined.

**Potential impact.** Depends on whether the vulnerable code path is reachable in your application.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/GHSA-58r4-6rv3-gfh8
```

**Evidence.**

_tool_output · [OSV.dev GHSA-58r4-6rv3-gfh8](https://osv.dev/vulnerability/GHSA-58r4-6rv3-gfh8) · line 19 · SHA-256 914e8c36a8f6e09539fb22da742bc0121969f70b40d75660b6a5d3ab9fe73a70_

```
{"id": "GHSA-58r4-6rv3-gfh8", "aliases": ["BIT-pillow-2026-112397", "CVE-2026-112397", "PYSEC-2026-4329"], "modified": "2026-10-28T11:10:53.627071818Z", "summary": "Pillow: Out-of-bounds access in _imagingmorph on a zero-width image", "severity": [{"type": "CVSS_V4", "score": "CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:N/VI:N/VA:H/SC:N/SI:N/SA:N"}], "declared_in_manifest": true}
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time. Reachability is judged from names, not a call graph: whether the audited product code imports the package at all (Go import paths, JavaScript import and require, Rust crate names), the affected functions the advisory lists against the identifiers in that code, a Cargo feature it says is off by default against the audited manifests, the platforms it lists against the declared Rust targets. Indirect calls (traits, macros, other dependencies) are not followed.

**Recommendation.** Upgrade to a fixed version (13.0.0).

**Retest procedure.** Re-run the dependency scan after upgrading.

### QSI-2026-72706 — pillow 10.3.0 is affected by GHSA-5x94-69rx-g8h2 (CVE-2026-54060)

- Severity: **Info** · Classification: Known vulnerable component · Confidence: Medium
> **Analyst review (QSI review, 2026-10-29 to 2026-12-25): not applicable to this code.** Read for all advisories of this version at once. The device opens three kinds of picture: its own files from resources/img, the JPEG frame its camera module has just encoded, and the QR image its own qrencode call wrote. Fonts come from its own resources too. No picture or font reaches Pillow from a card, a cable or a network, and the calls the other advisories need (rank filters, ImageMath, ImageMorph, ImageCms, transform, thumbnail, crop or paste far outside the picture, saving TIFF, PDF, TGA or JPEG) are not made. Version 13.0.0 fixes all but one of them, so moving the pin is still good housekeeping (QSI review, 2026-12-25). _automated severity: High._
- Affected asset: `dependency:PyPI/pillow@10.3.0`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.58.1 · 2026-12-25 09:07 UTC
- Priority score: 35.2 / 100
- CVSS v3.1: 7.5 (`CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H`)

OSV.dev reports GHSA-5x94-69rx-g8h2 (CVE-2026-54060) for PyPI package pillow at version 10.3.0: Pillow: `FontFile.compile()`: `Image.new()` called without `_decompression_bomb_check()`. The advisory names no affected functions, so reachability was not determined.

**Potential impact.** Depends on whether the vulnerable code path is reachable in your application.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/GHSA-5x94-69rx-g8h2
```

**Evidence.**

_tool_output · [OSV.dev GHSA-5x94-69rx-g8h2](https://osv.dev/vulnerability/GHSA-5x94-69rx-g8h2) · line 19 · SHA-256 6e89bf91a94da48a22accd3b6248693a0cef023bfe04be1ce5ac203eeb1e99fa_

```
{"id": "GHSA-5x94-69rx-g8h2", "aliases": ["BIT-pillow-2026-54060", "CVE-2026-54060", "PYSEC-2026-2254"], "modified": "2026-09-10T03:51:10.514604451Z", "summary": "Pillow: `FontFile.compile()`: `Image.new()` called without `_decompression_bomb_check()`", "severity": [{"type": "CVSS_V3", "score": "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H"}], "declared_in_manifest": true}
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time. Reachability is judged from names, not a call graph: whether the audited product code imports the package at all (Go import paths, JavaScript import and require, Rust crate names), the affected functions the advisory lists against the identifiers in that code, a Cargo feature it says is off by default against the audited manifests, the platforms it lists against the declared Rust targets. Indirect calls (traits, macros, other dependencies) are not followed.

**Recommendation.** Upgrade to a fixed version (12.3.0).

**Retest procedure.** Re-run the dependency scan after upgrading.

### QSI-2026-72707 — pillow 10.3.0 is affected by GHSA-5xm2-6676-qcp9 (CVE-2026-112399)

- Severity: **Info** · Classification: Known vulnerable component · Confidence: Medium
> **Analyst review (QSI review, 2026-10-29 to 2026-12-25): not applicable to this code.** Read for all advisories of this version at once. The device opens three kinds of picture: its own files from resources/img, the JPEG frame its camera module has just encoded, and the QR image its own qrencode call wrote. Fonts come from its own resources too. No picture or font reaches Pillow from a card, a cable or a network, and the calls the other advisories need (rank filters, ImageMath, ImageMorph, ImageCms, transform, thumbnail, crop or paste far outside the picture, saving TIFF, PDF, TGA or JPEG) are not made. Version 13.0.0 fixes all but one of them, so moving the pin is still good housekeeping (QSI review, 2026-12-25). _automated severity: High._
- Affected asset: `dependency:PyPI/pillow@10.3.0`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.58.1 · 2026-12-25 09:07 UTC
- Priority score: 35.2 / 100
- CVSS v3.1: not applicable

OSV.dev reports GHSA-5xm2-6676-qcp9 (CVE-2026-112399) for PyPI package pillow at version 10.3.0: Pillow: APNG background disposal allocates full canvas before decompression bomb check. The advisory names no affected functions, so reachability was not determined.

**Potential impact.** Depends on whether the vulnerable code path is reachable in your application.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/GHSA-5xm2-6676-qcp9
```

**Evidence.**

_tool_output · [OSV.dev GHSA-5xm2-6676-qcp9](https://osv.dev/vulnerability/GHSA-5xm2-6676-qcp9) · line 19 · SHA-256 6dc89e3256c4ca92cb5b4295dd33975af47d8181c0a01c65342e672afea9fbde_

```
{"id": "GHSA-5xm2-6676-qcp9", "aliases": ["BIT-pillow-2026-112399", "CVE-2026-112399"], "modified": "2026-10-26T08:56:16.789537980Z", "summary": "Pillow: APNG background disposal allocates full canvas before decompression bomb check", "severity": [{"type": "CVSS_V4", "score": "CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:N/VI:N/VA:H/SC:N/SI:N/SA:N"}], "declared_in_manifest": true}
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time. Reachability is judged from names, not a call graph: whether the audited product code imports the package at all (Go import paths, JavaScript import and require, Rust crate names), the affected functions the advisory lists against the identifiers in that code, a Cargo feature it says is off by default against the audited manifests, the platforms it lists against the declared Rust targets. Indirect calls (traits, macros, other dependencies) are not followed.

**Recommendation.** Upgrade to a fixed version (13.0.0).

**Retest procedure.** Re-run the dependency scan after upgrading.

### QSI-2026-72708 — pillow 10.3.0 is affected by GHSA-62p4-gmf7-7g93 (CVE-2026-54058)

- Severity: **Info** · Classification: Known vulnerable component · Confidence: Medium
> **Analyst review (QSI review, 2026-10-29 to 2026-12-25): not applicable to this code.** Read for all advisories of this version at once. The device opens three kinds of picture: its own files from resources/img, the JPEG frame its camera module has just encoded, and the QR image its own qrencode call wrote. Fonts come from its own resources too. No picture or font reaches Pillow from a card, a cable or a network, and the calls the other advisories need (rank filters, ImageMath, ImageMorph, ImageCms, transform, thumbnail, crop or paste far outside the picture, saving TIFF, PDF, TGA or JPEG) are not made. Version 13.0.0 fixes all but one of them, so moving the pin is still good housekeeping (QSI review, 2026-12-25). _automated severity: High._
- Affected asset: `dependency:PyPI/pillow@10.3.0`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.58.1 · 2026-12-25 09:07 UTC
- Priority score: 35.2 / 100
- CVSS v3.1: not applicable

OSV.dev reports GHSA-62p4-gmf7-7g93 (CVE-2026-54058) for PyPI package pillow at version 10.3.0: Pillow: Out-of-bounds read via attacker-controlled row stride on Pillow's mmap path (McIdas AREA files). The advisory names no affected functions, so reachability was not determined.

**Potential impact.** Depends on whether the vulnerable code path is reachable in your application.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/GHSA-62p4-gmf7-7g93
```

**Evidence.**

_tool_output · [OSV.dev GHSA-62p4-gmf7-7g93](https://osv.dev/vulnerability/GHSA-62p4-gmf7-7g93) · line 19 · SHA-256 9af650027a58ef1942a2359d47de49fb3bf9369e4f621119cbaf432746332c86_

```
{"id": "GHSA-62p4-gmf7-7g93", "aliases": ["BIT-pillow-2026-54058", "CVE-2026-54058", "PYSEC-2026-3493"], "modified": "2026-09-10T03:51:10.632149522Z", "summary": "Pillow: Out-of-bounds read via attacker-controlled row stride on Pillow's mmap path (McIdas AREA files)", "severity": [{"type": "CVSS_V4", "score": "CVSS:4.0/AV:N/AC:L/AT:P/PR:N/UI:N/VC:H/VI:N/VA:H/SC:N/SI:N/SA:N"}], "declared_in_manifest": true}
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time. Reachability is judged from names, not a call graph: whether the audited product code imports the package at all (Go import paths, JavaScript import and require, Rust crate names), the affected functions the advisory lists against the identifiers in that code, a Cargo feature it says is off by default against the audited manifests, the platforms it lists against the declared Rust targets. Indirect calls (traits, macros, other dependencies) are not followed.

**Recommendation.** Upgrade to a fixed version (12.3.0).

**Retest procedure.** Re-run the dependency scan after upgrading.

### QSI-2026-72709 — pillow 10.3.0 is affected by GHSA-65qm-jvmh-6pqg (CVE-2026-112400)

- Severity: **Info** · Classification: Known vulnerable component · Confidence: Medium
> **Analyst review (QSI review, 2026-10-29 to 2026-12-25): not applicable to this code.** Read for all advisories of this version at once. The device opens three kinds of picture: its own files from resources/img, the JPEG frame its camera module has just encoded, and the QR image its own qrencode call wrote. Fonts come from its own resources too. No picture or font reaches Pillow from a card, a cable or a network, and the calls the other advisories need (rank filters, ImageMath, ImageMorph, ImageCms, transform, thumbnail, crop or paste far outside the picture, saving TIFF, PDF, TGA or JPEG) are not made. Version 13.0.0 fixes all but one of them, so moving the pin is still good housekeeping (QSI review, 2026-12-25). _automated severity: High._
- Affected asset: `dependency:PyPI/pillow@10.3.0`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.58.1 · 2026-12-25 09:07 UTC
- Priority score: 35.2 / 100
- CVSS v3.1: not applicable

OSV.dev reports GHSA-65qm-jvmh-6pqg (CVE-2026-112400) for PyPI package pillow at version 10.3.0: Pillow: GIF seek keeps rejected size after DecompressionBombError, allowing DoS. The advisory names no affected functions, so reachability was not determined.

**Potential impact.** Depends on whether the vulnerable code path is reachable in your application.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/GHSA-65qm-jvmh-6pqg
```

**Evidence.**

_tool_output · [OSV.dev GHSA-65qm-jvmh-6pqg](https://osv.dev/vulnerability/GHSA-65qm-jvmh-6pqg) · line 19 · SHA-256 72ca9e707cdcb4fd9ff3e607c16b3a11c0a062015790f17a6131925b7b5b7f40_

```
{"id": "GHSA-65qm-jvmh-6pqg", "aliases": ["BIT-pillow-2026-112400", "CVE-2026-112400"], "modified": "2026-10-26T08:55:49.781288748Z", "summary": "Pillow: GIF seek keeps rejected size after DecompressionBombError, allowing DoS", "severity": [{"type": "CVSS_V4", "score": "CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:N/VI:N/VA:H/SC:N/SI:N/SA:N"}], "declared_in_manifest": true}
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time. Reachability is judged from names, not a call graph: whether the audited product code imports the package at all (Go import paths, JavaScript import and require, Rust crate names), the affected functions the advisory lists against the identifiers in that code, a Cargo feature it says is off by default against the audited manifests, the platforms it lists against the declared Rust targets. Indirect calls (traits, macros, other dependencies) are not followed.

**Recommendation.** Upgrade to a fixed version (13.0.0).

**Retest procedure.** Re-run the dependency scan after upgrading.

### QSI-2026-72710 — pillow 10.3.0 is affected by GHSA-6r8x-57c9-28j4 (CVE-2026-59199)

- Severity: **Info** · Classification: Known vulnerable component · Confidence: Medium
> **Analyst review (QSI review, 2026-10-29 to 2026-12-25): not applicable to this code.** Read for all advisories of this version at once. The device opens three kinds of picture: its own files from resources/img, the JPEG frame its camera module has just encoded, and the QR image its own qrencode call wrote. Fonts come from its own resources too. No picture or font reaches Pillow from a card, a cable or a network, and the calls the other advisories need (rank filters, ImageMath, ImageMorph, ImageCms, transform, thumbnail, crop or paste far outside the picture, saving TIFF, PDF, TGA or JPEG) are not made. Version 13.0.0 fixes all but one of them, so moving the pin is still good housekeeping (QSI review, 2026-12-25). _automated severity: High._
- Affected asset: `dependency:PyPI/pillow@10.3.0`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.58.1 · 2026-12-25 09:07 UTC
- Priority score: 35.2 / 100
- CVSS v3.1: 7.5 (`CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H`)

OSV.dev reports GHSA-6r8x-57c9-28j4 (CVE-2026-59199) for PyPI package pillow at version 10.3.0: Pillow: Heap out-of-bounds write `Image.paste()` / `Image.crop()` via signed coordinate overflow. The advisory names no affected functions, so reachability was not determined.

**Potential impact.** Depends on whether the vulnerable code path is reachable in your application.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/GHSA-6r8x-57c9-28j4
```

**Evidence.**

_tool_output · [OSV.dev GHSA-6r8x-57c9-28j4](https://osv.dev/vulnerability/GHSA-6r8x-57c9-28j4) · line 19 · SHA-256 26ace1937211b5a44cbe9d6e9848180a4fe03f1ecf34ff5df8fea3d278789883_

```
{"id": "GHSA-6r8x-57c9-28j4", "aliases": ["BIT-pillow-2026-59199", "CVE-2026-59199", "PYSEC-2026-3451"], "modified": "2026-09-10T03:51:10.822199342Z", "summary": "Pillow: Heap out-of-bounds write `Image.paste()` / `Image.crop()` via signed coordinate overflow", "severity": [{"type": "CVSS_V3", "score": "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H"}], "declared_in_manifest": true}
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time. Reachability is judged from names, not a call graph: whether the audited product code imports the package at all (Go import paths, JavaScript import and require, Rust crate names), the affected functions the advisory lists against the identifiers in that code, a Cargo feature it says is off by default against the audited manifests, the platforms it lists against the declared Rust targets. Indirect calls (traits, macros, other dependencies) are not followed.

**Recommendation.** Upgrade to a fixed version (12.3.0).

**Retest procedure.** Re-run the dependency scan after upgrading.

### QSI-2026-72711 — pillow 10.3.0 is affected by GHSA-7mwm-ghpf-9vrm (CVE-2026-112402)

- Severity: **Info** · Classification: Known vulnerable component · Confidence: Medium
> **Analyst review (QSI review, 2026-10-29 to 2026-12-25): not applicable to this code.** Read for all advisories of this version at once. The device opens three kinds of picture: its own files from resources/img, the JPEG frame its camera module has just encoded, and the QR image its own qrencode call wrote. Fonts come from its own resources too. No picture or font reaches Pillow from a card, a cable or a network, and the calls the other advisories need (rank filters, ImageMath, ImageMorph, ImageCms, transform, thumbnail, crop or paste far outside the picture, saving TIFF, PDF, TGA or JPEG) are not made. Version 13.0.0 fixes all but one of them, so moving the pin is still good housekeeping (QSI review, 2026-12-25). _automated severity: High._
- Affected asset: `dependency:PyPI/pillow@10.3.0`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.58.1 · 2026-12-25 09:07 UTC
- Priority score: 35.2 / 100
- CVSS v3.1: not applicable

OSV.dev reports GHSA-7mwm-ghpf-9vrm (CVE-2026-112402) for PyPI package pillow at version 10.3.0: Pillow: Double free in ImagingScaleAffine on calloc failure via Image.transform. The advisory names no affected functions, so reachability was not determined.

**Potential impact.** Depends on whether the vulnerable code path is reachable in your application.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/GHSA-7mwm-ghpf-9vrm
```

**Evidence.**

_tool_output · [OSV.dev GHSA-7mwm-ghpf-9vrm](https://osv.dev/vulnerability/GHSA-7mwm-ghpf-9vrm) · line 19 · SHA-256 f09d0a6aa4c810c959190bf21e7cfd86c25061565d02c65dbb246b3b9e6376f6_

```
{"id": "GHSA-7mwm-ghpf-9vrm", "aliases": ["BIT-pillow-2026-112402", "CVE-2026-112402", "PYSEC-2026-4331"], "modified": "2026-10-28T11:10:35.587185673Z", "summary": "Pillow: Double free in ImagingScaleAffine on calloc failure via Image.transform", "severity": [{"type": "CVSS_V4", "score": "CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:N/VI:N/VA:H/SC:N/SI:N/SA:N"}], "declared_in_manifest": true}
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time. Reachability is judged from names, not a call graph: whether the audited product code imports the package at all (Go import paths, JavaScript import and require, Rust crate names), the affected functions the advisory lists against the identifiers in that code, a Cargo feature it says is off by default against the audited manifests, the platforms it lists against the declared Rust targets. Indirect calls (traits, macros, other dependencies) are not followed.

**Recommendation.** Upgrade to a fixed version (13.0.0).

**Retest procedure.** Re-run the dependency scan after upgrading.

### QSI-2026-72712 — pillow 10.3.0 is affected by GHSA-8v84-f9pq-wr9x (CVE-2026-54059, PYSEC-2026-2253)

- Severity: **Info** · Classification: Known vulnerable component · Confidence: Medium
> **Analyst review (QSI review, 2026-10-29 to 2026-12-25): not applicable to this code.** Read for all advisories of this version at once. The device opens three kinds of picture: its own files from resources/img, the JPEG frame its camera module has just encoded, and the QR image its own qrencode call wrote. Fonts come from its own resources too. No picture or font reaches Pillow from a card, a cable or a network, and the calls the other advisories need (rank filters, ImageMath, ImageMorph, ImageCms, transform, thumbnail, crop or paste far outside the picture, saving TIFF, PDF, TGA or JPEG) are not made. Version 13.0.0 fixes all but one of them, so moving the pin is still good housekeeping (QSI review, 2026-12-25). _automated severity: High._
- Affected asset: `dependency:PyPI/pillow@10.3.0`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.58.1 · 2026-12-25 09:07 UTC
- Priority score: 35.2 / 100
- CVSS v3.1: 7.5 (`CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H`)

OSV.dev reports GHSA-8v84-f9pq-wr9x (CVE-2026-54059, PYSEC-2026-2253) for PyPI package pillow at version 10.3.0: Pillow `PcfFontFile._load_bitmaps()`: `Image.frombytes()` called without `_decompression_bomb_check()` — bomb protection bypass via PCF font loading. The advisory names no affected functions, so reachability was not determined.

**Potential impact.** Depends on whether the vulnerable code path is reachable in your application.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/GHSA-8v84-f9pq-wr9x
```

**Evidence.**

_tool_output · [OSV.dev GHSA-8v84-f9pq-wr9x](https://osv.dev/vulnerability/GHSA-8v84-f9pq-wr9x) · line 19 · SHA-256 929776217f46417e1a46242801b19a6a2515909a3d709e7b0d373f180cd42216_

```
{"id": "GHSA-8v84-f9pq-wr9x", "aliases": ["BIT-pillow-2026-54059", "CVE-2026-54059", "PYSEC-2026-2253"], "modified": "2026-09-10T03:51:11.229114807Z", "summary": "Pillow `PcfFontFile._load_bitmaps()`: `Image.frombytes()` called without `_decompression_bomb_check()` — bomb protection bypass via PCF font loading", "severity": [{"type": "CVSS_V3", "score": "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H"}], "declared_in_manifest": true}
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time. Reachability is judged from names, not a call graph: whether the audited product code imports the package at all (Go import paths, JavaScript import and require, Rust crate names), the affected functions the advisory lists against the identifiers in that code, a Cargo feature it says is off by default against the audited manifests, the platforms it lists against the declared Rust targets. Indirect calls (traits, macros, other dependencies) are not followed.

**Recommendation.** Upgrade to a fixed version (12.3.0).

**Retest procedure.** Re-run the dependency scan after upgrading.

### QSI-2026-72713 — pillow 10.3.0 is affected by GHSA-9hw9-ch79-4vh6 (CVE-2026-59205)

- Severity: **Info** · Classification: Known vulnerable component · Confidence: Medium
> **Analyst review (QSI review, 2026-10-29 to 2026-12-25): not applicable to this code.** Read for all advisories of this version at once. The device opens three kinds of picture: its own files from resources/img, the JPEG frame its camera module has just encoded, and the QR image its own qrencode call wrote. Fonts come from its own resources too. No picture or font reaches Pillow from a card, a cable or a network, and the calls the other advisories need (rank filters, ImageMath, ImageMorph, ImageCms, transform, thumbnail, crop or paste far outside the picture, saving TIFF, PDF, TGA or JPEG) are not made. Version 13.0.0 fixes all but one of them, so moving the pin is still good housekeeping (QSI review, 2026-12-25). _automated severity: High._
- Affected asset: `dependency:PyPI/pillow@10.3.0`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.58.1 · 2026-12-25 09:07 UTC
- Priority score: 35.2 / 100
- CVSS v3.1: 7.5 (`CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H`)

OSV.dev reports GHSA-9hw9-ch79-4vh6 (CVE-2026-59205) for PyPI package pillow at version 10.3.0: Pillow: Controlled heap out-of-bounds write in Pillow `ImageCmsTransform.apply()` via output mode mismatch. The advisory names no affected functions, so reachability was not determined.

**Potential impact.** Depends on whether the vulnerable code path is reachable in your application.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/GHSA-9hw9-ch79-4vh6
```

**Evidence.**

_tool_output · [OSV.dev GHSA-9hw9-ch79-4vh6](https://osv.dev/vulnerability/GHSA-9hw9-ch79-4vh6) · line 19 · SHA-256 d7b7fb64f3d14695e16e1ac32bf429e1421675bf07479eb39ca281d7dec4e285_

```
{"id": "GHSA-9hw9-ch79-4vh6", "aliases": ["BIT-pillow-2026-59205", "CVE-2026-59205", "PYSEC-2026-3453"], "modified": "2026-09-10T03:51:11.334365483Z", "summary": "Pillow: Controlled heap out-of-bounds write in Pillow `ImageCmsTransform.apply()` via output mode mismatch", "severity": [{"type": "CVSS_V3", "score": "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H"}], "declared_in_manifest": true}
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time. Reachability is judged from names, not a call graph: whether the audited product code imports the package at all (Go import paths, JavaScript import and require, Rust crate names), the affected functions the advisory lists against the identifiers in that code, a Cargo feature it says is off by default against the audited manifests, the platforms it lists against the declared Rust targets. Indirect calls (traits, macros, other dependencies) are not followed.

**Recommendation.** Upgrade to a fixed version (12.3.0).

**Retest procedure.** Re-run the dependency scan after upgrading.

### QSI-2026-72714 — pillow 10.3.0 is affected by GHSA-9v9v-9qvf-h2hj (CVE-2026-96644)

- Severity: **Info** · Classification: Known vulnerable component · Confidence: Medium
> **Analyst review (QSI review, 2026-10-29 to 2026-12-25): not applicable to this code.** Read for all advisories of this version at once. The device opens three kinds of picture: its own files from resources/img, the JPEG frame its camera module has just encoded, and the QR image its own qrencode call wrote. Fonts come from its own resources too. No picture or font reaches Pillow from a card, a cable or a network, and the calls the other advisories need (rank filters, ImageMath, ImageMorph, ImageCms, transform, thumbnail, crop or paste far outside the picture, saving TIFF, PDF, TGA or JPEG) are not made. Version 13.0.0 fixes all but one of them, so moving the pin is still good housekeeping (QSI review, 2026-12-25). _automated severity: High._
- Affected asset: `dependency:PyPI/pillow@10.3.0`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.58.1 · 2026-12-25 09:07 UTC
- Priority score: 35.2 / 100
- CVSS v3.1: not applicable

OSV.dev reports GHSA-9v9v-9qvf-h2hj (CVE-2026-96644) for PyPI package pillow at version 10.3.0: Pillow: Heap over-read in WMF/EMF rendering via 16-bit dimension truncation (Windows builds). The advisory names no affected functions, so reachability was not determined.

**Potential impact.** Depends on whether the vulnerable code path is reachable in your application.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/GHSA-9v9v-9qvf-h2hj
```

**Evidence.**

_tool_output · [OSV.dev GHSA-9v9v-9qvf-h2hj](https://osv.dev/vulnerability/GHSA-9v9v-9qvf-h2hj) · line 19 · SHA-256 382ec8dd5bf6ae69c6c6e42fef7d471515b3d8f5a11bf63ad225ecb1acd3b662_

```
{"id": "GHSA-9v9v-9qvf-h2hj", "aliases": ["BIT-pillow-2026-96644", "CVE-2026-96644", "PYSEC-2026-4343"], "modified": "2026-10-29T10:55:35.129178084Z", "summary": "Pillow: Heap over-read in WMF/EMF rendering via 16-bit dimension truncation (Windows builds)", "severity": [{"type": "CVSS_V4", "score": "CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:P/VC:L/VI:N/VA:H/SC:N/SI:N/SA:N"}], "declared_in_manifest": true}
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time. Reachability is judged from names, not a call graph: whether the audited product code imports the package at all (Go import paths, JavaScript import and require, Rust crate names), the affected functions the advisory lists against the identifiers in that code, a Cargo feature it says is off by default against the audited manifests, the platforms it lists against the declared Rust targets. Indirect calls (traits, macros, other dependencies) are not followed.

**Recommendation.** Upgrade to a fixed version (13.0.0).

**Retest procedure.** Re-run the dependency scan after upgrading.

### QSI-2026-72715 — pillow 10.3.0 is affected by GHSA-c6hw-5grf-ff96 (CVE-2026-112404)

- Severity: **Info** · Classification: Known vulnerable component · Confidence: Medium
> **Analyst review (QSI review, 2026-10-29 to 2026-12-25): not applicable to this code.** Read for all advisories of this version at once. The device opens three kinds of picture: its own files from resources/img, the JPEG frame its camera module has just encoded, and the QR image its own qrencode call wrote. Fonts come from its own resources too. No picture or font reaches Pillow from a card, a cable or a network, and the calls the other advisories need (rank filters, ImageMath, ImageMorph, ImageCms, transform, thumbnail, crop or paste far outside the picture, saving TIFF, PDF, TGA or JPEG) are not made. Version 13.0.0 fixes all but one of them, so moving the pin is still good housekeeping (QSI review, 2026-12-25). _automated severity: High._
- Affected asset: `dependency:PyPI/pillow@10.3.0`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.58.1 · 2026-12-25 09:07 UTC
- Priority score: 35.2 / 100
- CVSS v3.1: not applicable

OSV.dev reports GHSA-c6hw-5grf-ff96 (CVE-2026-112404) for PyPI package pillow at version 10.3.0: Pillow: OOB read in TiffDecode.c tile and RGBA paths leaks heap memory into pixels. The advisory names no affected functions, so reachability was not determined.

**Potential impact.** Depends on whether the vulnerable code path is reachable in your application.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/GHSA-c6hw-5grf-ff96
```

**Evidence.**

_tool_output · [OSV.dev GHSA-c6hw-5grf-ff96](https://osv.dev/vulnerability/GHSA-c6hw-5grf-ff96) · line 19 · SHA-256 d91235c82267ee95dd349f51ac79fd37f11cb93301a4dfae1b855eb6ce8adb53_

```
{"id": "GHSA-c6hw-5grf-ff96", "aliases": ["BIT-pillow-2026-112404", "CVE-2026-112404"], "modified": "2026-10-26T08:55:55.669563065Z", "summary": "Pillow: OOB read in TiffDecode.c tile and RGBA paths leaks heap memory into pixels", "severity": [{"type": "CVSS_V4", "score": "CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:L/VI:N/VA:H/SC:N/SI:N/SA:N"}], "declared_in_manifest": true}
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time. Reachability is judged from names, not a call graph: whether the audited product code imports the package at all (Go import paths, JavaScript import and require, Rust crate names), the affected functions the advisory lists against the identifiers in that code, a Cargo feature it says is off by default against the audited manifests, the platforms it lists against the declared Rust targets. Indirect calls (traits, macros, other dependencies) are not followed.

**Recommendation.** Upgrade to a fixed version (13.0.0).

**Retest procedure.** Re-run the dependency scan after upgrading.

### QSI-2026-72716 — pillow 10.3.0 is affected by GHSA-cfh3-3jmp-rvhc (CVE-2026-25990, PYSEC-2026-2249)

- Severity: **Info** · Classification: Known vulnerable component · Confidence: Medium
> **Analyst review (QSI review, 2026-10-29 to 2026-12-25): not applicable to this code.** Read for all advisories of this version at once. The device opens three kinds of picture: its own files from resources/img, the JPEG frame its camera module has just encoded, and the QR image its own qrencode call wrote. Fonts come from its own resources too. No picture or font reaches Pillow from a card, a cable or a network, and the calls the other advisories need (rank filters, ImageMath, ImageMorph, ImageCms, transform, thumbnail, crop or paste far outside the picture, saving TIFF, PDF, TGA or JPEG) are not made. Version 13.0.0 fixes all but one of them, so moving the pin is still good housekeeping (QSI review, 2026-12-25). _automated severity: High._
- Affected asset: `dependency:PyPI/pillow@10.3.0`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.58.1 · 2026-12-25 09:07 UTC
- Priority score: 35.2 / 100
- CVSS v3.1: not applicable

OSV.dev reports GHSA-cfh3-3jmp-rvhc (CVE-2026-25990, PYSEC-2026-2249) for PyPI package pillow at version 10.3.0: Pillow affected by out-of-bounds write when loading PSD images. The advisory names no affected functions, so reachability was not determined.

**Potential impact.** Depends on whether the vulnerable code path is reachable in your application.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/GHSA-cfh3-3jmp-rvhc
```

**Evidence.**

_tool_output · [OSV.dev GHSA-cfh3-3jmp-rvhc](https://osv.dev/vulnerability/GHSA-cfh3-3jmp-rvhc) · line 19 · SHA-256 d7f4ae2836fed448f44e48de9d1e097742ab4a785896e20055be29c42ff44710_

```
{"id": "GHSA-cfh3-3jmp-rvhc", "aliases": ["BIT-pillow-2026-25990", "CVE-2026-25990", "PYSEC-2026-2249"], "modified": "2026-09-10T03:50:59.393816085Z", "summary": "Pillow affected by out-of-bounds write when loading PSD images", "severity": [{"type": "CVSS_V4", "score": "CVSS:4.0/AV:L/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N"}], "declared_in_manifest": true}
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time. Reachability is judged from names, not a call graph: whether the audited product code imports the package at all (Go import paths, JavaScript import and require, Rust crate names), the affected functions the advisory lists against the identifiers in that code, a Cargo feature it says is off by default against the audited manifests, the platforms it lists against the declared Rust targets. Indirect calls (traits, macros, other dependencies) are not followed.

**Recommendation.** Upgrade to a fixed version (12.1.1).

**Retest procedure.** Re-run the dependency scan after upgrading.

### QSI-2026-72695 — Non-cryptographic generator next to key or seed generation in tools/mnemonic.py

- Severity: **Info** · Classification: Potential cryptographic risk · Confidence: Medium
> **Analyst review (QSI review, 2026-10-29 to 2026-12-25): not applicable to this code.** tools/mnemonic.py is a developer command-line helper for cross-checking a mnemonic made from dice rolls or coin flips; it is not part of the device image (QSI review, 2026-11-23). _automated severity: High._
- Affected asset: `tools/mnemonic.py:keygen`
- Data source: tools/mnemonic.py
- Detection method: Regular-expression matching of language-specific API patterns.
- Analyzer: entropy 1.58.1 · 2026-12-25 09:07 UTC
- Priority score: 30.6 / 100
- CVSS v3.1: not applicable

'random.randint(' at line 84, within a few lines of 'mnemonic_generation' (4 occurrence(s)).

**Potential impact.** Mnemonics, seeds or private keys drawn from such a generator can be enumerated from its small internal state: Milk Sad (CVE-2023-39910, mt19937 behind 'bx seed') and Trust Wallet (CVE-2023-31290) lost funds this way.

**Reproduction steps.**

```
Open line 84 in the supplied file tools/mnemonic.py and inspect the quoted lines (see evidence).
```

**Evidence.**

_file_excerpt · [tools/mnemonic.py](https://github.com/SeedSigner/seedsigner/blob/ada81cde050e46c19cb6e3fa73872b73955a138c/tools/mnemonic.py#L84) · line 84 · SHA-256 81554da16391deb1865464a4df4ebb0a2b7e3b8ad2020319c7c6e0dc836cce93_

```
   82 |     if method == 'dice':
   83 |         if zero_indexed_dice:
   84 |             entropy = ''.join([str(random.randint(0, 5)) for i in range(mnemonic_generation.DICE__NUM_ROLLS__12WORD if mnemonic_length == 12 else mnemonic_generation.DICE__NUM_ROLLS__24WORD)])
   85 |         else:
   86 |             entropy = ''.join([str(random.randint(1, 6)) for i in range(mnemonic_generation.DICE__NUM_ROLLS__12WORD if mnemonic_length == 12 else mnemonic_generation.DICE__NUM_ROLLS__24WORD)])
```

_file_excerpt · [tools/mnemonic.py](https://github.com/SeedSigner/seedsigner/blob/ada81cde050e46c19cb6e3fa73872b73955a138c/tools/mnemonic.py#L86) · line 86 · SHA-256 1a73f1c331308a7e40d04099df3a3eed3986396f4951026ee1a73b191c8a3444_

```
   84 |             entropy = ''.join([str(random.randint(0, 5)) for i in range(mnemonic_generation.DICE__NUM_ROLLS__12WORD if mnemonic_length == 12 else mnemonic_generation.DICE__NUM_ROLLS__24WORD)])
   85 |         else:
   86 |             entropy = ''.join([str(random.randint(1, 6)) for i in range(mnemonic_generation.DICE__NUM_ROLLS__12WORD if mnemonic_length == 12 else mnemonic_generation.DICE__NUM_ROLLS__24WORD)])
   87 | 
   88 |     elif method == 'coins':
```

_file_excerpt · [tools/mnemonic.py](https://github.com/SeedSigner/seedsigner/blob/ada81cde050e46c19cb6e3fa73872b73955a138c/tools/mnemonic.py#L89) · line 89 · SHA-256 c781ae848a2442a4d4da68c06d6cebc1b94de618065507f33f9975fe6d87ac02_

```
   87 | 
   88 |     elif method == 'coins':
   89 |         entropy = ''.join([str(random.randint(0, 1)) for i in range(128 if mnemonic_length == 12 else 256)])
   90 | 
   91 |     elif method == 'final_word':
```

**Limitations of the check.** Heuristic pattern match on source text without data-flow analysis. The usage context (security-relevant or not) must be confirmed manually; treat as preliminary.

**Recommendation.** Use the platform CSPRNG (secrets, os.urandom, crypto.getRandomValues, crypto/rand, SecureRandom, OsRng) or a hardware TRNG for every key, seed and mnemonic.

**Retest procedure.** Re-scan the source and review the call sites listed in the evidence.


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


**Next step:** Inventory where classical public-key cryptography protects long-lived data and keys, and choose the first migration: usually a hybrid TLS key exchange and wrapped keys.

_Levels: 0 none; 1 present, not wired; 2 in use outside the critical paths; 3 hybrid in a critical path; 4 post-quantum by default in the critical paths (root of trust, key wrapping, channel key exchange). Judged from code and manifests._

### What the quantum-vulnerable algorithms do

| Role | Algorithms (files) | ID | First step |
|---|---|---|---|
| **transaction and message signing** | ECDSA (5) | QSI-2026-72693 | Follow each chain's post-quantum roadmap, avoid public-key reuse, and keep signers ready to add post-quantum signature schemes as chains adopt them |
| **role not determined** | ECDSA (1) | QSI-2026-72694 | Classify each usage, record data lifetimes, and plan migration to ML-DSA (FIPS 204) or SLH-DSA (FIPS 205), in a hybrid/composite form where the ecosystem supports it; introduce an abstraction layer for crypto-agility |

_Roles are judged from file paths, function names and the code around each match; review confirms them. Root-of-trust keys and wrapped keys come first: they are hard to replace or can be recorded today._
No readiness questionnaire was completed for this project.

### Quantum algorithms relevant to this inventory

| Quantum algorithm | Effect | Attack model | Inventoried algorithms (rows) | What it means for this audit |
|---|---|---|---|---|
| Shor's algorithm — factoring | breaks | Q1 | RSA (2) | Breaks RSA at every key length: a longer modulus only raises the cost polynomially. Plan migration to ML-KEM (or a hybrid) for key establishment and ML-DSA / SLH-DSA for signatures; start with keys protecting data that must stay confidential for years (harvest now, decrypt later) and with long-lived signatures. |
| Shor's algorithm — elliptic-curve discrete logarithms | breaks | Q1 | ECDSA (6) | Elliptic-curve keys are expected to fall before RSA keys of comparable classical strength. On blockchains, coins whose public key is already on chain (reused addresses, pay-to-public-key and Taproot outputs) are exposed first; plan the move to post-quantum signatures and avoid key reuse in the meantime. |
| Grover's algorithm — key search and preimages | weakens (larger keys restore the margin) | Q1 | PBKDF2 (1), SHA-2 (5) | Not a break. 256-bit keys (AES-256, ChaCha20) keep a comfortable margin; AES-128 meets NIST category 1, while some authorities ask for 256-bit keys in quantum-resistant contexts (see the AES-128 entry). Prefer 256-bit keys for long-lived data; 256-bit hashes need no change for preimage resistance. |
| Brassard–Høyer–Tapp — collision search | weakens (larger keys restore the margin) | Q1 | SHA-2 (5) | 256-bit hashes (SHA-256, SHA3-256) remain adequate for collision resistance; 160-bit hashes are already weak classically (SHA-1 collisions are practical). Use 384/512-bit hashes where NIST categories 4–5 are required. |

_Effects: breaks — replace the algorithm; weakens — larger keys or outputs restore the margin; included in standard parameters — no action at standard parameter sets; only with superposition queries — not applicable to ordinary deployments._


### NSA's CNSA 2.0 and this inventory

**Not CNSA 2.0 yet. Inventory rows: outside the suite — 10; CNSA 1.0, due for replacement — 2.**

| Algorithm (parameter set) | Rows | CNSA 2.0 expects |
|---|---|---|
| **In CNSA 2.0** | | |
| SHA-2 (SHA-512) | 1 | in the suite |
| **CNSA 1.0 only: to be replaced** | | |
| RSA (RSA-3072) | 2 | ML-DSA-87 where it signs (LMS or XMSS for software and firmware), ML-KEM-1024 where it encrypts |
| **Not in CNSA 2.0** | | |
| ECDSA (secp256k1) | 6 | ML-DSA-87 (LMS or XMSS for software and firmware signing) |
| SHA-2 (SHA-256) | 4 | SHA-384 or SHA-512 |

_Not judged: 1 row(s) of kinds the suite lists no algorithm for (modes, password hashing, protocols, formats, proof systems); 0 library row(s), since CNSA 2.0 judges algorithms, not packages; 0 row(s) not resolved to the registry._

**Named in NSA's advisory of 2 December 2026.** The advisory asks to record, in particular, DSA, elliptic curves other than P-384 or P-521 for ECDH or ECDSA, EdDSA, deprecated Diffie-Hellman groups and pairing-based cryptography. Inventory rows of those kinds: 6.

| Algorithm (parameter set) | Rows |
|---|---|
| ECDSA (secp256k1) — ECDH or ECDSA on a curve other than P-384 or P-521 | 6 |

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
- osv_advisories: PyPI/pillow@10.3.0: 55 advisories at OSV.dev, the 20 most severe are listed as findings; see OSV.dev for the rest
- bn254: the map of what rests on the BN254 curve is not part of a public report, whether or not the project uses the curve; it is made for the project itself and given to it on request

## 10. Remediation plan / Priorities for 30, 60 and 90 days

### 30 days

| Priority | ID | Action | Type | Closure criteria |
|---|---|---|---|---|
| P2 | QSI-2026-72696 | Upgrade setuptools to a fixed version (84.1.0). | root-cause fix | Dependency scan no longer reports GHSA-xmj3-9gf7-h52w. |
| P2 | QSI-2026-72697 | Upgrade pillow to a fixed version (13.0.0). | root-cause fix | Dependency scan no longer reports GHSA-332p-7hrc-92wf (CVE-2026-112393). |
| P2 | QSI-2026-72698 | Upgrade pillow to a fixed version (13.0.0). | root-cause fix | Dependency scan no longer reports GHSA-5x8w-8jj5-q52h (CVE-2026-112398). |
| P2 | QSI-2026-72699 | Upgrade pillow to a fixed version (13.0.0). | root-cause fix | Dependency scan no longer reports GHSA-8g5g-8vmr-9782 (CVE-2026-112403). |
| P2 | QSI-2026-72700 | Upgrade pillow to a fixed version (13.0.0). | root-cause fix | Dependency scan no longer reports GHSA-w889-685w-c8fh (CVE-2026-112900). |
| P2 | QSI-2026-72701 | Upgrade pillow to a fixed version (13.0.0). | root-cause fix | Dependency scan no longer reports GHSA-22hg-r758-rrw9 (CVE-2026-112390). |
| P2 | QSI-2026-72702 | Upgrade pillow to a fixed version (13.0.0). | root-cause fix | Dependency scan no longer reports GHSA-27h8-gf7j-v5hc (CVE-2026-112392). |
| P2 | QSI-2026-72703 | Upgrade pillow to a fixed version (13.0.0). | root-cause fix | Dependency scan no longer reports GHSA-3j72-p6qg-6xp7 (CVE-2026-96642). |
| P2 | QSI-2026-72704 | Upgrade pillow to a fixed version (12.3.0). | root-cause fix | Dependency scan no longer reports GHSA-45hq-cxwh-f6vc (CVE-2026-55379). |
| P2 | QSI-2026-72705 | Upgrade pillow to a fixed version (13.0.0). | root-cause fix | Dependency scan no longer reports GHSA-58r4-6rv3-gfh8 (CVE-2026-112397). |
| P2 | QSI-2026-72706 | Upgrade pillow to a fixed version (12.3.0). | root-cause fix | Dependency scan no longer reports GHSA-5x94-69rx-g8h2 (CVE-2026-54060). |
| P2 | QSI-2026-72707 | Upgrade pillow to a fixed version (13.0.0). | root-cause fix | Dependency scan no longer reports GHSA-5xm2-6676-qcp9 (CVE-2026-112399). |
| P2 | QSI-2026-72708 | Upgrade pillow to a fixed version (12.3.0). | root-cause fix | Dependency scan no longer reports GHSA-62p4-gmf7-7g93 (CVE-2026-54058). |
| P2 | QSI-2026-72709 | Upgrade pillow to a fixed version (13.0.0). | root-cause fix | Dependency scan no longer reports GHSA-65qm-jvmh-6pqg (CVE-2026-112400). |
| P2 | QSI-2026-72710 | Upgrade pillow to a fixed version (12.3.0). | root-cause fix | Dependency scan no longer reports GHSA-6r8x-57c9-28j4 (CVE-2026-59199). |
| P2 | QSI-2026-72711 | Upgrade pillow to a fixed version (13.0.0). | root-cause fix | Dependency scan no longer reports GHSA-7mwm-ghpf-9vrm (CVE-2026-112402). |
| P2 | QSI-2026-72712 | Upgrade pillow to a fixed version (12.3.0). | root-cause fix | Dependency scan no longer reports GHSA-8v84-f9pq-wr9x (CVE-2026-54059, PYSEC-2026-2253). |
| P2 | QSI-2026-72713 | Upgrade pillow to a fixed version (12.3.0). | root-cause fix | Dependency scan no longer reports GHSA-9hw9-ch79-4vh6 (CVE-2026-59205). |
| P2 | QSI-2026-72714 | Upgrade pillow to a fixed version (13.0.0). | root-cause fix | Dependency scan no longer reports GHSA-9v9v-9qvf-h2hj (CVE-2026-96644). |
| P2 | QSI-2026-72715 | Upgrade pillow to a fixed version (13.0.0). | root-cause fix | Dependency scan no longer reports GHSA-c6hw-5grf-ff96 (CVE-2026-112404). |
| P2 | QSI-2026-72716 | Upgrade pillow to a fixed version (12.1.1). | root-cause fix | Dependency scan no longer reports GHSA-cfh3-3jmp-rvhc (CVE-2026-25990, PYSEC-2026-2249). |
### 60 days

| Priority | ID | Action | Type | Closure criteria |
|---|---|---|---|---|
### 90 days

| Priority | ID | Action | Type | Closure criteria |
|---|---|---|---|---|
| P3 | QSI-2026-72692 | Add RSA (file:seedsigner_pubkey.gpg) to the cryptographic inventory with an owner and a data-lifetime estimate; design for crypto-agility (algorithm identifiers, configurable providers). | short-term risk reduction | Inventory entry with owner, lifetime and target algorithm exists. |
| P3 | QSI-2026-72693 | Add ECDSA (source code) to the cryptographic inventory with an owner and a data-lifetime estimate; design for crypto-agility (algorithm identifiers, configurable providers). | short-term risk reduction | Inventory entry with owner, lifetime and target algorithm exists. |
| P3 | QSI-2026-72694 | Add ECDSA (source code) to the cryptographic inventory with an owner and a data-lifetime estimate; design for crypto-agility (algorithm identifiers, configurable providers). | short-term risk reduction | Inventory entry with owner, lifetime and target algorithm exists. |
| P4 | QSI-2026-72692 | Plan the move from RSA to ML-DSA (FIPS 204) where it signs or ML-KEM (FIPS 203) where it encrypts, in a hybrid form where the ecosystem supports it; the date depends on support in your libraries and protocols and at your counterparties. | root-cause fix | A re-audit finds RSA here only together with a post-quantum algorithm, or not at all. |
| P4 | QSI-2026-72693 | Plan the move from ECDSA to ML-DSA (FIPS 204) or SLH-DSA (FIPS 205), in a hybrid/composite form where the ecosystem supports it; the date depends on support in your libraries and protocols and at your counterparties. | root-cause fix | A re-audit finds ECDSA here only together with a post-quantum algorithm, or not at all. |
| P4 | QSI-2026-72694 | Plan the move from ECDSA to ML-DSA (FIPS 204) or SLH-DSA (FIPS 205), in a hybrid/composite form where the ecosystem supports it; the date depends on support in your libraries and protocols and at your counterparties. | root-cause fix | A re-audit finds ECDSA here only together with a post-quantum algorithm, or not at all. |
| P4 | QSI-2026-72695 | Use the platform CSPRNG (secrets, os.urandom, crypto.getRandomValues, crypto/rand, SecureRandom, OsRng) or a hardware TRNG for every key, seed and mnemonic. | root-cause fix | Re-scan the source and review the call sites listed in the evidence. |

## 11. Tools used

- blockchain 1.0.1
- bn254 1.0.2
- certificates 1.5.0
- chain_map 1.2.5
- configs 1.3.0
- crediting 1.5.2
- dependencies 1.8.1
- ebics 1.1.0
- hndl 1.1.1
- inventory_document 1.3.0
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
- qsi-engine 1.58.1
- OSV.dev API v1

## 12. Sources and normative documents

1. A. Becker et al. — Commercial National Security Algorithm (CNSA) Suite 2.0 Profile for SSH (draft-becker-cnsa2-ssh-profile-08) — IETF Internet-Draft by NSA's Center for Cybersecurity Standards. <https://datatracker.ietf.org/doc/draft-becker-cnsa2-ssh-profile/> (Informational draft, revision 08 of 2026-12-03; read 2026-12-04. Key exchange mlkem1024-sha384 (exchange hash SHA-384 or SHA-512), host and user keys ssh-mldsa-87, AEAD_AES_256_GCM or aes256-gcm@openssh.com, and no other algorithm negotiated; no trust on first use; no host-based, keyboard-interactive or 'none' authentication.)
2. A. Becker, M. Jenkins — Commercial National Security Algorithm (CNSA) Suite 2.0 Profile for TLS 1.3 (draft-becker-cnsa2-tls-profile-06) — IETF Internet-Draft by NSA's Center for Cybersecurity Standards. <https://datatracker.ietf.org/doc/draft-becker-cnsa2-tls-profile/> (Informational draft, revision 06 of 2026-10-30, not an IETF standard; read 2026-12-04. TLS 1.3 or DTLS 1.3 only; TLS_AES_256_GCM_SHA384 first; ML-KEM-1024 (0x0202) the only key exchange a CNSA-compliant server accepts; ML-DSA-87 (0x0906) the only signature, HashML-DSA not permitted; HKDF with SHA-384; no early data; external PSKs only alongside certificates. A connection at TLS 1.2 or lower cannot be CNSA 2.0 compliant.)
3. A. Chailloux, M. Naya-Plasencia, A. Schrottenloher — An Efficient Quantum Collision Search Algorithm and Implications on Symmetric Cryptography (ASIACRYPT 2017; IACR ePrint 2017/847) — IACR ePrint. <https://eprint.iacr.org/2017/847> (peer-reviewed article: Õ(2^{2n/5}) time, O(n) qubits, Õ(2^{n/5}) classical memory)
4. C. Chevignard, P.-A. Fouque, A. Schrottenloher — Reducing the Number of Qubits in Quantum Discrete Logarithms on Elliptic Curves (IACR ePrint 2026/280) — IACR ePrint. <https://eprint.iacr.org/2026/280> (revision of a EUROCRYPT 2026 paper: 3.12n + o(n) qubits; for n = 256, 1193 qubits and 22 runs of 2^38.98 Toffoli gates)
5. C. Gidney — How to factor 2048 bit RSA integers with less than a million noisy qubits (arXiv:2505.15917) — arXiv. <https://arxiv.org/abs/2505.15917> (preprint (2025-05-21): < 1 million noisy qubits, < 1 week, 0.1% gate error, 1 µs surface-code cycle)
6. C. Gidney, M. Ekerå — How to factor 2048 bit RSA integers in 8 hours using 20 million noisy qubits (Quantum 5, 433) — Quantum. <https://doi.org/10.22331/q-2021-04-15-433> (peer-reviewed article (2021): 10^-3 gate error, 1 µs cycle, 10 µs reaction time)
7. C. Zalka — Grover's quantum searching algorithm is optimal (Phys. Rev. A 60, 2746, 1999; arXiv:quant-ph/9711070) — APS. <https://doi.org/10.1103/PhysRevA.60.2746> (peer-reviewed article: optimal for any success probability; parallel search gains no more than splitting the space)
8. CNSS Policy 15: Use of Public Standards for Secure Information Sharing (March 2025) — Committee on National Security Systems. <https://www.cnss.gov/CNSS/issuances/Policies.cfm> (national policy that makes CNSA binding on National Security Systems, released 2025-03-04 (date from nsa.gov's Post-Quantum Cybersecurity Resources page). As NSA's FAQ v2.2 and its advisory of 2026-12-02 restate it: CNSA 2.0 in new NSS acquisitions from 2027-01-01 unless otherwise noted, equipment that cannot support CNSA 2.0 phased out by 2030-12-31, CNSA 2.0 mandated by 2031-12-31; earlier waivers revoked. The policy text itself was not read by QSI.)
9. CVE-2023-31290 — Trust Wallet Core: 32 bits of mnemonic entropy (mt19937 seeded with one 32-bit value) — NIST NVD. <https://nvd.nist.gov/vuln/detail/CVE-2023-31290> (published 2023-04-27; Trust Wallet Core before 3.1.1 (browser extension 0.0.172-0.0.182), exploited in the wild in December 2022 and March 2023: only about four billion possible mnemonics)
10. CVE-2023-39910 — Libbitcoin Explorer 'bx seed' entropy (Milk Sad): mt19937 limits it to 32 bits — NIST NVD. <https://nvd.nist.gov/vuln/detail/CVE-2023-39910> (published 2023-08-09; Libbitcoin Explorer 3.0.0-3.6.0, exploited in the wild in 2023)
11. CWE-338 — Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG) — MITRE. <https://cwe.mitre.org/data/definitions/338.html> (weakness catalogue entry: the consequence is predictable values where unpredictability was assumed, which is what makes a token or key guessable)
12. Common Vulnerability Scoring System v3.1: Specification Document — FIRST. <https://www.first.org/cvss/v3.1/specification-document> (final)
13. D. J. Bernstein — Cost analysis of hash collisions: Will quantum computers make SHARCS obsolete? (2009) — cr.yp.to. <https://cr.yp.to/hash/collisioncost-20090823.pdf> (paper dated 2009-08-23)
14. D. Litinski — How to compute a 256-bit elliptic curve private key with only 50 million Toffoli gates (arXiv:2306.08585) — arXiv. <https://arxiv.org/abs/2306.08585> (preprint (2023-06-14): 6000 modules × 1152 physical qubits, one key per 10 minutes under its architecture assumptions)
15. F. Valsorda — What to Make of the NSA Advisory — words.filippo.io. <https://words.filippo.io/nsa-advisory/> (expert reading of 2026-12-02 (re-affirmed 2026-12-04) that quotes the advisory: 256-bit elliptic curves (P-256, Curve25519/X25519/Ed25519) are likely broken or much weaker than thought; RSA and P-384 an interim; ML-KEM and ML-DSA fine. An interpretation: NSA has not named the affected algorithms)
16. FIPS 203 — Module-Lattice-Based Key-Encapsulation Mechanism Standard (ML-KEM) — NIST. <https://csrc.nist.gov/pubs/fips/203/final> (final (August 2024))
17. FIPS 204 — Module-Lattice-Based Digital Signature Standard (ML-DSA) — NIST. <https://csrc.nist.gov/pubs/fips/204/final> (final (August 2024))
18. FIPS 205 — Stateless Hash-Based Digital Signature Standard (SLH-DSA) — NIST. <https://csrc.nist.gov/pubs/fips/205/final> (final (August 2024))
19. G. Brassard, P. Høyer, A. Tapp — Quantum Algorithm for the Collision Problem (LATIN '98; arXiv:quant-ph/9705002) — Springer / arXiv. <https://arxiv.org/abs/quant-ph/9705002> (peer-reviewed article: collisions of r-to-one functions in O((N/r)^{1/3}) expected evaluations)
20. J. Proos, C. Zalka — Shor's discrete logarithm quantum algorithm for elliptic curves (Quantum Inf. Comput. 3(4), 2003; arXiv:quant-ph/0301141) — Quantum Information & Computation. <https://doi.org/10.26421/QIC3.4-3> (peer-reviewed article)
21. L. K. Grover — A fast quantum mechanical algorithm for database search (STOC 1996) — ACM. <https://doi.org/10.1145/237814.237866> (peer-reviewed article)
22. M. Amy et al. — Estimating the cost of generic quantum pre-image attacks on SHA-2 and SHA-3 (SAC 2016; arXiv:1603.09383) — Springer / arXiv. <https://arxiv.org/abs/1603.09383> (peer-reviewed article: SHA-256 about 2^153.8 surface-code cycles on 2^12.6 logical qubits; SHA3-256 about 2^146.5 cycles on 2^20)
23. M. Cain et al. — Shor's algorithm is possible with as few as 10,000 reconfigurable atomic qubits (arXiv:2603.28627) — arXiv. <https://arxiv.org/abs/2603.28627> (preprint (2026-03-30): P-256 in a few days with 26,000 physical neutral-atom qubits; RSA-2048 one to two orders of magnitude longer)
24. M. Jenkins, A. Becker — CNSA Suite 2.0 Profile for Certificates and Certificate Revocation Lists (draft-jenkins-cnsa2-pkix-profile-08) — IETF Internet-Draft by NSA's Center for Cybersecurity Standards. <https://datatracker.ietf.org/doc/draft-jenkins-cnsa2-pkix-profile/> (Informational draft, revision 08 of 2026-12-02; read 2026-12-04. NSA selected ML-DSA-87 and ML-KEM-1024 from NIST's post-quantum standards; with SHA-384 (preferred) or SHA-512, AES-256 and LMS/XMSS they make up CNSA 2.0. Certificates are signed with ML-DSA-87; HashML-DSA is not permitted.)
25. M. Mosca — Cybersecurity in an Era with Quantum Computers: Will We Be Ready? (IEEE Security & Privacy, 2018) — IEEE. <https://doi.org/10.1109/MSP.2018.3761723> (peer-reviewed article; source of the x + y > z migration inequality)
26. M. Roetteler, M. Naehrig, K. Svore, K. Lauter — Quantum resource estimates for computing elliptic curve discrete logarithms (ASIACRYPT 2017) — IACR / arXiv. <https://arxiv.org/abs/1706.06752> (peer-reviewed article: at most 9n + 2⌈log2 n⌉ + 10 qubits and 448 n^3 log2 n + 4090 n^3 Toffoli gates)
27. NIAP Policy Letter #33 — CNSA transition for Common Criteria evaluations — National Information Assurance Partnership (NIAP). <https://www.niap-ccevs.org/Policy/policy-ltr-33.pdf> (as summarised by atsec on 2026-09-04 (QSI could not fetch the letter): from 2027-01-01 NIAP accepts into evaluation only products at least CNSA 1.0 compliant (non-compliant ones not posted after 2027-07-01); from 2028-01-01 only products CNSA 2.0 compliant for every cryptographic function (non-compliant ones not posted after 2029-01-01))
28. NIST IR 8547 — Transition to Post-Quantum Cryptography Standards — NIST. <https://csrc.nist.gov/pubs/ir/8547/final> (final (2026-10-27; the initial public draft of November 2024 is obsoleted). Tables 2 and 4: ECDSA, EdDSA and RSA signatures, finite-field and elliptic-curve DH and MQV, and RSA key establishment are deprecated after 2030 and disallowed after 2035 at every key size — the draft deprecated only the 112-bit level. A composite (hybrid) key establishment stays FIPS 140-validatable while one input comes from an approved scheme. Repeats the federal deadlines of OMB M-26-15: post-quantum key establishment by 2030-12-31 and signatures by 2031-12-31 for high value assets and high impact systems)
29. NIST — Post-Quantum Cryptography Standardization: Evaluation Criteria, Security (Call for Proposals, Section 4.A.5) — NIST. <https://csrc.nist.gov/Projects/Post-Quantum-Cryptography/Post-Quantum-Cryptography-Standardization/Evaluation-Criteria/Security-(Evaluation-Criteria)> (security categories: AES-128 key search 2^170/MAXDEPTH quantum gates, AES-192 2^233/MAXDEPTH, AES-256 2^298/MAXDEPTH; MAXDEPTH 2^40–2^96)
30. NSA — Announcing the Commercial National Security Algorithm Suite 2.0 (U/OO/194427-22, PP-22-1338, Ver. 1.0) — NSA. <https://media.defense.gov/2025/May/30/2003728741/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS.PDF> (cybersecurity advisory for U.S. National Security Systems; the file at this 2025 address carries the September 2022 Ver. 1.0 text (PP-22-1338). Read in full on 2026-12-07 from a copy the owner saved (automated download is refused). Table IV: AES-256, CRYSTALS-Kyber and -Dilithium at Level V (now ML-KEM-1024 and ML-DSA-87), SHA-384 or SHA-512, and LMS and XMSS for signing firmware and software ('All parameters approved for all classification levels', LMS 'SHA256/192 recommended'; 'all NIST SP 800-208 algorithms are approved for this use case', with SP 800-208's state management and signing in hardware; the FAQ v2.2 of October 2026 narrows this: 'The multi-tree algorithms HSS and XMSSMT are not allowed'). Table V, CNSA 1.0: AES-256, ECDH and ECDSA over P-384, SHA-384, DH and RSA with a 3072-bit minimum modulus. Per-category transition dates (signing 2025/2030; browsers, servers and cloud 2025/2033; networking 2026/2030; operating systems 2027/2033; niche equipment 2030/2033; custom and legacy replaced by 2033; complete by 2035), which CNSS Policy 15 of 2025 overtakes: CNSA 2.0 mandated by 31 December 2031 (FAQ v2.2). Footnote 1: hybrid solutions 'may be allowed or required due to protocol standards, product availability, or interoperability requirements', but CNSA 2.0 algorithms become mandatory to select. 'Using any cryptographic algorithms the National Manager did not approve is generally not allowed, and requires a waiver.')
31. NSA — Immediate Actions to Push Toward Post-Quantum (Cybersecurity Advisory PP-26-4956) — NSA. <https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF> (cybersecurity advisory of 2026-12-02 for National Security Systems, the Department of War and the Defense Industrial Base, cleared for broad release. Six actions: inventory; TLS 1.3 with post-quantum settings ('If needing a hybrid key exchange, configure according to IETF RFC 10024'); CAs and roots for the new algorithms ('RSA 3K or P-384 as the base size for roots', 2K only for legacy support); re-issued certificates, PKI and code signing; vendor updates; isolation and traffic monitoring, with CNSA 1.0 as the interim where CNSA 2.0 cannot run yet. The inventory is to flag 'algorithms not approved in CNSA 2.0 or CNSA 1.0 (e.g., DSA, elliptic curves other than P-384 or P-521 for ECDH or ECDSA, EdDSA, deprecated Diffie-Hellman groups, pairing-based cryptography)', and weaker curves and 'deprecated DH options (e.g., IKE groups 22-24)' are to be removed from preferences. Names no affected algorithm. Its appendix repeats CNSS Policy 15's tables: CNSA 2.0 (ML-DSA-87 'in any use case, including signing firmware and software'; LMS and XMSS; SHA3-384 or SHA3-512 'for internal hardware functionality only') and CNSA 1.0 (ECDH and ECDSA over P-384 only). Read in full on 2026-12-07 from a copy the owner saved (automated download is refused).)
32. NSA — NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems — NSA. <https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/> (press release of 2026-12-02, read 2026-12-07: 'Frontier SI companies have engaged with the U.S. government to responsibly disclose recent discoveries that impact the security of some cryptographic systems currently in use'; firmware signatures and hardware roots of trust first; CNSA 2.0 in acquisitions; inventory, assess risk, triage and implement)
33. NSA — The Commercial National Security Algorithm Suite 2.0 and Quantum Computing FAQ (Ver. 2.2, U/OO/6072712-26, PP-26-3194) — NSA. <https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0__FAQ_v2.2.PDF> (October 2026 (PDF dated 2026-10-13), the version NSA's advisory of 2026-12-02 cites; read in full on 2026-12-07 from a copy the owner saved (automated download is refused). Only single-tree LMS and XMSS ('The multi-tree algorithms HSS and XMSSMT are not allowed'), LMS SHA-256/192 preferred, signers CMVP-validated, verifiers CAVP; SLH-DSA 'not approved for any use in NSS'; validated ML-DSA for all signing uses, HashML-DSA not allowed, external mu fine; SHA3-384/512 only for integrity checks inside hardware, SHA-3 and SHAKE not general-purpose; no FN-DSA, no Ascon; hybrids not required, and NSS PKI without composite certificates. CNSS Policy 15's dates: new acquisitions CNSA 2.0 from 1 January 2027, no new product with a non-quantum-resistant burned-in root of trust from 2027, NIAP archiving from late 2027, equipment that cannot support CNSA 2.0 phased out by 31 December 2030, CNSA 2.0 mandated by 31 December 2031. Cryptocurrencies are 'typically not considered NSS' and 'may choose whether to follow NSA public guidance'.)
34. OSV advisory GHSA-22hg-r758-rrw9 — OSV.dev. <https://osv.dev/vulnerability/GHSA-22hg-r758-rrw9> (modified 2026-10-26T08:56:03.565713059Z)
35. OSV advisory GHSA-27h8-gf7j-v5hc — OSV.dev. <https://osv.dev/vulnerability/GHSA-27h8-gf7j-v5hc> (modified 2026-10-27T11:10:35.409737764Z)
36. OSV advisory GHSA-332p-7hrc-92wf — OSV.dev. <https://osv.dev/vulnerability/GHSA-332p-7hrc-92wf> (modified 2026-10-26T08:56:07.886625845Z)
37. OSV advisory GHSA-3j72-p6qg-6xp7 — OSV.dev. <https://osv.dev/vulnerability/GHSA-3j72-p6qg-6xp7> (modified 2026-10-29T10:55:45.826300321Z)
38. OSV advisory GHSA-45hq-cxwh-f6vc — OSV.dev. <https://osv.dev/vulnerability/GHSA-45hq-cxwh-f6vc> (modified 2026-09-10T03:50:51.372929814Z)
39. OSV advisory GHSA-58r4-6rv3-gfh8 — OSV.dev. <https://osv.dev/vulnerability/GHSA-58r4-6rv3-gfh8> (modified 2026-10-28T11:10:53.627071818Z)
40. OSV advisory GHSA-5x8w-8jj5-q52h — OSV.dev. <https://osv.dev/vulnerability/GHSA-5x8w-8jj5-q52h> (modified 2026-10-28T11:10:48.833199086Z)
41. OSV advisory GHSA-5x94-69rx-g8h2 — OSV.dev. <https://osv.dev/vulnerability/GHSA-5x94-69rx-g8h2> (modified 2026-09-10T03:51:10.514604451Z)
42. OSV advisory GHSA-5xm2-6676-qcp9 — OSV.dev. <https://osv.dev/vulnerability/GHSA-5xm2-6676-qcp9> (modified 2026-10-26T08:56:16.789537980Z)
43. OSV advisory GHSA-62p4-gmf7-7g93 — OSV.dev. <https://osv.dev/vulnerability/GHSA-62p4-gmf7-7g93> (modified 2026-09-10T03:51:10.632149522Z)
44. OSV advisory GHSA-65qm-jvmh-6pqg — OSV.dev. <https://osv.dev/vulnerability/GHSA-65qm-jvmh-6pqg> (modified 2026-10-26T08:55:49.781288748Z)
45. OSV advisory GHSA-6r8x-57c9-28j4 — OSV.dev. <https://osv.dev/vulnerability/GHSA-6r8x-57c9-28j4> (modified 2026-09-10T03:51:10.822199342Z)
46. OSV advisory GHSA-7mwm-ghpf-9vrm — OSV.dev. <https://osv.dev/vulnerability/GHSA-7mwm-ghpf-9vrm> (modified 2026-10-28T11:10:35.587185673Z)
47. OSV advisory GHSA-8g5g-8vmr-9782 — OSV.dev. <https://osv.dev/vulnerability/GHSA-8g5g-8vmr-9782> (modified 2026-10-28T11:10:51.788355157Z)
48. OSV advisory GHSA-8v84-f9pq-wr9x — OSV.dev. <https://osv.dev/vulnerability/GHSA-8v84-f9pq-wr9x> (modified 2026-09-10T03:51:11.229114807Z)
49. OSV advisory GHSA-9hw9-ch79-4vh6 — OSV.dev. <https://osv.dev/vulnerability/GHSA-9hw9-ch79-4vh6> (modified 2026-09-10T03:51:11.334365483Z)
50. OSV advisory GHSA-9v9v-9qvf-h2hj — OSV.dev. <https://osv.dev/vulnerability/GHSA-9v9v-9qvf-h2hj> (modified 2026-10-29T10:55:35.129178084Z)
51. OSV advisory GHSA-c6hw-5grf-ff96 — OSV.dev. <https://osv.dev/vulnerability/GHSA-c6hw-5grf-ff96> (modified 2026-10-26T08:55:55.669563065Z)
52. OSV advisory GHSA-cfh3-3jmp-rvhc — OSV.dev. <https://osv.dev/vulnerability/GHSA-cfh3-3jmp-rvhc> (modified 2026-09-10T03:50:59.393816085Z)
53. OSV advisory GHSA-w889-685w-c8fh — OSV.dev. <https://osv.dev/vulnerability/GHSA-w889-685w-c8fh> (modified 2026-10-26T08:55:37.091976147Z)
54. OSV advisory GHSA-xmj3-9gf7-h52w — OSV.dev. <https://osv.dev/vulnerability/GHSA-xmj3-9gf7-h52w> (modified 2026-10-23T22:00:03.739009766Z)
55. P. W. Shor — Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer (SIAM J. Comput., 1997) — SIAM. <https://doi.org/10.1137/S0097539795293172> (peer-reviewed article)
56. R. Babbush et al. — Securing Elliptic Curve Cryptocurrencies against Quantum Vulnerabilities: Resource Estimates and Mitigations (arXiv:2603.28846) — arXiv. <https://arxiv.org/abs/2603.28846> (preprint (2026-03-30, v2 2026-04-15): 256-bit ECDLP with < 1200 logical qubits and < 90 M Toffoli gates (or < 1450 and < 70 M); < 500,000 physical qubits at 10^-3 error, minutes)
57. S. Jaques, M. Naehrig, M. Roetteler, F. Virdia — Implementing Grover oracles for quantum key search on AES and LowMC (EUROCRYPT 2020; arXiv:1910.01700) — Springer / arXiv. <https://arxiv.org/abs/1910.01700> (peer-reviewed article: lower cost estimates for the AES key searches that define the NIST categories)

## Appendices: Cryptographic inventory

By origin: keys and certificates 2 (2 Shor-breakable) · own code 12 (6 Shor-breakable).

| Algorithm | Parameter | Library | Location | Quantum status | Classical status |
|---|---|---|---|---|---|
| PBKDF2 |  |  | src/seedsigner/models/seed.py:186 | reduced margin (Grover), approved | acceptable |
| SHA-2 | SHA-512 |  | src/seedsigner/models/seed.py:181 | reduced margin (Grover), approved | acceptable |
| SHA-2 | SHA-256 |  | src/seedsigner/gui/screens/tools_screens.py:112 | Grover: acceptable to NIST, below ECCG/ANSSI guidance | acceptable |
| SHA-2 | SHA-256 |  | src/seedsigner/helpers/mnemonic_generation.py:74 | Grover: acceptable to NIST, below ECCG/ANSSI guidance | acceptable |
| SHA-2 | SHA-256 |  | src/seedsigner/helpers/ur2/xoshiro256.py:66 | Grover: acceptable to NIST, below ECCG/ANSSI guidance | acceptable |
| SHA-2 | SHA-256 |  | src/seedsigner/views/tools_views.py:183 | Grover: acceptable to NIST, below ECCG/ANSSI guidance | acceptable |
| ECDSA | secp256k1 |  | src/seedsigner/helpers/embit_utils.py:10 | vulnerable (Shor) | acceptable |
| ECDSA | secp256k1 |  | src/seedsigner/models/encode_qr.py:161 | vulnerable (Shor) | acceptable |
| ECDSA | secp256k1 |  | src/seedsigner/models/psbt_parser.py:314 | vulnerable (Shor) | acceptable |
| ECDSA | secp256k1 |  | src/seedsigner/models/seed.py:149 | vulnerable (Shor) | acceptable |
| ECDSA | secp256k1 |  | src/seedsigner/views/psbt_views.py:974 | vulnerable (Shor) | acceptable |
| ECDSA | secp256k1 |  | src/seedsigner/views/seed_views.py:930 | vulnerable (Shor) | acceptable |
| RSA | 3072-bit |  | seedsigner_pubkey.gpg (line 1) | vulnerable (Shor) | acceptable |
| RSA | 3072-bit |  | seedsigner_pubkey.gpg (line 1) | vulnerable (Shor) | acceptable |

## Appendices: Input files

| File | Size | SHA-256 | Redactions |
|---|---|---|---|
| l10n/requirements-l10n.txt | 1099 | `9ffcfaafedd10eee5b8020d7a9c6117e00eebaa354aa2248a0b1f7974f809cc3` | 0 |
| pyproject.toml | 2006 | `806812aaa643b69646850af44736db858192095ae1da0dd6432fa9a52a2a9331` | 0 |
| requirements-raspi.txt | 98 | `97a87553c8c5e02b39450fd57707fef2d68d1564c89402d3d25be468eb3c8481` | 0 |
| requirements.txt | 7698 | `f43fdf89d5cfe76e4f1d01d27df6c5030d6aa1767217d9d8c855e4a5fe34b45a` | 0 |
| seedsigner_pubkey.gpg | 2456 | `cb7d694d3c7f3c655d9d2e7a30a45b60fd6d8fb30e37afc53440eb156df9e57a` | 0 |
| setup.py | 181 | `d79d8ecf1aa4f4e496d725ea43fa2082d91016d760ad1581aae0ca8e5be61c4b` | 0 |
| src/main.py | 1540 | `0fec0abc13bf4f8d754e78ee16649b51028a85c3286f2abcb860fcc0b723bf27` | 0 |
| src/seedsigner/__init__.py | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | 0 |
| src/seedsigner/controller.py | 18529 | `2b536116eb906cb6b30ef1ee0aeb85ff3b6e5dd4cb49f30ce9cf55ede4cbb97d` | 0 |
| src/seedsigner/gui/__init__.py | 30 | `dbcabb7d019bd42ebf2861fff87f66cbd004a652b0f5ea912505bc3b4dbe3258` | 0 |
| src/seedsigner/gui/components.py | 79525 | `9bf81d18f771279eaf856a536a59a54d9b445fb7fe777ce1a0dbf412e844af93` | 0 |
| src/seedsigner/gui/keyboard.py | 25548 | `dbfa96f48aec0b0d6cf7d83f4b493aca81fa4f67fee4d7c11e310c622e393334` | 0 |
| src/seedsigner/gui/renderer.py | 4501 | `308c77a3e190df410245c7c2762e2ee7464fa73933d6da4e8acc2a936460af67` | 0 |
| src/seedsigner/gui/screens/__init__.py | 21 | `a5496c911fdee0f9907e2d37723907443f11db5d81eb9559a8a527aba51a4b9f` | 0 |
| src/seedsigner/gui/screens/psbt_screens.py | 33501 | `d8fae1241725686353d884bf816325bcff936d64ad831700234ecc943354063b` | 0 |
| src/seedsigner/gui/screens/scan_screens.py | 13062 | `938d846d7c518a035ab0b757fd87ee2c75cbe64b00ed5959e42592f35d460696` | 0 |
| src/seedsigner/gui/screens/screen.py | 55000 | `0212127e2533cdc72d421fb0ebc58f8f3278f1d3a4960ba9941abb01051f8eff` | 0 |
| src/seedsigner/gui/screens/seed_screens.py | 70769 | `c0b9eca6e4c76947997ba1352d3971ac259391f4746b19d74ba24d89bf85b17a` | 0 |
| src/seedsigner/gui/screens/settings_screens.py | 19504 | `e379674269d2edcce5f794a41b05896f4b692db39d5e19e3ea774415232c9a49` | 0 |
| src/seedsigner/gui/screens/tools_screens.py | 31245 | `4e407f8bfd50fe12fcd6e32037b44895abea4c2d196df6bdcaf228839bd03da4` | 0 |
| src/seedsigner/gui/toast.py | 13196 | `ec4cb0206b3d3d9903be66dfedee0bf920ade3bb71fb1f8496de8988bab7b245` | 0 |
| src/seedsigner/hardware/__init__.py | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | 0 |
| src/seedsigner/hardware/buttons.py | 7931 | `4471efdfa2dfd502ab17f1a0e016bacb1031060293f9fb27c00d988748f625f7` | 0 |
| src/seedsigner/hardware/camera.py | 3241 | `4d1d61508ab5f83ebe23a20e2f9ea01fbd9269f3026865720d515497f717533b` | 0 |
| src/seedsigner/hardware/displays/ST7789.py | 4997 | `4d43e4974a43bb8aa12f7e0697ade09894a582085dfe67eec6b9582930479a7e` | 0 |
| src/seedsigner/hardware/displays/__init__.py | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | 0 |
| src/seedsigner/hardware/displays/display_driver.py | 3068 | `99b99244032d27ce88865a1e4e5d3765e933a9b46a97e8f4ac63e4b05ca6a2d8` | 0 |
| src/seedsigner/hardware/displays/ili9341.py | 12574 | `c73eb77327bb882ecc78e7e5af355af969ce09d22435d981168cdab017fad998` | 0 |
| src/seedsigner/hardware/displays/st7789_mpy.py | 32972 | `71347193cdc17edb2aa54485f38befaa827dcadc02687d826d32f1597a3ce89f` | 0 |
| src/seedsigner/hardware/microsd.py | 2389 | `6b7dfe146c69b151eb4fe3dad3bd4e518875f04e30d51ec544d4d6432d317ac1` | 0 |
| src/seedsigner/hardware/pivideostream.py | 1819 | `0eb5e7d8333ed7d590d79eecdadf395d1c71d77772febea413dd1f924909e51c` | 0 |
| src/seedsigner/helpers/__init__.py | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | 0 |
| src/seedsigner/helpers/embit_utils.py | 7727 | `c087d1932303317654685fd24b3753429964a5b4f63c5d927f1663bc9b18c3d1` | 0 |
| src/seedsigner/helpers/l10n.py | 162 | `611cbe564315817964999f3437eecc6a988e2b968a8169066b146e0d1f784686` | 0 |
| src/seedsigner/helpers/mnemonic_generation.py | 4630 | `1da00ac502a88ae77733681fd19f0fb61df03ebdee759b9ac78798fe9399c8fc` | 0 |
| src/seedsigner/helpers/qr.py | 4808 | `ed12c8c01002e52af9946e2c0b579c4fd692dee81612dabbc77e73fb1f0bdca8` | 0 |
| src/seedsigner/helpers/ur2/__init__.py | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | 0 |
| src/seedsigner/helpers/ur2/bytewords.py | 4929 | `b652f89758fb84d2beafaeb01e77a8af5f3e7a201d5b3fa1473e01ef8418bfc1` | 0 |
| src/seedsigner/helpers/ur2/cbor_lite.py | 11208 | `313c06f8d23542fcd7eaa0c25ccb57d568571ba7afd6e630c5d9d418c2265913` | 0 |
| src/seedsigner/helpers/ur2/constants.py | 179 | `d7a4ccd6c624c69aec6983667399c6566dddb60134349e43443ac05b67956495` | 0 |
| src/seedsigner/helpers/ur2/crc32.py | 1037 | `888541118b69e5a3f587e1556f0787f6b644ff263811c6913843eb18b68513da` | 0 |
| src/seedsigner/helpers/ur2/fountain_decoder.py | 12114 | `4285d087cb3dcfb740c9c92329c4ba805cc3044f1a874fb0daa33405ef4fec3f` | 0 |
| src/seedsigner/helpers/ur2/fountain_encoder.py | 5244 | `155812c2f58fc22888b6b2ec601d40fe405f6a4cbc0be58794c8052bf411b25a` | 0 |
| src/seedsigner/helpers/ur2/fountain_utils.py | 1597 | `cbbc87708a1ad1f4e5494f04a4c29ca585946fa55fb0a4dd92711d7d40c20d42` | 0 |
| src/seedsigner/helpers/ur2/random_sampler.py | 1568 | `dcb23762815edd2a0b0fe48fba02fac5b3aba3d67c1f27bafe6823b1dda04b59` | 0 |
| src/seedsigner/helpers/ur2/ur.py | 494 | `b51393572a556ff4426412783b1902d1afc6241f26870ecf649eefb719880929` | 0 |
| src/seedsigner/helpers/ur2/ur_decoder.py | 5203 | `61fc0d5319f6915aab118bcd13e6aa25e0e021c5b4dcc6af2222ff30a14e9c6a` | 0 |
| src/seedsigner/helpers/ur2/ur_encoder.py | 2430 | `2a05145e5961347404ccf7230727eee85efa2822f0b39890ae42e6fe47202c1b` | 0 |
| src/seedsigner/helpers/ur2/utils.py | 1619 | `565724921749e1ed0e92b6beb38d4f00df2ec373b105928bed1f8c30da297c6d` | 0 |
| src/seedsigner/helpers/ur2/xoshiro256.py | 4397 | `d4d700a789502a4ba21f4a3a24a3c8381f13a3c7fb896b0e19dffc6948aef1d4` | 0 |
| src/seedsigner/helpers/version.py | 37956 | `70759ff9f528343912572b8ff4e1597cf08f4371029346e93b5875322ed3b7b7` | 0 |
| src/seedsigner/models/__init__.py | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | 0 |
| src/seedsigner/models/decode_qr.py | 39285 | `ca35d03c9ede201893a01e5faceb96d58449e1600a28e564ae29d6a2b0248912` | 0 |
| src/seedsigner/models/encode_qr.py | 13142 | `cba66b93b19ed0831e27bec44c49e6e488cf1634f2b82e5c5f3e9cffe9695957` | 0 |
| src/seedsigner/models/psbt_parser.py | 82783 | `3f8cbba4d378aa4f82ac9a1d4c05b5b7017f9b720eb92c38d530f4aab3dafbe3` | 0 |
| src/seedsigner/models/qr_type.py | 930 | `56b4789b1bc55e2b129d0a1fe873f7b2ff2d7ddafe62f8fce6c0e4d3814b5230` | 0 |
| src/seedsigner/models/seed.py | 7768 | `4f612eeae59dd972bd9187818c6648a70efe7e258f4d5c81662f9175060a7658` | 0 |
| src/seedsigner/models/seed_storage.py | 2957 | `2c2ad94d462898ca0d83b7dc935750db96d60c173aa0422dffc41ca9b2cde686` | 0 |
| src/seedsigner/models/settings.py | 13398 | `864853cc67cd59d60c220bceb922c502fe06db3993de3de76acee11604e23c13` | 0 |
| src/seedsigner/models/settings_definition.py | 35542 | `ffdefda767a713a8c7a54dffd712739daa235b01efdffa2068fbaba86b241cce` | 0 |
| src/seedsigner/models/singleton.py | 1059 | `caaa41a60af389c8b5322d510536d310664fa4ef53e8957c9fab7f021c4e71ac` | 0 |
| src/seedsigner/models/threads.py | 1079 | `678a61d601a2c8a0d5ff3b1c110f781b07b17a2f152e20a6fcf55e95f6a531ee` | 0 |
| src/seedsigner/views/__init__.py | 50 | `07d90e6e3c9bc4127568b08e5bdf2725ac093964a987c50d52efe3e4dca8d505` | 0 |
| src/seedsigner/views/psbt_views.py | 41251 | `47fff120f41e2710226560d722b70d51a8bee0ece389b9b3567092988b413750` | 0 |
| src/seedsigner/views/scan_views.py | 9526 | `f49166b5417dbc649da3b2b7871308aae608f573312e105945de36568d3628d3` | 0 |
| src/seedsigner/views/screensaver.py | 9727 | `e3eb0f54536dcd7d02296c5e5c6aa34ffcae152e24e994cc67d1e4b626a9d3cc` | 0 |
| src/seedsigner/views/seed_views.py | 90475 | `4c977bac0dbf3e893b0e58b7fabdf0ab89b141f32717e038de659a097e470d4c` | 0 |
| src/seedsigner/views/settings_views.py | 15828 | `eaaa53d1250f6ba624cbddb0a696306f08187653a598f783002e51a5c3c09797` | 0 |
| src/seedsigner/views/tools_views.py | 34242 | `c9dde008d0e3565a27bb572529d6a9a23607fc9cfa1560e6d4b12ab68e11f537` | 0 |
| src/seedsigner/views/view.py | 16231 | `b92cb1e521001a270d678ef7d32126c7736fecd629f781251a860a4d349d957d` | 0 |
| tools/mnemonic.py | 6971 | `92d3059fc0eb86241d4d8839d6c64116423291526d093bb4f1b37fdd95c13f60` | 0 |
| tools/seed_phrase_to_qr.py | 1580 | `de71bf293c28d5c4e637c545a07685160c2aa92c9f64213d7a5259d9e91de66b` | 0 |
| tools/write_versionfile.py | 1602 | `2bb499c921b6f8cf04f40f835ca3a6cd92ea445c50deb893e90d38262e19f53a` | 0 |
| src/seedsigner/resources/seedsigner-translations/.github/diff_report/diff_screenshots.py | 6279 | `7a1ecba23853b008f72921dfb453b14959e35ed7d8f0ebfa906a4eb0908319f2` | 0 |
| src/seedsigner/resources/seedsigner-translations/tools/extract_characters_from_babel_mo.py | 2700 | `df7055b2f0c8460ee5fd9f1e995cb7a8346e43af628d90a2b08b46d7766cd7ff` | 0 |
| src/seedsigner/resources/seedsigner-translations/tools/requirements.txt | 6 | `68359c38ed3bf77f71bad8d21c219fbe8c094d44374b35d2974e202f8b24472b` | 0 |
