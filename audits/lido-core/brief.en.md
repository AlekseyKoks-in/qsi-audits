# Post-quantum cryptography review: lido-core @ 2bd532298d85

*One-page brief* · Reviewed: 2026-12-25 13:22 UTC · Risk profile: Crypto exchange, custodian or wallet · Client: Lido — public repository (passive review)

Source: https://github.com/lidofinance/core/tree/2bd532298d85cdf520169fdc0c5fb0cc9baf03c3

**Post-quantum maturity:** Level 0 of 4 — no post-quantum cryptography. **Next step:** Inventory where classical public-key cryptography protects long-lived data and keys, and choose the first migration: usually a hybrid TLS key exchange and wrapped keys.

**Findings:** Critical 0 · High 0 · Medium 10 · Low 11 · Info 69 (of them advisories unlikely to apply: 61)

**Quantum timeline (Mosca: x + y − z):** Signatures 10 + 5 − 8 = 7 → too late

## What matters most

1. **Medium** · Solidity < 0.8 without built-in overflow checks (0.4.24) in 7 file(s) (QSI-2026-75459) · *preliminary*\
   What to do: Upgrade to Solidity ≥ 0.8 or use SafeMath consistently.
2. **Medium** · Solidity < 0.8 without built-in overflow checks (0.6.11) in 1 file(s) (QSI-2026-75461) · *preliminary*\
   What to do: Upgrade to Solidity ≥ 0.8 or use SafeMath consistently.
3. **Medium** · Solidity < 0.8 without built-in overflow checks (0.6.12) in 1 file(s) (QSI-2026-75462) · *preliminary*\
   What to do: Upgrade to Solidity ≥ 0.8 or use SafeMath consistently.
4. **Medium** · Raw ecrecover usage in contracts/common/lib/ECDSA.sol (QSI-2026-75474) · *preliminary*\
   What to do: Use OpenZeppelin ECDSA.recover with EIP-712 domain separation and nonces.

17 more in the full report.

## What the quantum-vulnerable cryptography protects

| Role | Algorithms | What to do |
|---|---|---|
| **Medium** · transaction and message signing | ECDSA | Follow each chain's post-quantum roadmap, avoid public-key reuse, and keep signers ready to add post-quantum… |
| **Medium** · role not determined | BLS12-381, ECDSA | Classify each usage, record data lifetimes, and plan migration to ML-DSA (FIPS 204) or SLH-DSA (FIPS 205)… |

## Known vulnerable components

Advisories for the versions in use: 61; unlikely to apply to this build: 61 (no call path to the affected code, a module only tests use, functions not named in the code, a Cargo feature that is off or a platform not built); to review: 0.

Analyst review: 0 confirmed, 62 not applicable, 0 dismissed as false positives. (QSI review, 2026-11-24 and 2026-12-25)

---

Static review of source code and manifests; files analysed: 267. No requests were sent to the owner's systems.

Full report, content SHA-256: `7a288b364b963c3c11eb47406d3820bb26a96cd8e02894070b885975416b3ee8`

Full report signature (report.sig.json): Ed25519 key, then the ML-DSA-65 one where it co-signs, SHA-256 fingerprints `5b3cf9c9bd0fa54447e2b5dfa7a6bab569bd0c666fa46949599e5c348d17083e · ML-DSA-65 dbd4e297b3213d1d7577a565e76de14cc5ad0e409f1dc68291c67266fc95066a · SLH-DSA-SHA2-256s 6d1e94f1a2f2c7ceed060a843da4796a70d77a620ca38ecb63595b344dbfdbe5`. bundle.sig.json lists the SHA-256 of every file in this bundle and is signed too; verify-bundle checks it offline.

Preliminary findings need confirmation in the code; the full report gives the evidence, the limits of each check and how to re-test.