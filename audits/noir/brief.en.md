# Post-quantum cryptography review: noir @ 5c98fecd3fe6

*One-page brief* · Reviewed: 2026-12-25 13:25 UTC · Risk profile: Crypto exchange, custodian or wallet · Client: Aztec / Noir — public repository (passive review)

Source: https://github.com/noir-lang/noir/tree/5c98fecd3fe6c51bd9e3a605cafe412d25ae8915

**Post-quantum maturity:** Level 0 of 4 — no post-quantum cryptography. **Next step:** Inventory where classical public-key cryptography protects long-lived data and keys, and choose the first migration: usually a hybrid TLS key exchange and wrapped keys.

**Findings:** Critical 0 · High 0 · Medium 5 · Low 8 · Info 13 (of them advisories unlikely to apply: 10)

**Quantum timeline (Mosca: x + y − z):** Key establishment 10 + 5 − 8 = 7 → too late; Signatures 10 + 5 − 8 = 7 → too late

## What matters most

1. **Medium** · Quantum-vulnerable Pedersen commitment: threshold signing and MPC protocols (1 file(s)) (QSI-2026-76205) · *preliminary*\
   What to do: Track post-quantum threshold signatures (NIST IR 8214C) and keep the protocol layer ready to swap the signature scheme; record which keys…
2. **Medium** · Quantum-vulnerable BLS12-381: role not determined (2 file(s)) (QSI-2026-76203) · *preliminary*\
   What to do: Classify each usage, record data lifetimes, and plan migration to the post-quantum signature scheme that the network or protocol adopts…
3. **Medium** · Quantum-vulnerable ECDSA: role not determined (1 file(s)) (QSI-2026-76204) · *preliminary*\
   What to do: Classify each usage, record data lifetimes, and plan migration to ML-DSA (FIPS 204) or SLH-DSA (FIPS 205), in a hybrid/composite form…
4. **Medium** · Quantum-vulnerable Pedersen hash: role not determined (1 file(s)) (QSI-2026-76206) · *preliminary*\
   What to do: Classify each usage, record data lifetimes, and plan migration to a hash with no algebraic-group structure (Poseidon, SHA-2, SHA-3…

9 more in the full report.

## What the quantum-vulnerable cryptography protects

| Role | Algorithms | What to do |
|---|---|---|
| **Medium** · threshold signing and MPC protocols | Pedersen commitment | Track post-quantum threshold signatures (NIST IR 8214C) and keep the protocol layer ready to swap the… |
| **Medium** · role not determined | BLS12-381, ECDSA, Pedersen hash | Classify each usage, record data lifetimes, and plan migration to the post-quantum signature scheme that the… |

## Known vulnerable components

Advisories for the versions in use: 17; unlikely to apply to this build: 10 (no call path to the affected code, a module only tests use, functions not named in the code, a Cargo feature that is off or a platform not built); to review: 7.

Analyst review: 0 confirmed, 8 not applicable, 0 dismissed as false positives. (QSI review, 2026-12-25)

---

Static review of source code and manifests; files analysed: 782. No requests were sent to the owner's systems.

Full report, content SHA-256: `af1322610947f0cda270eb5f75e94bf54ff2b50c8e5b97b23624c19502d67d32`

Full report signature (report.sig.json): Ed25519 key, then the ML-DSA-65 one where it co-signs, SHA-256 fingerprints `5b3cf9c9bd0fa54447e2b5dfa7a6bab569bd0c666fa46949599e5c348d17083e · ML-DSA-65 dbd4e297b3213d1d7577a565e76de14cc5ad0e409f1dc68291c67266fc95066a · SLH-DSA-SHA2-256s 6d1e94f1a2f2c7ceed060a843da4796a70d77a620ca38ecb63595b344dbfdbe5`. bundle.sig.json lists the SHA-256 of every file in this bundle and is signed too; verify-bundle checks it offline.

Preliminary findings need confirmation in the code; the full report gives the evidence, the limits of each check and how to re-test.