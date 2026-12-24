# Post-quantum cryptography review: noir @ 5c98fecd3fe6

*One-page brief* · Reviewed: 2026-12-24 19:47 UTC · Risk profile: Crypto exchange, custodian or wallet · Client: Aztec / Noir — public repository (passive review)

Source: https://github.com/noir-lang/noir/tree/5c98fecd3fe6c51bd9e3a605cafe412d25ae8915

**Post-quantum maturity:** Level 0 of 4 — no post-quantum cryptography. **Next step:** Inventory where classical public-key cryptography protects long-lived data and keys, and choose the first migration: usually a hybrid TLS key exchange and wrapped keys.

**Findings:** Critical 1 · High 13 · Medium 22 · Low 11 · Info 5 (of them advisories unlikely to apply: 2)

**Quantum timeline (Mosca: x + y − z):** Key establishment 10 + 5 − 8 = 7 → too late; Signatures 10 + 5 − 8 = 7 → too late

## What matters most

1. **Critical** · vite 8.3.4 is affected by GHSA-p4f5-76q4-ffq7 (CVE-2026-140097) (QSI-2026-70949)\
   What to do: Upgrade to a fixed version (6.4.6, 7.3.8, 8.1.7, 8.2.5, 8.3.7).
2. **High** · quick-xml 0.26.0 is affected by RUSTSEC-2026-0194 (QSI-2026-70912)\
   What to do: Upgrade to a fixed version (0.41.0).
3. **High** · @fastify/busboy 2.1.1 is affected by GHSA-x8mw-p69m-v3mx (CVE-2026-19481) (QSI-2026-70922)\
   What to do: Upgrade to a fixed version (3.2.1).
4. **High** · brace-expansion 5.0.8 is affected by GHSA-6j4f-fj2g-mc7p (CVE-2026-102276) (QSI-2026-70924)\
   What to do: Upgrade to a fixed version (1.1.19, 2.1.5, 3.0.7, 5.0.10).

43 more in the full report.

## What the quantum-vulnerable cryptography protects

| Role | Algorithms | What to do |
|---|---|---|
| **Medium** · threshold signing and MPC protocols | Pedersen commitment | Track post-quantum threshold signatures (NIST IR 8214C) and keep the protocol layer ready to swap the… |
| **Medium** · role not determined | BLS12-381, ECDSA, Pedersen hash | Classify each usage, record data lifetimes, and plan migration to the post-quantum signature scheme that the… |

## Known vulnerable components

Advisories for the versions in use: 43; unlikely to apply to this build: 2 (no call path to the affected code, a module only tests use, functions not named in the code, a Cargo feature that is off or a platform not built); to review: 41.

---

Static review of source code and manifests; files analysed: 782. No requests were sent to the owner's systems.

Full report, content SHA-256: `c9276f1000abdebc32fdf74a1ccd7f6d1297ef7d54a4a85eb54a6f3a196eb449`

Full report signature (report.sig.json): Ed25519 key, then the ML-DSA-65 one where it co-signs, SHA-256 fingerprints `5b3cf9c9bd0fa54447e2b5dfa7a6bab569bd0c666fa46949599e5c348d17083e · ML-DSA-65 dbd4e297b3213d1d7577a565e76de14cc5ad0e409f1dc68291c67266fc95066a · SLH-DSA-SHA2-256s 6d1e94f1a2f2c7ceed060a843da4796a70d77a620ca38ecb63595b344dbfdbe5`. bundle.sig.json lists the SHA-256 of every file in this bundle and is signed too; verify-bundle checks it offline.

Preliminary findings need confirmation in the code; the full report gives the evidence, the limits of each check and how to re-test.