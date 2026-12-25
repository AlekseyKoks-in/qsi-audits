# Post-quantum cryptography review: seedsigner @ ada81cde050e

*One-page brief* · Reviewed: 2026-12-25 09:07 UTC · Risk profile: Crypto exchange, custodian or wallet · Client: SeedSigner — public repository (passive review)

Source: https://github.com/SeedSigner/seedsigner/tree/ada81cde050e46c19cb6e3fa73872b73955a138c

**Post-quantum maturity:** Level 0 of 4 — no post-quantum cryptography. **Next step:** Inventory where classical public-key cryptography protects long-lived data and keys, and choose the first migration: usually a hybrid TLS key exchange and wrapped keys.

**Findings:** Critical 0 · High 0 · Medium 3 · Low 0 · Info 22 (of them advisories unlikely to apply: 21)

**Quantum timeline (Mosca: x + y − z):** Key establishment 10 + 5 − 8 = 7 → too late; Signatures 10 + 5 − 8 = 7 → too late

## What matters most

1. **Medium** · Quantum-vulnerable RSA key (3072-bit) in seedsigner_pubkey.gpg (QSI-2026-72692)\
   What to do: Inventory and plan migration to ML-DSA (FIPS 204) where it signs or ML-KEM (FIPS 203) where it encrypts, in a hybrid form where the…
2. **Medium** · Quantum-vulnerable ECDSA: transaction and message signing (5 file(s)) (QSI-2026-72693) · *confirmed by the analyst*\
   What to do: Follow each chain's post-quantum roadmap, avoid public-key reuse, and keep signers ready to add post-quantum signature schemes as chains…
3. **Medium** · Quantum-vulnerable ECDSA: role not determined (1 file(s)) (QSI-2026-72694) · *confirmed by the analyst*\
   What to do: Classify each usage, record data lifetimes, and plan migration to ML-DSA (FIPS 204) or SLH-DSA (FIPS 205), in a hybrid/composite form…

## What the quantum-vulnerable cryptography protects

| Role | Algorithms | What to do |
|---|---|---|
| **Medium** · transaction and message signing | ECDSA | Follow each chain's post-quantum roadmap, avoid public-key reuse, and keep signers ready to add post-quantum… |
| **Medium** · role not determined | ECDSA | Classify each usage, record data lifetimes, and plan migration to ML-DSA (FIPS 204) or SLH-DSA (FIPS 205)… |

## Known vulnerable components

Advisories for the versions in use: 21; unlikely to apply to this build: 21 (no call path to the affected code, a module only tests use, functions not named in the code, a Cargo feature that is off or a platform not built); to review: 0.

Analyst review: 2 confirmed, 22 not applicable, 0 dismissed as false positives. (QSI review, 2026-10-29 to 2026-12-25)

---

Static review of source code and manifests; files analysed: 76. No requests were sent to the owner's systems.

Full report, content SHA-256: `01f7dc86e71c6f9d85f73677c690d1f655cee5552a077ffb8ab6b56857e63d6f`

Full report signature (report.sig.json): Ed25519 key, then the ML-DSA-65 one where it co-signs, SHA-256 fingerprints `5b3cf9c9bd0fa54447e2b5dfa7a6bab569bd0c666fa46949599e5c348d17083e · ML-DSA-65 dbd4e297b3213d1d7577a565e76de14cc5ad0e409f1dc68291c67266fc95066a · SLH-DSA-SHA2-256s 6d1e94f1a2f2c7ceed060a843da4796a70d77a620ca38ecb63595b344dbfdbe5`. bundle.sig.json lists the SHA-256 of every file in this bundle and is signed too; verify-bundle checks it offline.

Preliminary findings need confirmation in the code; the full report gives the evidence, the limits of each check and how to re-test.