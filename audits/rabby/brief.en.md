# Post-quantum cryptography review: rabby @ 663c0e80e9f6

*One-page brief* · Reviewed: 2026-12-25 13:37 UTC · Risk profile: Crypto exchange, custodian or wallet · Client: Rabby Wallet (DeBank) — public repository (passive review)

Source: https://github.com/RabbyHub/Rabby/tree/663c0e80e9f6139cbb87932ddea909e1e4a382f1

**Post-quantum maturity:** Level 0 of 4 — no post-quantum cryptography. **Next step:** Inventory where classical public-key cryptography protects long-lived data and keys, and choose the first migration: usually a hybrid TLS key exchange and wrapped keys.

**Findings:** Critical 0 · High 42 · Medium 62 · Low 4 · Info 168 (of them advisories unlikely to apply: 163)

**Quantum timeline (Mosca: x + y − z):** Key establishment 10 + 5 − 8 = 7 → too late; Signatures 10 + 5 − 8 = 7 → too late

## What matters most

1. **High** · lodash 4.17.21 is affected by GHSA-r5fr-rjxr-66jc (CVE-2026-4800) (QSI-2026-77138)\
   What to do: Upgrade to a fixed version (4.18.0).
2. **High** · zod 4.4.3 is affected by GHSA-mrhx-c7xc-m3w5 (CVE-2023-54404) (QSI-2026-77146)\
   What to do: Upgrade to a fixed version (4.6.6).
3. **High** · axios 0.24.0 is affected by GHSA-3g43-6gmg-66jw (CVE-2026-44495) (QSI-2026-77169)\
   What to do: Upgrade to a fixed version (0.31.1, 1.15.2).
4. **High** · axios 1.12.2 is affected by GHSA-3g43-6gmg-66jw (CVE-2026-44495) (QSI-2026-77190)\
   What to do: Upgrade to a fixed version (0.31.1, 1.15.2).

104 more in the full report.

## What the quantum-vulnerable cryptography protects

| Role | Algorithms | What to do |
|---|---|---|
| **Medium** · transaction and message signing | ECDSA | Follow each chain's post-quantum roadmap, avoid public-key reuse, and keep signers ready to add post-quantum… |
| **Medium** · role not determined | ECDSA | Classify each usage, record data lifetimes, and plan migration to ML-DSA (FIPS 204) or SLH-DSA (FIPS 205)… |

## Known vulnerable components

Advisories for the versions in use: 268; unlikely to apply to this build: 163 (no call path to the affected code, a module only tests use, functions not named in the code, a Cargo feature that is off or a platform not built); to review: 105.

Analyst review: 0 confirmed, 165 not applicable, 0 dismissed as false positives. (QSI review, 2026-11-22 and 2026-12-25)

---

Static review of source code and manifests; files analysed: 1696. No requests were sent to the owner's systems.

Full report, content SHA-256: `bfee4c8851105d53f585d7cc8ce30e174a5894826702e38994ca8f569e542c8f`

Full report signature (report.sig.json): Ed25519 key, then the ML-DSA-65 one where it co-signs, SHA-256 fingerprints `5b3cf9c9bd0fa54447e2b5dfa7a6bab569bd0c666fa46949599e5c348d17083e · ML-DSA-65 dbd4e297b3213d1d7577a565e76de14cc5ad0e409f1dc68291c67266fc95066a · SLH-DSA-SHA2-256s 6d1e94f1a2f2c7ceed060a843da4796a70d77a620ca38ecb63595b344dbfdbe5`. bundle.sig.json lists the SHA-256 of every file in this bundle and is signed too; verify-bundle checks it offline.

Preliminary findings need confirmation in the code; the full report gives the evidence, the limits of each check and how to re-test.