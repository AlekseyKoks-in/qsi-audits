# Post-quantum cryptography review: arc-node @ 6e764023ee65

*One-page brief* · Reviewed: 2026-12-29 15:46 UTC · Risk profile: Crypto exchange, custodian or wallet · Client: Circle (Arc) — public repository (passive review)

Source: https://github.com/circlefin/arc-node/tree/6e764023ee6515fe70573e123ed2db912a7207b4

**Post-quantum maturity:** Level 2 of 4 — post-quantum in use outside the critical paths. **Next step:** Extend post-quantum protection to the critical roles that stay classical, starting with what can be recorded today (wrapped keys, channel key exchange).

**Findings:** Critical 0 · High 4 · Medium 15 · Low 49 · Info 103 (of them advisories unlikely to apply: 47)

**Quantum timeline (Mosca: x + y − z):** Signatures 10 + 5 − 8 = 7 → too late

## What matters most

1. **High** · libp2p-quic 0.13.0 is affected by GHSA-5hq8-qhww-jm7q (CVE-2026-61544, RUSTSEC-2026-0525) (QSI-2026-78609)\
   What to do: Upgrade to a fixed version (0.13.1).
2. **High** · quinn-proto 0.11.15 is affected by RUSTSEC-2026-0341 (QSI-2026-78627)\
   What to do: Upgrade to a fixed version (0.11.17).
3. **High** · yamux 0.13.8 is affected by GHSA-4w32-2493-32g7 (CVE-2026-31814) (QSI-2026-78656)\
   What to do: Upgrade to a fixed version (0.13.9).
4. **Medium** · Quantum-vulnerable ECDSA: transaction and message signing (38 file(s)) (QSI-2026-78514) · *preliminary*\
   What to do: Follow each chain's post-quantum roadmap, avoid public-key reuse, and keep signers ready to add post-quantum signature schemes as chains…

64 more in the full report.

## What the quantum-vulnerable cryptography protects

| Role | Algorithms | What to do |
|---|---|---|
| **Medium** · transaction and message signing | ECDSA, Ed25519 | Follow each chain's post-quantum roadmap, avoid public-key reuse, and keep signers ready to add post-quantum… |
| **Medium** · role not determined | Ed25519, ECDSA | Classify each usage, record data lifetimes, and plan migration to ML-DSA (FIPS 204) or SLH-DSA (FIPS 205)… |

## Known vulnerable components

Advisories for the versions in use: 93; unlikely to apply to this build: 47 (no call path to the affected code, a module only tests use, functions not named in the code, a Cargo feature that is off or a platform not built); to review: 46.

Analyst review: 0 confirmed, 29 not applicable, 0 dismissed as false positives. (QSI review, 2026-12-29)

---

Static review of source code and manifests; files analysed: 1064. No requests were sent to the owner's systems.

Full report, content SHA-256: `9911cf13662441dc04ae3570d980516197f9f26e0d54ccae335eb78890f03140`

Full report signature (report.sig.json): Ed25519 key, then the ML-DSA-65 one where it co-signs, SHA-256 fingerprints `5b3cf9c9bd0fa54447e2b5dfa7a6bab569bd0c666fa46949599e5c348d17083e · ML-DSA-65 dbd4e297b3213d1d7577a565e76de14cc5ad0e409f1dc68291c67266fc95066a · SLH-DSA-SHA2-256s 6d1e94f1a2f2c7ceed060a843da4796a70d77a620ca38ecb63595b344dbfdbe5`. bundle.sig.json lists the SHA-256 of every file in this bundle and is signed too; verify-bundle checks it offline.

Preliminary findings need confirmation in the code; the full report gives the evidence, the limits of each check and how to re-test.