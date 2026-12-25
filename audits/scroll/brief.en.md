# Post-quantum cryptography review: scroll @ 3046bbd18a6a

*One-page brief* · Reviewed: 2026-12-25 13:26 UTC · Risk profile: Crypto exchange, custodian or wallet · Client: scroll — public repository (passive review)

Source: https://github.com/scroll-tech/scroll/tree/3046bbd18a6a05bf29dd3ffef7b5676203201050

**Post-quantum maturity:** Level 3 of 4 — hybrid protection in a critical path. **Next step:** Pin the toolchain version and set the TLS groups in the code (X25519MLKEM768 first): the hybrid key exchange found rests on a default the code does not show, and a toolchain or library change would change it.

**Findings:** Critical 0 · High 3 · Medium 17 · Low 60 · Info 154 (of them advisories unlikely to apply: 122)

**Quantum timeline (Mosca: x + y − z):** Signatures 10 + 5 − 8 = 7 → too late

## What matters most

1. **High** · TLS certificate verification disabled in bridge-history-api/cmd/api/app/app.go (QSI-2026-76229)\
   What to do: Remove the override; use a proper CA bundle or pinning.
2. **High** · github.com/klauspost/compress v1.17.9 is affected by GHSA-fpmh-frq8-7rj8 (CVE-2026-116591… (QSI-2026-76357)\
   What to do: Upgrade to a fixed version (1.20.2).
3. **High** · github.com/golang-jwt/jwt/v4 v4.5.0 is affected by GHSA-mh63-6h87-95cp (CVE-2025-30204… (QSI-2026-76440)\
   What to do: Upgrade to a fixed version (4.5.2).
4. **Medium** · golang.org/x/net v0.25.0 is affected by GHSA-vvgc-356p-c3xw (CVE-2025-22872, GO-2025-3595) (QSI-2026-76380)\
   What to do: Upgrade to a fixed version (0.38.0).

76 more in the full report.

## What the quantum-vulnerable cryptography protects

| Role | Algorithms | What to do |
|---|---|---|
| **Medium** · transaction and message signing | ECDSA | Follow each chain's post-quantum roadmap, avoid public-key reuse, and keep signers ready to add post-quantum… |
| **Medium** · authentication and identity (certificates, tokens, device attestation) | ECDSA | Keep credentials short-lived and plan ML-DSA certificates, tokens and keys as the ecosystem supports them |
| **Medium** · role not determined | ECDSA | Classify each usage, record data lifetimes, and plan migration to ML-DSA (FIPS 204) or SLH-DSA (FIPS 205)… |

## Known vulnerable components

Advisories for the versions in use: 176; unlikely to apply to this build: 122 (no call path to the affected code, a module only tests use, functions not named in the code, a Cargo feature that is off or a platform not built); to review: 54.

Analyst review: 0 confirmed, 10 not applicable, 4 dismissed as false positives. (QSI review, 2026-11-24 and 2026-12-25)

---

Static review of source code and manifests; files analysed: 401. No requests were sent to the owner's systems.

Full report, content SHA-256: `a10ec1b5079d0aa9676338b3d8013476e8a851bae22d4253b17819c714a6fda2`

Full report signature (report.sig.json): Ed25519 key, then the ML-DSA-65 one where it co-signs, SHA-256 fingerprints `5b3cf9c9bd0fa54447e2b5dfa7a6bab569bd0c666fa46949599e5c348d17083e · ML-DSA-65 dbd4e297b3213d1d7577a565e76de14cc5ad0e409f1dc68291c67266fc95066a · SLH-DSA-SHA2-256s 6d1e94f1a2f2c7ceed060a843da4796a70d77a620ca38ecb63595b344dbfdbe5`. bundle.sig.json lists the SHA-256 of every file in this bundle and is signed too; verify-bundle checks it offline.

Preliminary findings need confirmation in the code; the full report gives the evidence, the limits of each check and how to re-test.