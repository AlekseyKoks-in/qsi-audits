# Post-quantum cryptography review: reown-appkit @ 8f9f39f1dfe0

*One-page brief* · Reviewed: 2026-12-25 13:32 UTC · Risk profile: Crypto exchange, custodian or wallet · Client: Reown (ex-WalletConnect) — public repository (passive review)

Source: https://github.com/reown-com/appkit/tree/8f9f39f1dfe0a21bb619dd9a33b6d7500523298b

**Post-quantum maturity:** Level 0 of 4 — no post-quantum cryptography. **Next step:** Inventory where classical public-key cryptography protects long-lived data and keys, and choose the first migration: usually a hybrid TLS key exchange and wrapped keys.

**Findings:** Critical 0 · High 13 · Medium 23 · Low 2 · Info 306 (of them advisories unlikely to apply: 302)

**Quantum timeline (Mosca: x + y − z):** Signatures 10 + 5 − 8 = 7 → too late

## What matters most

1. **High** · zod 3.22.4 is affected by GHSA-mrhx-c7xc-m3w5 (CVE-2023-54404) (QSI-2026-76891)\
   What to do: Upgrade to a fixed version (4.6.6).
2. **High** · axios 1.18.0 is affected by GHSA-r4gj-5m52-g5wh (CVE-2026-101907) (QSI-2026-76909)\
   What to do: Upgrade to a fixed version (1.20.0).
3. **High** · axios 1.8.4 is affected by GHSA-3g43-6gmg-66jw (CVE-2026-44495) (QSI-2026-76915)\
   What to do: Upgrade to a fixed version (0.31.1, 1.15.2).
4. **High** · zod 3.25.76 is affected by GHSA-mrhx-c7xc-m3w5 (CVE-2023-54404) (QSI-2026-77127)\
   What to do: Upgrade to a fixed version (4.6.6).

34 more in the full report.

## What the quantum-vulnerable cryptography protects

| Role | Algorithms | What to do |
|---|---|---|
| **Medium** · transaction and message signing | ECDSA, Ed25519, Schnorr (BIP-340), sr25519 | Follow each chain's post-quantum roadmap, avoid public-key reuse, and keep signers ready to add post-quantum… |
| **Medium** · role not determined | ECDSA, Ed25519 | Classify each usage, record data lifetimes, and plan migration to ML-DSA (FIPS 204) or SLH-DSA (FIPS 205)… |

## Known vulnerable components

Advisories for the versions in use: 335; unlikely to apply to this build: 302 (no call path to the affected code, a module only tests use, functions not named in the code, a Cargo feature that is off or a platform not built); to review: 33.

Analyst review: 0 confirmed, 303 not applicable, 0 dismissed as false positives. (QSI review, 2026-11-24 and 2026-12-25)

---

Static review of source code and manifests; files analysed: 1246. No requests were sent to the owner's systems.

Full report, content SHA-256: `193e2f076b01e9b04b77727cdba6acf23afa022d9c5134abdfcb4b1f3465bda2`

Full report signature (report.sig.json): Ed25519 key, then the ML-DSA-65 one where it co-signs, SHA-256 fingerprints `5b3cf9c9bd0fa54447e2b5dfa7a6bab569bd0c666fa46949599e5c348d17083e · ML-DSA-65 dbd4e297b3213d1d7577a565e76de14cc5ad0e409f1dc68291c67266fc95066a · SLH-DSA-SHA2-256s 6d1e94f1a2f2c7ceed060a843da4796a70d77a620ca38ecb63595b344dbfdbe5`. bundle.sig.json lists the SHA-256 of every file in this bundle and is signed too; verify-bundle checks it offline.

Preliminary findings need confirmation in the code; the full report gives the evidence, the limits of each check and how to re-test.