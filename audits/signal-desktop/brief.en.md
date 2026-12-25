# Post-quantum cryptography review: signal-desktop @ 17502b9d1a9e

*One-page brief* · Reviewed: 2026-12-25 13:24 UTC · Risk profile: Crypto exchange, custodian or wallet · Client: Signal Messenger — public repository (passive review)

Source: https://github.com/signalapp/Signal-Desktop/tree/17502b9d1a9e34af689f31508c4ac4ccee5b5cb7

**Post-quantum maturity:** Level 2 of 4 — post-quantum in use outside the critical paths. **Next step:** Extend post-quantum protection to the critical roles that stay classical, starting with what can be recorded today (wrapped keys, channel key exchange).

**Findings:** Critical 0 · High 1 · Medium 2 · Low 0 · Info 32 (of them advisories unlikely to apply: 29)

**Quantum timeline (Mosca: x + y − z):** Key establishment 10 + 5 − 8 = 7 → too late

## What matters most

1. **High** · zod 4.3.6 is affected by GHSA-mrhx-c7xc-m3w5 (CVE-2023-54404) (QSI-2026-75896)\
   What to do: Upgrade to a fixed version (4.6.6).
2. **Medium** · Quantum-vulnerable X25519: key wrapping and data encryption (2 file(s)) (QSI-2026-75894) · *preliminary*\
   What to do: Encrypt to ML-KEM or a hybrid KEM (X25519 + ML-KEM-768) and re-wrap any stored keys; data that may already have been copied needs its own…
3. **Medium** · Quantum-vulnerable X25519: role not determined (3 file(s)) (QSI-2026-75892) · *preliminary*\
   What to do: Classify each usage, record data lifetimes, and plan migration to hybrid key establishment with ML-KEM (FIPS 203), e.g. X25519MLKEM768 in…

## What the quantum-vulnerable cryptography protects

| Role | Algorithms | What to do |
|---|---|---|
| **Medium** · key wrapping and data encryption | X25519 | Encrypt to ML-KEM or a hybrid KEM (X25519 + ML-KEM-768) and re-wrap any stored keys; data that may already… |
| **Medium** · role not determined | X25519 | Classify each usage, record data lifetimes, and plan migration to hybrid key establishment with ML-KEM (FIPS… |

## Known vulnerable components

Advisories for the versions in use: 30; unlikely to apply to this build: 29 (no call path to the affected code, a module only tests use, functions not named in the code, a Cargo feature that is off or a platform not built); to review: 1.

Analyst review: 0 confirmed, 30 not applicable, 0 dismissed as false positives. (QSI review, 2026-11-24 and 2026-12-25)

---

Static review of source code and manifests; files analysed: 2199. No requests were sent to the owner's systems.

Full report, content SHA-256: `f510985b14d363d9d7bd86560d925294001a9f17d38e2a3852f4f1d41aa40524`

Full report signature (report.sig.json): Ed25519 key, then the ML-DSA-65 one where it co-signs, SHA-256 fingerprints `5b3cf9c9bd0fa54447e2b5dfa7a6bab569bd0c666fa46949599e5c348d17083e · ML-DSA-65 dbd4e297b3213d1d7577a565e76de14cc5ad0e409f1dc68291c67266fc95066a · SLH-DSA-SHA2-256s 6d1e94f1a2f2c7ceed060a843da4796a70d77a620ca38ecb63595b344dbfdbe5`. bundle.sig.json lists the SHA-256 of every file in this bundle and is signed too; verify-bundle checks it offline.

Preliminary findings need confirmation in the code; the full report gives the evidence, the limits of each check and how to re-test.