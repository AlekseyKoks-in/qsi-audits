# Security & Post-Quantum Readiness Audit Report

**Project:** rs-soroban-env @ 0c99950e9612 · Stellar Development Foundation — public repository (passive review)
| | |
|---|---|
| Organization | QSI |
| Report date | 2026-12-24 20:08 UTC |
| Report version | 1 |
| Audit run | 6cd90e43-adfa-4ab2-bb5d-bd1b63ebbc0a (Document audit) |
| Analyzer engine | qsi-engine 1.57.0 |
| Risk profile | Crypto exchange, custodian or wallet |
| Content SHA-256 | `d7d69dbe73529668f4b2ae8d3070a4c90178812040bf72af225406a70b34bf63` |
| Signature key (Ed25519 SHA-256 fingerprint, then the ML-DSA-65 one where it co-signs; the signature is the separate file report.sig.json) | `5b3cf9c9bd0fa54447e2b5dfa7a6bab569bd0c666fa46949599e5c348d17083e · ML-DSA-65 dbd4e297b3213d1d7577a565e76de14cc5ad0e409f1dc68291c67266fc95066a · SLH-DSA-SHA2-256s 6d1e94f1a2f2c7ceed060a843da4796a70d77a620ca38ecb63595b344dbfdbe5` |
> This report presents automated and documented analysis results for the stated scope. It is not a legal opinion, a certification or an attestation of compliance with any standard.

## 1. Executive summary

- Critical: **0**
- High: **0**
- Medium: **7**
- Low: **16**
- Info: **4**

- Confirmed technical vulnerability: 0
- Known vulnerable component: 19
- Confirmed configuration error: 0
- Potential cryptographic risk: 0
- Long-term post-quantum risk: 5
- Improvement recommendation: 3
- Insufficient data: 0

Mosca's inequality (x + y > z): x = 10, y = 5, z = 8 → migration would finish too late under this scenario. _z is a planning assumption chosen per risk profile, not a prediction. A cryptographically relevant quantum computer is not publicly known to exist today._

**Post-quantum maturity: Level 2 of 4 — post-quantum in use outside the critical paths.** Next step: Extend post-quantum protection to the critical roles that stay classical, starting with what can be recorded today (wrapped keys, channel key exchange).

## 2. Scope and boundaries

Mode: Document audit

Repository: <https://github.com/stellar/rs-soroban-env> @ `0c99950e96128beba3319aa96b116646ce974e69` — evidence links open the lines at this commit.

129 files, 1634865 bytes in total, 0 redaction(s); the per-file SHA-256 list is in appendix C.

## 3. Methodology

| Area | Status | Count | Examples |
|---|---|---|---|
| dependencies | checked | 10 | Cargo.lock: 273 dependencies parsed (273 pinned); Cargo.toml: 8 dependencies parsed (8 pinned); soroban-builtin-sdk-macros/Cargo.toml: 4 dependencies parsed (0 pinned) |
| source_code | checked | 116 | soroban-builtin-sdk-macros/src/derive_fn.rs: 66 lines scanned with 34 rule patterns and 547 registry patterns; soroban-builtin-sdk-macros/src/derive_type.rs: 207 lines scanned with 34 rule patterns and 547 registry patterns; soroban-builtin-sdk-macros/src/lib.rs: 60 lines scanned with 34 rule patterns and 547 registry patterns |
| entropy | checked | 1 | random-number generation: 116 code files read with 0 macro definitions from the tree and 1 build file(s); 0 ineffective guard(s), 0 weak random-bytes provider(s), 0 weak key-generation site(s) |
| key_storage | checked | 1 | key settings with a fallback in the code: 0; decryption fallbacks: 0; derived nonces: 0; key columns: 0 (no KMS, HSM or vault service found); author warnings: 0 |
| osv_advisories | checked | 1 | 278 pinned packages queried at OSV.dev; 12 affected |
| bn254 | not checked | 1 | the map of what rests on the BN254 curve is not part of a public report, whether or not the project uses the curve; it is made for the project itself and given to it on request |

_Long lists are grouped here; the full per-file list is in the JSON report, signed with the same key._

## 4. Assets examined and not examined

- bn254 — not checked: the map of what rests on the BN254 curve is not part of a public report, whether or not the project uses the curve; it is made for the project itself and given to it on request

## 5. Architecture overview

Static review of the source tree rs-soroban-env at 0c99950e96128beba3319aa96b116646ce974e69. 129 files analysed; of 1132 files, 352 are test, fuzzing, benchmark or example code and were left out, 651 are not read by any analyzer, 0 exceed the per-file limit and 0 did not fit the total limit. Files no analyzer reads include: .gitignore, RELEASING.md, .github/pull_request_template.md, .github/workflows/publish.yml, soroban-env-host/observations/test__basic__i32_as_seen_by_host.json. 33 files in build-output or dependency-cache directories (.git, .hg, .venv, __pycache__, build, dist, node_modules, target, vendor, venv) were not read. No requests were sent to the owner's systems.

## 6. Overall security posture

- Indicative posture index: **76** / 100 — _Derived from findings in scope (confirmed and potential issues weighted by severity). Indicative only; not comparable across differently scoped audits._
- Quantum-vulnerable share of inventory: 28.2%

## 7. Detailed findings

### QSI-2026-71796 — Quantum-vulnerable Ed25519: transaction and message signing (1 file(s))

- Severity: **Medium** · Classification: Long-term post-quantum risk · Confidence: Medium · _preliminary — requires further verification_
- Affected asset: `source-code:Ed25519:transaction_signing`
- Data source: soroban-env-host/src/builtin_contracts/stellar_asset_contract/metadata.rs
- Detection method: Regular-expression matching of crypto API patterns; the role comes from words in paths, enclosing function names and the lines around the matches.
- Analyzer: source_code 1.57.0 · 2026-12-24 20:08 UTC
- Priority score: 35.6 / 100
- CVSS v3.1: not applicable

1 reference(s) to Ed25519 across 1 file(s), e.g. soroban-env-host/src/builtin_contracts/stellar_asset_contract/metadata.rs:158. Role, judged from paths, function names and nearby code: transaction and message signing. A CRQC derives the private key from a public key that is already known (on chain after the first spend, in reused addresses): funds and approvals controlled by these keys need a migration path.

**Potential impact.** Long-term risk depends on what the algorithm protects: signatures (authenticity until migration) or key exchange/encryption (retroactive decryption of recorded data).

**Reproduction steps.**

```
Open soroban-env-host/src/builtin_contracts/stellar_asset_contract/metadata.rs:158 and inspect the quoted lines; the evidence lists further files.
```

**Evidence.**

_file_excerpt · [soroban-env-host/src/builtin_contracts/stellar_asset_contract/metadata.rs](https://github.com/stellar/rs-soroban-env/blob/0c99950e96128beba3319aa96b116646ce974e69/soroban-env-host/src/builtin_contracts/stellar_asset_contract/metadata.rs#L158) · line 158 · SHA-256 3d7fb8af17a8920210188c6a4caffc601f7bc324ca0d4bb4d80a92121e56c790_

```
  157 |     s.push(':');
  158 |     s.push_str(&ed25519::PublicKey(issuer.to_array()?).to_string());
  159 |     let name = String::try_from_val(e, &e.string_new_from_slice(s.as_bytes())?)?;
```

**Limitations of the check.** This is a forward-looking risk that depends on the arrival of a cryptographically relevant quantum computer (CRQC). No such computer is publicly known to exist today; the timeline is uncertain. It is not a present-day exploitable vulnerability. Heuristic pattern match on source text without data-flow analysis. The usage context (security-relevant or not) must be confirmed manually; treat as preliminary.

**Recommendation.** Follow each chain's post-quantum roadmap, avoid public-key reuse, and keep signers ready to add post-quantum signature schemes as chains adopt them.

**Retest procedure.** Re-run the inventory after refactoring.

### QSI-2026-71797 — Quantum-vulnerable BN254 (alt_bn128): role not determined (1 file(s))

- Severity: **Medium** · Classification: Long-term post-quantum risk · Confidence: Medium · _preliminary — requires further verification_
- Affected asset: `source-code:BN254 (alt_bn128):general`
- Data source: soroban-env-host/src/crypto/bn254.rs
- Detection method: Regular-expression matching of crypto API patterns; the role comes from words in paths, enclosing function names and the lines around the matches.
- Analyzer: source_code 1.57.0 · 2026-12-24 20:08 UTC
- Priority score: 34.2 / 100
- CVSS v3.1: not applicable

5 reference(s) to BN254 (alt_bn128) across 1 file(s), e.g. soroban-env-host/src/crypto/bn254.rs:4. Role, judged from paths, function names and nearby code: role not determined. The code does not show what the keys protect; review decides the priority.

**Potential impact.** Long-term risk depends on what the algorithm protects: signatures (authenticity until migration) or key exchange/encryption (retroactive decryption of recorded data).

**Reproduction steps.**

```
Open soroban-env-host/src/crypto/bn254.rs:4 and inspect the quoted lines; the evidence lists further files.
```

**Evidence.**

_file_excerpt · [soroban-env-host/src/crypto/bn254.rs](https://github.com/stellar/rs-soroban-env/blob/0c99950e96128beba3319aa96b116646ce974e69/soroban-env-host/src/crypto/bn254.rs#L4) · line 4 · SHA-256 f7bf8b218395ce977ab90e65b7e49029f29344afa5b619dacdde20dd077539fd_

```
    3 | 
    4 | use ark_bn254::{Bn254, Fq as Fp, Fq12, Fq2 as Fp2, Fr, G1Affine, G1Projective, G2Affine};
    5 | use ark_ec::AffineRepr;
```

_file_excerpt · [soroban-env-host/src/crypto/bn254.rs](https://github.com/stellar/rs-soroban-env/blob/0c99950e96128beba3319aa96b116646ce974e69/soroban-env-host/src/crypto/bn254.rs#L526) · line 526 · SHA-256 a4274c7c0a1836e3effc17a944587fc4523bc97379c56241b9941d97db383452_

```
  525 |         vp2: &Vec<G2Affine>,
  526 |     ) -> Result<PairingOutput<Bn254>, HostError> {
  527 |         self.charge_budget(ContractCostType::Bn254Pairing, Some(vp1.len() as u64))?;
```

_file_excerpt · [soroban-env-host/src/crypto/bn254.rs](https://github.com/stellar/rs-soroban-env/blob/0c99950e96128beba3319aa96b116646ce974e69/soroban-env-host/src/crypto/bn254.rs#L560) · line 560 · SHA-256 05f2a34a6c508f13012111c63e0e6e88430ec4b4a066bf4716afa2a06874d00d_

```
  559 |         // every panic condition has been excluded.
  560 |         let mlo = Bn254::multi_miller_loop(vp1, vp2);
  561 |         // final_exponentiation returning None means the `mlo.0.is_zero()`
```

**Limitations of the check.** This is a forward-looking risk that depends on the arrival of a cryptographically relevant quantum computer (CRQC). No such computer is publicly known to exist today; the timeline is uncertain. It is not a present-day exploitable vulnerability. Heuristic pattern match on source text without data-flow analysis. The usage context (security-relevant or not) must be confirmed manually; treat as preliminary.

**Recommendation.** Classify each usage, record data lifetimes, and plan migration to the post-quantum signature scheme that the network or protocol adopts; introduce an abstraction layer for crypto-agility.

**Retest procedure.** Re-run the inventory after refactoring.

### QSI-2026-71798 — Quantum-vulnerable ECDSA: role not determined (1 file(s))

- Severity: **Medium** · Classification: Long-term post-quantum risk · Confidence: Medium · _preliminary — requires further verification_
- Affected asset: `source-code:ECDSA:general`
- Data source: soroban-env-host/src/crypto/mod.rs
- Detection method: Regular-expression matching of crypto API patterns; the role comes from words in paths, enclosing function names and the lines around the matches.
- Analyzer: source_code 1.57.0 · 2026-12-24 20:08 UTC
- Priority score: 34.2 / 100
- CVSS v3.1: not applicable

15 reference(s) to ECDSA across 1 file(s), e.g. soroban-env-host/src/crypto/mod.rs:102. Role, judged from paths, function names and nearby code: role not determined. The code does not show what the keys protect; review decides the priority.

**Potential impact.** Long-term risk depends on what the algorithm protects: signatures (authenticity until migration) or key exchange/encryption (retroactive decryption of recorded data).

**Reproduction steps.**

```
Open soroban-env-host/src/crypto/mod.rs:102 and inspect the quoted lines; the evidence lists further files.
```

**Evidence.**

_file_excerpt · [soroban-env-host/src/crypto/mod.rs](https://github.com/stellar/rs-soroban-env/blob/0c99950e96128beba3319aa96b116646ce974e69/soroban-env-host/src/crypto/mod.rs#L102) · line 102 · SHA-256 d93603853957e179e153b1c85f5515848dab1bb4afe578505093e1387081e68a_

```
  101 |         &self,
  102 |         verifying_key: &p256::ecdsa::VerifyingKey,
  103 |         msg_hash: &Hash,
```

_file_excerpt · [soroban-env-host/src/crypto/mod.rs](https://github.com/stellar/rs-soroban-env/blob/0c99950e96128beba3319aa96b116646ce974e69/soroban-env-host/src/crypto/mod.rs#L114) · line 114 · SHA-256 24c43897781920baa5c997781ba7250fbf2159ab9566832351490ca542ebf8a2_

```
  113 |                     ScErrorCode::InvalidInput,
  114 |                     "failed secp256r1 verification",
  115 |                     &[],
```

_file_excerpt · [soroban-env-host/src/crypto/mod.rs](https://github.com/stellar/rs-soroban-env/blob/0c99950e96128beba3319aa96b116646ce974e69/soroban-env-host/src/crypto/mod.rs#L123) · line 123 · SHA-256 fadb54cf6ddd44355e4ad2b67f56ed06be857d0c58fb0c9a5ae4526afc548654_

```
  122 |         bytes: &[u8],
  123 |     ) -> Result<p256::ecdsa::VerifyingKey, HostError> {
  124 |         use sec1::point::Tag;
```

**Limitations of the check.** This is a forward-looking risk that depends on the arrival of a cryptographically relevant quantum computer (CRQC). No such computer is publicly known to exist today; the timeline is uncertain. It is not a present-day exploitable vulnerability. Heuristic pattern match on source text without data-flow analysis. The usage context (security-relevant or not) must be confirmed manually; treat as preliminary.

**Recommendation.** Classify each usage, record data lifetimes, and plan migration to ML-DSA (FIPS 204) or SLH-DSA (FIPS 205), in a hybrid/composite form where the ecosystem supports it; introduce an abstraction layer for crypto-agility.

**Retest procedure.** Re-run the inventory after refactoring.

### QSI-2026-71799 — Quantum-vulnerable Ed25519: role not determined (4 file(s))

- Severity: **Medium** · Classification: Long-term post-quantum risk · Confidence: Medium · _preliminary — requires further verification_
- Affected asset: `source-code:Ed25519:general`
- Data source: soroban-env-host/src/crypto/mod.rs
- Detection method: Regular-expression matching of crypto API patterns; the role comes from words in paths, enclosing function names and the lines around the matches.
- Analyzer: source_code 1.57.0 · 2026-12-24 20:08 UTC
- Priority score: 34.2 / 100
- CVSS v3.1: not applicable

13 reference(s) to Ed25519 across 4 file(s), e.g. soroban-env-host/src/crypto/mod.rs:39. Role, judged from paths, function names and nearby code: role not determined. The code does not show what the keys protect; review decides the priority.

**Potential impact.** Long-term risk depends on what the algorithm protects: signatures (authenticity until migration) or key exchange/encryption (retroactive decryption of recorded data).

**Reproduction steps.**

```
Open soroban-env-host/src/crypto/mod.rs:39 and inspect the quoted lines; the evidence lists further files.
```

**Evidence.**

_file_excerpt · [soroban-env-host/src/crypto/mod.rs](https://github.com/stellar/rs-soroban-env/blob/0c99950e96128beba3319aa96b116646ce974e69/soroban-env-host/src/crypto/mod.rs#L39) · line 39 · SHA-256 cc46d772ead6ea569a6eb081e8122217b5cd15b0e9ff554689bac4a153c37c26_

```
   38 |     // Ed25519 functions
   39 |     pub(crate) fn ed25519_signature_from_bytesobj_input(
   40 |         &self,
```

_file_excerpt · [soroban-env-host/src/crypto/mod.rs](https://github.com/stellar/rs-soroban-env/blob/0c99950e96128beba3319aa96b116646ce974e69/soroban-env-host/src/crypto/mod.rs#L43) · line 43 · SHA-256 4bd187849dd9995abe44a09658e6908138d52b8fc02de9fcf43760229a4333e4_

```
   42 |         sig: BytesObject,
   43 |     ) -> Result<ed25519_dalek::Signature, HostError> {
   44 |         self.fixed_length_bytes_from_bytesobj_input::<ed25519_dalek::Signature, {ed25519_dalek::SIGNATURE_LENGTH}>(name, sig)
```

_file_excerpt · [soroban-env-host/src/crypto/mod.rs](https://github.com/stellar/rs-soroban-env/blob/0c99950e96128beba3319aa96b116646ce974e69/soroban-env-host/src/crypto/mod.rs#L44) · line 44 · SHA-256 9d58b2c021c122e57885affb53f02fd2a5fc0cd59817ba5c4b70a7badd009372_

```
   43 |     ) -> Result<ed25519_dalek::Signature, HostError> {
   44 |         self.fixed_length_bytes_from_bytesobj_input::<ed25519_dalek::Signature, {ed25519_dalek::SIGNATURE_LENGTH}>(name, sig)
   45 |     }
```

_file_excerpt · [soroban-env-host/src/events/mod.rs](https://github.com/stellar/rs-soroban-env/blob/0c99950e96128beba3319aa96b116646ce974e69/soroban-env-host/src/events/mod.rs#L30) · line 30 · SHA-256 3482bc89aebfeb8ad0d9b9651d72695d317c56f48b7ac7efad2d530f58e7f910_

```
   29 |             PublicKeyTypeEd25519(e) => {
   30 |                 let strkey = stellar_strkey::ed25519::PublicKey(e.0);
   31 |                 write!(f, "{}", strkey)
```

_file_excerpt · [soroban-env-host/src/events/mod.rs](https://github.com/stellar/rs-soroban-env/blob/0c99950e96128beba3319aa96b116646ce974e69/soroban-env-host/src/events/mod.rs#L39) · line 39 · SHA-256 c3edc532abb6311da6865b33fa1eb79bf1e925453f4a593b9b435899694e10de_

```
   38 |         ScAddress::MuxedAccount(muxed_account) => {
   39 |             let strkey = stellar_strkey::ed25519::MuxedAccount {
   40 |                 ed25519: muxed_account.ed25519.0,
```

_file_excerpt · [soroban-env-host/src/host.rs](https://github.com/stellar/rs-soroban-env/blob/0c99950e96128beba3319aa96b116646ce974e69/soroban-env-host/src/host.rs#L3043) · line 3043 · SHA-256 8d10698fb1763e521cb3db1cc24af6f56d0301dbf4d68d205765657d4006e4a4_

```
 3042 |         let verifying_key = self.ed25519_pub_key_from_bytesobj_input(k)?;
 3043 |         let sig = self.ed25519_signature_from_bytesobj_input("sig", s)?;
 3044 |         let res = self.visit_obj(x, |payload: &ScBytes| {
```

_file_excerpt · [soroban-env-host/src/host/conversion.rs](https://github.com/stellar/rs-soroban-env/blob/0c99950e96128beba3319aa96b116646ce974e69/soroban-env-host/src/host/conversion.rs#L680) · line 680 · SHA-256 2c4cc8ee37bd943281f3c0e7f08d0953600e1f757722c7282e37c50d02e43d24_

```
  679 |                 let AccountId(PublicKey::PublicKeyTypeEd25519(Uint256(ed25519))) = acc_id;
  680 |                 stellar_strkey::Strkey::PublicKeyEd25519(stellar_strkey::ed25519::PublicKey(
  681 |                     ed25519.metered_clone(self)?,
```

_file_excerpt · [soroban-env-host/src/host/conversion.rs](https://github.com/stellar/rs-soroban-env/blob/0c99950e96128beba3319aa96b116646ce974e69/soroban-env-host/src/host/conversion.rs#L713) · line 713 · SHA-256 207706835ae3e9bb0b094280703f852ad700d85812b104e41f101a34b197d0bd_

```
  712 |                 let strkey = stellar_strkey::Strkey::MuxedAccountEd25519(
  713 |                     stellar_strkey::ed25519::MuxedAccount {
  714 |                         id: muxed_account.id,
```

**Limitations of the check.** This is a forward-looking risk that depends on the arrival of a cryptographically relevant quantum computer (CRQC). No such computer is publicly known to exist today; the timeline is uncertain. It is not a present-day exploitable vulnerability. Heuristic pattern match on source text without data-flow analysis. The usage context (security-relevant or not) must be confirmed manually; treat as preliminary.

**Recommendation.** Classify each usage, record data lifetimes, and plan migration to ML-DSA (FIPS 204) or SLH-DSA (FIPS 205), in a hybrid/composite form where the ecosystem supports it; introduce an abstraction layer for crypto-agility.

**Retest procedure.** Re-run the inventory after refactoring.

### QSI-2026-71800 — Quantum-vulnerable BLS12-381: role not determined (2 file(s))

- Severity: **Medium** · Classification: Long-term post-quantum risk · Confidence: Medium · _preliminary — requires further verification_
- Affected asset: `source-code:BLS12-381:general`
- Data source: soroban-env-host/src/crypto/mod.rs
- Detection method: Regular-expression matching of crypto API patterns; the role comes from words in paths, enclosing function names and the lines around the matches.
- Analyzer: source_code 1.57.0 · 2026-12-24 20:08 UTC
- Priority score: 34.2 / 100
- CVSS v3.1: not applicable

4 reference(s) to BLS12-381 across 2 file(s), e.g. soroban-env-host/src/crypto/mod.rs:23. Role, judged from paths, function names and nearby code: role not determined. The code does not show what the keys protect; review decides the priority.

**Potential impact.** Long-term risk depends on what the algorithm protects: signatures (authenticity until migration) or key exchange/encryption (retroactive decryption of recorded data).

**Reproduction steps.**

```
Open soroban-env-host/src/crypto/mod.rs:23 and inspect the quoted lines; the evidence lists further files.
```

**Evidence.**

_file_excerpt · [soroban-env-host/src/crypto/mod.rs](https://github.com/stellar/rs-soroban-env/blob/0c99950e96128beba3319aa96b116646ce974e69/soroban-env-host/src/crypto/mod.rs#L23) · line 23 · SHA-256 7990a12f3e16bfef9c4846c4ef99db1fac6a5217e5e22db8ff01a957ee395551_

```
   22 | use generic_array::ArrayLength;
   23 | pub(crate) mod bls12_381;
   24 | pub(crate) mod bn254;
```

_file_excerpt · [soroban-env-host/src/host.rs](https://github.com/stellar/rs-soroban-env/blob/0c99950e96128beba3319aa96b116646ce974e69/soroban-env-host/src/host.rs#L3415) · line 3415 · SHA-256 18ef08fa0a3b37cc3441d8d4bb1466aa33065b16ac19f8229edbede023ef8f32_

```
 3414 | 
 3415 |         if self.symbol_matches("BLS12_381".as_bytes(), field)? {
 3416 |             self.poseidon_permutation_impl::<BlsScalar>(
```

_file_excerpt · [soroban-env-host/src/host.rs](https://github.com/stellar/rs-soroban-env/blob/0c99950e96128beba3319aa96b116646ce974e69/soroban-env-host/src/host.rs#L3439) · line 3439 · SHA-256 89a8366163fe76c93b72608f1660664a4d76ad4083e851695fff38613604ab80_

```
 3438 |                 ScErrorCode::InvalidInput,
 3439 |                 "poseidon_permutation: invalid field symbol, must be 'BLS12_381' or 'BN254'",
 3440 |                 &[field.to_val()],
```

_file_excerpt · [soroban-env-host/src/host.rs](https://github.com/stellar/rs-soroban-env/blob/0c99950e96128beba3319aa96b116646ce974e69/soroban-env-host/src/host.rs#L3465) · line 3465 · SHA-256 6cc20e9377d6f35423e985acb0fa303ed0a23c3d796e183e770af6cf197addd5_

```
 3464 | 
 3465 |         if self.symbol_matches("BLS12_381".as_bytes(), field)? {
 3466 |             self.poseidon2_permutation_impl::<BlsScalar>(
```

**Limitations of the check.** This is a forward-looking risk that depends on the arrival of a cryptographically relevant quantum computer (CRQC). No such computer is publicly known to exist today; the timeline is uncertain. It is not a present-day exploitable vulnerability. Heuristic pattern match on source text without data-flow analysis. The usage context (security-relevant or not) must be confirmed manually; treat as preliminary.

**Recommendation.** Classify each usage, record data lifetimes, and plan migration to the post-quantum signature scheme that the network or protocol adopts; introduce an abstraction layer for crypto-agility.

**Retest procedure.** Re-run the inventory after refactoring.

### QSI-2026-71819 — serde_with 3.12.0 is affected by GHSA-7gcf-g7xr-8hxj

- Severity: **Medium** · Classification: Known vulnerable component · Confidence: Low
- Affected asset: `dependency:crates.io/serde_with@3.12.0`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.57.0 · 2026-12-24 20:08 UTC
- Priority score: 33.1 / 100
- CVSS v3.1: not applicable

OSV.dev reports GHSA-7gcf-g7xr-8hxj for crates.io package serde_with at version 3.12.0: serde_with: KeyValueMap serialization panics on empty sequence or map entries. No product source file imports serde_with: it comes in through other dependencies, whose use of it was not traced. The advisory names no affected functions, so reachability was not determined.

**Potential impact.** Depends on whether the vulnerable code path is reachable in your application.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/GHSA-7gcf-g7xr-8hxj
```

**Evidence.**

_tool_output · [OSV.dev GHSA-7gcf-g7xr-8hxj](https://osv.dev/vulnerability/GHSA-7gcf-g7xr-8hxj) · manifest · SHA-256 9a6efbdf7670d9ead9898fb39da9d141ceec2380712ba7d56de6b7ec07c98051_

```
{"id": "GHSA-7gcf-g7xr-8hxj", "aliases": [], "modified": "2026-09-10T03:51:10.897685062Z", "summary": "serde_with: KeyValueMap serialization panics on empty sequence or map entries", "severity": [{"type": "CVSS_V4", "score": "CVSS:4.0/AV:L/AC:L/AT:N/PR:N/UI:N/VC:N/VI:N/VA:L/SC:N/SI:N/SA:N"}], "declared_in_manifest": false}
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time. Reachability is judged from names, not a call graph: whether the audited product code imports the package at all (Go import paths, JavaScript import and require, Rust crate names), the affected functions the advisory lists against the identifiers in that code, a Cargo feature it says is off by default against the audited manifests, the platforms it lists against the declared Rust targets. Indirect calls (traits, macros, other dependencies) are not followed.

**Recommendation.** Upgrade to a fixed version (3.21.0).

**Retest procedure.** Re-run the dependency scan after upgrading.

### QSI-2026-71820 — time 0.3.41 is affected by GHSA-r6v5-fh4h-64xc (CVE-2026-25727, RUSTSEC-2026-0009)

- Severity: **Medium** · Classification: Known vulnerable component · Confidence: Low · _preliminary — requires further verification_
- Affected asset: `dependency:crates.io/time@0.3.41`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.57.0 · 2026-12-24 20:08 UTC
- Priority score: 28.2 / 100
- CVSS v3.1: not applicable

OSV.dev reports GHSA-r6v5-fh4h-64xc (CVE-2026-25727, RUSTSEC-2026-0009) for crates.io package time at version 0.3.41: time vulnerable to stack exhaustion Denial of Service attack. The audited code does not name the affected functions (time::Date::parse, time::OffsetDateTime::parse, time::PrimitiveDateTime::parse, time::Time::parse, time::UtcDateTime::parse, time::UtcOffset::parse …); time comes in through other dependencies, which may still call them.

**Potential impact.** Depends on whether the vulnerable code path is reachable in your application.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/GHSA-r6v5-fh4h-64xc
```

**Evidence.**

_tool_output · [OSV.dev GHSA-r6v5-fh4h-64xc](https://osv.dev/vulnerability/GHSA-r6v5-fh4h-64xc) · manifest · SHA-256 47bed44226c6f8f5c94bfd27c3dd67ade62aa708c5d61bcca37c2b8bbe9b577d_

```
{"id": "GHSA-r6v5-fh4h-64xc", "aliases": ["CVE-2026-25727", "RUSTSEC-2026-0009"], "modified": "2026-09-10T03:50:35.583241382Z", "summary": "time vulnerable to stack exhaustion Denial of Service attack", "severity": [{"type": "CVSS_V4", "score": "CVSS:4.0/AV:N/AC:H/AT:N/PR:L/UI:A/VC:N/VI:N/VA:H/SC:N/SI:N/SA:H"}], "declared_in_manifest": false}
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time. Reachability is judged from names, not a call graph: whether the audited product code imports the package at all (Go import paths, JavaScript import and require, Rust crate names), the affected functions the advisory lists against the identifiers in that code, a Cargo feature it says is off by default against the audited manifests, the platforms it lists against the declared Rust targets. Indirect calls (traits, macros, other dependencies) are not followed.

**Recommendation.** Upgrade to a fixed version (0.3.47).

**Retest procedure.** Re-run the dependency scan after upgrading.

### QSI-2026-71816 — rand 0.8.5 is affected by GHSA-cq8v-f236-94qc (RUSTSEC-2026-0097)

- Severity: **Low** · Classification: Known vulnerable component · Confidence: Medium
- Affected asset: `dependency:crates.io/rand@0.8.5`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.57.0 · 2026-12-24 20:08 UTC
- Priority score: 39.2 / 100
- CVSS v3.1: not applicable

OSV.dev reports GHSA-cq8v-f236-94qc (RUSTSEC-2026-0097) for crates.io package rand at version 0.8.5: Rand is unsound with a custom logger using rand::rng(). The audited code names rand::rng: the affected code may be reachable.

**Potential impact.** Depends on whether the vulnerable code path is reachable in your application.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/GHSA-cq8v-f236-94qc
```

**Evidence.**

_tool_output · [OSV.dev GHSA-cq8v-f236-94qc](https://osv.dev/vulnerability/GHSA-cq8v-f236-94qc) · manifest · SHA-256 a61cde8ef254431f750cff43ce8ebe999ba61525990761c3c15b83d24b6124b6_

```
{"id": "GHSA-cq8v-f236-94qc", "aliases": ["RUSTSEC-2026-0097"], "modified": "2026-09-10T03:50:43.958966498Z", "summary": "Rand is unsound with a custom logger using rand::rng()", "severity": null, "declared_in_manifest": true}
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time. Reachability is judged from names, not a call graph: whether the audited product code imports the package at all (Go import paths, JavaScript import and require, Rust crate names), the affected functions the advisory lists against the identifiers in that code, a Cargo feature it says is off by default against the audited manifests, the platforms it lists against the declared Rust targets. Indirect calls (traits, macros, other dependencies) are not followed.

**Recommendation.** Upgrade to a fixed version (0.10.1, 0.8.6, 0.9.3).

**Retest procedure.** Re-run the dependency scan after upgrading.

### QSI-2026-71821 — tracing-subscriber 0.3.18 is affected by GHSA-xwfj-jgwm-7wp5 (CVE-2025-58160, RUSTSEC-2025-0055)

- Severity: **Low** · Classification: Known vulnerable component · Confidence: Low
- Affected asset: `dependency:crates.io/tracing-subscriber@0.3.18`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.57.0 · 2026-12-24 20:08 UTC
- Priority score: 29.4 / 100
- CVSS v3.1: not applicable

OSV.dev reports GHSA-xwfj-jgwm-7wp5 (CVE-2025-58160, RUSTSEC-2025-0055) for crates.io package tracing-subscriber at version 0.3.18: Tracing logging user input may result in poisoning logs with ANSI escape sequences. No product source file imports tracing-subscriber: it comes in through other dependencies, whose use of it was not traced. The advisory names no affected functions, so reachability was not determined.

**Potential impact.** Depends on whether the vulnerable code path is reachable in your application.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/GHSA-xwfj-jgwm-7wp5
```

**Evidence.**

_tool_output · [OSV.dev GHSA-xwfj-jgwm-7wp5](https://osv.dev/vulnerability/GHSA-xwfj-jgwm-7wp5) · manifest · SHA-256 c5ea2040929b0bf0d590c444d6ef1ef2de439865d4d25d158415ac6297ef25c5_

```
{"id": "GHSA-xwfj-jgwm-7wp5", "aliases": ["CVE-2025-58160", "RUSTSEC-2025-0055"], "modified": "2026-09-10T03:50:27.766863705Z", "summary": " Tracing logging user input may result in poisoning logs with ANSI escape sequences", "severity": [{"type": "CVSS_V4", "score": "CVSS:4.0/AV:N/AC:L/AT:P/PR:N/UI:P/VC:N/VI:L/VA:N/SC:N/SI:N/SA:N"}], "declared_in_manifest": false}
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time. Reachability is judged from names, not a call graph: whether the audited product code imports the package at all (Go import paths, JavaScript import and require, Rust crate names), the affected functions the advisory lists against the identifiers in that code, a Cargo feature it says is off by default against the audited manifests, the platforms it lists against the declared Rust targets. Indirect calls (traits, macros, other dependencies) are not followed.

**Recommendation.** Upgrade to a fixed version (0.3.20).

**Retest procedure.** Re-run the dependency scan after upgrading.

### QSI-2026-71814 — keccak 0.1.4 is affected by GHSA-3288-p39f-rqpv (RUSTSEC-2026-0012)

- Severity: **Low** · Classification: Known vulnerable component · Confidence: Low · _preliminary — requires further verification_
- Affected asset: `dependency:crates.io/keccak@0.1.4`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.57.0 · 2026-12-24 20:08 UTC
- Priority score: 25.0 / 100
- CVSS v3.1: not applicable

OSV.dev reports GHSA-3288-p39f-rqpv (RUSTSEC-2026-0012) for crates.io package keccak at version 0.1.4: Unsoundness in opt-in ARMv8 assembly backend for `keccak`. The affected code sits behind the `asm` Cargo feature, off by default, which no audited manifest enables: the advisory does not apply unless another dependency enables it.

**Potential impact.** Depends on whether the vulnerable code path is reachable in your application.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/GHSA-3288-p39f-rqpv
```

**Evidence.**

_tool_output · [OSV.dev GHSA-3288-p39f-rqpv](https://osv.dev/vulnerability/GHSA-3288-p39f-rqpv) · manifest · SHA-256 d5a8f5565101ab9d60521142f31c54583db5b87e9a59fc99e1fa93d6c2e5f782_

```
{"id": "GHSA-3288-p39f-rqpv", "aliases": ["RUSTSEC-2026-0012"], "modified": "2026-09-10T03:50:59.332505686Z", "summary": "Unsoundness in opt-in ARMv8 assembly backend for `keccak`", "severity": [{"type": "CVSS_V4", "score": "CVSS:4.0/AV:L/AC:H/AT:P/PR:N/UI:N/VC:N/VI:L/VA:N/SC:N/SI:N/SA:N/E:U"}], "declared_in_manifest": false}
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time. Reachability is judged from names, not a call graph: whether the audited product code imports the package at all (Go import paths, JavaScript import and require, Rust crate names), the affected functions the advisory lists against the identifiers in that code, a Cargo feature it says is off by default against the audited manifests, the platforms it lists against the declared Rust targets. Indirect calls (traits, macros, other dependencies) are not followed.

**Recommendation.** Upgrade to a fixed version (0.1.6).

**Retest procedure.** Re-run the dependency scan after upgrading.

### QSI-2026-71802 — crypto-bigint 0.5.2 is affected by RUSTSEC-2026-0387 (no severity rating)

- Severity: **Low** · Classification: Known vulnerable component · Confidence: Low · _preliminary — requires further verification_
- Affected asset: `dependency:crates.io/crypto-bigint@0.5.2`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.57.0 · 2026-12-24 20:08 UTC
- Priority score: 20.3 / 100
- CVSS v3.1: not applicable

OSV.dev reports RUSTSEC-2026-0387 for crates.io package crypto-bigint at version 0.5.2: Multiple timing variability issues in operations intended to be constant-time. The advisory carries neither a CVSS vector nor a database severity, so QSI rates it low and preliminary until it is triaged. No product source file imports crypto-bigint: it comes in through other dependencies, whose use of it was not traced. The advisory names no affected functions, so reachability was not determined.

**Potential impact.** Unknown without triage: read the advisory and check whether the affected code is reachable in your build.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0387
```

**Evidence.**

_tool_output · [OSV.dev RUSTSEC-2026-0387](https://osv.dev/vulnerability/RUSTSEC-2026-0387) · manifest · SHA-256 c04c0d427ec918d4430f1ca2ddab9e6d23797b68ac5b7e21f02f108f57e9bede_

```
{"id": "RUSTSEC-2026-0387", "aliases": [], "modified": "2026-12-04T13:45:02.302441111Z", "summary": "Multiple timing variability issues in operations intended to be constant-time", "severity": null, "declared_in_manifest": false}
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time. The advisory has no severity rating. Reachability is judged from names, not a call graph: whether the audited product code imports the package at all (Go import paths, JavaScript import and require, Rust crate names), the affected functions the advisory lists against the identifiers in that code, a Cargo feature it says is off by default against the audited manifests, the platforms it lists against the declared Rust targets. Indirect calls (traits, macros, other dependencies) are not followed.

**Recommendation.** Triage the advisory; upgrade to a fixed version (0.7.6) if it applies.

**Retest procedure.** Re-run the dependency scan after upgrading.

### QSI-2026-71803 — ctutils 0.4.2 is affected by RUSTSEC-2026-0385 (no severity rating)

- Severity: **Low** · Classification: Known vulnerable component · Confidence: Low · _preliminary — requires further verification_
- Affected asset: `dependency:crates.io/ctutils@0.4.2`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.57.0 · 2026-12-24 20:08 UTC
- Priority score: 20.3 / 100
- CVSS v3.1: not applicable

OSV.dev reports RUSTSEC-2026-0385 for crates.io package ctutils at version 0.4.2: Non-constant-time mask generation and `u128` comparisons. The advisory carries neither a CVSS vector nor a database severity, so QSI rates it low and preliminary until it is triaged. No product source file imports ctutils: it comes in through other dependencies, whose use of it was not traced. The advisory names no affected functions, so reachability was not determined.

**Potential impact.** Unknown without triage: read the advisory and check whether the affected code is reachable in your build.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0385
```

**Evidence.**

_tool_output · [OSV.dev RUSTSEC-2026-0385](https://osv.dev/vulnerability/RUSTSEC-2026-0385) · manifest · SHA-256 200470326c8a5ad19deb3639dff41d33749b1153097b6b87ef95e4beec747848_

```
{"id": "RUSTSEC-2026-0385", "aliases": [], "modified": "2026-10-23T08:30:02.389575143Z", "summary": "Non-constant-time mask generation and `u128` comparisons", "severity": null, "declared_in_manifest": false}
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time. The advisory has no severity rating. Reachability is judged from names, not a call graph: whether the audited product code imports the package at all (Go import paths, JavaScript import and require, Rust crate names), the affected functions the advisory lists against the identifiers in that code, a Cargo feature it says is off by default against the audited manifests, the platforms it lists against the declared Rust targets. Indirect calls (traits, macros, other dependencies) are not followed.

**Recommendation.** Triage the advisory; upgrade to a fixed version (0.4.4) if it applies.

**Retest procedure.** Re-run the dependency scan after upgrading.

### QSI-2026-71805 — heapless 0.9.3 is affected by RUSTSEC-2026-0574 (no severity rating)

- Severity: **Low** · Classification: Known vulnerable component · Confidence: Low · _preliminary — requires further verification_
- Affected asset: `dependency:crates.io/heapless@0.9.3`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.57.0 · 2026-12-24 20:08 UTC
- Priority score: 20.3 / 100
- CVSS v3.1: not applicable

OSV.dev reports RUSTSEC-2026-0574 for crates.io package heapless at version 0.9.3: `FindMutView::pop` after mutating the value would lead to a use after free. The advisory carries neither a CVSS vector nor a database severity, so QSI rates it low and preliminary until it is triaged. The audited code does not name the affected functions (heapless::sorted_linked_list::FindMutView::pop); heapless comes in through other dependencies, which may still call them.

**Potential impact.** Unknown without triage: read the advisory and check whether the affected code is reachable in your build.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0574
```

**Evidence.**

_tool_output · [OSV.dev RUSTSEC-2026-0574](https://osv.dev/vulnerability/RUSTSEC-2026-0574) · manifest · SHA-256 8036d7decb205a3a78a01ce5b0c508dd8b0522d0e0ac6e4be98d7cc2a3a88814_

```
{"id": "RUSTSEC-2026-0574", "aliases": [], "modified": "2026-11-19T09:00:03.915405109Z", "summary": "`FindMutView::pop` after mutating the value would lead to a use after free", "severity": null, "declared_in_manifest": false}
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time. The advisory has no severity rating. Reachability is judged from names, not a call graph: whether the audited product code imports the package at all (Go import paths, JavaScript import and require, Rust crate names), the affected functions the advisory lists against the identifiers in that code, a Cargo feature it says is off by default against the audited manifests, the platforms it lists against the declared Rust targets. Indirect calls (traits, macros, other dependencies) are not followed.

**Recommendation.** Triage the advisory; upgrade to a fixed version (0.9.4) if it applies.

**Retest procedure.** Re-run the dependency scan after upgrading.

### QSI-2026-71806 — heapless 0.9.3 is affected by RUSTSEC-2026-0575 (no severity rating)

- Severity: **Low** · Classification: Known vulnerable component · Confidence: Low · _preliminary — requires further verification_
- Affected asset: `dependency:crates.io/heapless@0.9.3`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.57.0 · 2026-12-24 20:08 UTC
- Priority score: 20.3 / 100
- CVSS v3.1: not applicable

OSV.dev reports RUSTSEC-2026-0575 for crates.io package heapless at version 0.9.3: `Spsc::peek` used `Relaxed` ordering where it should have use `Acquire`. The advisory carries neither a CVSS vector nor a database severity, so QSI rates it low and preliminary until it is triaged. The audited code does not name the affected functions (heapless::spsc::Spsc::peek); heapless comes in through other dependencies, which may still call them.

**Potential impact.** Unknown without triage: read the advisory and check whether the affected code is reachable in your build.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0575
```

**Evidence.**

_tool_output · [OSV.dev RUSTSEC-2026-0575](https://osv.dev/vulnerability/RUSTSEC-2026-0575) · manifest · SHA-256 9f03365d2d31b79a56c6ea51189c7bce15fb54454c2d6742f955918015ec6112_

```
{"id": "RUSTSEC-2026-0575", "aliases": [], "modified": "2026-11-19T09:00:04.331392862Z", "summary": "`Spsc::peek` used `Relaxed` ordering where it should have use `Acquire`", "severity": null, "declared_in_manifest": false}
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time. The advisory has no severity rating. Reachability is judged from names, not a call graph: whether the audited product code imports the package at all (Go import paths, JavaScript import and require, Rust crate names), the affected functions the advisory lists against the identifiers in that code, a Cargo feature it says is off by default against the audited manifests, the platforms it lists against the declared Rust targets. Indirect calls (traits, macros, other dependencies) are not followed.

**Recommendation.** Triage the advisory; upgrade to a fixed version (0.9.4) if it applies.

**Retest procedure.** Re-run the dependency scan after upgrading.

### QSI-2026-71807 — heapless 0.9.3 is affected by RUSTSEC-2026-0576 (no severity rating)

- Severity: **Low** · Classification: Known vulnerable component · Confidence: Low · _preliminary — requires further verification_
- Affected asset: `dependency:crates.io/heapless@0.9.3`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.57.0 · 2026-12-24 20:08 UTC
- Priority score: 20.3 / 100
- CVSS v3.1: not applicable

OSV.dev reports RUSTSEC-2026-0576 for crates.io package heapless at version 0.9.3: `IndexMap::truncate` could lead to an inconsistent state. The advisory carries neither a CVSS vector nor a database severity, so QSI rates it low and preliminary until it is triaged. The audited code does not name the affected functions (heapless::index_map::IndexMap::truncate); heapless comes in through other dependencies, which may still call them.

**Potential impact.** Unknown without triage: read the advisory and check whether the affected code is reachable in your build.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0576
```

**Evidence.**

_tool_output · [OSV.dev RUSTSEC-2026-0576](https://osv.dev/vulnerability/RUSTSEC-2026-0576) · manifest · SHA-256 cac89759a1ba626d6fdebb9eb010c068a97a8d8680f22993b22c42ee2997fa94_

```
{"id": "RUSTSEC-2026-0576", "aliases": [], "modified": "2026-11-19T09:00:03.918246184Z", "summary": "`IndexMap::truncate` could lead to an inconsistent state", "severity": null, "declared_in_manifest": false}
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time. The advisory has no severity rating. Reachability is judged from names, not a call graph: whether the audited product code imports the package at all (Go import paths, JavaScript import and require, Rust crate names), the affected functions the advisory lists against the identifiers in that code, a Cargo feature it says is off by default against the audited manifests, the platforms it lists against the declared Rust targets. Indirect calls (traits, macros, other dependencies) are not followed.

**Recommendation.** Triage the advisory; upgrade to a fixed version (0.9.4) if it applies.

**Retest procedure.** Re-run the dependency scan after upgrading.

### QSI-2026-71808 — heapless 0.9.3 is affected by RUSTSEC-2026-0577 (no severity rating)

- Severity: **Low** · Classification: Known vulnerable component · Confidence: Low · _preliminary — requires further verification_
- Affected asset: `dependency:crates.io/heapless@0.9.3`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.57.0 · 2026-12-24 20:08 UTC
- Priority score: 20.3 / 100
- CVSS v3.1: not applicable

OSV.dev reports RUSTSEC-2026-0577 for crates.io package heapless at version 0.9.3: Panicking `Drop` implementation could lead to UB. The advisory carries neither a CVSS vector nor a database severity, so QSI rates it low and preliminary until it is triaged. The audited code does not name the affected functions (heapless::deque::Deque::clear, heapless::history_buf::HistoryBuf::clear, heapless::history_buf::HistoryBuf::write, heapless::index_map::IndexMap::clear, heapless::index_map::IndexMap::retain, heapless::index_map::IndexMap::truncate …); heapless comes in through other dependencies, which may still call them.

**Potential impact.** Unknown without triage: read the advisory and check whether the affected code is reachable in your build.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0577
```

**Evidence.**

_tool_output · [OSV.dev RUSTSEC-2026-0577](https://osv.dev/vulnerability/RUSTSEC-2026-0577) · manifest · SHA-256 5b57e830ce2d429efd9cb1e499aa9b3c6aaf89deaa7402e9c7e0faac2758e903_

```
{"id": "RUSTSEC-2026-0577", "aliases": [], "modified": "2026-11-19T09:00:04.328496490Z", "summary": "Panicking `Drop` implementation could lead to UB", "severity": null, "declared_in_manifest": false}
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time. The advisory has no severity rating. Reachability is judged from names, not a call graph: whether the audited product code imports the package at all (Go import paths, JavaScript import and require, Rust crate names), the affected functions the advisory lists against the identifiers in that code, a Cargo feature it says is off by default against the audited manifests, the platforms it lists against the declared Rust targets. Indirect calls (traits, macros, other dependencies) are not followed.

**Recommendation.** Triage the advisory; upgrade to a fixed version (0.9.4) if it applies.

**Retest procedure.** Re-run the dependency scan after upgrading.

### QSI-2026-71809 — heapless 0.9.3 is affected by RUSTSEC-2026-0578 (no severity rating)

- Severity: **Low** · Classification: Known vulnerable component · Confidence: Low · _preliminary — requires further verification_
- Affected asset: `dependency:crates.io/heapless@0.9.3`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.57.0 · 2026-12-24 20:08 UTC
- Priority score: 20.3 / 100
- CVSS v3.1: not applicable

OSV.dev reports RUSTSEC-2026-0578 for crates.io package heapless at version 0.9.3: `SortedLinkedList::zeroize` lead to an inconsistent state. The advisory carries neither a CVSS vector nor a database severity, so QSI rates it low and preliminary until it is triaged. The audited code does not name the affected functions (heapless::sorted_linked_list::SortedLinkedList::zeroize); heapless comes in through other dependencies, which may still call them.

**Potential impact.** Unknown without triage: read the advisory and check whether the affected code is reachable in your build.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0578
```

**Evidence.**

_tool_output · [OSV.dev RUSTSEC-2026-0578](https://osv.dev/vulnerability/RUSTSEC-2026-0578) · manifest · SHA-256 e8d0c30a9cc7cab83146a688628a34d55adcbfab254506dc2b0192d326846460_

```
{"id": "RUSTSEC-2026-0578", "aliases": [], "modified": "2026-11-19T09:00:04.321872625Z", "summary": "`SortedLinkedList::zeroize` lead to an inconsistent state", "severity": null, "declared_in_manifest": false}
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time. The advisory has no severity rating. Reachability is judged from names, not a call graph: whether the audited product code imports the package at all (Go import paths, JavaScript import and require, Rust crate names), the affected functions the advisory lists against the identifiers in that code, a Cargo feature it says is off by default against the audited manifests, the platforms it lists against the declared Rust targets. Indirect calls (traits, macros, other dependencies) are not followed.

**Recommendation.** Triage the advisory; upgrade to a fixed version (0.9.4) if it applies.

**Retest procedure.** Re-run the dependency scan after upgrading.

### QSI-2026-71810 — heapless 0.9.3 is affected by RUSTSEC-2026-0579 (no severity rating)

- Severity: **Low** · Classification: Known vulnerable component · Confidence: Low · _preliminary — requires further verification_
- Affected asset: `dependency:crates.io/heapless@0.9.3`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.57.0 · 2026-12-24 20:08 UTC
- Priority score: 20.3 / 100
- CVSS v3.1: not applicable

OSV.dev reports RUSTSEC-2026-0579 for crates.io package heapless at version 0.9.3: The `Deque` implementation from `TryFrom` was wrong when the `Deque` ended up full. The advisory carries neither a CVSS vector nor a database severity, so QSI rates it low and preliminary until it is triaged. The audited code does not name the affected functions (heapless::Deque::try_from); heapless comes in through other dependencies, which may still call them.

**Potential impact.** Unknown without triage: read the advisory and check whether the affected code is reachable in your build.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0579
```

**Evidence.**

_tool_output · [OSV.dev RUSTSEC-2026-0579](https://osv.dev/vulnerability/RUSTSEC-2026-0579) · manifest · SHA-256 bea200d5cec036d98e0f13e7fc6b2e9ce592314cb1918a6a21d2d1c2eea51dd8_

```
{"id": "RUSTSEC-2026-0579", "aliases": [], "modified": "2026-11-19T09:00:03.915731439Z", "summary": "The `Deque` implementation from `TryFrom` was wrong when the `Deque` ended up full", "severity": null, "declared_in_manifest": false}
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time. The advisory has no severity rating. Reachability is judged from names, not a call graph: whether the audited product code imports the package at all (Go import paths, JavaScript import and require, Rust crate names), the affected functions the advisory lists against the identifiers in that code, a Cargo feature it says is off by default against the audited manifests, the platforms it lists against the declared Rust targets. Indirect calls (traits, macros, other dependencies) are not followed.

**Recommendation.** Triage the advisory; upgrade to a fixed version (0.9.4) if it applies.

**Retest procedure.** Re-run the dependency scan after upgrading.

### QSI-2026-71811 — heapless 0.9.3 is affected by RUSTSEC-2026-0580 (no severity rating)

- Severity: **Low** · Classification: Known vulnerable component · Confidence: Low · _preliminary — requires further verification_
- Affected asset: `dependency:crates.io/heapless@0.9.3`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.57.0 · 2026-12-24 20:08 UTC
- Priority score: 20.3 / 100
- CVSS v3.1: not applicable

OSV.dev reports RUSTSEC-2026-0580 for crates.io package heapless at version 0.9.3: The treiber stack implementation in heapless had a race condition. The advisory carries neither a CVSS vector nor a database severity, so QSI rates it low and preliminary until it is triaged. The audited code names heapless::pool: the affected code may be reachable.

**Potential impact.** Unknown without triage: read the advisory and check whether the affected code is reachable in your build.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0580
```

**Evidence.**

_tool_output · [OSV.dev RUSTSEC-2026-0580](https://osv.dev/vulnerability/RUSTSEC-2026-0580) · manifest · SHA-256 d7fc272ae71e632e608f39a00a878d7c148b3534146d7d3f3c1ab40d7a839470_

```
{"id": "RUSTSEC-2026-0580", "aliases": [], "modified": "2026-11-19T09:00:04.526645559Z", "summary": "The treiber stack implementation in heapless had a race condition", "severity": null, "declared_in_manifest": false}
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time. The advisory has no severity rating. Reachability is judged from names, not a call graph: whether the audited product code imports the package at all (Go import paths, JavaScript import and require, Rust crate names), the affected functions the advisory lists against the identifiers in that code, a Cargo feature it says is off by default against the audited manifests, the platforms it lists against the declared Rust targets. Indirect calls (traits, macros, other dependencies) are not followed.

**Recommendation.** Triage the advisory; upgrade to a fixed version (0.9.4) if it applies.

**Retest procedure.** Re-run the dependency scan after upgrading.

### QSI-2026-71812 — heapless 0.9.3 is affected by RUSTSEC-2026-0581 (no severity rating)

- Severity: **Low** · Classification: Known vulnerable component · Confidence: Low · _preliminary — requires further verification_
- Affected asset: `dependency:crates.io/heapless@0.9.3`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.57.0 · 2026-12-24 20:08 UTC
- Priority score: 20.3 / 100
- CVSS v3.1: not applicable

OSV.dev reports RUSTSEC-2026-0581 for crates.io package heapless at version 0.9.3: `Deque::make_contiguous` could lead to broken invariants. The advisory carries neither a CVSS vector nor a database severity, so QSI rates it low and preliminary until it is triaged. The audited code does not name the affected functions (heapless::deque::Deque::make_contiguous); heapless comes in through other dependencies, which may still call them.

**Potential impact.** Unknown without triage: read the advisory and check whether the affected code is reachable in your build.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0581
```

**Evidence.**

_tool_output · [OSV.dev RUSTSEC-2026-0581](https://osv.dev/vulnerability/RUSTSEC-2026-0581) · manifest · SHA-256 e134d1cf51573225805d3457b5cc7efecd5c9cb917a4b4da1ece41317c0894f4_

```
{"id": "RUSTSEC-2026-0581", "aliases": [], "modified": "2026-11-19T09:00:03.911566789Z", "summary": "`Deque::make_contiguous` could lead to broken invariants", "severity": null, "declared_in_manifest": false}
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time. The advisory has no severity rating. Reachability is judged from names, not a call graph: whether the audited product code imports the package at all (Go import paths, JavaScript import and require, Rust crate names), the affected functions the advisory lists against the identifiers in that code, a Cargo feature it says is off by default against the audited manifests, the platforms it lists against the declared Rust targets. Indirect calls (traits, macros, other dependencies) are not followed.

**Recommendation.** Triage the advisory; upgrade to a fixed version (0.9.4) if it applies.

**Retest procedure.** Re-run the dependency scan after upgrading.

### QSI-2026-71813 — heapless 0.9.3 is affected by RUSTSEC-2026-0582 (no severity rating)

- Severity: **Low** · Classification: Known vulnerable component · Confidence: Low · _preliminary — requires further verification_
- Affected asset: `dependency:crates.io/heapless@0.9.3`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.57.0 · 2026-12-24 20:08 UTC
- Priority score: 20.3 / 100
- CVSS v3.1: not applicable

OSV.dev reports RUSTSEC-2026-0582 for crates.io package heapless at version 0.9.3: On maps of `u16::MAX` elements, `IndexMap::insert` could lead to a broken invariant. The advisory carries neither a CVSS vector nor a database severity, so QSI rates it low and preliminary until it is triaged. The audited code does not name the affected functions (heapless::index_map::IndexMap::insert); heapless comes in through other dependencies, which may still call them.

**Potential impact.** Unknown without triage: read the advisory and check whether the affected code is reachable in your build.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0582
```

**Evidence.**

_tool_output · [OSV.dev RUSTSEC-2026-0582](https://osv.dev/vulnerability/RUSTSEC-2026-0582) · manifest · SHA-256 a4a714de3b1b4b8b4b7f6f8c97a3c93cae061db7faeca3ee0605e5a9c03d4830_

```
{"id": "RUSTSEC-2026-0582", "aliases": [], "modified": "2026-11-19T09:00:04.317864790Z", "summary": "On maps of `u16::MAX` elements, `IndexMap::insert` could lead to a broken invariant", "severity": null, "declared_in_manifest": false}
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time. The advisory has no severity rating. Reachability is judged from names, not a call graph: whether the audited product code imports the package at all (Go import paths, JavaScript import and require, Rust crate names), the affected functions the advisory lists against the identifiers in that code, a Cargo feature it says is off by default against the audited manifests, the platforms it lists against the declared Rust targets. Indirect calls (traits, macros, other dependencies) are not followed.

**Recommendation.** Triage the advisory; upgrade to a fixed version (0.9.4) if it applies.

**Retest procedure.** Re-run the dependency scan after upgrading.

### QSI-2026-71817 — serde_json 1.0.108 is affected by RUSTSEC-2026-0650 (no severity rating)

- Severity: **Low** · Classification: Known vulnerable component · Confidence: Low · _preliminary — requires further verification_
- Affected asset: `dependency:crates.io/serde_json@1.0.108`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.57.0 · 2026-12-24 20:08 UTC
- Priority score: 20.3 / 100
- CVSS v3.1: not applicable

OSV.dev reports RUSTSEC-2026-0650 for crates.io package serde_json at version 1.0.108: Parsing Value from untrusted input can overflow stack. The advisory carries neither a CVSS vector nor a database severity, so QSI rates it low and preliminary until it is triaged. The advisory names no affected functions, so reachability was not determined.

**Potential impact.** Unknown without triage: read the advisory and check whether the affected code is reachable in your build.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0650
```

**Evidence.**

_tool_output · [OSV.dev RUSTSEC-2026-0650](https://osv.dev/vulnerability/RUSTSEC-2026-0650) · manifest · SHA-256 ed6c469f1a325c8a153af1c2e240468bcf95ca3e614cc7f8f78f473209c5e1f5_

```
{"id": "RUSTSEC-2026-0650", "aliases": [], "modified": "2026-12-07T09:45:02.269115236Z", "summary": "Parsing Value from untrusted input can overflow stack", "severity": null, "declared_in_manifest": true}
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time. The advisory has no severity rating. Reachability is judged from names, not a call graph: whether the audited product code imports the package at all (Go import paths, JavaScript import and require, Rust crate names), the affected functions the advisory lists against the identifiers in that code, a Cargo feature it says is off by default against the audited manifests, the platforms it lists against the declared Rust targets. Indirect calls (traits, macros, other dependencies) are not followed.

**Recommendation.** Triage the advisory; upgrade to a fixed version (1.0.157) if it applies.

**Retest procedure.** Re-run the dependency scan after upgrading.

### QSI-2026-71818 — serde_json 1.0.108 is affected by RUSTSEC-2026-0659 (no severity rating)

- Severity: **Low** · Classification: Known vulnerable component · Confidence: Low · _preliminary — requires further verification_
- Affected asset: `dependency:crates.io/serde_json@1.0.108`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.57.0 · 2026-12-24 20:08 UTC
- Priority score: 20.3 / 100
- CVSS v3.1: not applicable

OSV.dev reports RUSTSEC-2026-0659 for crates.io package serde_json at version 1.0.108: Deserialization of `bool` in a map key can produce non-UTF-8 error message. The advisory carries neither a CVSS vector nor a database severity, so QSI rates it low and preliminary until it is triaged. The advisory names no affected functions, so reachability was not determined.

**Potential impact.** Unknown without triage: read the advisory and check whether the affected code is reachable in your build.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0659
```

**Evidence.**

_tool_output · [OSV.dev RUSTSEC-2026-0659](https://osv.dev/vulnerability/RUSTSEC-2026-0659) · manifest · SHA-256 ab225c4f53a3841af27eeec2b0789906464d65e0862e86c69653beab5d67a8f8_

```
{"id": "RUSTSEC-2026-0659", "aliases": [], "modified": "2026-12-08T08:30:07.106567580Z", "summary": "Deserialization of `bool` in a map key can produce non-UTF-8 error message", "severity": null, "declared_in_manifest": true}
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time. The advisory has no severity rating. Reachability is judged from names, not a call graph: whether the audited product code imports the package at all (Go import paths, JavaScript import and require, Rust crate names), the affected functions the advisory lists against the identifiers in that code, a Cargo feature it says is off by default against the audited manifests, the platforms it lists against the declared Rust targets. Indirect calls (traits, macros, other dependencies) are not followed.

**Recommendation.** Triage the advisory; upgrade to a fixed version (1.0.156) if it applies.

**Retest procedure.** Re-run the dependency scan after upgrading.

### QSI-2026-71822 — One post-quantum foundation for signatures: structured lattices only

- Severity: **Info** · Classification: Improvement recommendation · Confidence: Medium
- Affected asset: `tree:pq-foundations:signatures`
- Data source: soroban-env-host/src/crypto/ml_dsa.rs
- Detection method: The algorithm registry gives each post-quantum algorithm in the inventory its function and its mathematical foundation; a hybrid counts by its post-quantum component.
- Analyzer: source_code 1.57.0 · 2026-12-24 20:08 UTC
- Priority score: 24.8 / 100
- CVSS v3.1: not applicable

The post-quantum algorithms the code uses for signatures (ML-DSA; first at soroban-env-host/src/crypto/ml_dsa.rs:21, 2 file(s)) all rest on structured (module or NTRU) lattices. On 30 Nov 2026 CIRG assessed a new quantum algorithm for some module-lattice problems, found by Anthropic: far from practical against today's parameters, but expected to improve. CIRG recommends hybrids that combine schemes with different mathematical foundations, and systems in which a scheme can be replaced quickly.

**Potential impact.** No attack on the deployed parameters is known. If structured lattices weaken, all post-quantum protection of signatures here weakens at once; a hybrid with X25519 or ECDH covers that only until a quantum computer exists.

**Reproduction steps.**

```
Open soroban-env-host/src/crypto/ml_dsa.rs:21 and inspect the quoted lines; the evidence lists further files.
```

**Evidence.**

_file_excerpt · [soroban-env-host/src/crypto/ml_dsa.rs](https://github.com/stellar/rs-soroban-env/blob/0c99950e96128beba3319aa96b116646ce974e69/soroban-env-host/src/crypto/ml_dsa.rs#L21) · line 21 · SHA-256 281984d021ffe91cfce1930b0447d95d50a1311b390ca5f999a864c2e2e8acbf_

```
   21 | use ml_dsa::{
```

_file_excerpt · [soroban-env-host/src/host.rs](https://github.com/stellar/rs-soroban-env/blob/0c99950e96128beba3319aa96b116646ce974e69/soroban-env-host/src/host.rs#L3503) · line 3503 · SHA-256 b251e641a207aa44c7b1204d878485c0216c06e06c1284ccfcd9978561c01851_

```
 3503 | self.ml_dsa_verify_sig_with_context::<ml_dsa::MlDsa44>(
```

**Limitations of the check.** Key establishment and signatures are assessed separately: a second foundation in one does not cover the other. Read from the algorithms the source code uses, not from TLS or SSH group and key names (the standard hybrids there all rest on ML-KEM or ML-DSA), a toolchain's defaults or the code of a post-quantum library itself (a directory named after the algorithm, a vendored copy); a project's own module named after the algorithm counts. A scheme used only in a part of the system the audit did not see is not counted.

**Recommendation.** Continue the migration. Where the application allows, add a hash-based signature (SLH-DSA, XMSS, LMS), first for long-lived keys and roots of trust. Choose the highest parameter set each use supports, and keep the algorithm choice in configuration so that a scheme can be replaced.

**Retest procedure.** Re-audit after the change.

### QSI-2026-71804 — curve25519-dalek 4.1.3 is affected by RUSTSEC-2026-0620 (no severity rating)

- Severity: **Info** · Classification: Known vulnerable component · Confidence: Low · _preliminary — requires further verification_
- Affected asset: `dependency:crates.io/curve25519-dalek@4.1.3`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.57.0 · 2026-12-24 20:08 UTC
- Priority score: 17.8 / 100
- CVSS v3.1: not applicable

OSV.dev reports RUSTSEC-2026-0620 for crates.io package curve25519-dalek at version 4.1.3: Scalar Multiplication Arithmetic Bug in AVX-512 Backend. The advisory carries neither a CVSS vector nor a database severity, so QSI rates it low and preliminary until it is triaged. The advisory affects only x86_64 targets; the repository declares the Rust targets wasm32-unknown-unknown, wasm32v1-none.

**Potential impact.** Unknown without triage: read the advisory and check whether the affected code is reachable in your build.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0620
```

**Evidence.**

_tool_output · [OSV.dev RUSTSEC-2026-0620](https://osv.dev/vulnerability/RUSTSEC-2026-0620) · manifest · SHA-256 a8dca19ba7fad9138a96e3355d1f38b9c9ac99484a73a6f35565d1e997da3b41_

```
{"id": "RUSTSEC-2026-0620", "aliases": [], "modified": "2026-11-29T16:45:02.223195995Z", "summary": "Scalar Multiplication Arithmetic Bug in AVX-512 Backend", "severity": null, "declared_in_manifest": true}
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time. The advisory has no severity rating. Reachability is judged from names, not a call graph: whether the audited product code imports the package at all (Go import paths, JavaScript import and require, Rust crate names), the affected functions the advisory lists against the identifiers in that code, a Cargo feature it says is off by default against the audited manifests, the platforms it lists against the declared Rust targets. Indirect calls (traits, macros, other dependencies) are not followed.

**Recommendation.** Triage the advisory; upgrade to a fixed version (5.1.0) if it applies.

**Retest procedure.** Re-run the dependency scan after upgrading.

### QSI-2026-71801 — chrono 0.4.31: informational advisory RUSTSEC-2026-0543 (unmaintained)

- Severity: **Info** · Classification: Improvement recommendation · Confidence: Low
- Affected asset: `dependency:crates.io/chrono@0.4.31`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.57.0 · 2026-12-24 20:08 UTC
- Priority score: 11.8 / 100
- CVSS v3.1: not applicable

OSV.dev lists RUSTSEC-2026-0543 for crates.io package chrono at version 0.4.31 as informational (unmaintained): chrono is unmaintained. It reports no vulnerability; an unmaintained package will not receive fixes for future ones.

**Potential impact.** No known vulnerability. Future security fixes may not be released.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0543
```

**Evidence.**

_tool_output · [OSV.dev RUSTSEC-2026-0543](https://osv.dev/vulnerability/RUSTSEC-2026-0543) · manifest · SHA-256 37d2d647609cf3ea819b650afa04f4f974a83c89d3c0613ec3b45f6d0e14c207_

```
{"id": "RUSTSEC-2026-0543", "aliases": [], "modified": "2026-11-17T10:15:02.344223779Z", "summary": "chrono is unmaintained", "severity": null, "declared_in_manifest": false}
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time.

**Recommendation.** Plan a move to a maintained alternative, or record the decision to keep it.

**Retest procedure.** Re-run the dependency scan after the change.

### QSI-2026-71815 — paste 1.0.12: informational advisory RUSTSEC-2024-0436 (unmaintained)

- Severity: **Info** · Classification: Improvement recommendation · Confidence: Low
- Affected asset: `dependency:crates.io/paste@1.0.12`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.57.0 · 2026-12-24 20:08 UTC
- Priority score: 11.8 / 100
- CVSS v3.1: not applicable

OSV.dev lists RUSTSEC-2024-0436 for crates.io package paste at version 1.0.12 as informational (unmaintained): paste - no longer maintained. It reports no vulnerability; an unmaintained package will not receive fixes for future ones.

**Potential impact.** No known vulnerability. Future security fixes may not be released.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2024-0436
```

**Evidence.**

_tool_output · [OSV.dev RUSTSEC-2024-0436](https://osv.dev/vulnerability/RUSTSEC-2024-0436) · manifest · SHA-256 ea867adb8ba26c96c3779becf55b3de25d46f37f23ab55131e09c98a8b0b9975_

```
{"id": "RUSTSEC-2024-0436", "aliases": [], "modified": "2026-01-27T22:03:15.694766Z", "summary": "paste - no longer maintained", "severity": null, "declared_in_manifest": false}
```

**Limitations of the check.** Advisory data comes from OSV.dev at the recorded time.

**Recommendation.** Plan a move to a maintained alternative, or record the decision to keep it.

**Retest procedure.** Re-run the dependency scan after the change.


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

### Post-quantum maturity: Level 2 of 4 — post-quantum in use outside the critical paths

- In use: ML-DSA — soroban-env-host/src/host.rs
- Present, not wired: ML-DSA — soroban-env-host/src/crypto/ml_dsa.rs
- A post-quantum library is declared as a dependency

**Next step:** Extend post-quantum protection to the critical roles that stay classical, starting with what can be recorded today (wrapped keys, channel key exchange).

_Levels: 0 none; 1 present, not wired; 2 in use outside the critical paths; 3 hybrid in a critical path; 4 post-quantum by default in the critical paths (root of trust, key wrapping, channel key exchange). Judged from code and manifests._

### What the quantum-vulnerable algorithms do

| Role | Algorithms (files) | ID | First step |
|---|---|---|---|
| **transaction and message signing** | Ed25519 (1) | QSI-2026-71796 | Follow each chain's post-quantum roadmap, avoid public-key reuse, and keep signers ready to add post-quantum signature schemes as chains adopt them |
| **role not determined** | Ed25519 (4), BLS12-381 (2), BN254 (alt_bn128) (1), ECDSA (1) | QSI-2026-71797, QSI-2026-71798, QSI-2026-71799, QSI-2026-71800 | Classify each usage, record data lifetimes, and plan migration to the post-quantum signature scheme that the network or protocol adopts; introduce an abstraction layer for crypto-agility |

_Roles are judged from file paths, function names and the code around each match; review confirms them. Root-of-trust keys and wrapped keys come first: they are hard to replace or can be recorded today._
No readiness questionnaire was completed for this project.

### Quantum algorithms relevant to this inventory

| Quantum algorithm | Effect | Attack model | Inventoried algorithms (rows) | What it means for this audit |
|---|---|---|---|---|
| Shor's algorithm — discrete logarithms in finite fields | breaks | Q1 | BLS12-381 (3), BN254 (alt_bn128) (1) | Breaks finite-field Diffie–Hellman and DSA at every size. Move key establishment to ML-KEM (hybrid with X25519 or ECDH during the transition) and signatures to ML-DSA or SLH-DSA. |
| Shor's algorithm — elliptic-curve discrete logarithms | breaks | Q1 | BLS12-381 (3), BN254 (alt_bn128) (1), ECDSA (2), Ed25519 (5) | Elliptic-curve keys are expected to fall before RSA keys of comparable classical strength. On blockchains, coins whose public key is already on chain (reused addresses, pay-to-public-key and Taproot outputs) are exposed first; plan the move to post-quantum signatures and avoid key reuse in the meantime. |
| Grover's algorithm — key search and preimages | weakens (larger keys restore the margin) | Q1 | HMAC (1), Keccak-256 (1), Poseidon (8), SHA-2 (3) | Not a break. 256-bit keys (AES-256, ChaCha20) keep a comfortable margin; AES-128 meets NIST category 1, while some authorities ask for 256-bit keys in quantum-resistant contexts (see the AES-128 entry). Prefer 256-bit keys for long-lived data; 256-bit hashes need no change for preimage resistance. |
| Brassard–Høyer–Tapp — collision search | weakens (larger keys restore the margin) | Q1 | Keccak-256 (1), Poseidon (8), SHA-2 (3) | 256-bit hashes (SHA-256, SHA3-256) remain adequate for collision resistance; 160-bit hashes are already weak classically (SHA-1 collisions are practical). Use 384/512-bit hashes where NIST categories 4–5 are required. |
| Quantum lattice sieving | included in standard parameters | Q1 | ML-DSA (2) | No change for ML-KEM or ML-DSA at the standard parameter sets. A 2024 claim of a polynomial-time quantum LWE algorithm was withdrawn after a bug was found (see claims). |

_Effects: breaks — replace the algorithm; weakens — larger keys or outputs restore the margin; included in standard parameters — no action at standard parameter sets; only with superposition queries — not applicable to ordinary deployments._


### NSA's CNSA 2.0 and this inventory

**Not CNSA 2.0 yet. Inventory rows: outside the suite — 23; parameter set to check — 3.**

| Algorithm (parameter set) | Rows | CNSA 2.0 expects |
|---|---|---|
| **Not in CNSA 2.0** | | |
| Poseidon | 8 | SHA-384 or SHA-512 |
| Ed25519 | 5 | ML-DSA-87 (LMS or XMSS for software and firmware signing) |
| BLS12-381 | 3 | ML-DSA-87 (LMS or XMSS for software and firmware signing) |
| SHA-2 (SHA-256) | 3 | SHA-384 or SHA-512 |
| BN254 (alt_bn128) | 1 | ML-DSA-87 (LMS or XMSS for software and firmware signing) |
| ECDSA (P-256) | 1 | ML-DSA-87 (LMS or XMSS for software and firmware signing) |
| ECDSA (secp256k1) | 1 | ML-DSA-87 (LMS or XMSS for software and firmware signing) |
| Keccak-256 | 1 | SHA-384 or SHA-512 |
| **Depends on the parameter set** | | |
| ML-DSA | 2 | in CNSA 2.0: ML-DSA-87 |
| HMAC | 1 | HMAC over SHA-384 or SHA-512 |

_Not judged: 0 row(s) of kinds the suite lists no algorithm for (modes, password hashing, protocols, formats, proof systems); 13 library row(s), since CNSA 2.0 judges algorithms, not packages; 0 row(s) not resolved to the registry._

**Named in NSA's advisory of 2 December 2026.** The advisory asks to record, in particular, DSA, elliptic curves other than P-384 or P-521 for ECDH or ECDSA, EdDSA, deprecated Diffie-Hellman groups and pairing-based cryptography. Inventory rows of those kinds: 11.

| Algorithm (parameter set) | Rows |
|---|---|
| ECDSA (P-256) — ECDH or ECDSA on a curve other than P-384 or P-521 | 1 |
| ECDSA (secp256k1) — ECDH or ECDSA on a curve other than P-384 or P-521 | 1 |
| Ed25519 — EdDSA | 5 |
| BLS12-381 — Pairing-based cryptography | 3 |
| BN254 (alt_bn128) — Pairing-based cryptography | 1 |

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
- bn254: the map of what rests on the BN254 curve is not part of a public report, whether or not the project uses the curve; it is made for the project itself and given to it on request

## 10. Remediation plan / Priorities for 30, 60 and 90 days

### 30 days

| Priority | ID | Action | Type | Closure criteria |
|---|---|---|---|---|
| P2 | QSI-2026-71819 | Upgrade serde_with to a fixed version (3.21.0). | root-cause fix | Dependency scan no longer reports GHSA-7gcf-g7xr-8hxj. |
| P2 | QSI-2026-71820 | Upgrade time to a fixed version (0.3.47). | root-cause fix | Dependency scan no longer reports GHSA-r6v5-fh4h-64xc (CVE-2026-25727, RUSTSEC-2026-0009). |
| P2 | QSI-2026-71816 | Upgrade rand to a fixed version (0.10.1, 0.8.6, 0.9.3). | root-cause fix | Dependency scan no longer reports GHSA-cq8v-f236-94qc (RUSTSEC-2026-0097). |
| P2 | QSI-2026-71821 | Upgrade tracing-subscriber to a fixed version (0.3.20). | root-cause fix | Dependency scan no longer reports GHSA-xwfj-jgwm-7wp5 (CVE-2025-58160, RUSTSEC-2025-0055). |
| P2 | QSI-2026-71814 | Upgrade keccak to a fixed version (0.1.6). | root-cause fix | Dependency scan no longer reports GHSA-3288-p39f-rqpv (RUSTSEC-2026-0012). |
### 60 days

| Priority | ID | Action | Type | Closure criteria |
|---|---|---|---|---|
| P3 | QSI-2026-71802 | Triage RUSTSEC-2026-0387; upgrade crypto-bigint to a fixed version (0.7.6) if it applies. | root-cause fix | Dependency scan no longer reports RUSTSEC-2026-0387, or the triage is recorded. |
| P3 | QSI-2026-71803 | Triage RUSTSEC-2026-0385; upgrade ctutils to a fixed version (0.4.4) if it applies. | root-cause fix | Dependency scan no longer reports RUSTSEC-2026-0385, or the triage is recorded. |
| P3 | QSI-2026-71805 | Triage RUSTSEC-2026-0574; upgrade heapless to a fixed version (0.9.4) if it applies. | root-cause fix | Dependency scan no longer reports RUSTSEC-2026-0574, or the triage is recorded. |
| P3 | QSI-2026-71806 | Triage RUSTSEC-2026-0575; upgrade heapless to a fixed version (0.9.4) if it applies. | root-cause fix | Dependency scan no longer reports RUSTSEC-2026-0575, or the triage is recorded. |
| P3 | QSI-2026-71807 | Triage RUSTSEC-2026-0576; upgrade heapless to a fixed version (0.9.4) if it applies. | root-cause fix | Dependency scan no longer reports RUSTSEC-2026-0576, or the triage is recorded. |
| P3 | QSI-2026-71808 | Triage RUSTSEC-2026-0577; upgrade heapless to a fixed version (0.9.4) if it applies. | root-cause fix | Dependency scan no longer reports RUSTSEC-2026-0577, or the triage is recorded. |
| P3 | QSI-2026-71809 | Triage RUSTSEC-2026-0578; upgrade heapless to a fixed version (0.9.4) if it applies. | root-cause fix | Dependency scan no longer reports RUSTSEC-2026-0578, or the triage is recorded. |
| P3 | QSI-2026-71810 | Triage RUSTSEC-2026-0579; upgrade heapless to a fixed version (0.9.4) if it applies. | root-cause fix | Dependency scan no longer reports RUSTSEC-2026-0579, or the triage is recorded. |
| P3 | QSI-2026-71811 | Triage RUSTSEC-2026-0580; upgrade heapless to a fixed version (0.9.4) if it applies. | root-cause fix | Dependency scan no longer reports RUSTSEC-2026-0580, or the triage is recorded. |
| P3 | QSI-2026-71812 | Triage RUSTSEC-2026-0581; upgrade heapless to a fixed version (0.9.4) if it applies. | root-cause fix | Dependency scan no longer reports RUSTSEC-2026-0581, or the triage is recorded. |
| P3 | QSI-2026-71813 | Triage RUSTSEC-2026-0582; upgrade heapless to a fixed version (0.9.4) if it applies. | root-cause fix | Dependency scan no longer reports RUSTSEC-2026-0582, or the triage is recorded. |
| P3 | QSI-2026-71817 | Triage RUSTSEC-2026-0650; upgrade serde_json to a fixed version (1.0.157) if it applies. | root-cause fix | Dependency scan no longer reports RUSTSEC-2026-0650, or the triage is recorded. |
| P3 | QSI-2026-71818 | Triage RUSTSEC-2026-0659; upgrade serde_json to a fixed version (1.0.156) if it applies. | root-cause fix | Dependency scan no longer reports RUSTSEC-2026-0659, or the triage is recorded. |
| P3 | QSI-2026-71804 | Triage RUSTSEC-2026-0620; upgrade curve25519-dalek to a fixed version (5.1.0) if it applies. | root-cause fix | Dependency scan no longer reports RUSTSEC-2026-0620, or the triage is recorded. |
### 90 days

| Priority | ID | Action | Type | Closure criteria |
|---|---|---|---|---|
| P3 | QSI-2026-71796 | Add Ed25519 (source code) to the cryptographic inventory with an owner and a data-lifetime estimate; design for crypto-agility (algorithm identifiers, configurable providers). | short-term risk reduction | Inventory entry with owner, lifetime and target algorithm exists. |
| P3 | QSI-2026-71797 | Add BN254 (alt_bn128) (source code) to the cryptographic inventory with an owner and a data-lifetime estimate; design for crypto-agility (algorithm identifiers, configurable providers). | short-term risk reduction | Inventory entry with owner, lifetime and target algorithm exists. |
| P3 | QSI-2026-71798 | Add ECDSA (source code) to the cryptographic inventory with an owner and a data-lifetime estimate; design for crypto-agility (algorithm identifiers, configurable providers). | short-term risk reduction | Inventory entry with owner, lifetime and target algorithm exists. |
| P3 | QSI-2026-71799 | Add Ed25519 (source code) to the cryptographic inventory with an owner and a data-lifetime estimate; design for crypto-agility (algorithm identifiers, configurable providers). | short-term risk reduction | Inventory entry with owner, lifetime and target algorithm exists. |
| P3 | QSI-2026-71800 | Add BLS12-381 (source code) to the cryptographic inventory with an owner and a data-lifetime estimate; design for crypto-agility (algorithm identifiers, configurable providers). | short-term risk reduction | Inventory entry with owner, lifetime and target algorithm exists. |
| P4 | QSI-2026-71796 | Plan the move from Ed25519 to ML-DSA (FIPS 204) or SLH-DSA (FIPS 205), in a hybrid/composite form where the ecosystem supports it; the date depends on support in your libraries and protocols and at your counterparties. | root-cause fix | A re-audit finds Ed25519 here only together with a post-quantum algorithm, or not at all. |
| P4 | QSI-2026-71797 | Plan the move from BN254 (alt_bn128) to the post-quantum signature scheme that the network or protocol adopts; the date depends on support in your libraries and protocols and at your counterparties. | root-cause fix | A re-audit finds BN254 (alt_bn128) here only together with a post-quantum algorithm, or not at all. |
| P4 | QSI-2026-71798 | Plan the move from ECDSA to ML-DSA (FIPS 204) or SLH-DSA (FIPS 205), in a hybrid/composite form where the ecosystem supports it; the date depends on support in your libraries and protocols and at your counterparties. | root-cause fix | A re-audit finds ECDSA here only together with a post-quantum algorithm, or not at all. |
| P4 | QSI-2026-71799 | Plan the move from Ed25519 to ML-DSA (FIPS 204) or SLH-DSA (FIPS 205), in a hybrid/composite form where the ecosystem supports it; the date depends on support in your libraries and protocols and at your counterparties. | root-cause fix | A re-audit finds Ed25519 here only together with a post-quantum algorithm, or not at all. |
| P4 | QSI-2026-71800 | Plan the move from BLS12-381 to the post-quantum signature scheme that the network or protocol adopts; the date depends on support in your libraries and protocols and at your counterparties. | root-cause fix | A re-audit finds BLS12-381 here only together with a post-quantum algorithm, or not at all. |
| P4 | QSI-2026-71801 | Replace chrono with a maintained alternative or record why it stays. | root-cause fix | chrono replaced, or the decision recorded. |
| P4 | QSI-2026-71815 | Replace paste with a maintained alternative or record why it stays. | root-cause fix | paste replaced, or the decision recorded. |
### 365 days

| Priority | ID | Action | Type | Closure criteria |
|---|---|---|---|---|
| P4 | QSI-2026-71822 | Plan a second post-quantum foundation for signatures (the uses are listed in the evidence). | root-cause fix | The inventory shows post-quantum algorithms of at least two foundations for signatures, or the reason one is enough is recorded. |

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
2. A. Becker, L. Ducas, N. Gama, T. Laarhoven — New directions in nearest neighbor searching with applications to lattice sieving (SODA 2016; IACR ePrint 2015/1128) — IACR ePrint. <https://eprint.iacr.org/2015/1128> (peer-reviewed article: classical sieving in 2^{0.292n + o(n)})
3. A. Becker, M. Jenkins — Commercial National Security Algorithm (CNSA) Suite 2.0 Profile for TLS 1.3 (draft-becker-cnsa2-tls-profile-06) — IETF Internet-Draft by NSA's Center for Cybersecurity Standards. <https://datatracker.ietf.org/doc/draft-becker-cnsa2-tls-profile/> (Informational draft, revision 06 of 2026-10-30, not an IETF standard; read 2026-12-04. TLS 1.3 or DTLS 1.3 only; TLS_AES_256_GCM_SHA384 first; ML-KEM-1024 (0x0202) the only key exchange a CNSA-compliant server accepts; ML-DSA-87 (0x0906) the only signature, HashML-DSA not permitted; HKDF with SHA-384; no early data; external PSKs only alongside certificates. A connection at TLS 1.2 or lower cannot be CNSA 2.0 compliant.)
4. A. Chailloux, J. Loyer — Lattice sieving via quantum random walks (ASIACRYPT 2021; IACR ePrint 2021/570) — IACR ePrint. <https://eprint.iacr.org/2021/570> (peer-reviewed article: 2^{0.2570d + o(d)}, previously 2^{0.2653d + o(d)} (Laarhoven))
5. A. Chailloux, M. Naya-Plasencia, A. Schrottenloher — An Efficient Quantum Collision Search Algorithm and Implications on Symmetric Cryptography (ASIACRYPT 2017; IACR ePrint 2017/847) — IACR ePrint. <https://eprint.iacr.org/2017/847> (peer-reviewed article: Õ(2^{2n/5}) time, O(n) qubits, Õ(2^{n/5}) classical memory)
6. Anthropic — Four papers on lattices: a Lean 4 formalization (formal-math/lattices) — Anthropic. <https://github.com/anthropics/formal-math/tree/main/lattices> (research artifact (2026-11-30, read 2026-12-01): quasi-polynomial quantum algorithms for integral and module lattices, including search Module-LWE for every fixed rank as the ring degree grows; stated as not practical for the ML-KEM and ML-DSA parameter sets)
7. C. Chevignard, P.-A. Fouque, A. Schrottenloher — Reducing the Number of Qubits in Quantum Discrete Logarithms on Elliptic Curves (IACR ePrint 2026/280) — IACR ePrint. <https://eprint.iacr.org/2026/280> (revision of a EUROCRYPT 2026 paper: 3.12n + o(n) qubits; for n = 256, 1193 qubits and 22 runs of 2^38.98 Toffoli gates)
8. C. Gidney, M. Ekerå — How to factor 2048 bit RSA integers in 8 hours using 20 million noisy qubits (Quantum 5, 433) — Quantum. <https://doi.org/10.22331/q-2021-04-15-433> (peer-reviewed article (2021): 10^-3 gate error, 1 µs cycle, 10 µs reaction time)
9. C. Zalka — Grover's quantum searching algorithm is optimal (Phys. Rev. A 60, 2746, 1999; arXiv:quant-ph/9711070) — APS. <https://doi.org/10.1103/PhysRevA.60.2746> (peer-reviewed article: optimal for any success probability; parallel search gains no more than splitting the space)
10. CIRG — Initial Assessment of Anthropic's Findings on Lattice Cryptography (statement 1) — Cryptography Incident Review Group. <https://cirg.org/statements/1/> (statement (2026-11-30, read 2026-12-01): a quantum quasi-polynomial-time attack on some module-lattice problems is asymptotic and far costlier than known attacks on ML-KEM and ML-DSA; no classical improvement and no quantum improvement on unstructured lattices; recommends continuing the migration, the highest security level each application supports, hybrids of different mathematical foundations, agility, and standardising more diverse public-key designs)
11. CNSS Policy 15: Use of Public Standards for Secure Information Sharing (March 2025) — Committee on National Security Systems. <https://www.cnss.gov/CNSS/issuances/Policies.cfm> (national policy that makes CNSA binding on National Security Systems, released 2025-03-04 (date from nsa.gov's Post-Quantum Cybersecurity Resources page). As NSA's FAQ v2.2 and its advisory of 2026-12-02 restate it: CNSA 2.0 in new NSS acquisitions from 2027-01-01 unless otherwise noted, equipment that cannot support CNSA 2.0 phased out by 2030-12-31, CNSA 2.0 mandated by 2031-12-31; earlier waivers revoked. The policy text itself was not read by QSI.)
12. CRYSTALS-Kyber — Algorithm Specifications and Supporting Documentation (round 3, 2021-08-04) — CRYSTALS team. <https://pq-crystals.org/kyber/data/kyber-specification-round3-20210804.pdf> (NIST round-3 submission: core-SVP cost 2^{0.292β} classical, 2^{0.265β} quantum; Kyber768 166 quantum bits)
13. Common Vulnerability Scoring System v3.1: Specification Document — FIRST. <https://www.first.org/cvss/v3.1/specification-document> (final)
14. D. J. Bernstein — Cost analysis of hash collisions: Will quantum computers make SHARCS obsolete? (2009) — cr.yp.to. <https://cr.yp.to/hash/collisioncost-20090823.pdf> (paper dated 2009-08-23)
15. D. Litinski — How to compute a 256-bit elliptic curve private key with only 50 million Toffoli gates (arXiv:2306.08585) — arXiv. <https://arxiv.org/abs/2306.08585> (preprint (2023-06-14): 6000 modules × 1152 physical qubits, one key per 10 minutes under its architecture assumptions)
16. F. Valsorda — What to Make of the NSA Advisory — words.filippo.io. <https://words.filippo.io/nsa-advisory/> (expert reading of 2026-12-02 (re-affirmed 2026-12-04) that quotes the advisory: 256-bit elliptic curves (P-256, Curve25519/X25519/Ed25519) are likely broken or much weaker than thought; RSA and P-384 an interim; ML-KEM and ML-DSA fine. An interpretation: NSA has not named the affected algorithms)
17. FIPS 203 — Module-Lattice-Based Key-Encapsulation Mechanism Standard (ML-KEM) — NIST. <https://csrc.nist.gov/pubs/fips/203/final> (final (August 2024))
18. FIPS 204 — Module-Lattice-Based Digital Signature Standard (ML-DSA) — NIST. <https://csrc.nist.gov/pubs/fips/204/final> (final (August 2024))
19. FIPS 205 — Stateless Hash-Based Digital Signature Standard (SLH-DSA) — NIST. <https://csrc.nist.gov/pubs/fips/205/final> (final (August 2024))
20. G. Brassard, P. Høyer, A. Tapp — Quantum Algorithm for the Collision Problem (LATIN '98; arXiv:quant-ph/9705002) — Springer / arXiv. <https://arxiv.org/abs/quant-ph/9705002> (peer-reviewed article: collisions of r-to-one functions in O((N/r)^{1/3}) expected evaluations)
21. J. Proos, C. Zalka — Shor's discrete logarithm quantum algorithm for elliptic curves (Quantum Inf. Comput. 3(4), 2003; arXiv:quant-ph/0301141) — Quantum Information & Computation. <https://doi.org/10.26421/QIC3.4-3> (peer-reviewed article)
22. L. K. Grover — A fast quantum mechanical algorithm for database search (STOC 1996) — ACM. <https://doi.org/10.1145/237814.237866> (peer-reviewed article)
23. M. Amy et al. — Estimating the cost of generic quantum pre-image attacks on SHA-2 and SHA-3 (SAC 2016; arXiv:1603.09383) — Springer / arXiv. <https://arxiv.org/abs/1603.09383> (peer-reviewed article: SHA-256 about 2^153.8 surface-code cycles on 2^12.6 logical qubits; SHA3-256 about 2^146.5 cycles on 2^20)
24. M. Cain et al. — Shor's algorithm is possible with as few as 10,000 reconfigurable atomic qubits (arXiv:2603.28627) — arXiv. <https://arxiv.org/abs/2603.28627> (preprint (2026-03-30): P-256 in a few days with 26,000 physical neutral-atom qubits; RSA-2048 one to two orders of magnitude longer)
25. M. Ekerå, J. Gärtner — A high-level comparison of state-of-the-art quantum algorithms for breaking asymmetric cryptography (arXiv:2405.14381) — arXiv. <https://arxiv.org/abs/2405.14381> (preprint (2024-05-23): Regev-style algorithms show no overall advantage yet for cryptographic RSA and finite-field sizes)
26. M. Jenkins, A. Becker — CNSA Suite 2.0 Profile for Certificates and Certificate Revocation Lists (draft-jenkins-cnsa2-pkix-profile-08) — IETF Internet-Draft by NSA's Center for Cybersecurity Standards. <https://datatracker.ietf.org/doc/draft-jenkins-cnsa2-pkix-profile/> (Informational draft, revision 08 of 2026-12-02; read 2026-12-04. NSA selected ML-DSA-87 and ML-KEM-1024 from NIST's post-quantum standards; with SHA-384 (preferred) or SHA-512, AES-256 and LMS/XMSS they make up CNSA 2.0. Certificates are signed with ML-DSA-87; HashML-DSA is not permitted.)
27. M. Mosca — Cybersecurity in an Era with Quantum Computers: Will We Be Ready? (IEEE Security & Privacy, 2018) — IEEE. <https://doi.org/10.1109/MSP.2018.3761723> (peer-reviewed article; source of the x + y > z migration inequality)
28. M. Roetteler, M. Naehrig, K. Svore, K. Lauter — Quantum resource estimates for computing elliptic curve discrete logarithms (ASIACRYPT 2017) — IACR / arXiv. <https://arxiv.org/abs/1706.06752> (peer-reviewed article: at most 9n + 2⌈log2 n⌉ + 10 qubits and 448 n^3 log2 n + 4090 n^3 Toffoli gates)
29. NIAP Policy Letter #33 — CNSA transition for Common Criteria evaluations — National Information Assurance Partnership (NIAP). <https://www.niap-ccevs.org/Policy/policy-ltr-33.pdf> (as summarised by atsec on 2026-09-04 (QSI could not fetch the letter): from 2027-01-01 NIAP accepts into evaluation only products at least CNSA 1.0 compliant (non-compliant ones not posted after 2027-07-01); from 2028-01-01 only products CNSA 2.0 compliant for every cryptographic function (non-compliant ones not posted after 2029-01-01))
30. NIST IR 8545 — Status Report on the Fourth Round of the NIST PQC Standardization Process — NIST. <https://csrc.nist.gov/pubs/ir/8545/final> (final (March 2025): HQC selected; BIKE and Classic McEliece no longer under consideration in the current process)
31. NIST IR 8547 — Transition to Post-Quantum Cryptography Standards — NIST. <https://csrc.nist.gov/pubs/ir/8547/final> (final (2026-10-27; the initial public draft of November 2024 is obsoleted). Tables 2 and 4: ECDSA, EdDSA and RSA signatures, finite-field and elliptic-curve DH and MQV, and RSA key establishment are deprecated after 2030 and disallowed after 2035 at every key size — the draft deprecated only the 112-bit level. A composite (hybrid) key establishment stays FIPS 140-validatable while one input comes from an approved scheme. Repeats the federal deadlines of OMB M-26-15: post-quantum key establishment by 2030-12-31 and signatures by 2031-12-31 for high value assets and high impact systems)
32. NIST — Post-Quantum Cryptography Standardization: Evaluation Criteria, Security (Call for Proposals, Section 4.A.5) — NIST. <https://csrc.nist.gov/Projects/Post-Quantum-Cryptography/Post-Quantum-Cryptography-Standardization/Evaluation-Criteria/Security-(Evaluation-Criteria)> (security categories: AES-128 key search 2^170/MAXDEPTH quantum gates, AES-192 2^233/MAXDEPTH, AES-256 2^298/MAXDEPTH; MAXDEPTH 2^40–2^96)
33. NSA — Announcing the Commercial National Security Algorithm Suite 2.0 (U/OO/194427-22, PP-22-1338, Ver. 1.0) — NSA. <https://media.defense.gov/2025/May/30/2003728741/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS.PDF> (cybersecurity advisory for U.S. National Security Systems; the file at this 2025 address carries the September 2022 Ver. 1.0 text (PP-22-1338). Read in full on 2026-12-07 from a copy the owner saved (automated download is refused). Table IV: AES-256, CRYSTALS-Kyber and -Dilithium at Level V (now ML-KEM-1024 and ML-DSA-87), SHA-384 or SHA-512, and LMS and XMSS for signing firmware and software ('All parameters approved for all classification levels', LMS 'SHA256/192 recommended'; 'all NIST SP 800-208 algorithms are approved for this use case', with SP 800-208's state management and signing in hardware; the FAQ v2.2 of October 2026 narrows this: 'The multi-tree algorithms HSS and XMSSMT are not allowed'). Table V, CNSA 1.0: AES-256, ECDH and ECDSA over P-384, SHA-384, DH and RSA with a 3072-bit minimum modulus. Per-category transition dates (signing 2025/2030; browsers, servers and cloud 2025/2033; networking 2026/2030; operating systems 2027/2033; niche equipment 2030/2033; custom and legacy replaced by 2033; complete by 2035), which CNSS Policy 15 of 2025 overtakes: CNSA 2.0 mandated by 31 December 2031 (FAQ v2.2). Footnote 1: hybrid solutions 'may be allowed or required due to protocol standards, product availability, or interoperability requirements', but CNSA 2.0 algorithms become mandatory to select. 'Using any cryptographic algorithms the National Manager did not approve is generally not allowed, and requires a waiver.')
34. NSA — Immediate Actions to Push Toward Post-Quantum (Cybersecurity Advisory PP-26-4956) — NSA. <https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF> (cybersecurity advisory of 2026-12-02 for National Security Systems, the Department of War and the Defense Industrial Base, cleared for broad release. Six actions: inventory; TLS 1.3 with post-quantum settings ('If needing a hybrid key exchange, configure according to IETF RFC 10024'); CAs and roots for the new algorithms ('RSA 3K or P-384 as the base size for roots', 2K only for legacy support); re-issued certificates, PKI and code signing; vendor updates; isolation and traffic monitoring, with CNSA 1.0 as the interim where CNSA 2.0 cannot run yet. The inventory is to flag 'algorithms not approved in CNSA 2.0 or CNSA 1.0 (e.g., DSA, elliptic curves other than P-384 or P-521 for ECDH or ECDSA, EdDSA, deprecated Diffie-Hellman groups, pairing-based cryptography)', and weaker curves and 'deprecated DH options (e.g., IKE groups 22-24)' are to be removed from preferences. Names no affected algorithm. Its appendix repeats CNSS Policy 15's tables: CNSA 2.0 (ML-DSA-87 'in any use case, including signing firmware and software'; LMS and XMSS; SHA3-384 or SHA3-512 'for internal hardware functionality only') and CNSA 1.0 (ECDH and ECDSA over P-384 only). Read in full on 2026-12-07 from a copy the owner saved (automated download is refused).)
35. NSA — NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems — NSA. <https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/> (press release of 2026-12-02, read 2026-12-07: 'Frontier SI companies have engaged with the U.S. government to responsibly disclose recent discoveries that impact the security of some cryptographic systems currently in use'; firmware signatures and hardware roots of trust first; CNSA 2.0 in acquisitions; inventory, assess risk, triage and implement)
36. NSA — The Commercial National Security Algorithm Suite 2.0 and Quantum Computing FAQ (Ver. 2.2, U/OO/6072712-26, PP-26-3194) — NSA. <https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0__FAQ_v2.2.PDF> (October 2026 (PDF dated 2026-10-13), the version NSA's advisory of 2026-12-02 cites; read in full on 2026-12-07 from a copy the owner saved (automated download is refused). Only single-tree LMS and XMSS ('The multi-tree algorithms HSS and XMSSMT are not allowed'), LMS SHA-256/192 preferred, signers CMVP-validated, verifiers CAVP; SLH-DSA 'not approved for any use in NSS'; validated ML-DSA for all signing uses, HashML-DSA not allowed, external mu fine; SHA3-384/512 only for integrity checks inside hardware, SHA-3 and SHAKE not general-purpose; no FN-DSA, no Ascon; hybrids not required, and NSS PKI without composite certificates. CNSS Policy 15's dates: new acquisitions CNSA 2.0 from 1 January 2027, no new product with a non-quantum-resistant burned-in root of trust from 2027, NIAP archiving from late 2027, equipment that cannot support CNSA 2.0 phased out by 31 December 2030, CNSA 2.0 mandated by 31 December 2031. Cryptocurrencies are 'typically not considered NSS' and 'may choose whether to follow NSA public guidance'.)
37. OSV advisory GHSA-3288-p39f-rqpv — OSV.dev. <https://osv.dev/vulnerability/GHSA-3288-p39f-rqpv> (modified 2026-09-10T03:50:59.332505686Z)
38. OSV advisory GHSA-7gcf-g7xr-8hxj — OSV.dev. <https://osv.dev/vulnerability/GHSA-7gcf-g7xr-8hxj> (modified 2026-09-10T03:51:10.897685062Z)
39. OSV advisory GHSA-cq8v-f236-94qc — OSV.dev. <https://osv.dev/vulnerability/GHSA-cq8v-f236-94qc> (modified 2026-09-10T03:50:43.958966498Z)
40. OSV advisory GHSA-r6v5-fh4h-64xc — OSV.dev. <https://osv.dev/vulnerability/GHSA-r6v5-fh4h-64xc> (modified 2026-09-10T03:50:35.583241382Z)
41. OSV advisory GHSA-xwfj-jgwm-7wp5 — OSV.dev. <https://osv.dev/vulnerability/GHSA-xwfj-jgwm-7wp5> (modified 2026-09-10T03:50:27.766863705Z)
42. OSV advisory RUSTSEC-2024-0436 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2024-0436> (modified 2026-01-27T22:03:15.694766Z)
43. OSV advisory RUSTSEC-2026-0385 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0385> (modified 2026-10-23T08:30:02.389575143Z)
44. OSV advisory RUSTSEC-2026-0387 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0387> (modified 2026-12-04T13:45:02.302441111Z)
45. OSV advisory RUSTSEC-2026-0543 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0543> (modified 2026-11-17T10:15:02.344223779Z)
46. OSV advisory RUSTSEC-2026-0574 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0574> (modified 2026-11-19T09:00:03.915405109Z)
47. OSV advisory RUSTSEC-2026-0575 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0575> (modified 2026-11-19T09:00:04.331392862Z)
48. OSV advisory RUSTSEC-2026-0576 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0576> (modified 2026-11-19T09:00:03.918246184Z)
49. OSV advisory RUSTSEC-2026-0577 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0577> (modified 2026-11-19T09:00:04.328496490Z)
50. OSV advisory RUSTSEC-2026-0578 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0578> (modified 2026-11-19T09:00:04.321872625Z)
51. OSV advisory RUSTSEC-2026-0579 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0579> (modified 2026-11-19T09:00:03.915731439Z)
52. OSV advisory RUSTSEC-2026-0580 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0580> (modified 2026-11-19T09:00:04.526645559Z)
53. OSV advisory RUSTSEC-2026-0581 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0581> (modified 2026-11-19T09:00:03.911566789Z)
54. OSV advisory RUSTSEC-2026-0582 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0582> (modified 2026-11-19T09:00:04.317864790Z)
55. OSV advisory RUSTSEC-2026-0620 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0620> (modified 2026-11-29T16:45:02.223195995Z)
56. OSV advisory RUSTSEC-2026-0650 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0650> (modified 2026-12-07T09:45:02.269115236Z)
57. OSV advisory RUSTSEC-2026-0659 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0659> (modified 2026-12-08T08:30:07.106567580Z)
58. P. W. Shor — Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer (SIAM J. Comput., 1997) — SIAM. <https://doi.org/10.1137/S0097539795293172> (peer-reviewed article)
59. R. Babbush et al. — Securing Elliptic Curve Cryptocurrencies against Quantum Vulnerabilities: Resource Estimates and Mitigations (arXiv:2603.28846) — arXiv. <https://arxiv.org/abs/2603.28846> (preprint (2026-03-30, v2 2026-04-15): 256-bit ECDLP with < 1200 logical qubits and < 90 M Toffoli gates (or < 1450 and < 70 M); < 500,000 physical qubits at 10^-3 error, minutes)
60. S. Jaques, M. Naehrig, M. Roetteler, F. Virdia — Implementing Grover oracles for quantum key search on AES and LowMC (EUROCRYPT 2020; arXiv:1910.01700) — Springer / arXiv. <https://arxiv.org/abs/1910.01700> (peer-reviewed article: lower cost estimates for the AES key searches that define the NIST categories)

## Appendices: Cryptographic inventory

By origin: dependency manifests 13 (0 Shor-breakable) · own code 26 (11 Shor-breakable).

| Algorithm | Parameter | Library | Quantum status | Classical status | Count | Locations | Examples |
|---|---|---|---|---|---|---|---|
| HMAC |  |  | reduced margin (Grover), approved | acceptable | 1 | 1 | soroban-env-host/src/crypto/mod.rs:14 |
| Keccak-256 | Keccak-256 |  | Grover: acceptable to NIST, below ECCG/ANSSI guidance | acceptable | 1 | 1 | soroban-env-host/src/crypto/mod.rs:18 |
| Poseidon |  |  | Grover: acceptable to NIST, below ECCG/ANSSI guidance | acceptable | 8 | 8 | soroban-env-host/src/crypto/mod.rs:5; soroban-env-host/src/crypto/poseidon/mod.rs:6; soroban-env-host/src/crypto/poseidon/poseidon.rs:4 |
| SHA-2 | SHA-256 |  | Grover: acceptable to NIST, below ECCG/ANSSI guidance | acceptable | 3 | 3 | soroban-env-host/src/crypto/bls12_381.rs:27; soroban-env-host/src/crypto/mod.rs:17; soroban-env-host/src/host/lifecycle.rs:2 |
| Crypto library | 0.13.2 | p256 (RustCrypto elliptic curves) | n/a | acceptable | 2 | 2 | Cargo.lock; soroban-env-host/Cargo.toml |
| Crypto library | 0.13.4 | k256 (RustCrypto elliptic curves) | n/a | acceptable | 1 | 1 | Cargo.lock |
| Crypto library | 0.16.9 | ecdsa (RustCrypto ecdsa) | n/a | acceptable | 1 | 1 | Cargo.lock |
| Crypto library | 2.1.1 | ed25519-dalek (ed25519-dalek) | n/a | acceptable | 1 | 1 | Cargo.lock |
| Crypto library | 4.1.3 | curve25519-dalek (ed25519-dalek) | n/a | acceptable | 1 | 1 | Cargo.lock |
| Crypto library | 0.13.1 | k256 (RustCrypto elliptic curves) | n/a | acceptable | 1 | 1 | soroban-env-host/Cargo.toml |
| Crypto library | 0.13.3 | k256 (RustCrypto elliptic curves) | n/a | acceptable | 1 | 1 | soroban-env-host/Cargo.toml |
| Crypto library | 0.16.7 | ecdsa (RustCrypto ecdsa) | n/a | acceptable | 1 | 1 | soroban-env-host/Cargo.toml |
| Crypto library | 2.0.0 | ed25519-dalek (ed25519-dalek) | n/a | acceptable | 1 | 1 | soroban-env-host/Cargo.toml |
| Crypto library | >=4.1.3 | curve25519-dalek (ed25519-dalek) | n/a | acceptable | 1 | 1 | soroban-env-host/Cargo.toml |
| ML-DSA |  |  | post-quantum | acceptable | 2 | 2 | soroban-env-host/src/crypto/ml_dsa.rs:21; soroban-env-host/src/host.rs:3503 |
| PQC library | 0.1.1 | ml-dsa (RustCrypto post-quantum crates) | post-quantum | acceptable | 2 | 2 | Cargo.lock; soroban-env-host/Cargo.toml |
| BLS12-381 |  |  | vulnerable (Shor) | acceptable | 3 | 3 | soroban-env-host/src/crypto/bls12_381.rs; soroban-env-host/src/crypto/mod.rs:23; soroban-env-host/src/host.rs:3415 |
| BN254 (alt_bn128) |  |  | vulnerable (Shor) | deprecated | 1 | 1 | soroban-env-host/src/crypto/bn254.rs:4 |
| ECDSA | P-256 |  | vulnerable (Shor) | acceptable | 1 | 1 | soroban-env-host/src/crypto/mod.rs:102 |
| ECDSA | secp256k1 |  | vulnerable (Shor) | acceptable | 1 | 1 | soroban-env-host/src/crypto/mod.rs:218 |
| Ed25519 | Ed25519 |  | vulnerable (Shor) | acceptable | 5 | 5 | soroban-env-host/src/builtin_contracts/stellar_asset_contract/metadata.rs:158; soroban-env-host/src/crypto/mod.rs:39; soroban-env-host/src/events/mod.rs:30 |

_Long lists are grouped here; the full per-file list is in the JSON report, signed with the same key._

## Appendices: Input files

| File | Size | SHA-256 | Redactions |
|---|---|---|---|
| .cargo/config.toml | 6685 | `deaae172a164fb2ba5bfa0e6b3658fc8ef043a348c861936762a8a210c213ca0` | 0 |
| Cargo.lock | 66997 | `8004e3b6495cf7791937bff1131e216c8998def149562f66e2cf431ed99d3995` | 0 |
| Cargo.toml | 1714 | `d24c948dc1b2ed4c0bd856c41493867d866a4b4965b640ad6315db9716347152` | 0 |
| Makefile | 1610 | `73c8ff2762b6490f992546c9914733620bcd680cc91d79af036a1e190b8b31dc` | 0 |
| rust-toolchain.toml | 369 | `a93034bc4702710436624ddc42e89325be59ebc8e584e7c58b9b6c00fc2d3b2d` | 0 |
| soroban-builtin-sdk-macros/Cargo.toml | 554 | `e2e52a67795c6540896ee63bfaf72c0b52ad318e78ca7028a1b02e961d8ff063` | 0 |
| soroban-builtin-sdk-macros/src/derive_fn.rs | 2815 | `627430878da696e94b872adc29d71390e866277ee7acf6c1b42e7cdd2ccf15a0` | 0 |
| soroban-builtin-sdk-macros/src/derive_type.rs | 8525 | `459416267127d646b9d105c16c046b210eeb22cd4c482511f268d8396120f215` | 0 |
| soroban-builtin-sdk-macros/src/lib.rs | 1734 | `7120a6c227f456234536bfef7c7f9d82918a8c89d8c25f3f16eaccc404a79aad` | 0 |
| soroban-env-common/Cargo.toml | 1521 | `07a820c9c891a409cbe763dfbdb2321d0103fa844ffc2bdefaffaed275a7f2be` | 0 |
| soroban-env-common/build.rs | 99 | `818b5844721186dd913412974faaff4bb45954e41b2cedeecb4b0a5ddcf90b35` | 0 |
| soroban-env-common/src/bytes.rs | 3066 | `768838872830e2352670e97ad9d9313c24db0efb8854847474739ed33c7c5735` | 0 |
| soroban-env-common/src/compare.rs | 7518 | `a61b9a80f87ee4b47ec8fb731fe2352ab4152941de87c0c3a4d4d032fa2f155e` | 0 |
| soroban-env-common/src/convert.rs | 19786 | `0ec5cb77ee4849bd270ce7ad629c793e921246f7f26e9c5d12bc6f412214b5ab` | 0 |
| soroban-env-common/src/env.rs | 18735 | `d2b81cd30de3099dc714503c6d87904b38d76e5da23a70c33dc9a36e9ead3150` | 0 |
| soroban-env-common/src/error.rs | 15600 | `efd9f516f411d55dd01a22e33f3418068d82c715290382e98a5cba4f58bdc46e` | 0 |
| soroban-env-common/src/hash.rs | 1501 | `15c9e63948d9ce9486581659f1aea95a08eb849416500a0a096f8d9d11ec1350` | 0 |
| soroban-env-common/src/lib.rs | 4018 | `57665754a7a74c76b2f6c90a6f846e45d917eec2b48427f7c606fb8049cf74d2` | 0 |
| soroban-env-common/src/meta.rs | 3279 | `4cd2287db41b82d68928def2b71ad815c1cf3e3ea5efafe8e4f02b9392001c31` | 0 |
| soroban-env-common/src/num.rs | 14398 | `9242b8a3eeb918cbc602ecbb6e185b3d8bc6cacf27bb50d35c7aad767de5ff0c` | 0 |
| soroban-env-common/src/object.rs | 6008 | `8241f6640f0fb0f0fa875fce49490d0fe8247c682a6eeee37391f2d93a4ec8a7` | 0 |
| soroban-env-common/src/option.rs | 907 | `870a61869cabc46e32f50c93605686f4d66f1952bf89f596b8fbfdcaf5deb38e` | 0 |
| soroban-env-common/src/result.rs | 1261 | `d3210db790113cf7950e76c15492358ca9a469159f8dee2c27c2dee91228c4b0` | 0 |
| soroban-env-common/src/storage_type.rs | 1474 | `056d61661c117c628f61dbc1307aa76a72254c69be680d9508f9e5598a977bc0` | 0 |
| soroban-env-common/src/string.rs | 2036 | `13ec3079a2f66e4affb3ecdeba15134f2941ef05076f544a195736dbd64bf8e9` | 0 |
| soroban-env-common/src/symbol.rs | 21593 | `8c11e956065de27f8d67d55eab1fdfacc515d31c57c3e8e30baa5d905d30d68d` | 0 |
| soroban-env-common/src/tuple.rs | 4295 | `fed0d299699f9ad2f429f68199534af4b319cfbc960dfdf488e9dc943fae95ad` | 0 |
| soroban-env-common/src/val.rs | 31320 | `c236111a028b7dcde91dfc1e816ed22f5eabe94b95499d03fccf089a73b6ef8e` | 0 |
| soroban-env-common/src/vmcaller_env.rs | 11627 | `ea4fba3d54f89bdaacb93ba6132955f6b9fb4d78e4d07890adee5cdb6f6da1d8` | 0 |
| soroban-env-common/src/wrapper_macros.rs | 12097 | `0228b5e35382d4dbca4b760f3f6a57d0a7ecbb9ffa897f16d445c82ce6e63e93` | 0 |
| soroban-env-guest/Cargo.toml | 625 | `65d7195e1ef69e1cba7c6aabd96072fe37482f0b1c7ecaeb17e17cc38b2ab937` | 0 |
| soroban-env-guest/src/guest.rs | 16376 | `d837794209e6f0cd20b4ee4de10dd2019417577fab6c6f4866da0397a6add69b` | 0 |
| soroban-env-guest/src/lib.rs | 561 | `b34cdc92dbf3880bd463d0c82b7df5866ac88d74b8bc42d8a9321eb9104dcfdf` | 0 |
| soroban-env-host/Cargo.toml | 5123 | `10866901b8a2f16b1876dd7e80ac5cb1c3b08339c6883f76a83c5cfa72a39e87` | 0 |
| soroban-env-host/build.rs | 283 | `f90c468c4ab2735a8edeca9f82ca31cf327a27fd8baf47f7417dab8653151005` | 0 |
| soroban-env-host/src/auth.rs | 129016 | `8307d3aeaf9c1a7c8199d2107714aff9c298ae299475ec4470ad28ead446e91b` | 0 |
| soroban-env-host/src/bin/main.rs | 1615 | `499367447384bdebd2654a72fe3f3f916e523762b2442e1b8417ea7d98d49e9f` | 0 |
| soroban-env-host/src/budget.rs | 64867 | `2ce3d7ba5c0c1ad1593a4e76c2ab1b7d88d5aede0501e875dd99902f8346fe80` | 0 |
| soroban-env-host/src/budget/dimension.rs | 8056 | `14d8a99a08a0844636e62d66a77e15d9a215929a65bc062777730f88ce532bfe` | 0 |
| soroban-env-host/src/budget/limits.rs | 4658 | `0080964f53ec49d2df64306354887cc5565b2628584e64548126a4b95e2eca1e` | 0 |
| soroban-env-host/src/budget/model.rs | 5668 | `70c47d818a27c286180e758280590839971b0cb071f227d33f96f2e935bcc3c7` | 0 |
| soroban-env-host/src/budget/util.rs | 7351 | `2e16740c47331fe2c88aad6bf3f80ede095f0259e5517cf3ff848a242495a6f9` | 0 |
| soroban-env-host/src/budget/wasmi_helper.rs | 5257 | `72c4869ce8a190b7afb82091692330700c6f43ba984164815d95ca3c1d62b6b3` | 0 |
| soroban-env-host/src/builtin_contracts.rs | 560 | `f0bd26290068aff0d567b8e950c3abd9545b9f6fbb50a521001e21f9b3a7ed1e` | 0 |
| soroban-env-host/src/builtin_contracts/account_contract.rs | 9242 | `7af518b93ec3124d9b38a67a8272e73a7f5af6a5f495e612d08fec87416aad3c` | 0 |
| soroban-env-host/src/builtin_contracts/base_types.rs | 14101 | `a66d54af8360d2c950f469f7aceb2a5ebb805e716b94b687dc15f366c0900f7d` | 0 |
| soroban-env-host/src/builtin_contracts/common_types.rs | 3474 | `e70a1ef6507838259fba577aefb9add282e7fe108ea4c98fa79d4b4af50f7348` | 0 |
| soroban-env-host/src/builtin_contracts/contract_error.rs | 1099 | `f763a1979d169c8df77ece0426b40a29686435b9b5da466243de60fd005761db` | 0 |
| soroban-env-host/src/builtin_contracts/invoker_contract_auth.rs | 6122 | `f3ae7c92ba3f2e9b80cfee73b1b6eba1b3edffbf2c7d92ee1ec649f618617690` | 0 |
| soroban-env-host/src/builtin_contracts/stellar_asset_contract.rs | 248 | `944142447b113d671f1e47dc8a2d8191ef4ff11167b793f2a4c2f4d72efc8e4f` | 0 |
| soroban-env-host/src/builtin_contracts/stellar_asset_contract/admin.rs | 704 | `ad70748dab976704bdf5fa87dfe30c0746280a24eb46c36a9c102aeb1f11980d` | 0 |
| soroban-env-host/src/builtin_contracts/stellar_asset_contract/allowance.rs | 5164 | `9bb65ada40aa4430359eb27a7e77aed2d90d7d7316e48b99dda71540eecb2fe3` | 0 |
| soroban-env-host/src/builtin_contracts/stellar_asset_contract/asset_info.rs | 3092 | `9a0583a6bec016f2822bc357baa2cce81c8e4ad3077fd8d5e2100172c0b22def` | 0 |
| soroban-env-host/src/builtin_contracts/stellar_asset_contract/balance.rs | 39345 | `671ea7ffb78b3c59b97ce417fac9cb5b4a6c8af5a592d8d51bd0b8a344108d29` | 0 |
| soroban-env-host/src/builtin_contracts/stellar_asset_contract/contract.rs | 14110 | `5fe6f53f7da37861501ae6e6205907f3473679a8cabe1eca61759d50210e997a` | 0 |
| soroban-env-host/src/builtin_contracts/stellar_asset_contract/event.rs | 4403 | `125cc56ff663883f629520b9ea1fc1978527c61b86867063cd57cba7730b211c` | 0 |
| soroban-env-host/src/builtin_contracts/stellar_asset_contract/metadata.rs | 6992 | `12ca5219bd19e98b81880a01e5fe99bfffaf1c5d283371bff34961763ac00331` | 0 |
| soroban-env-host/src/builtin_contracts/stellar_asset_contract/public_types.rs | 1318 | `84834c2fec3c9763ba73d89fdd44db86da9a35400e82401cd5ba04ed03874026` | 0 |
| soroban-env-host/src/builtin_contracts/stellar_asset_contract/storage_types.rs | 1113 | `655a0cec594b78db2eeccabfe03e27f2ae0537c65729e456b604cbbdb579f298` | 0 |
| soroban-env-host/src/builtin_contracts/storage_utils.rs | 362 | `216d16572291ac021fd3ee7a0ce6d4b1810f8dbee07fc2791bbf32236a75ed10` | 0 |
| soroban-env-host/src/crypto/bls12_381.rs | 31382 | `1d75840927326348ef2e75c4e0c8d40106187e942eae5aa6b8a767bd7f4083f2` | 0 |
| soroban-env-host/src/crypto/bn254.rs | 22741 | `91d5f195e217783d883732c31e1ce33c318c553663bfcd299805b88b61c94885` | 0 |
| soroban-env-host/src/crypto/metered_scalar.rs | 8459 | `b84d9c5e689fd4055ec2de080d3a3c84088943c49d1920bff296d9240f1f833e` | 0 |
| soroban-env-host/src/crypto/ml_dsa.rs | 9649 | `106302dab96ec9e9f99551b8b138a585b99bb86982fac5715ff37b99f18d4201` | 0 |
| soroban-env-host/src/crypto/mod.rs | 16449 | `cdfde68a22e3fc0acf01d44d0efd9024c1d46802bc1ebf88c1ca3bdac6994af9` | 0 |
| soroban-env-host/src/crypto/poseidon/mod.rs | 915 | `a4fc963a5c1761ea73004b2906789078d4eec801d10f63e11c76930a95742ae7` | 0 |
| soroban-env-host/src/crypto/poseidon/poseidon.rs | 4398 | `5846c5e04d6bf324f3acf731886de138f0b0885d56231ffd5894267a4979b13e` | 0 |
| soroban-env-host/src/crypto/poseidon/poseidon2.rs | 11235 | `7a56d57770d361a570eb485ee8631268ddeade991566f5383b8f99d715ab926e` | 0 |
| soroban-env-host/src/crypto/poseidon/poseidon2_params.rs | 4136 | `6af419d0ef7e91cea5a67c0a158fbe72111a50e3fd46ef9fad2be03528f57c48` | 0 |
| soroban-env-host/src/crypto/poseidon/poseidon_params.rs | 3957 | `32820b7efefe8f1e3260f5fd710e5e32f3f6cdc865952cf1584dfb638eb9c5bb` | 0 |
| soroban-env-host/src/crypto/poseidon/utils.rs | 1188 | `ad887f21baf85f2221d85818720c5b0705f1b15ca9e4dc52225e38b52685d158` | 0 |
| soroban-env-host/src/e2e_invoke.rs | 50421 | `3ae8d07e58e898ec8144c5127bc3435427d45591fd72c04ca6fe747f66ea0de4` | 0 |
| soroban-env-host/src/events/diagnostic.rs | 5750 | `a66118d5747c50c89b1c7e1fa859b6b43b91f10add59353f274b115e3a171776` | 0 |
| soroban-env-host/src/events/internal.rs | 11050 | `44c6828241d86a89af619d88026b57b38a7915632a8d163716c4afe9ac6743be` | 0 |
| soroban-env-host/src/events/mod.rs | 10348 | `8e8c489af9b03c9783bc9e396e6bd3fbd9d88b26e53ef345c77756af344ab8fe` | 0 |
| soroban-env-host/src/events/system_events.rs | 1356 | `126b8da42733be7deea23b239008eeca261828c191862f26be1d759b82422f53` | 0 |
| soroban-env-host/src/fees.rs | 15773 | `08017d0c144556974f05c7511887c91bdf4f9650772bd1b7bb630667fb3be46b` | 0 |
| soroban-env-host/src/host.rs | 143192 | `29dab11703256fe8fa58cf1f76556540325a8ca55beec6f75b75539d0d74f44e` | 0 |
| soroban-env-host/src/host/comparison.rs | 30570 | `58acd6130f38aa371d8bb78c7780314a1c3afdc05ee6b8fbe9e0ca19f3003382` | 0 |
| soroban-env-host/src/host/conversion.rs | 34426 | `bccb03358f834c0558e7b077de23643c2a5cb2bbf13b427612c63c34a59a93f4` | 0 |
| soroban-env-host/src/host/data_helper.rs | 42914 | `24f431604013d735654eec72c0fec8e41ff4dd9b3e353dbc0a641450062fa64b` | 0 |
| soroban-env-host/src/host/declared_size.rs | 39159 | `d7dba05a3added5b195a2d3985fe7a6261055e30967cb71ccbedcafe54f91e5e` | 0 |
| soroban-env-host/src/host/error.rs | 17368 | `6d4fa87584f3dc60588f83ac2bc359f8b89f6ca2b89b6bbfc34a32f854155faa` | 0 |
| soroban-env-host/src/host/frame.rs | 59783 | `55fce1dfc160bdff39bb5ea7d9d57b8a7eb0edcc21d94b253544d7f0645e9221` | 0 |
| soroban-env-host/src/host/ledger_entry.rs | 5565 | `101f183dfa65ec07d52bb1a96f3656de5121a301bcc96000fd058cefa5b39fbf` | 0 |
| soroban-env-host/src/host/ledger_info_helper.rs | 1502 | `9144a723b7119e868776cb21260b2f44ce286bc6a6485ada29c6133fc71e33ae` | 0 |
| soroban-env-host/src/host/lifecycle.rs | 26854 | `e842de9f63a3d3f833d460d52914a361026dfd823dc51c5a82ca46fc5a897ee1` | 0 |
| soroban-env-host/src/host/mem_helper.rs | 18356 | `7572dd84a13b22d152005ea55d3ee37ce2293da6d013382114815b8b9ec1e58e` | 0 |
| soroban-env-host/src/host/metered_clone.rs | 27328 | `e987eab2736380414d73d6d353743c42410751fac027630a9172fd6e812c1469` | 0 |
| soroban-env-host/src/host/metered_hash.rs | 2482 | `3792f8eea8df5b983fb363b0a282f8e91e3b7dfca5a424484cb5d3e0ae5c056b` | 0 |
| soroban-env-host/src/host/metered_map.rs | 15359 | `f81c4b76b8487f4f6d849751cd26353bf8778ecf0916266cf2e5fb09fd2e5b5c` | 0 |
| soroban-env-host/src/host/metered_vector.rs | 15101 | `01cb08e2b689a539d06d23518fb7f6507be48677e3b30919cd28151d8dd78da5` | 0 |
| soroban-env-host/src/host/metered_xdr.rs | 2650 | `22e70db0f290b025fb1e992b230564210a7b315c9ea7dca1e3e28609c64b7a52` | 0 |
| soroban-env-host/src/host/num.rs | 3676 | `db5c486082fc7c58daba77fb9690801c6e68601b3db7a6a2de9ed04590327d3a` | 0 |
| soroban-env-host/src/host/prng.rs | 8157 | `eeed1bff44661301241a4bd31c87705cc202eb8efd829763646947091bb6de39` | 0 |
| soroban-env-host/src/host/trace.rs | 13358 | `6de79ddfdcc146c188a6f340329d9ec62dfe7cfea46a534b3d8734e487855226` | 0 |
| soroban-env-host/src/host/trace/fmt.rs | 8072 | `0436f0f15540985f007b728d426470218ea463ed8b1dde23dedee0c08b986b07` | 0 |
| soroban-env-host/src/host/validity.rs | 1818 | `b5c6baa004d08a398e6553f5336c5c1dc2ccb099dfdc0ed708ed967147c883d5` | 0 |
| soroban-env-host/src/host_object.rs | 22259 | `f48df34cfd08f6a06c2b6a7e34e227524832648db1999792ff3f656d308e916e` | 0 |
| soroban-env-host/src/ledger_info.rs | 1348 | `5a7d202b945c0e639624746f926040eb873f640217652d55fb68fbc5acfb1f4c` | 0 |
| soroban-env-host/src/lib.rs | 2295 | `066328815dd01b7616d29bf56f74cf089c53cac95ae66910b44a56befe931cbb` | 0 |
| soroban-env-host/src/macros.rs | 3069 | `40406f573892430b2bdfce358923e0cd47bd06e0c2ab7d472a15f09b9a06b57d` | 0 |
| soroban-env-host/src/storage.rs | 39421 | `03831101eefc0fa9957ec690152f932aec42b3f9b7282e4a60da813dd756e3aa` | 0 |
| soroban-env-host/src/vm.rs | 20023 | `dcaa075b50bb4aa900ef1dec78a715fcdcb2e189f80d61a85cc03aa9d5676ae0` | 0 |
| soroban-env-host/src/vm/dispatch.rs | 13945 | `6814aed8a87857b728a4a0dcffd959df516bad781875fe874ecc035e232e0eae` | 0 |
| soroban-env-host/src/vm/fuel_refillable.rs | 2310 | `b8e65b7971534028a2e4f2e865653cee23252a4b750ba5c9da35071b7b1cb110` | 0 |
| soroban-env-host/src/vm/func_info.rs | 6266 | `80fa97bf3e4b23155b0d52e9694d3f3351f2109f61b7a2bdf1df591f4df0d579` | 0 |
| soroban-env-host/src/vm/module_cache.rs | 7959 | `240ce8aa32e6723bde86891ba02930d7dc723ffee8af1411c9ae9262ed1fcf0e` | 0 |
| soroban-env-host/src/vm/parsed_module.rs | 31859 | `67900843e0903d307bbd93696950cc9943a79be6b4e55fd7a9a2fb0795e048ce` | 0 |
| soroban-env-macros/Cargo.toml | 710 | `ceca1d0ef5d050e4122b778a6f922ff9638365556a49398cf57192a0029bb858` | 0 |
| soroban-env-macros/src/call_macro_with_all_host_functions.rs | 5468 | `c09e407ee43ff22459be37984b927fee60e24fc649950d0c55f349030a11e52c` | 0 |
| soroban-env-macros/src/lib.rs | 7805 | `363a909ad723b7b97b568793f865979d935bebe102b055f9ec88daca1bdf2044` | 0 |
| soroban-env-macros/src/path.rs | 561 | `6d186fe3120e11b1deb22d5faa6005b68ded100c76cfde483d729fe8ea15c813` | 0 |
| soroban-env-macros/src/synth_wasm_expr_type.rs | 12311 | `350dc56852495c24af799b1398a490f31eba313fc273a106a6997c346b96ed0f` | 0 |
| soroban-fuzz-targets/Cargo.toml | 689 | `d30c34a4f158a2ccc57a4a4b9f4437edcd1d42e4cb6bb6e7aabc5e9de08bc906` | 0 |
| soroban-fuzz-targets/src/expr.rs | 6631 | `a73a323a5cbdb1bc9e48f233acb5098941c4d786b8882c312fdc0d414e604534` | 0 |
| soroban-fuzz-targets/src/lib.rs | 1150 | `3515e355cf1166e6786fb8bb3de69fad701890bd02e94272eaf08bb05d34eebf` | 0 |
| soroban-fuzz-targets/src/wasmi.rs | 4166 | `7466fbb5786c8e457ea19c947f1cff7a74b21ee93a477606b082179c21447115` | 0 |
| soroban-simulation/Cargo.toml | 1049 | `f12c43a7bfbb5def7e8a3d42c3e6f55f7330b10394367ac789eaef38fa50f58b` | 0 |
| soroban-simulation/src/lib.rs | 253 | `c554a9c4dc9655d33e65137f3e6b8f1335b256da59ea5460150c8b4e37b3b752` | 0 |
| soroban-simulation/src/network_config.rs | 7233 | `4f94adec79e4ec265a9b3760de3e2e5e39ce08ccf4ed380406f51e6b31ac1bec` | 0 |
| soroban-simulation/src/resources.rs | 12456 | `35702ace20e4c6712bb4680ab0b6f651749e8cb56367629e2e3daae07718ba03` | 0 |
| soroban-simulation/src/simulation.rs | 15415 | `7278d70854bd6bed517560045aa282014568533401e5965b8d71813c5f3f40b7` | 0 |
| soroban-simulation/src/snapshot_source.rs | 9727 | `bb6febacc3e5729108305606c7724931ccc7ef67db9806f2b17f0097810e387c` | 0 |
| soroban-synth-wasm/Cargo.toml | 809 | `4115f43e6325b4964960785e38559d7295734d4eac2ab7cec49fc33bac039ac5` | 0 |
| soroban-synth-wasm/src/func_emitter.rs | 15938 | `38d2d41444363114390bd9272701b0441a27402584df4983a08e075b7b9440e2` | 0 |
| soroban-synth-wasm/src/host_funcs.rs | 3306 | `5e70c2dfd0919f3f262b88e19aaf38b660cde443636533fb8c44bcfc08ba18f5` | 0 |
| soroban-synth-wasm/src/lib.rs | 1130 | `b94fdbd1d86e3438c269123a6f6c9426e0791bf3b60d81d7b0b40dceb9544328` | 0 |
| soroban-synth-wasm/src/mod_emitter.rs | 16360 | `cba054710ff6760889e36d128beeca2f4f94fbf1abacd82094daedafddbf0eec` | 0 |
