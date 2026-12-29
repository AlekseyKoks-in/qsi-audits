# Post-quantum cryptography review: rage @ b5b68c4f4f7e

*One-page brief* · Reviewed: 2026-12-29 15:52 UTC · Risk profile: Crypto exchange, custodian or wallet · Client: str4d (rage / age encryption) — public repository (passive review)

Source: https://github.com/str4d/rage/tree/b5b68c4f4f7ea5c368bc060f6fe0237549c3a13f

**Post-quantum maturity:** Level 1 of 4 — post-quantum code present, not wired. **Next step:** Wire the existing post-quantum primitive into a critical path (key wrapping or the channel) behind a hybrid construction, and test interoperability.

**Findings:** Critical 0 · High 0 · Medium 4 · Low 19 · Info 13 (of them advisories unlikely to apply: 22)

**Quantum timeline (Mosca: x + y − z):** Key establishment 10 + 5 − 8 = 7 → too late; Signatures 10 + 5 − 8 = 7 → too late

## What matters most

1. **Medium** · Quantum-vulnerable X25519: key wrapping and data encryption (4 file(s)) (QSI-2026-78987) · *preliminary*\
   What to do: Encrypt to ML-KEM or a hybrid KEM (X25519 + ML-KEM-768) and re-wrap any stored keys; data that may already have been copied needs its own…
2. **Medium** · Quantum-vulnerable X25519: role not determined (5 file(s)) (QSI-2026-78986) · *preliminary*\
   What to do: Classify each usage, record data lifetimes, and plan migration to hybrid key establishment with ML-KEM (FIPS 203), e.g. X25519MLKEM768 in…
3. **Medium** · Quantum-vulnerable RSA: authentication and identity (certificates, tokens, device attestation) (3… (QSI-2026-78988) · *preliminary*\
   What to do: Keep credentials short-lived and plan ML-DSA certificates, tokens and keys as the ecosystem supports them.
4. **Medium** · rsa 0.10.0-rc.18 is affected by GHSA-c38w-74pg-36hr (CVE-2023-49092, RUSTSEC-2023-0071) (QSI-2026-78997)\
   What to do: Upgrade to a fixed version (0.10.0).

19 more in the full report.

## What the quantum-vulnerable cryptography protects

| Role | Algorithms | What to do |
|---|---|---|
| **Medium** · key wrapping and data encryption | X25519 | Encrypt to ML-KEM or a hybrid KEM (X25519 + ML-KEM-768) and re-wrap any stored keys; data that may already… |
| **Medium** · authentication and identity (certificates, tokens, device attestation) | RSA | Keep credentials short-lived and plan ML-DSA certificates, tokens and keys as the ecosystem supports them |
| **Medium** · role not determined | X25519 | Classify each usage, record data lifetimes, and plan migration to hybrid key establishment with ML-KEM (FIPS… |

## Known vulnerable components

Advisories for the versions in use: 28; unlikely to apply to this build: 22 (no call path to the affected code, a module only tests use, functions not named in the code, a Cargo feature that is off or a platform not built); to review: 6.

Analyst review: 0 confirmed, 8 not applicable, 0 dismissed as false positives. (QSI review, 2026-12-29)

---

Static review of source code and manifests; files analysed: 54. No requests were sent to the owner's systems.

Full report, content SHA-256: `b3ab753d2b98fb40580127627ab03ec68e1983ff4fae7f6b23464a892d356a61`

Full report signature (report.sig.json): Ed25519 key, then the ML-DSA-65 one where it co-signs, SHA-256 fingerprints `5b3cf9c9bd0fa54447e2b5dfa7a6bab569bd0c666fa46949599e5c348d17083e · ML-DSA-65 dbd4e297b3213d1d7577a565e76de14cc5ad0e409f1dc68291c67266fc95066a · SLH-DSA-SHA2-256s 6d1e94f1a2f2c7ceed060a843da4796a70d77a620ca38ecb63595b344dbfdbe5`. bundle.sig.json lists the SHA-256 of every file in this bundle and is signed too; verify-bundle checks it offline.

Preliminary findings need confirmation in the code; the full report gives the evidence, the limits of each check and how to re-test.