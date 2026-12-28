# Post-quantum cryptography review: nitro @ ccc5c828d9ea

*One-page brief* · Reviewed: 2026-12-28 21:13 UTC · Risk profile: Web3 project · Client: Offchain Labs (Arbitrum) — public repository (passive review)

Source: https://github.com/OffchainLabs/nitro/tree/ccc5c828d9ea22f161efc784bac4d4a6559b7e59

**Post-quantum maturity:** Level 3 of 4 — hybrid protection in a critical path. **Next step:** Pin the toolchain version and set the TLS groups in the code (X25519MLKEM768 first): the hybrid key exchange found rests on a default the code does not show, and a toolchain or library change would change it.

**Findings:** Critical 0 · High 4 · Medium 23 · Low 75 · Info 180 (of them advisories unlikely to apply: 197)

**Quantum timeline (Mosca: x + y − z):** Signatures 10 + 5 − 12 = 3 → too late

## What matters most

1. **High** · ruzstd 0.8.2 is affected by RUSTSEC-2026-0344 (QSI-2026-78082)\
   What to do: Upgrade to a fixed version (0.9.1).
2. **High** · p3-challenger 0.3.3-succinct is affected by GHSA-vj64-rjf3-w3v7 (CVE-2026-46654) (QSI-2026-78097)\
   What to do: Upgrade to a fixed version (0.4.3, 0.5.3).
3. **High** · ruzstd 0.8.3 is affected by RUSTSEC-2026-0344 (QSI-2026-78207)\
   What to do: Upgrade to a fixed version (0.9.1).
4. **Medium** · Raw ecrecover usage in contracts-local/src/osp/ReferenceDAProofValidator.sol (QSI-2026-78041) · *preliminary*\
   What to do: Use OpenZeppelin ECDSA.recover with EIP-712 domain separation and nonces.

98 more in the full report.

## What the quantum-vulnerable cryptography protects

| Role | Algorithms | What to do |
|---|---|---|
| **Medium** · transaction and message signing | ECDSA, Ed25519 | Follow each chain's post-quantum roadmap, avoid public-key reuse, and keep signers ready to add post-quantum… |
| **Medium** · authentication and identity (certificates, tokens, device attestation) | ECDSA, Ed25519 | Keep credentials short-lived and plan ML-DSA certificates, tokens and keys as the ecosystem supports them |
| **Medium** · role not determined | ECDSA | Classify each usage, record data lifetimes, and plan migration to ML-DSA (FIPS 204) or SLH-DSA (FIPS 205)… |

## Known vulnerable components

Advisories for the versions in use: 257; unlikely to apply to this build: 197 (no call path to the affected code, a module only tests use, functions not named in the code, a Cargo feature that is off or a platform not built); to review: 60.

Analyst review: 0 confirmed, 156 not applicable, 0 dismissed as false positives. (QSI review, 2026-12-23 and 2026-12-28)

---

Static review of source code and manifests; files analysed: 1008. No requests were sent to the owner's systems.

Full report, content SHA-256: `bf927634362176a6c26a68ef3a54c639019eab6079aa1ee589cf8ca0fb6b4cdb`

Full report signature (report.sig.json): Ed25519 key, then the ML-DSA-65 one where it co-signs, SHA-256 fingerprints `5b3cf9c9bd0fa54447e2b5dfa7a6bab569bd0c666fa46949599e5c348d17083e · ML-DSA-65 dbd4e297b3213d1d7577a565e76de14cc5ad0e409f1dc68291c67266fc95066a · SLH-DSA-SHA2-256s 6d1e94f1a2f2c7ceed060a843da4796a70d77a620ca38ecb63595b344dbfdbe5`. bundle.sig.json lists the SHA-256 of every file in this bundle and is signed too; verify-bundle checks it offline.

Preliminary findings need confirmation in the code; the full report gives the evidence, the limits of each check and how to re-test.