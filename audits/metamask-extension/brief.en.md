# Post-quantum cryptography review: metamask-extension @ d2db7ee9a19b

*One-page brief* · Reviewed: 2026-12-25 13:28 UTC · Risk profile: Crypto exchange, custodian or wallet · Client: MetaMask (Consensys) — public repository (passive review)

Source: https://github.com/MetaMask/metamask-extension/tree/d2db7ee9a19b0322105618521370ab690911209f

**Post-quantum maturity:** Level 0 of 4 — no post-quantum cryptography. **Next step:** Inventory where classical public-key cryptography protects long-lived data and keys, and choose the first migration: usually a hybrid TLS key exchange and wrapped keys.

**Findings:** Critical 0 · High 2 · Medium 17 · Low 2 · Info 22 (of them advisories unlikely to apply: 19)

**Quantum timeline (Mosca: x + y − z):** Key establishment 10 + 5 − 8 = 7 → too late; Signatures 10 + 5 − 8 = 7 → too late

## What matters most

1. **High** · zod 3.25.76 is affected by GHSA-mrhx-c7xc-m3w5 (CVE-2023-54404) (QSI-2026-76507)\
   What to do: Upgrade to a fixed version (4.6.6).
2. **High** · zod 4.6.5 is affected by GHSA-mrhx-c7xc-m3w5 (CVE-2023-54404) (QSI-2026-76508)\
   What to do: Upgrade to a fixed version (4.6.6).
3. **Medium** · Quantum-vulnerable RSA key (2048-bit) in development/webpack/utils/constants.ts (QSI-2026-76471)\
   What to do: Inventory and plan migration to ML-DSA (FIPS 204) where it signs or ML-KEM (FIPS 203) where it encrypts, in a hybrid form where the…
4. **Medium** · Non-cryptographic RNG near security-sensitive identifiers in app/scripts/sidepanel/background.ts (QSI-2026-76470) · *preliminary*\
   What to do: Use a CSPRNG (secrets, crypto.getRandomValues, crypto/rand).

17 more in the full report.

## What the quantum-vulnerable cryptography protects

| Role | Algorithms | What to do |
|---|---|---|
| **Medium** · transaction and message signing | ECDSA | Follow each chain's post-quantum roadmap, avoid public-key reuse, and keep signers ready to add post-quantum… |
| **Medium** · role not determined | ECDSA, ECDH | Classify each usage, record data lifetimes, and plan migration to ML-DSA (FIPS 204) or SLH-DSA (FIPS 205)… |

## Known vulnerable components

Advisories for the versions in use: 34; unlikely to apply to this build: 19 (no call path to the affected code, a module only tests use, functions not named in the code, a Cargo feature that is off or a platform not built); to review: 15.

Analyst review: 0 confirmed, 19 not applicable, 0 dismissed as false positives. (QSI review, 2026-12-25)

---

Static review of source code and manifests; files analysed: 4856. No requests were sent to the owner's systems.

Full report, content SHA-256: `f74bc05c1936247956f83428224aaf19f0ac284a3b464a46e0f57cb0288e382e`

Full report signature (report.sig.json): Ed25519 key, then the ML-DSA-65 one where it co-signs, SHA-256 fingerprints `5b3cf9c9bd0fa54447e2b5dfa7a6bab569bd0c666fa46949599e5c348d17083e · ML-DSA-65 dbd4e297b3213d1d7577a565e76de14cc5ad0e409f1dc68291c67266fc95066a · SLH-DSA-SHA2-256s 6d1e94f1a2f2c7ceed060a843da4796a70d77a620ca38ecb63595b344dbfdbe5`. bundle.sig.json lists the SHA-256 of every file in this bundle and is signed too; verify-bundle checks it offline.

Preliminary findings need confirmation in the code; the full report gives the evidence, the limits of each check and how to re-test.