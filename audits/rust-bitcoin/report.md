# Security & Post-Quantum Readiness Audit Report

**Project:** rust-bitcoin @ f127ba2ae14e · rust-bitcoin — public repository (passive review)
| | |
|---|---|
| Organization | QSI |
| Report date | 2026-12-24 20:09 UTC |
| Report version | 1 |
| Audit run | 70c97d95-ec8a-43ec-b52e-e708d1a44bd7 (Document audit) |
| Analyzer engine | qsi-engine 1.57.0 |
| Risk profile | Crypto exchange, custodian or wallet |
| Content SHA-256 | `77216602b7d22e5ef8b8caa29cba9f0330987ee93a8b8e3df82ae86ae155d249` |
| Signature key (Ed25519 SHA-256 fingerprint, then the ML-DSA-65 one where it co-signs; the signature is the separate file report.sig.json) | `5b3cf9c9bd0fa54447e2b5dfa7a6bab569bd0c666fa46949599e5c348d17083e · ML-DSA-65 dbd4e297b3213d1d7577a565e76de14cc5ad0e409f1dc68291c67266fc95066a · SLH-DSA-SHA2-256s 6d1e94f1a2f2c7ceed060a843da4796a70d77a620ca38ecb63595b344dbfdbe5` |
> This report presents automated and documented analysis results for the stated scope. It is not a legal opinion, a certification or an attestation of compliance with any standard.

## 1. Executive summary

- Critical: **0**
- High: **0**
- Medium: **5**
- Low: **0**
- Info: **2**

- Confirmed technical vulnerability: 0
- Known vulnerable component: 0
- Confirmed configuration error: 0
- Potential cryptographic risk: 0
- Long-term post-quantum risk: 5
- Improvement recommendation: 1
- Insufficient data: 1

Mosca's inequality (x + y > z): x = 10, y = 5, z = 8 → migration would finish too late under this scenario. _z is a planning assumption chosen per risk profile, not a prediction. A cryptographically relevant quantum computer is not publicly known to exist today._

**Post-quantum maturity: Level 0 of 4 — no post-quantum cryptography.** Next step: Inventory where classical public-key cryptography protects long-lived data and keys, and choose the first migration: usually a hybrid TLS key exchange and wrapped keys.

## 2. Scope and boundaries

Mode: Document audit

Repository: <https://github.com/rust-bitcoin/rust-bitcoin> @ `f127ba2ae14e0447606bfee5d5783e623c423809` — evidence links open the lines at this commit.

125 files, 2038425 bytes in total, 18 redaction(s); the per-file SHA-256 list is in appendix C.

## 3. Methodology

| Area | Status | Count | Examples |
|---|---|---|---|
| dependencies | checked | 15 | Cargo.toml: 0 dependencies parsed (0 pinned); addresses/Cargo.toml: 10 dependencies parsed (0 pinned); base58/Cargo.toml: 3 dependencies parsed (0 pinned) |
| source_code | checked | 110 | addresses/src/error.rs: 314 lines scanned with 34 rule patterns and 547 registry patterns; addresses/src/lib.rs: 1608 lines scanned with 34 rule patterns and 547 registry patterns; 291 lines in #[cfg(test)] modules ignored; addresses/src/witness_program.rs: 246 lines scanned with 34 rule patterns and 547 registry patterns; 48 lines in #[cfg(test)] modules ignored |
| secrets | checked | 9 | bitcoin/src/address.rs: 1 redacted value(s) not reported (comments, test modules, fixture declarations, placeholders, values the source annotates as published, or hex values not bound to a secret name); bitcoin/src/taproot/mod.rs: 2 redacted value(s) not reported (comments, test modules, fixture declarations, placeholders, values the source annotates as published, or hex values not bound to a secret name); chacha20_poly1305/src/chacha20.rs: 8 redacted value(s) not reported (comments, test modules, fixture declarations, placeholders, values the source annotates as published, or hex values not bound to a secret name) |
| chain_map | checked | 1 | bitcoin/: the project's Bitcoin package |
| entropy | checked | 1 | random-number generation: 110 code files read with 0 macro definitions from the tree and 0 build file(s); 0 ineffective guard(s), 0 weak random-bytes provider(s), 0 weak key-generation site(s) |
| key_storage | checked | 1 | key settings with a fallback in the code: 0; decryption fallbacks: 0; derived nonces: 0; key columns: 0 (no KMS, HSM or vault service found); author warnings: 0 |
| osv_advisories | checked | 1 | 39 pinned packages queried at OSV.dev; 1 affected |
| bn254 | not checked | 1 | the map of what rests on the BN254 curve is not part of a public report, whether or not the project uses the curve; it is made for the project itself and given to it on request |

_Long lists are grouped here; the full per-file list is in the JSON report, signed with the same key._

## 4. Assets examined and not examined

- bn254 — not checked: the map of what rests on the BN254 curve is not part of a public report, whether or not the project uses the curve; it is made for the project itself and given to it on request

## 5. Architecture overview

Static review of the source tree rust-bitcoin at f127ba2ae14e0447606bfee5d5783e623c423809. 125 files analysed; of 250 files, 96 are test, fuzzing, benchmark or example code and were left out, 29 are not read by any analyzer, 0 exceed the per-file limit and 0 did not fit the total limit. The review was restricted to 11 path(s) of the repository: Cargo.toml, addresses, base58, bip158, bitcoin, chacha20_poly1305 and 5 more; 368 files outside them were not read. Files no analyzer reads include: bitcoin/embedded/scripts/install-deps, hashes/embedded/scripts/install-deps, crypto/README.md, addresses/README.md, hashes/embedded/memory.x. No requests were sent to the owner's systems.

## 6. Overall security posture

- Indicative posture index: **100** / 100 — _Derived from findings in scope (confirmed and potential issues weighted by severity). Indicative only; not comparable across differently scoped audits._
- Quantum-vulnerable share of inventory: 53.1%

## 7. Detailed findings

### QSI-2026-71845 — Transaction signing for 1 chain(s) relies on elliptic-curve signatures

- Severity: **Medium** · Classification: Long-term post-quantum risk · Confidence: High
- Affected asset: `chain-map`
- Data source: bitcoin/Cargo.toml
- Detection method: Message definitions (.proto) and per-chain code directories matched to QSI's table of chain signature schemes and to its review of the chains' post-quantum account signatures.
- Analyzer: chain_map 1.57.0 · 2026-12-24 20:09 UTC
- Priority score: 56.8 / 100
- CVSS v3.1: not applicable

The project's per-chain modules cover Bitcoin. These chains authorize transactions with ECDSA, Schnorr (BIP-340), which Shor's algorithm breaks on a cryptographically relevant quantum computer. Neither a wallet nor a library can move a chain to post-quantum signatures on its own: the chain has to adopt a scheme first. Post-quantum account signatures of these chains (QSI review of 2026-12-23): Bitcoin — planned: nine protocol developers stated on 3 December 2026 that they intend to draft, by the end of January 2027, a post-quantum signature scheme, its integration into Script and at least one new output type; the hash-based SHRINCS scheme was submitted as a draft BIP on 10 December, and BIP-360 (Pay-to-Merkle-Root) is a draft; none has an activation plan.

**Potential impact.** Once a CRQC exists, an attacker who sees an account's public key could derive the private key and move funds; how soon keys are exposed depends on each chain (address reuse, account model).

**Reproduction steps.**

```
Open the .proto files and the per-chain directories named in the evidence.
```

**Evidence.**

_file_excerpt · [bitcoin/Cargo.toml](https://github.com/rust-bitcoin/rust-bitcoin/blob/f127ba2ae14e0447606bfee5d5783e623c423809/bitcoin/Cargo.toml#L2) · line 2 · SHA-256 8c251f504e66c4d2892531087c59517ac474bad6fa98bd4155f07d2b1e13a4c8_

```
bitcoin/ (37 files); Cargo.toml: name = "bitcoin"
```

**Limitations of the check.** This is a forward-looking risk that depends on the arrival of a cryptographically relevant quantum computer (CRQC). No such computer is publicly known to exist today; the timeline is uncertain. It is not a present-day exploitable vulnerability. Chains are recognized from the names of the message definitions (.proto files and packages) and of per-chain code directories (one module per chain, such as packages/coin-bitcoin or rust/apps/ethereum). Not counted: copies of third-party code bundled in the tree, packages of a chain's own node or of a protocol, and the chains of a copied hardware-wallet protocol that the wallet's own code does not use. The schemes are the chains' documented account signatures, not an analysis of the wallet's signing code. The post-quantum status of each chain is QSI's reading of the chain's releases and published plans on the review date; plans and dates change.

**Recommendation.** Follow each chain's post-quantum roadmap, avoid public-key reuse, and keep signers ready to add post-quantum signature schemes as chains adopt them. Keep the signing layer crypto-agile per chain (algorithm identifiers in messages and storage, room for larger keys and signatures) and track each chain's post-quantum proposals, so that a new scheme can be added when a chain activates it.

**Retest procedure.** Re-run when a chain activates a post-quantum signature scheme or the wallet adds one.

### QSI-2026-71841 — Quantum-vulnerable Schnorr (BIP-340): transaction and message signing (7 file(s))

- Severity: **Medium** · Classification: Long-term post-quantum risk · Confidence: Medium · _preliminary — requires further verification_
- Affected asset: `source-code:Schnorr (BIP-340):transaction_signing`
- Data source: addresses/src/lib.rs
- Detection method: Regular-expression matching of crypto API patterns; the role comes from words in paths, enclosing function names and the lines around the matches.
- Analyzer: source_code 1.57.0 · 2026-12-24 20:09 UTC
- Priority score: 35.6 / 100
- CVSS v3.1: not applicable

70 reference(s) to Schnorr (BIP-340) across 7 file(s), e.g. addresses/src/lib.rs:123. Role, judged from paths, function names and nearby code: transaction and message signing. A CRQC derives the private key from a public key that is already known (on chain after the first spend, in reused addresses): funds and approvals controlled by these keys need a migration path.

**Potential impact.** Long-term risk depends on what the algorithm protects: signatures (authenticity until migration) or key exchange/encryption (retroactive decryption of recorded data).

**Reproduction steps.**

```
Open addresses/src/lib.rs:123 and inspect the quoted lines; the evidence lists further files.
```

**Evidence.**

_file_excerpt · [addresses/src/lib.rs](https://github.com/rust-bitcoin/rust-bitcoin/blob/f127ba2ae14e0447606bfee5d5783e623c423809/addresses/src/lib.rs#L123) · line 123 · SHA-256 a62c1a720cf261e21ac1a7f790debb52b0916021246b022bc74e44169045b4c4_

```
  122 |     FullPublicKey, LegacyPublicKey, PubkeyHash, TweakedPublicKey, UntweakedPublicKey,
  123 |     XOnlyPublicKey,
  124 | };
```

_file_excerpt · [addresses/src/lib.rs](https://github.com/rust-bitcoin/rust-bitcoin/blob/f127ba2ae14e0447606bfee5d5783e623c423809/addresses/src/lib.rs#L1004) · line 1004 · SHA-256 68f73523d9f7768c7fca900284aaf5ad49588cb1e7f457a1e4716378479f9ed7_

```
 1003 |         let payload = self.payload_as_bytes();
 1004 |         let xonly_pubkey = XOnlyPublicKey::from(pubkey);
 1005 | 
```

_file_excerpt · [addresses/src/lib.rs](https://github.com/rust-bitcoin/rust-bitcoin/blob/f127ba2ae14e0447606bfee5d5783e623c423809/addresses/src/lib.rs#L1015) · line 1015 · SHA-256 876440f5cad2a028e70c4ebfe7a651a4359c53478ca7fca746bb8f9fbe73307c_

```
 1014 |     /// assumed to have already been tweaked.
 1015 |     pub fn is_related_to_xonly_pubkey(&self, xonly_pubkey: XOnlyPublicKey) -> bool {
 1016 |         xonly_pubkey.serialize().0 == *self.payload_as_bytes()
```

_file_excerpt · [bitcoin/src/blockdata/script/builder.rs](https://github.com/rust-bitcoin/rust-bitcoin/blob/f127ba2ae14e0447606bfee5d5783e623c423809/bitcoin/src/blockdata/script/builder.rs#L4) · line 4 · SHA-256 6b19a01bf2ae39d2c14347241bfdf5eed393a37b231cbd0b916f78b9594071a8_

```
    3 | use super::{opcode_to_verify, Error};
    4 | use crate::key::{LegacyPublicKey, XOnlyPublicKey};
    5 | use crate::locktime::absolute;
```

_file_excerpt · [bitcoin/src/blockdata/script/builder.rs](https://github.com/rust-bitcoin/rust-bitcoin/blob/f127ba2ae14e0447606bfee5d5783e623c423809/bitcoin/src/blockdata/script/builder.rs#L101) · line 101 · SHA-256 a77d24d3ceefd5bd00ea7f4f819009ee0569035d33b14dc022cc01dfd9f60b08_

```
  100 |         /// Adds instructions to push an XOnly public key onto the stack.
  101 |         fn push_x_only_key(self, x_only_key: XOnlyPublicKey) -> Self {
  102 |             self.push_slice(x_only_key.serialize().0)
```

_file_excerpt · [bitcoin/src/crypto/key.rs](https://github.com/rust-bitcoin/rust-bitcoin/blob/f127ba2ae14e0447606bfee5d5783e623c423809/bitcoin/src/crypto/key.rs#L25) · line 25 · SHA-256 9b29aaa5edf6e67d448fc20542ef14d9ffe43528a53cb568a9223fb0a9c6d63f_

```
   24 |     SerializedXOnlyPublicKey, TweakedKeypair, TweakedPublicKey, UntweakedKeypair,
   25 |     UntweakedPublicKey, WPubkeyHash, WifKey, XOnlyPublicKey,
   26 | };
```

_file_excerpt · [bitcoin/src/lib.rs](https://github.com/rust-bitcoin/rust-bitcoin/blob/f127ba2ae14e0447606bfee5d5783e623c423809/bitcoin/src/lib.rs#L188) · line 188 · SHA-256 ee9bdfebb3cce7d866f2387bc9bf123f38b960224e8243d4277a1bf598ae22e1_

```
  187 |     crypto::key::{
  188 |         self, FullPublicKey, Keypair, LegacyPublicKey, PrivateKey, WifKey, XOnlyPublicKey,
  189 |     },
```

_file_excerpt · [bitcoin/src/taproot/mod.rs](https://github.com/rust-bitcoin/rust-bitcoin/blob/f127ba2ae14e0447606bfee5d5783e623c423809/bitcoin/src/taproot/mod.rs#L53) · line 53 · SHA-256 d552af0f934eb5b2183e1192b5d537bed29099ae7e023db4ba5506ee91614b94_

```
   52 | #[doc(inline)]
   53 | pub use crate::XOnlyPublicKey;
   54 | 
```

_file_excerpt · [bitcoin/src/taproot/mod.rs](https://github.com/rust-bitcoin/rust-bitcoin/blob/f127ba2ae14e0447606bfee5d5783e623c423809/bitcoin/src/taproot/mod.rs#L499) · line 499 · SHA-256 1df598a45b339923eeba62cb70baac0769ee322b2315d2ea2a24bd8093b46b21_

```
  498 |     /// See also [`TaprootBuilder::is_finalizable`]
  499 |     pub fn finalize<K: Into<XOnlyPublicKey>>(
  500 |         mut self,
```

_file_excerpt · [bitcoin/src/taproot/mod.rs](https://github.com/rust-bitcoin/rust-bitcoin/blob/f127ba2ae14e0447606bfee5d5783e623c423809/bitcoin/src/taproot/mod.rs#L1109) · line 1109 · SHA-256 388fbad98d219b448d192aaa35351052f357b8b9ada089a9cfee234b1921e072_

```
 1108 |         &self,
 1109 |         output_key: XOnlyPublicKey,
 1110 |         script: &TapScript,
```

**Limitations of the check.** This is a forward-looking risk that depends on the arrival of a cryptographically relevant quantum computer (CRQC). No such computer is publicly known to exist today; the timeline is uncertain. It is not a present-day exploitable vulnerability. Heuristic pattern match on source text without data-flow analysis. The usage context (security-relevant or not) must be confirmed manually; treat as preliminary.

**Recommendation.** Follow each chain's post-quantum roadmap, avoid public-key reuse, and keep signers ready to add post-quantum signature schemes as chains adopt them.

**Retest procedure.** Re-run the inventory after refactoring.

### QSI-2026-71842 — Quantum-vulnerable ECDSA: transaction and message signing (8 file(s))

- Severity: **Medium** · Classification: Long-term post-quantum risk · Confidence: Medium · _preliminary — requires further verification_
- Affected asset: `source-code:ECDSA:transaction_signing`
- Data source: bitcoin/src/blockdata/witness.rs
- Detection method: Regular-expression matching of crypto API patterns; the role comes from words in paths, enclosing function names and the lines around the matches.
- Analyzer: source_code 1.57.0 · 2026-12-24 20:09 UTC
- Priority score: 35.6 / 100
- CVSS v3.1: not applicable

127 reference(s) to ECDSA across 8 file(s), e.g. bitcoin/src/blockdata/witness.rs:29. Role, judged from paths, function names and nearby code: transaction and message signing. A CRQC derives the private key from a public key that is already known (on chain after the first spend, in reused addresses): funds and approvals controlled by these keys need a migration path.

**Potential impact.** Long-term risk depends on what the algorithm protects: signatures (authenticity until migration) or key exchange/encryption (retroactive decryption of recorded data).

**Reproduction steps.**

```
Open bitcoin/src/blockdata/witness.rs:29 and inspect the quoted lines; the evidence lists further files.
```

**Evidence.**

_file_excerpt · [bitcoin/src/blockdata/witness.rs](https://github.com/rust-bitcoin/rust-bitcoin/blob/f127ba2ae14e0447606bfee5d5783e623c423809/bitcoin/src/blockdata/witness.rs#L29) · line 29 · SHA-256 5528dfeaf19f41ae8b442a836d01fb1af70f710b67c36685d78ec42ae43ee643_

```
   28 |         /// It is expected that `pubkey` is related to the secret key used to create `signature`.
   29 |         fn p2wpkh(signature: ecdsa::Signature, pubkey: FullPublicKey) -> Self {
   30 |             let mut witness = Witness::new();
```

_file_excerpt · [bitcoin/src/blockdata/witness.rs](https://github.com/rust-bitcoin/rust-bitcoin/blob/f127ba2ae14e0447606bfee5d5783e623c423809/bitcoin/src/blockdata/witness.rs#L70) · line 70 · SHA-256 1d7c0c34b509a0fd4a4fbb9afb78e3a30a70d8c71254c3249c64bfb849505d15_

```
   69 |         /// Pushes the DER encoded signature + sighash_type, requires an allocation.
   70 |         fn push_ecdsa_signature(&mut self, signature: ecdsa::Signature) {
   71 |             self.push(signature.serialize())
```

_file_excerpt · [bitcoin/src/crypto/key.rs](https://github.com/rust-bitcoin/rust-bitcoin/blob/f127ba2ae14e0447606bfee5d5783e623c423809/bitcoin/src/crypto/key.rs#L12) · line 12 · SHA-256 c93e86cfaeebca80fbf060ce376c25680c18aa75440b4253ffcd7a15a541f9d7_

```
   11 | #[rustfmt::skip]                // Keep public re-exports separate.
   12 | pub use secp256k1::{constants, Parity};
   13 | #[cfg(feature = "serde")]
```

_file_excerpt · [bitcoin/src/crypto/sighash.rs](https://github.com/rust-bitcoin/rust-bitcoin/blob/f127ba2ae14e0447606bfee5d5783e623c423809/bitcoin/src/crypto/sighash.rs#L56) · line 56 · SHA-256 2822beecffec9cdaf16cd469a9b483c5f199eabb1a5112d154fb772fefc005fb_

```
   55 |     ($ty:ident) => {
   56 |         impl From<$ty> for secp256k1::Message {
   57 |             fn from(hash: $ty) -> secp256k1::Message {
```

_file_excerpt · [bitcoin/src/crypto/sighash.rs](https://github.com/rust-bitcoin/rust-bitcoin/blob/f127ba2ae14e0447606bfee5d5783e623c423809/bitcoin/src/crypto/sighash.rs#L57) · line 57 · SHA-256 a44e4b3f206b39e7373c5f48d480336f2629628dd7187b405314a5cc90da0c27_

```
   56 |         impl From<$ty> for secp256k1::Message {
   57 |             fn from(hash: $ty) -> secp256k1::Message {
   58 |                 secp256k1::Message::from_digest(hash.to_byte_array())
```

_file_excerpt · [bitcoin/src/crypto/sighash.rs](https://github.com/rust-bitcoin/rust-bitcoin/blob/f127ba2ae14e0447606bfee5d5783e623c423809/bitcoin/src/crypto/sighash.rs#L58) · line 58 · SHA-256 25b0f81a19b2e9754b744b8d912d6f6de45858b0c60259a7cd27242a84ba2c73_

```
   57 |             fn from(hash: $ty) -> secp256k1::Message {
   58 |                 secp256k1::Message::from_digest(hash.to_byte_array())
   59 |             }
```

_file_excerpt · [bitcoin/src/lib.rs](https://github.com/rust-bitcoin/rust-bitcoin/blob/f127ba2ae14e0447606bfee5d5783e623c423809/bitcoin/src/lib.rs#L75) · line 75 · SHA-256 ab3c659f323740e32e371c569c0f6ac7f7ff86e25ad6ec754da5d97e126b5819_

```
   74 | pub extern crate primitives;
   75 | pub extern crate secp256k1;
   76 | pub extern crate taproot_primitives;
```

_file_excerpt · [bitcoin/src/sign_message.rs](https://github.com/rust-bitcoin/rust-bitcoin/blob/f127ba2ae14e0447606bfee5d5783e623c423809/bitcoin/src/sign_message.rs#L28) · line 28 · SHA-256 bf4fee8211e6567a4e0a3a3739c0f3c72177fc774e7f45999f64f4cdf35bd455_

```
   27 |     use hashes::sha256d;
   28 |     use secp256k1::ecdsa::{RecoverableSignature, RecoveryId};
   29 | 
```

_file_excerpt · [bitcoin/src/sign_message.rs](https://github.com/rust-bitcoin/rust-bitcoin/blob/f127ba2ae14e0447606bfee5d5783e623c423809/bitcoin/src/sign_message.rs#L63) · line 63 · SHA-256 e5103bd3d5618003bfda34ed283bcfa72b5be925a6f77e78e667ea6b0d7acdc4_

```
   62 |         /// Constructs a new `MessageSignature` from a fixed-length array.
   63 |         pub fn from_byte_array(bytes: &[u8; 65]) -> Result<Self, secp256k1::Error> {
   64 |             // We just check this here so we can safely subtract further.
```

_file_excerpt · [bitcoin/src/sign_message.rs](https://github.com/rust-bitcoin/rust-bitcoin/blob/f127ba2ae14e0447606bfee5d5783e623c423809/bitcoin/src/sign_message.rs#L66) · line 66 · SHA-256 daffb40573316105a3cbc121be9b542304e26171369749552d75f17aa3ad69ff_

```
   65 |             if bytes[0] < 27 {
   66 |                 return Err(secp256k1::Error::InvalidRecoveryId);
   67 |             };
```

**Limitations of the check.** This is a forward-looking risk that depends on the arrival of a cryptographically relevant quantum computer (CRQC). No such computer is publicly known to exist today; the timeline is uncertain. It is not a present-day exploitable vulnerability. Heuristic pattern match on source text without data-flow analysis. The usage context (security-relevant or not) must be confirmed manually; treat as preliminary.

**Recommendation.** Follow each chain's post-quantum roadmap, avoid public-key reuse, and keep signers ready to add post-quantum signature schemes as chains adopt them.

**Retest procedure.** Re-run the inventory after refactoring.

### QSI-2026-71843 — Quantum-vulnerable ECDSA: role not determined (4 file(s))

- Severity: **Medium** · Classification: Long-term post-quantum risk · Confidence: Medium · _preliminary — requires further verification_
- Affected asset: `source-code:ECDSA:general`
- Data source: crypto/src/ecdsa.rs
- Detection method: Regular-expression matching of crypto API patterns; the role comes from words in paths, enclosing function names and the lines around the matches.
- Analyzer: source_code 1.57.0 · 2026-12-24 20:09 UTC
- Priority score: 34.2 / 100
- CVSS v3.1: not applicable

16 reference(s) to ECDSA across 4 file(s), e.g. crypto/src/ecdsa.rs:47. Role, judged from paths, function names and nearby code: role not determined. The code does not show what the keys protect; review decides the priority.

**Potential impact.** Long-term risk depends on what the algorithm protects: signatures (authenticity until migration) or key exchange/encryption (retroactive decryption of recorded data).

**Reproduction steps.**

```
Open crypto/src/ecdsa.rs:47 and inspect the quoted lines; the evidence lists further files.
```

**Evidence.**

_file_excerpt · [crypto/src/ecdsa.rs](https://github.com/rust-bitcoin/rust-bitcoin/blob/f127ba2ae14e0447606bfee5d5783e623c423809/crypto/src/ecdsa.rs#L47) · line 47 · SHA-256 53c2d800e17a34a85eb1592b1e52421478bf84dc95d463f9736abce9ab62b6f5_

```
   46 |     /// The underlying ECDSA Signature.
   47 |     pub signature: secp256k1::ecdsa::Signature,
   48 |     /// The corresponding hash type.
```

_file_excerpt · [crypto/src/ecdsa.rs](https://github.com/rust-bitcoin/rust-bitcoin/blob/f127ba2ae14e0447606bfee5d5783e623c423809/crypto/src/ecdsa.rs#L55) · line 55 · SHA-256 e94855bdb686f74e258a508f15131f1590dbac165bd7028d1cf0730771b56a61_

```
   54 |     #[inline]
   55 |     pub fn sighash_all(signature: secp256k1::ecdsa::Signature) -> Self {
   56 |         Self { signature, sighash_type: EcdsaSighashType::All }
```

_file_excerpt · [crypto/src/ecdsa.rs](https://github.com/rust-bitcoin/rust-bitcoin/blob/f127ba2ae14e0447606bfee5d5783e623c423809/crypto/src/ecdsa.rs#L72) · line 72 · SHA-256 2b73d6e3eb649b2a23602e482ce344e339f148dd5f49125fea88808d2268ee43_

```
   71 |         let sighash_type = EcdsaSighashType::from_consensus(u32::from(*sighash_type));
   72 |         let signature = secp256k1::ecdsa::Signature::from_der(sig)
   73 |             .map_err(|_| InvalidDerError)
```

_file_excerpt · [crypto/src/lib.rs](https://github.com/rust-bitcoin/rust-bitcoin/blob/f127ba2ae14e0447606bfee5d5783e623c423809/crypto/src/lib.rs#L25) · line 25 · SHA-256 578776bfe3591a6c57fcfeb143276ee3d3b8df7a8a565dc7d054a3f0b1f368f8_

```
   24 | 
   25 | pub extern crate secp256k1;
   26 | 
```

_file_excerpt · [crypto/src/taproot.rs](https://github.com/rust-bitcoin/rust-bitcoin/blob/f127ba2ae14e0447606bfee5d5783e623c423809/crypto/src/taproot.rs#L41) · line 41 · SHA-256 213d77204e7e7c822521a037fd89f4e9af3fd172cf63282da563512204b11de4_

```
   40 |     /// The underlying schnorr signature.
   41 |     pub signature: secp256k1::schnorr::Signature,
   42 |     /// The corresponding hash type.
```

_file_excerpt · [crypto/src/taproot.rs](https://github.com/rust-bitcoin/rust-bitcoin/blob/f127ba2ae14e0447606bfee5d5783e623c423809/crypto/src/taproot.rs#L57) · line 57 · SHA-256 0cac400fbdf512ea35e6d74060c50a98fc42199dd184dee36f1f92376f161cf4_

```
   56 |             // default type
   57 |             let signature = secp256k1::schnorr::Signature::from_byte_array(signature);
   58 |             Ok(Self { signature, sighash_type: TapSighashType::Default })
```

_file_excerpt · [crypto/src/taproot.rs](https://github.com/rust-bitcoin/rust-bitcoin/blob/f127ba2ae14e0447606bfee5d5783e623c423809/crypto/src/taproot.rs#L68) · line 68 · SHA-256 28bd3991c242414afc776fa4fc386bf16462ff632f79400412ceebcf8f0a8f95_

```
   67 |             }
   68 |             let signature = secp256k1::schnorr::Signature::from_byte_array(*signature);
   69 |             Ok(Self { signature, sighash_type })
```

_file_excerpt · [taproot_primitives/src/lib.rs](https://github.com/rust-bitcoin/rust-bitcoin/blob/f127ba2ae14e0447606bfee5d5783e623c423809/taproot_primitives/src/lib.rs#L26) · line 26 · SHA-256 d6300f17aee73f0bd828c9fdcb6ce3ddae6425ddcdfa65f65c3681722964a7bc_

```
   25 | pub extern crate hashes;
   26 | pub extern crate secp256k1;
   27 | 
```

_file_excerpt · [taproot_primitives/src/lib.rs](https://github.com/rust-bitcoin/rust-bitcoin/blob/f127ba2ae14e0447606bfee5d5783e623c423809/taproot_primitives/src/lib.rs#L45) · line 45 · SHA-256 0a8766074a73453f2b6314ff9afd59a6df105eda4b2c7153ec595c3107e68936_

```
   44 | use hashes::{hash_newtype, sha256, sha256t, HashEngine as _};
   45 | use secp256k1::Scalar;
   46 | 
```

_file_excerpt · [taproot_primitives/src/lib.rs](https://github.com/rust-bitcoin/rust-bitcoin/blob/f127ba2ae14e0447606bfee5d5783e623c423809/taproot_primitives/src/lib.rs#L428) · line 428 · SHA-256 0a6bcc9eaac7c6f524ec18cb59f4f7a67f61f2bcb70890f81c37a61fddefe56b_

```
  427 | 
  428 |         let secp_sk = secp256k1::SecretKey::from_secret_bytes(self.to_secret_bytes())
  429 |             .expect("secret key parsed from serialized secret key");
```

**Limitations of the check.** This is a forward-looking risk that depends on the arrival of a cryptographically relevant quantum computer (CRQC). No such computer is publicly known to exist today; the timeline is uncertain. It is not a present-day exploitable vulnerability. Heuristic pattern match on source text without data-flow analysis. The usage context (security-relevant or not) must be confirmed manually; treat as preliminary.

**Recommendation.** Classify each usage, record data lifetimes, and plan migration to ML-DSA (FIPS 204) or SLH-DSA (FIPS 205), in a hybrid/composite form where the ecosystem supports it; introduce an abstraction layer for crypto-agility.

**Retest procedure.** Re-run the inventory after refactoring.

### QSI-2026-71844 — Quantum-vulnerable Schnorr (BIP-340): role not determined (3 file(s))

- Severity: **Medium** · Classification: Long-term post-quantum risk · Confidence: Medium · _preliminary — requires further verification_
- Affected asset: `source-code:Schnorr (BIP-340):general`
- Data source: crypto/src/lib.rs
- Detection method: Regular-expression matching of crypto API patterns; the role comes from words in paths, enclosing function names and the lines around the matches.
- Analyzer: source_code 1.57.0 · 2026-12-24 20:09 UTC
- Priority score: 34.2 / 100
- CVSS v3.1: not applicable

8 reference(s) to Schnorr (BIP-340) across 3 file(s), e.g. crypto/src/lib.rs:33. Role, judged from paths, function names and nearby code: role not determined. The code does not show what the keys protect; review decides the priority.

**Potential impact.** Long-term risk depends on what the algorithm protects: signatures (authenticity until migration) or key exchange/encryption (retroactive decryption of recorded data).

**Reproduction steps.**

```
Open crypto/src/lib.rs:33 and inspect the quoted lines; the evidence lists further files.
```

**Evidence.**

_file_excerpt · [crypto/src/lib.rs](https://github.com/rust-bitcoin/rust-bitcoin/blob/f127ba2ae14e0447606bfee5d5783e623c423809/crypto/src/lib.rs#L33) · line 33 · SHA-256 9415f48bf1c101229771f715c5938d47e0fd714ba4311f88b6fede66e0b5ccd6_

```
   32 | #[doc(inline)]
   33 | pub use self::key::{FullPublicKey, Keypair, LegacyPublicKey, PrivateKey, XOnlyPublicKey};
   34 | 
```

_file_excerpt · [crypto/src/taproot.rs](https://github.com/rust-bitcoin/rust-bitcoin/blob/f127ba2ae14e0447606bfee5d5783e623c423809/crypto/src/taproot.rs#L41) · line 41 · SHA-256 213d77204e7e7c822521a037fd89f4e9af3fd172cf63282da563512204b11de4_

```
   40 |     /// The underlying schnorr signature.
   41 |     pub signature: secp256k1::schnorr::Signature,
   42 |     /// The corresponding hash type.
```

_file_excerpt · [crypto/src/taproot.rs](https://github.com/rust-bitcoin/rust-bitcoin/blob/f127ba2ae14e0447606bfee5d5783e623c423809/crypto/src/taproot.rs#L57) · line 57 · SHA-256 0cac400fbdf512ea35e6d74060c50a98fc42199dd184dee36f1f92376f161cf4_

```
   56 |             // default type
   57 |             let signature = secp256k1::schnorr::Signature::from_byte_array(signature);
   58 |             Ok(Self { signature, sighash_type: TapSighashType::Default })
```

_file_excerpt · [crypto/src/taproot.rs](https://github.com/rust-bitcoin/rust-bitcoin/blob/f127ba2ae14e0447606bfee5d5783e623c423809/crypto/src/taproot.rs#L68) · line 68 · SHA-256 28bd3991c242414afc776fa4fc386bf16462ff632f79400412ceebcf8f0a8f95_

```
   67 |             }
   68 |             let signature = secp256k1::schnorr::Signature::from_byte_array(*signature);
   69 |             Ok(Self { signature, sighash_type })
```

_file_excerpt · [taproot_primitives/src/lib.rs](https://github.com/rust-bitcoin/rust-bitcoin/blob/f127ba2ae14e0447606bfee5d5783e623c423809/taproot_primitives/src/lib.rs#L42) · line 42 · SHA-256 7bbdbc3b72b9163efc341a1a788fdea69b6bfd512150379b197fe7ac71a9d93f_

```
   41 | use crypto::key::{
   42 |     TweakedKeypair, TweakedPublicKey, UntweakedKeypair, UntweakedPublicKey, XOnlyPublicKey,
   43 | };
```

_file_excerpt · [taproot_primitives/src/lib.rs](https://github.com/rust-bitcoin/rust-bitcoin/blob/f127ba2ae14e0447606bfee5d5783e623c423809/taproot_primitives/src/lib.rs#L425) · line 425 · SHA-256 73e61752c16ba7243668d77331629a9c2d91098e96035447a32b3717ed3c219b_

```
  424 |     fn tap_tweak(&self, merkle_root: Option<TapNodeHash>) -> TweakedKeypair {
  425 |         let pubkey = XOnlyPublicKey::from_keypair(self);
  426 |         let tweak = TapTweakHash::from_key_and_merkle_root(pubkey, merkle_root).to_scalar();
```

_file_excerpt · [taproot_primitives/src/lib.rs](https://github.com/rust-bitcoin/rust-bitcoin/blob/f127ba2ae14e0447606bfee5d5783e623c423809/taproot_primitives/src/lib.rs#L431) · line 431 · SHA-256 98da70df00a22c65acf45d929606a3e768b6ec321491229888a44afd4b7971da_

```
  430 |         let (xonly, parity) = self.to_x_only_public_key().serialize();
  431 |         let secp_pk = secp256k1::XOnlyPublicKey::from_byte_array(xonly)
  432 |             .expect("x-only public key parsed from serialized point");
```

**Limitations of the check.** This is a forward-looking risk that depends on the arrival of a cryptographically relevant quantum computer (CRQC). No such computer is publicly known to exist today; the timeline is uncertain. It is not a present-day exploitable vulnerability. Heuristic pattern match on source text without data-flow analysis. The usage context (security-relevant or not) must be confirmed manually; treat as preliminary.

**Recommendation.** Classify each usage, record data lifetimes, and plan migration to the post-quantum signature scheme that the network or protocol adopts; introduce an abstraction layer for crypto-agility.

**Retest procedure.** Re-run the inventory after refactoring.

### QSI-2026-71846 — No post-quantum capable cryptographic library detected

- Severity: **Info** · Classification: Insufficient data · Confidence: Medium · _preliminary — requires further verification_
- Affected asset: `dependencies`
- Data source: dependency manifests
- Detection method: Dependency name matching.
- Analyzer: dependencies 1.57.0 · 2026-12-24 20:09 UTC
- Priority score: 13.3 / 100
- CVSS v3.1: not applicable

Across 15 dependency manifests, QSI found crypto libraries (secp256k1) but none from its PQC-capable list.

**Potential impact.** Readiness indicator only: PQC support may come from the platform (OpenSSL, OS, cloud KMS) rather than application dependencies.

**Reproduction steps.**

```
Review the dependency manifests listed in the evidence.
```

**Evidence.**

_dependency · Cargo.toml, addresses/Cargo.toml, base58/Cargo.toml, bip158/Cargo.toml, bitcoin/Cargo.toml, bitcoin/embedded/Cargo.lock, bitcoin/embedded/Cargo.toml, chacha20_poly1305/Cargo.toml, crypto/Cargo.toml, hashes/Cargo.toml, hashes/embedded/Cargo.lock, hashes/embedded/Cargo.toml, key_expression/Cargo.toml, primitives/Cargo.toml, taproot_primitives/Cargo.toml · SHA-256 287cb2008737c0fe03b7729193c577d77a128b5d87065e91d8e4624b7d0f14ce_

```
Crypto libraries: secp256k1
```

**Limitations of the check.** Absence of evidence is not evidence of absence: system libraries and transitive dependencies may not be listed.

**Recommendation.** Confirm where PQC support will come from (TLS terminator, KMS/HSM, library upgrade).

**Retest procedure.** Re-scan after upgrades.

### QSI-2026-71847 — bare-metal 0.2.5: informational advisory RUSTSEC-2026-0110 (unmaintained)

- Severity: **Info** · Classification: Improvement recommendation · Confidence: Low
- Affected asset: `dependency:crates.io/bare-metal@0.2.5`
- Data source: OSV.dev
- Detection method: OSV.dev querybatch API lookup of the exact declared version.
- Analyzer: dependencies 1.57.0 · 2026-12-24 20:09 UTC
- Priority score: 11.8 / 100
- CVSS v3.1: not applicable

OSV.dev lists RUSTSEC-2026-0110 for crates.io package bare-metal at version 0.2.5 as informational (unmaintained): bare-metal is deprecated. It reports no vulnerability; an unmaintained package will not receive fixes for future ones.

**Potential impact.** No known vulnerability. Future security fixes may not be released.

**Reproduction steps.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0110
```

**Evidence.**

_tool_output · [OSV.dev RUSTSEC-2026-0110](https://osv.dev/vulnerability/RUSTSEC-2026-0110) · manifest · SHA-256 1377cbc63847011c54324d486e3a7bae12ccbda6c1c9a981451db3532783f3c2_

```
{"id": "RUSTSEC-2026-0110", "aliases": [], "modified": "2026-04-24T09:45:08.136572Z", "summary": "bare-metal is deprecated", "severity": null, "declared_in_manifest": false}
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

### Post-quantum maturity: Level 0 of 4 — no post-quantum cryptography


**Next step:** Inventory where classical public-key cryptography protects long-lived data and keys, and choose the first migration: usually a hybrid TLS key exchange and wrapped keys.

_Levels: 0 none; 1 present, not wired; 2 in use outside the critical paths; 3 hybrid in a critical path; 4 post-quantum by default in the critical paths (root of trust, key wrapping, channel key exchange). Judged from code and manifests._

### What the quantum-vulnerable algorithms do

| Role | Algorithms (files) | ID | First step |
|---|---|---|---|
| **transaction and message signing** | ECDSA (9), Schnorr (BIP-340) (8) | QSI-2026-71841, QSI-2026-71842, QSI-2026-71845 | Follow each chain's post-quantum roadmap, avoid public-key reuse, and keep signers ready to add post-quantum signature schemes as chains adopt them |
| **role not determined** | ECDSA (4), Schnorr (BIP-340) (3) | QSI-2026-71843, QSI-2026-71844 | Classify each usage, record data lifetimes, and plan migration to ML-DSA (FIPS 204) or SLH-DSA (FIPS 205), in a hybrid/composite form where the ecosystem supports it; introduce an abstraction layer for crypto-agility |

_Roles are judged from file paths, function names and the code around each match; review confirms them. Root-of-trust keys and wrapped keys come first: they are hard to replace or can be recorded today._
No readiness questionnaire was completed for this project.

### Quantum algorithms relevant to this inventory

| Quantum algorithm | Effect | Attack model | Inventoried algorithms (rows) | What it means for this audit |
|---|---|---|---|---|
| Shor's algorithm — elliptic-curve discrete logarithms | breaks | Q1 | ECDSA (15), Schnorr (BIP-340) (11) | Elliptic-curve keys are expected to fall before RSA keys of comparable classical strength. On blockchains, coins whose public key is already on chain (reused addresses, pay-to-public-key and Taproot outputs) are exposed first; plan the move to post-quantum signatures and avoid key reuse in the meantime. |
| Grover's algorithm — key search and preimages | weakens (larger keys restore the margin) | Q1 | ChaCha20-Poly1305 (2), HKDF (1), HMAC (6), Poly1305 (1), RIPEMD-160 (1), SHA-1 (1), SHA-2 (6) | Not a break. 256-bit keys (AES-256, ChaCha20) keep a comfortable margin; AES-128 meets NIST category 1, while some authorities ask for 256-bit keys in quantum-resistant contexts (see the AES-128 entry). Prefer 256-bit keys for long-lived data; 256-bit hashes need no change for preimage resistance. |
| Brassard–Høyer–Tapp — collision search | weakens (larger keys restore the margin) | Q1 | RIPEMD-160 (1), SHA-1 (1), SHA-2 (6) | 256-bit hashes (SHA-256, SHA3-256) remain adequate for collision resistance; 160-bit hashes are already weak classically (SHA-1 collisions are practical). Use 384/512-bit hashes where NIST categories 4–5 are required. |

_Effects: breaks — replace the algorithm; weakens — larger keys or outputs restore the margin; included in standard parameters — no action at standard parameter sets; only with superposition queries — not applicable to ordinary deployments._


### NSA's CNSA 2.0 and this inventory

**Not CNSA 2.0 yet. Inventory rows: outside the suite — 34; parameter set to check — 7.**

| Algorithm (parameter set) | Rows | CNSA 2.0 expects |
|---|---|---|
| **In CNSA 2.0** | | |
| SHA-2 (SHA-512) | 1 | in the suite |
| **Allowed under a condition** | | |
| HKDF | 1 | only over SHA-384 or SHA-512 |
| HMAC (HMAC-SHA-512) | 1 | only over SHA-384 or SHA-512 |
| **Not in CNSA 2.0** | | |
| ECDSA (secp256k1) | 12 | ML-DSA-87 (LMS or XMSS for software and firmware signing) |
| Schnorr (BIP-340) | 11 | ML-DSA-87 (LMS or XMSS for software and firmware signing) |
| SHA-2 (SHA-256) | 5 | SHA-384 or SHA-512 |
| ChaCha20-Poly1305 | 2 | AES-256 |
| HMAC (HMAC-SHA-256) | 1 | HMAC over SHA-384 or SHA-512 |
| Poly1305 | 1 | HMAC over SHA-384 or SHA-512 |
| RIPEMD-160 | 1 | SHA-384 or SHA-512 |
| SHA-1 | 1 | SHA-384 or SHA-512 |
| **Depends on the parameter set** | | |
| HMAC | 4 | HMAC over SHA-384 or SHA-512 |
| ECDSA | 3 | P-384: CNSA 1.0 only; CNSA 2.0: ML-DSA-87 (LMS or XMSS for software and firmware signing) |

_Not judged: 0 row(s) of kinds the suite lists no algorithm for (modes, password hashing, protocols, formats, proof systems); 5 library row(s), since CNSA 2.0 judges algorithms, not packages; 0 row(s) not resolved to the registry._

**Named in NSA's advisory of 2 December 2026.** The advisory asks to record, in particular, DSA, elliptic curves other than P-384 or P-521 for ECDH or ECDSA, EdDSA, deprecated Diffie-Hellman groups and pairing-based cryptography. Inventory rows of those kinds: 12.

| Algorithm (parameter set) | Rows |
|---|---|
| ECDSA (secp256k1) — ECDH or ECDSA on a curve other than P-384 or P-521 | 12 |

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
### 60 days

| Priority | ID | Action | Type | Closure criteria |
|---|---|---|---|---|
### 90 days

| Priority | ID | Action | Type | Closure criteria |
|---|---|---|---|---|
| P3 | QSI-2026-71845 | Add ECDSA, Schnorr (BIP-340) (the wallet's transaction signing) to the cryptographic inventory with an owner and a data-lifetime estimate; design for crypto-agility (algorithm identifiers, configurable providers). | short-term risk reduction | Inventory entry with owner, lifetime and target algorithm exists. |
| P3 | QSI-2026-71841 | Add Schnorr (BIP-340) (source code) to the cryptographic inventory with an owner and a data-lifetime estimate; design for crypto-agility (algorithm identifiers, configurable providers). | short-term risk reduction | Inventory entry with owner, lifetime and target algorithm exists. |
| P3 | QSI-2026-71842 | Add ECDSA (source code) to the cryptographic inventory with an owner and a data-lifetime estimate; design for crypto-agility (algorithm identifiers, configurable providers). | short-term risk reduction | Inventory entry with owner, lifetime and target algorithm exists. |
| P3 | QSI-2026-71843 | Add ECDSA (source code) to the cryptographic inventory with an owner and a data-lifetime estimate; design for crypto-agility (algorithm identifiers, configurable providers). | short-term risk reduction | Inventory entry with owner, lifetime and target algorithm exists. |
| P3 | QSI-2026-71844 | Add Schnorr (BIP-340) (source code) to the cryptographic inventory with an owner and a data-lifetime estimate; design for crypto-agility (algorithm identifiers, configurable providers). | short-term risk reduction | Inventory entry with owner, lifetime and target algorithm exists. |
| P4 | QSI-2026-71845 | Plan the move from ECDSA, Schnorr (BIP-340) to the post-quantum signature scheme that each network adopts; the date depends on support in your libraries and protocols and at your counterparties. | root-cause fix | A re-audit finds ECDSA, Schnorr (BIP-340) here only together with a post-quantum algorithm, or not at all. |
| P4 | QSI-2026-71841 | Plan the move from Schnorr (BIP-340) to the post-quantum signature scheme that the network or protocol adopts; the date depends on support in your libraries and protocols and at your counterparties. | root-cause fix | A re-audit finds Schnorr (BIP-340) here only together with a post-quantum algorithm, or not at all. |
| P4 | QSI-2026-71842 | Plan the move from ECDSA to ML-DSA (FIPS 204) or SLH-DSA (FIPS 205), in a hybrid/composite form where the ecosystem supports it; the date depends on support in your libraries and protocols and at your counterparties. | root-cause fix | A re-audit finds ECDSA here only together with a post-quantum algorithm, or not at all. |
| P4 | QSI-2026-71843 | Plan the move from ECDSA to ML-DSA (FIPS 204) or SLH-DSA (FIPS 205), in a hybrid/composite form where the ecosystem supports it; the date depends on support in your libraries and protocols and at your counterparties. | root-cause fix | A re-audit finds ECDSA here only together with a post-quantum algorithm, or not at all. |
| P4 | QSI-2026-71844 | Plan the move from Schnorr (BIP-340) to the post-quantum signature scheme that the network or protocol adopts; the date depends on support in your libraries and protocols and at your counterparties. | root-cause fix | A re-audit finds Schnorr (BIP-340) here only together with a post-quantum algorithm, or not at all. |
| P4 | QSI-2026-71847 | Replace bare-metal with a maintained alternative or record why it stays. | root-cause fix | bare-metal replaced, or the decision recorded. |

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
4. BIP SHRINCS — a hash-based semi-stateful signature scheme (bitcoin/bips pull request 2407) — Bitcoin Improvement Proposals. <https://github.com/bitcoin/bips/pull/2407> (submitted on 10 December 2026; an open pull request, not yet a numbered BIP)
5. BIP-360 — Pay-to-Merkle-Root (P2MR) — Bitcoin Improvement Proposals. <https://github.com/bitcoin/bips/blob/master/bip-0360.mediawiki> (Draft)
6. C. Chevignard, P.-A. Fouque, A. Schrottenloher — Reducing the Number of Qubits in Quantum Discrete Logarithms on Elliptic Curves (IACR ePrint 2026/280) — IACR ePrint. <https://eprint.iacr.org/2026/280> (revision of a EUROCRYPT 2026 paper: 3.12n + o(n) qubits; for n = 256, 1193 qubits and 22 runs of 2^38.98 Toffoli gates)
7. C. Zalka — Grover's quantum searching algorithm is optimal (Phys. Rev. A 60, 2746, 1999; arXiv:quant-ph/9711070) — APS. <https://doi.org/10.1103/PhysRevA.60.2746> (peer-reviewed article: optimal for any success probability; parallel search gains no more than splitting the space)
8. CNSS Policy 15: Use of Public Standards for Secure Information Sharing (March 2025) — Committee on National Security Systems. <https://www.cnss.gov/CNSS/issuances/Policies.cfm> (national policy that makes CNSA binding on National Security Systems, released 2025-03-04 (date from nsa.gov's Post-Quantum Cybersecurity Resources page). As NSA's FAQ v2.2 and its advisory of 2026-12-02 restate it: CNSA 2.0 in new NSS acquisitions from 2027-01-01 unless otherwise noted, equipment that cannot support CNSA 2.0 phased out by 2030-12-31, CNSA 2.0 mandated by 2031-12-31; earlier waivers revoked. The policy text itself was not read by QSI.)
9. Common Vulnerability Scoring System v3.1: Specification Document — FIRST. <https://www.first.org/cvss/v3.1/specification-document> (final)
10. D. J. Bernstein — Cost analysis of hash collisions: Will quantum computers make SHARCS obsolete? (2009) — cr.yp.to. <https://cr.yp.to/hash/collisioncost-20090823.pdf> (paper dated 2009-08-23)
11. D. Litinski — How to compute a 256-bit elliptic curve private key with only 50 million Toffoli gates (arXiv:2306.08585) — arXiv. <https://arxiv.org/abs/2306.08585> (preprint (2023-06-14): 6000 modules × 1152 physical qubits, one key per 10 minutes under its architecture assumptions)
12. F. Valsorda — What to Make of the NSA Advisory — words.filippo.io. <https://words.filippo.io/nsa-advisory/> (expert reading of 2026-12-02 (re-affirmed 2026-12-04) that quotes the advisory: 256-bit elliptic curves (P-256, Curve25519/X25519/Ed25519) are likely broken or much weaker than thought; RSA and P-384 an interim; ML-KEM and ML-DSA fine. An interpretation: NSA has not named the affected algorithms)
13. FIPS 203 — Module-Lattice-Based Key-Encapsulation Mechanism Standard (ML-KEM) — NIST. <https://csrc.nist.gov/pubs/fips/203/final> (final (August 2024))
14. FIPS 204 — Module-Lattice-Based Digital Signature Standard (ML-DSA) — NIST. <https://csrc.nist.gov/pubs/fips/204/final> (final (August 2024))
15. FIPS 205 — Stateless Hash-Based Digital Signature Standard (SLH-DSA) — NIST. <https://csrc.nist.gov/pubs/fips/205/final> (final (August 2024))
16. G. Brassard, P. Høyer, A. Tapp — Quantum Algorithm for the Collision Problem (LATIN '98; arXiv:quant-ph/9705002) — Springer / arXiv. <https://arxiv.org/abs/quant-ph/9705002> (peer-reviewed article: collisions of r-to-one functions in O((N/r)^{1/3}) expected evaluations)
17. J. Proos, C. Zalka — Shor's discrete logarithm quantum algorithm for elliptic curves (Quantum Inf. Comput. 3(4), 2003; arXiv:quant-ph/0301141) — Quantum Information & Computation. <https://doi.org/10.26421/QIC3.4-3> (peer-reviewed article)
18. Joint statement on post-quantum signature prioritization (3 December 2026): nine Bitcoin protocol developers intend to draft a post-quantum signature scheme, its integration into Bitcoin Script and at least one new output type by the end of January 2027 — Delving Bitcoin. <https://delvingbitcoin.org/t/joint-statement-on-post-quantum-signature-prioritization/3166> (statement of intent; no specification or activation plan yet)
19. L. K. Grover — A fast quantum mechanical algorithm for database search (STOC 1996) — ACM. <https://doi.org/10.1145/237814.237866> (peer-reviewed article)
20. M. Amy et al. — Estimating the cost of generic quantum pre-image attacks on SHA-2 and SHA-3 (SAC 2016; arXiv:1603.09383) — Springer / arXiv. <https://arxiv.org/abs/1603.09383> (peer-reviewed article: SHA-256 about 2^153.8 surface-code cycles on 2^12.6 logical qubits; SHA3-256 about 2^146.5 cycles on 2^20)
21. M. Cain et al. — Shor's algorithm is possible with as few as 10,000 reconfigurable atomic qubits (arXiv:2603.28627) — arXiv. <https://arxiv.org/abs/2603.28627> (preprint (2026-03-30): P-256 in a few days with 26,000 physical neutral-atom qubits; RSA-2048 one to two orders of magnitude longer)
22. M. Jenkins, A. Becker — CNSA Suite 2.0 Profile for Certificates and Certificate Revocation Lists (draft-jenkins-cnsa2-pkix-profile-08) — IETF Internet-Draft by NSA's Center for Cybersecurity Standards. <https://datatracker.ietf.org/doc/draft-jenkins-cnsa2-pkix-profile/> (Informational draft, revision 08 of 2026-12-02; read 2026-12-04. NSA selected ML-DSA-87 and ML-KEM-1024 from NIST's post-quantum standards; with SHA-384 (preferred) or SHA-512, AES-256 and LMS/XMSS they make up CNSA 2.0. Certificates are signed with ML-DSA-87; HashML-DSA is not permitted.)
23. M. Mosca — Cybersecurity in an Era with Quantum Computers: Will We Be Ready? (IEEE Security & Privacy, 2018) — IEEE. <https://doi.org/10.1109/MSP.2018.3761723> (peer-reviewed article; source of the x + y > z migration inequality)
24. M. Roetteler, M. Naehrig, K. Svore, K. Lauter — Quantum resource estimates for computing elliptic curve discrete logarithms (ASIACRYPT 2017) — IACR / arXiv. <https://arxiv.org/abs/1706.06752> (peer-reviewed article: at most 9n + 2⌈log2 n⌉ + 10 qubits and 448 n^3 log2 n + 4090 n^3 Toffoli gates)
25. NIAP Policy Letter #33 — CNSA transition for Common Criteria evaluations — National Information Assurance Partnership (NIAP). <https://www.niap-ccevs.org/Policy/policy-ltr-33.pdf> (as summarised by atsec on 2026-09-04 (QSI could not fetch the letter): from 2027-01-01 NIAP accepts into evaluation only products at least CNSA 1.0 compliant (non-compliant ones not posted after 2027-07-01); from 2028-01-01 only products CNSA 2.0 compliant for every cryptographic function (non-compliant ones not posted after 2029-01-01))
26. NIST IR 8547 — Transition to Post-Quantum Cryptography Standards — NIST. <https://csrc.nist.gov/pubs/ir/8547/final> (final (2026-10-27; the initial public draft of November 2024 is obsoleted). Tables 2 and 4: ECDSA, EdDSA and RSA signatures, finite-field and elliptic-curve DH and MQV, and RSA key establishment are deprecated after 2030 and disallowed after 2035 at every key size — the draft deprecated only the 112-bit level. A composite (hybrid) key establishment stays FIPS 140-validatable while one input comes from an approved scheme. Repeats the federal deadlines of OMB M-26-15: post-quantum key establishment by 2030-12-31 and signatures by 2031-12-31 for high value assets and high impact systems)
27. NIST — Post-Quantum Cryptography Standardization: Evaluation Criteria, Security (Call for Proposals, Section 4.A.5) — NIST. <https://csrc.nist.gov/Projects/Post-Quantum-Cryptography/Post-Quantum-Cryptography-Standardization/Evaluation-Criteria/Security-(Evaluation-Criteria)> (security categories: AES-128 key search 2^170/MAXDEPTH quantum gates, AES-192 2^233/MAXDEPTH, AES-256 2^298/MAXDEPTH; MAXDEPTH 2^40–2^96)
28. NSA — Announcing the Commercial National Security Algorithm Suite 2.0 (U/OO/194427-22, PP-22-1338, Ver. 1.0) — NSA. <https://media.defense.gov/2025/May/30/2003728741/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS.PDF> (cybersecurity advisory for U.S. National Security Systems; the file at this 2025 address carries the September 2022 Ver. 1.0 text (PP-22-1338). Read in full on 2026-12-07 from a copy the owner saved (automated download is refused). Table IV: AES-256, CRYSTALS-Kyber and -Dilithium at Level V (now ML-KEM-1024 and ML-DSA-87), SHA-384 or SHA-512, and LMS and XMSS for signing firmware and software ('All parameters approved for all classification levels', LMS 'SHA256/192 recommended'; 'all NIST SP 800-208 algorithms are approved for this use case', with SP 800-208's state management and signing in hardware; the FAQ v2.2 of October 2026 narrows this: 'The multi-tree algorithms HSS and XMSSMT are not allowed'). Table V, CNSA 1.0: AES-256, ECDH and ECDSA over P-384, SHA-384, DH and RSA with a 3072-bit minimum modulus. Per-category transition dates (signing 2025/2030; browsers, servers and cloud 2025/2033; networking 2026/2030; operating systems 2027/2033; niche equipment 2030/2033; custom and legacy replaced by 2033; complete by 2035), which CNSS Policy 15 of 2025 overtakes: CNSA 2.0 mandated by 31 December 2031 (FAQ v2.2). Footnote 1: hybrid solutions 'may be allowed or required due to protocol standards, product availability, or interoperability requirements', but CNSA 2.0 algorithms become mandatory to select. 'Using any cryptographic algorithms the National Manager did not approve is generally not allowed, and requires a waiver.')
29. NSA — Immediate Actions to Push Toward Post-Quantum (Cybersecurity Advisory PP-26-4956) — NSA. <https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF> (cybersecurity advisory of 2026-12-02 for National Security Systems, the Department of War and the Defense Industrial Base, cleared for broad release. Six actions: inventory; TLS 1.3 with post-quantum settings ('If needing a hybrid key exchange, configure according to IETF RFC 10024'); CAs and roots for the new algorithms ('RSA 3K or P-384 as the base size for roots', 2K only for legacy support); re-issued certificates, PKI and code signing; vendor updates; isolation and traffic monitoring, with CNSA 1.0 as the interim where CNSA 2.0 cannot run yet. The inventory is to flag 'algorithms not approved in CNSA 2.0 or CNSA 1.0 (e.g., DSA, elliptic curves other than P-384 or P-521 for ECDH or ECDSA, EdDSA, deprecated Diffie-Hellman groups, pairing-based cryptography)', and weaker curves and 'deprecated DH options (e.g., IKE groups 22-24)' are to be removed from preferences. Names no affected algorithm. Its appendix repeats CNSS Policy 15's tables: CNSA 2.0 (ML-DSA-87 'in any use case, including signing firmware and software'; LMS and XMSS; SHA3-384 or SHA3-512 'for internal hardware functionality only') and CNSA 1.0 (ECDH and ECDSA over P-384 only). Read in full on 2026-12-07 from a copy the owner saved (automated download is refused).)
30. NSA — NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems — NSA. <https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/> (press release of 2026-12-02, read 2026-12-07: 'Frontier SI companies have engaged with the U.S. government to responsibly disclose recent discoveries that impact the security of some cryptographic systems currently in use'; firmware signatures and hardware roots of trust first; CNSA 2.0 in acquisitions; inventory, assess risk, triage and implement)
31. NSA — The Commercial National Security Algorithm Suite 2.0 and Quantum Computing FAQ (Ver. 2.2, U/OO/6072712-26, PP-26-3194) — NSA. <https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0__FAQ_v2.2.PDF> (October 2026 (PDF dated 2026-10-13), the version NSA's advisory of 2026-12-02 cites; read in full on 2026-12-07 from a copy the owner saved (automated download is refused). Only single-tree LMS and XMSS ('The multi-tree algorithms HSS and XMSSMT are not allowed'), LMS SHA-256/192 preferred, signers CMVP-validated, verifiers CAVP; SLH-DSA 'not approved for any use in NSS'; validated ML-DSA for all signing uses, HashML-DSA not allowed, external mu fine; SHA3-384/512 only for integrity checks inside hardware, SHA-3 and SHAKE not general-purpose; no FN-DSA, no Ascon; hybrids not required, and NSS PKI without composite certificates. CNSS Policy 15's dates: new acquisitions CNSA 2.0 from 1 January 2027, no new product with a non-quantum-resistant burned-in root of trust from 2027, NIAP archiving from late 2027, equipment that cannot support CNSA 2.0 phased out by 31 December 2030, CNSA 2.0 mandated by 31 December 2031. Cryptocurrencies are 'typically not considered NSS' and 'may choose whether to follow NSA public guidance'.)
32. OSV advisory RUSTSEC-2026-0110 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0110> (modified 2026-04-24T09:45:08.136572Z)
33. P. W. Shor — Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer (SIAM J. Comput., 1997) — SIAM. <https://doi.org/10.1137/S0097539795293172> (peer-reviewed article)
34. R. Babbush et al. — Securing Elliptic Curve Cryptocurrencies against Quantum Vulnerabilities: Resource Estimates and Mitigations (arXiv:2603.28846) — arXiv. <https://arxiv.org/abs/2603.28846> (preprint (2026-03-30, v2 2026-04-15): 256-bit ECDLP with < 1200 logical qubits and < 90 M Toffoli gates (or < 1450 and < 70 M); < 500,000 physical qubits at 10^-3 error, minutes)
35. S. Jaques, M. Naehrig, M. Roetteler, F. Virdia — Implementing Grover oracles for quantum key search on AES and LowMC (EUROCRYPT 2020; arXiv:1910.01700) — Springer / arXiv. <https://arxiv.org/abs/1910.01700> (peer-reviewed article: lower cost estimates for the AES key searches that define the NIST categories)

## Appendices: Cryptographic inventory

By origin: dependency manifests 5 (0 Shor-breakable) · own code 44 (26 Shor-breakable).

| Algorithm | Parameter | Library | Quantum status | Classical status | Count | Locations | Examples |
|---|---|---|---|---|---|---|---|
| RIPEMD-160 | RIPEMD-160 |  | weak classically | legacy | 1 | 1 | hashes/src/lib.rs:126 |
| SHA-1 | SHA-1 |  | weak classically | deprecated | 1 | 1 | hashes/src/sha1/crypto.rs:32 |
| ChaCha20-Poly1305 |  |  | reduced margin (Grover), approved | acceptable | 1 | 1 | chacha20_poly1305/src/chacha20.rs |
| ChaCha20-Poly1305 | ChaCha20-Poly1305 |  | reduced margin (Grover), approved | acceptable | 1 | 1 | chacha20_poly1305/src/lib.rs:37 |
| HKDF |  |  | reduced margin (Grover), approved | acceptable | 1 | 1 | hashes/src/lib.rs:115 |
| HMAC |  |  | reduced margin (Grover), approved | acceptable | 4 | 4 | hashes/src/hkdf/mod.rs:13; hashes/src/hmac/mod.rs:85; hashes/src/lib.rs:116 |
| HMAC | HMAC-SHA-256 |  | reduced margin (Grover), approved | acceptable | 1 | 1 | hashes/src/lib.rs:156 |
| HMAC | HMAC-SHA-512 |  | reduced margin (Grover), approved | acceptable | 1 | 1 | hashes/src/lib.rs:159 |
| Poly1305 |  |  | reduced margin (Grover), approved | acceptable | 1 | 1 | chacha20_poly1305/src/poly1305.rs |
| SHA-2 | SHA-512 |  | reduced margin (Grover), approved | acceptable | 1 | 1 | hashes/src/sha512/crypto.rs:100 |
| SHA-2 | SHA-256 |  | Grover: acceptable to NIST, below ECCG/ANSSI guidance | acceptable | 5 | 5 | hashes/src/sha256/crypto/arm_sha2.rs:29; hashes/src/sha256/crypto/avx2.rs:164; hashes/src/sha256/crypto/mod.rs:215 |
| Crypto library | 0.33.0 | secp256k1 (secp256k1 bindings) | n/a | acceptable | 5 | 5 | bitcoin/Cargo.toml; bitcoin/embedded/Cargo.lock; crypto/Cargo.toml |
| ECDSA | secp256k1 |  | vulnerable (Shor) | acceptable | 12 | 12 | bitcoin/Cargo.toml:2; bitcoin/src/crypto/key.rs:12; bitcoin/src/crypto/sighash.rs:56 |
| ECDSA |  |  | vulnerable (Shor) | acceptable | 3 | 3 | bitcoin/src/blockdata/witness.rs:29; bitcoin/src/crypto/sighash.rs:91; crypto/src/key.rs:820 |
| Schnorr (BIP-340) |  |  | vulnerable (Shor) | acceptable | 10 | 10 | addresses/src/lib.rs:123; bitcoin/src/blockdata/script/builder.rs:4; bitcoin/src/crypto/key.rs:25 |
| Schnorr (BIP-340) | secp256k1, Taproot |  | vulnerable (Shor) | acceptable | 1 | 1 | bitcoin/Cargo.toml:2 |

_Long lists are grouped here; the full per-file list is in the JSON report, signed with the same key._

## Appendices: Input files

| File | Size | SHA-256 | Redactions |
|---|---|---|---|
| Cargo.toml | 5373 | `e8bf29d651f5c6ee4c292a3402614f8ece9c767dedcdd4a2ed6b0d3eb88d7cf5` | 0 |
| addresses/Cargo.toml | 2013 | `3bd9f423606d7458fd2c255dc59307d5dc61ec7626888299c28f518f8b3aa697` | 0 |
| addresses/src/error.rs | 9710 | `ad67a11a320f725c1dbb103da0b1f1e7ee3d633bbc9f4f293f9f0feabc7c4073` | 0 |
| addresses/src/lib.rs | 66824 | `ece00974e73f9eb54b931fcbf26fa63fa348dbd560546cfa2871b2a7843e161a` | 0 |
| addresses/src/witness_program.rs | 9228 | `b8e1d242636be622dad37f6d2f272cf4a822c5f96d93ac162d85e01b9ed8e36b` | 0 |
| base58/Cargo.toml | 1012 | `d837e0d7392179c2fc996700cfdfb8d9e8cd6f4d48aa6b3304b3002da3b12dae` | 0 |
| base58/src/error.rs | 11149 | `8a76188cc5f1a0eb9102502f0810740f0525a03d32fc66339daf5e43c6794e67` | 0 |
| base58/src/ext_array_vec.rs | 3330 | `355f940b6980a81af463032e9d6aecf9302afbd2620d8c2ba661ed8c9d3c81d7` | 0 |
| base58/src/lib.rs | 25702 | `353388dadd79e5167b35c162b29f675a7dd06ec83219176331565ee2fad7089e` | 0 |
| bip158/Cargo.toml | 1469 | `eef49bdb47c4934084695b3a06fa29c3efea18157076e8057a88c20d28277e88` | 0 |
| bip158/src/filter.rs | 21845 | `533e291cc898fdb4dd255e34546ba30061e31d760761a21244c69db249d0939e` | 0 |
| bip158/src/hash_types.rs | 4682 | `76677bcf066aa24651c3df1816adde3c74cd59d0439db21d9910a16f598252c5` | 0 |
| bip158/src/lib.rs | 2709 | `db46c5a6966e9ead82c845b73aba2f13063b848b449ba453626844c46e8d496b` | 0 |
| bitcoin/Cargo.toml | 5122 | `fb516481d3eaf37d66f8eb5abace88706504f4ec910d6514578169a704a32425` | 0 |
| bitcoin/embedded/Cargo.lock | 11126 | `f5b10832abfbfd8f6f1f216747d473de2ce9af006a2d936704da806a38588653` | 0 |
| bitcoin/embedded/Cargo.toml | 897 | `955fd6ff50f61fe797ebd2ae6bc5efa4730df4c06126b007096b69462963b20c` | 0 |
| bitcoin/embedded/src/main.rs | 1484 | `29075044edc0e8c72c5ad9358290cd41a1605ce414801230988da4784bc920c6` | 0 |
| bitcoin/src/address.rs | 16897 | `66b5446df5096dbe6074784b497c0f9441f510171d8283ffc7472330f7b42cc1` | 1 |
| bitcoin/src/bip158.rs | 23408 | `817e7965f048d514fbb746cb670c65114554e026feaf7195a1a5eb2fd2c5660f` | 0 |
| bitcoin/src/blockdata/block.rs | 29237 | `f42a9c15f772b4adc72ad67b8b6eabd69a1224c6f415b8a6fcbc24a139868c40` | 0 |
| bitcoin/src/blockdata/constants.rs | 18990 | `fdf80b8a5eb0ae04fc82a101d7e63d52f460ca44084a1b4fec92e8939407d593` | 0 |
| bitcoin/src/blockdata/mod.rs | 3063 | `f75808cb3a5704725756c7d9f627126ef2681ce2437bdef860f81358dff8c366` | 0 |
| bitcoin/src/blockdata/opcodes.rs | 41605 | `f07eafaf98fec6cedaffd7a8dea2b12ee45cced5be59059561010ef05f413eae` | 0 |
| bitcoin/src/blockdata/script/borrowed.rs | 23945 | `c6645b184ed13c98bf834a4319890f0f6f74287f9c3d09f97f3f1750259ff0cc` | 0 |
| bitcoin/src/blockdata/script/builder.rs | 6878 | `07e5a99622d45b1d598c69b68b20f061cce279e95156c742cb1852b57f0217d9` | 0 |
| bitcoin/src/blockdata/script/instruction.rs | 9661 | `6910dc6b75e179e849878c31d1281837965171e0efe4aba3030209040c5e0e32` | 0 |
| bitcoin/src/blockdata/script/mod.rs | 10542 | `d7c50a4889de1ecd5d3115338fb32d8b8ca736ff6f93f66d4341fc969c8b2add` | 0 |
| bitcoin/src/blockdata/script/owned.rs | 13066 | `6ec49656f2f33d57d406547612f93cce95a50c91e7e58bf7efe22346754efb1a` | 0 |
| bitcoin/src/blockdata/script/push_bytes.rs | 4959 | `4e88c38df3ecffb89d8411f5c38b92dfb12131da86270985d6266434b848c4f3` | 0 |
| bitcoin/src/blockdata/script/script_code.rs | 1709 | `bef241d9842a104af8e2a14258548218fe4b4dbd9d00b82d8e753b65499e46ac` | 0 |
| bitcoin/src/blockdata/script/witness_version.rs | 3013 | `6f45000dd8ec46d35414a37851dbff91a30b9a00d74ecf3d6b15d981ef74cb92` | 0 |
| bitcoin/src/blockdata/transaction.rs | 88053 | `a78e7f37d17c90fc07e2cf7f597bf7cb91c0b71f26433bbecc717be9e904901d` | 0 |
| bitcoin/src/blockdata/witness.rs | 20870 | `7516177bb6effefd27a72bb84659268863556982c8766d2455d8b54f39fa71f4` | 0 |
| bitcoin/src/consensus_validation.rs | 9904 | `c4c2ed94e5ad3b4791094b5393352365b6b555d88e72262552271c69f6c03103` | 0 |
| bitcoin/src/crypto/key.rs | 4794 | `2df23abc0dabfff5cbcb1676eb835acc4c1b63ac4bd5c70b626c0f4a6118bfd3` | 0 |
| bitcoin/src/crypto/mod.rs | 591 | `d7ede9e715b6de219217605542a6463c5f6c578b22fff8599b19da391fb25ed7` | 0 |
| bitcoin/src/crypto/sighash.rs | 92044 | `158eb7428c169de7f0617db2c82357e2a53afb669e2e06ceae5f008c3b9b168d` | 0 |
| bitcoin/src/hash_types.rs | 3522 | `183a8cd9c6ce6db95f21f4d35bcc75d877a8b39d62988db191a5ae7e0098a83e` | 0 |
| bitcoin/src/internal_macros.rs | 2993 | `60544e3927dfb93b1341adb74356758a10d4f5c38a9fad5eaff01e495b91a891` | 0 |
| bitcoin/src/lib.rs | 11363 | `f3e202f3d9b18ced89e127f6868f1abf5d83c2011071ed894f989e9252520049` | 0 |
| bitcoin/src/merkle_tree/mod.rs | 957 | `ada941367ce3c12fd025317af125e479348e83a59824b9dd00fb751a2e63aca9` | 0 |
| bitcoin/src/network/mod.rs | 3952 | `e61971081da1dd960c196e5bed715f1da47d9a75d48887fa8a37e76f1a5ad049` | 0 |
| bitcoin/src/network/params.rs | 12479 | `3f116d15831a48fc87cc5b697436b647881aa3321aa24fc82fba434f713ef9bd` | 0 |
| bitcoin/src/policy.rs | 2601 | `bc7ef91de58e80e0e2108e24f22fc370cdd8e7567c2df7894df0e4d2df37f9eb` | 0 |
| bitcoin/src/pow.rs | 36399 | `533f346853985f4ad5927e4ee099e499af04a7b11260df45176f228858914261` | 0 |
| bitcoin/src/sign_message.rs | 14034 | `0490974e5abf48fc440341969267e3054cf9d211ea053a04796c84318ea8afa3` | 0 |
| bitcoin/src/taproot/merkle_branch/borrowed.rs | 10201 | `0f05c94d9865395c46f806cc3cf44121d8938dceb86a607f6dfe78bc95c26119` | 0 |
| bitcoin/src/taproot/merkle_branch/buf.rs | 9107 | `57e6dbc78d2a1d9c385073aa3d19790303cf519610b93fa83001a76e156a6ff7` | 0 |
| bitcoin/src/taproot/merkle_branch/mod.rs | 2638 | `7e2a80098101843975f596a5e547257dbe199180b41cc3745a68e110c032a124` | 0 |
| bitcoin/src/taproot/mod.rs | 84505 | `3f7348eb8976129c7bca923770d3738026d7892d021593ed394364cefa7540ea` | 2 |
| chacha20_poly1305/Cargo.toml | 774 | `9c7b67669ae343d2f19ced0fc8d9c9472604332ca51bb143cb780f3bc48da854` | 0 |
| chacha20_poly1305/src/chacha20.rs | 30677 | `c21cbe5b9fe807284d2cd3e65787725e439f36412ad7a0aee96f66e9595527e3` | 8 |
| chacha20_poly1305/src/chacha20/avx2.rs | 13746 | `be640d2626aa4ee2466b626cc78129a150ab39f800dc1932d51e1b23de7339a7` | 1 |
| chacha20_poly1305/src/chacha20/neon.rs | 19982 | `2c1dfdf324d4e110955ae984b39dc6d86514479e646f2f3922085c2c38d92b91` | 2 |
| chacha20_poly1305/src/chacha20/sse2.rs | 12404 | `43b1abcbcb85df34a9d6b5996fbc7b0dc24375c5579b3c311d05606fd16d77ba` | 1 |
| chacha20_poly1305/src/lib.rs | 8259 | `285c8255e6dde2bbb615b0257e12d449db4b340c7a88bf1726c1390642e984c0` | 1 |
| chacha20_poly1305/src/poly1305.rs | 9985 | `acf7d6f169d5277c7799915ae6ed1d90b3389edabeae8b6cfbb00012266f7c0f` | 1 |
| crypto/Cargo.toml | 2128 | `0b2764683d818c132a6e54a72f770e52488650c2d2181ceaf6dc508d50f0b85d` | 0 |
| crypto/src/ecdsa.rs | 16680 | `15b5b705b602cfccdc101dc668c9f1e1dac3a98e9b0e5b02417b3b306f59b79b` | 0 |
| crypto/src/key.rs | 97439 | `e6ec0c249f979301ec4102cd05e208bfd3697f48de38c7ebea85808d17721713` | 1 |
| crypto/src/lib.rs | 1936 | `63a929ca613ec617c03b443f48baa2eddfd00c66967ed0eee58ff13c3ac08510` | 0 |
| crypto/src/sighash.rs | 19617 | `631667280ad0756069ca6eac0a3874dd2805a241d84a199ffd29be748cb142e6` | 0 |
| crypto/src/taproot.rs | 21754 | `9d693dad362736086d00a7d8f8d36592f7629ba6560ffcd550f680929e6f9150` | 0 |
| hashes/Cargo.toml | 1823 | `3a81da5cf718beec623aa609e35511acc888b8d30cb893ec0cc26d0fbac62981` | 0 |
| hashes/embedded/Cargo.lock | 7256 | `23e5c2173fbc8554c909edfd4e64a761591a562d4dd41204a6b4b324ccdc9de9` | 0 |
| hashes/embedded/Cargo.toml | 1089 | `ec0da86761d2af6227cbed506de3928556db677078ed3bb444dfcec346a0d7ab` | 0 |
| hashes/embedded/src/main.rs | 1926 | `465f12a2e8ba2641f8c18543eaa885a0dac2a4fa1101e6a4a40a641af0579144` | 0 |
| hashes/src/cmp.rs | 4405 | `5e2856045a9b18bf176b3aae12336b23fa1aba73ed36e3e61aaf3fdeda34af46` | 0 |
| hashes/src/hash160/mod.rs | 4414 | `0b141e2362abcd7bfad058a8f834c2a67bd8c800e2fcd03c788192c53d013f20` | 0 |
| hashes/src/hkdf/mod.rs | 10569 | `bef046b7d422595aea0727a1922b9439574c8787822d4d27ab85dffe872fb019` | 0 |
| hashes/src/hmac/mod.rs | 12860 | `f9d6d941441682bb8d915c6d94fb1a0d0702256f9a884111ec6e09b19dd6b72d` | 0 |
| hashes/src/internal_macros.rs | 8424 | `b694e44d79ac571e25ded16cb3f0c9f6a0f87883c3e2aacea06a147ceebac3a8` | 0 |
| hashes/src/lib.rs | 10878 | `8330d3eeac3ff37774830e8a51512dc1fe57cc9f6a433ed2e5dfaa1eedecc36e` | 0 |
| hashes/src/macros.rs | 26846 | `7225b9d7f80cdf831807107e4f44afcdc0e1613ac46706ec5d8a174d67dea9a3` | 0 |
| hashes/src/muhash/mod.rs | 1523 | `795e2a9dcf7ec438125eeea2ed2dd7f6a18a42dd2eade559499f66a839833979` | 0 |
| hashes/src/ripemd160/crypto.rs | 19744 | `7e593401bf1d5ea7dd3d80f020a493366e9cdbaa1cbc5d14f89bbfcbdbe3b51e` | 0 |
| hashes/src/ripemd160/mod.rs | 2501 | `e112a478fc820538876841cb112f8b8a0be1d1eb7a6aab0f51ce4637ae4602a9` | 0 |
| hashes/src/sha1/crypto.rs | 1988 | `f857f488d2056e7316e3b89db35e8d3cb1204835a3d10adb89b3cf1561433e3a` | 0 |
| hashes/src/sha1/mod.rs | 2243 | `15abaf4b771584a185692fb8dc6dce03d9ca2ec93adf302038dc9a01951d7962` | 0 |
| hashes/src/sha256/crypto/arm_sha2.rs | 38500 | `761196ba342de96d9b1ac73968e11711aa65e9e561cc55eac139d749df2b57dc` | 0 |
| hashes/src/sha256/crypto/avx2.rs | 22485 | `0c0bc9ec1a651d3699c6af599445576fde79a72dcc7e2f59ab168bfa50b56fc4` | 0 |
| hashes/src/sha256/crypto/mod.rs | 42919 | `8cf411df2a92cb7f7f4abe7b45ba1941dbb491756f37f7ed0c695c7528f92255` | 0 |
| hashes/src/sha256/crypto/sse41.rs | 21527 | `cc91be883a03721e7a4dcabef558d0e2c06cea9244a4fe7188cfacee9e41afc4` | 0 |
| hashes/src/sha256/crypto/x86_shani.rs | 50170 | `e84adbbc18c6e86ebe24f42405367a2b134460b3d7f66bb5db3abedba5f692c5` | 0 |
| hashes/src/sha256/mod.rs | 13393 | `7d5adb9d3dbe4beecc65f5853b2557e0b6a5a881d1e865040e364091aa2834f3` | 0 |
| hashes/src/sha256d/mod.rs | 5511 | `8cb6e7fff0a47c6dab928bddfddcd06983bb1560d9f43440ba1c838740ec3ba4` | 0 |
| hashes/src/sha256t/mod.rs | 9208 | `f0cd394d6e9d5c8e30b22b574dde121690bfb31fcf4d28e72c1ba6e4541673c8` | 0 |
| hashes/src/sha384/mod.rs | 5768 | `3dc8e584db2516a8b3f7773ede3af349210d3a12f905bdb935b16101883eed73` | 0 |
| hashes/src/sha3_256/mod.rs | 7406 | `4131dcdc92f67cf5d4b1d872e58a7d878c9a6cfd0278e61ce94fda0d636c7596` | 0 |
| hashes/src/sha512/crypto.rs | 11306 | `a5b91b2dfe9ccadfdd7f08b2445222f5600d555bef9461326a2bc0e602e1d064` | 0 |
| hashes/src/sha512/mod.rs | 3685 | `9db14d804dcd9fd3597fc8b4a521bbabfcf32072157944bf54b0669357ece0cc` | 0 |
| hashes/src/sha512_256/mod.rs | 5859 | `fde2f1e7eeb3df2a7f7dd50514f0e985ca9233a3bffe4ded58ce1603b34870aa` | 0 |
| hashes/src/siphash24/mod.rs | 12498 | `3263477af8a6419895b6990cd709dd008d379d036e63eb220d27a23c4f51c87b` | 0 |
| key_expression/Cargo.toml | 2024 | `910599a1bfa3917a3d5f398e4c9e3640ceab90b1cefffe7752d449079c6140a3` | 0 |
| key_expression/src/bip32.rs | 92318 | `01e732b72bc832c6cd2ba7d7ba45432371a357e78231dbe4acb0578aaf148c13` | 0 |
| key_expression/src/lib.rs | 852 | `e8867d4c237adc41047ad01c18b3d99478d39275788f1f284930eaed4000b18d` | 0 |
| primitives/Cargo.toml | 2178 | `ff4824a9b6e2ec38e04fe1416ba8aa862f49572cc7c8793555c89e394d8eb1d2` | 0 |
| primitives/src/block.rs | 98351 | `15f208bbb3aaf3c5170559ab41c538f6573036e3c07a58878cfd0e9fe224e6d9` | 0 |
| primitives/src/hash_types/block_hash.rs | 3181 | `33350e38b3fcd4907c3453dca56397f4138952f9cbeaa1571737631af4c95700` | 0 |
| primitives/src/hash_types/generic.rs | 2089 | `f8733916256247da37a781222f0f80fbf0b86c45f0c51faf9c58766aa296e0eb` | 0 |
| primitives/src/hash_types/mod.rs | 13053 | `818f9b21f2a72247e3e33199879f6062d91dc08ae075651497c6c69164530fcb` | 0 |
| primitives/src/hash_types/ntxid.rs | 1217 | `c670e29ca3c15ea261e8246fd7656eeb76f1bd430216f16248bfed6ea91bcbcd` | 0 |
| primitives/src/hash_types/script_hash.rs | 6666 | `422524ffd76c13071f99b40627061bdd68bc72299e9e4bb50b482c2810d4109f` | 0 |
| primitives/src/hash_types/transaction_merkle_node.rs | 4299 | `59fd7e0db3b9551c3bbd5b98c7e0971e82c5d347492a7e6af8f18968aa89c328` | 0 |
| primitives/src/hash_types/txid.rs | 1260 | `5c70971e351eed37777c5e27effa6c1196c6351701314d43656f1aa630e8f391` | 0 |
| primitives/src/hash_types/witness_commitment.rs | 610 | `e7cf954fbd63817a7bb6ae06fae899510bc5603820c73ce27d4cbf3daeb20c31` | 0 |
| primitives/src/hash_types/witness_merkle_node.rs | 5181 | `3c574b3459d7918ef31732c30ed0568ed88a3066b7d56d14db10ef2283b64030` | 0 |
| primitives/src/hash_types/witness_script_hash.rs | 4186 | `5c4d78d2598391a44c2abf2fc2e33c28067de2ea94bcd5f9a975506095ac4c86` | 0 |
| primitives/src/hash_types/wtxid.rs | 973 | `517f27799abd0504c97d86cee83b758f29296d84990458eb28ae56004bfeafa2` | 0 |
| primitives/src/hex_codec.rs | 4135 | `5e49a620a0cd54f3aa3a4330695be29ba5e23411a46955c96d355f4f8c4a80e3` | 0 |
| primitives/src/lib.rs | 5486 | `5743595c9efea8947ced95d4b7c0370a9ebae1080a64440be3872a6c24f59b48` | 0 |
| primitives/src/merkle_tree.rs | 16002 | `d6449e5acf7c61fde7a8144ecb8d304076095ffdde66c1ebdc24e14a786d71be` | 0 |
| primitives/src/opcodes.rs | 15187 | `7f21910077ea25e9c7215359b6c8e040193852d2fb9c987efafd18e7880fb4af` | 0 |
| primitives/src/script/borrowed.rs | 13985 | `459a937a9ead0385129d5352459766785ff4b871087cac0b4ce1f80eab9f2888` | 0 |
| primitives/src/script/builder.rs | 7472 | `9153dfc34c2ede56539d00e6db0bb7b39a09450a07b71249b782740fe82bb729` | 0 |
| primitives/src/script/error.rs | 1063 | `4e4bf6dab86b801bac29e49fafec70306e251860cb6a65f98c4a724e84a9972c` | 0 |
| primitives/src/script/mod.rs | 20220 | `f3bde67ce4de1e2dd6b976d5941f8b4c08587634176ca8e3d60422a2cf54d1e7` | 0 |
| primitives/src/script/owned.rs | 18360 | `042ede48727e659bc4c180b41676b9521c8bd00f41c20c3ab509d11c77b4e000` | 0 |
| primitives/src/script/push_bytes.rs | 23070 | `c8c00a961c670c77bc0d43e95191eb743c786c6ed6baa16d3f855c4248ce3b60` | 0 |
| primitives/src/script/tag.rs | 1727 | `bf739230a9e9401bf9b513c2dc4baccfde09db341ab47900f3c1195b17d635fa` | 0 |
| primitives/src/transaction.rs | 135524 | `6439681b5d335decd22d56742c46855477b3965a896c205b547a1dca4afea1c1` | 0 |
| primitives/src/witness.rs | 74499 | `1e8cb120552a2679ee86feef0406003e329d67361557735917d732e111c6604d` | 0 |
| primitives/src/witness_version.rs | 14525 | `ac3e6a532a41af4f690315de94ae4b26665a863d3737587eaf29b8a8cae4c565` | 0 |
| taproot_primitives/Cargo.toml | 1696 | `53e2d6683ce90b7395196b769b66d6e16e025833472b52982f47c1e784dd9c3a` | 0 |
| taproot_primitives/src/lib.rs | 21276 | `0efe9ae04fe70035b6d6d9d56defe9de124c1e49f474c63c6d99e055341295ac` | 0 |
