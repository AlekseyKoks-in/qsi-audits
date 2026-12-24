# Post-quantum cryptography review: rs-soroban-env @ 0c99950e9612

*One-page brief* · Reviewed: 2026-12-24 20:08 UTC · Risk profile: Crypto exchange, custodian or wallet · Client: Stellar Development Foundation — public repository (passive review)

Source: https://github.com/stellar/rs-soroban-env/tree/0c99950e96128beba3319aa96b116646ce974e69

**Post-quantum maturity:** Level 2 of 4 — post-quantum in use outside the critical paths. **Next step:** Extend post-quantum protection to the critical roles that stay classical, starting with what can be recorded today (wrapped keys, channel key exchange).

**Findings:** Critical 0 · High 0 · Medium 7 · Low 16 · Info 4 (of them advisories unlikely to apply: 11)

**Quantum timeline (Mosca: x + y − z):** Signatures 10 + 5 − 8 = 7 → too late

## What matters most

1. **Medium** · Quantum-vulnerable Ed25519: transaction and message signing (1 file(s)) (QSI-2026-71796) · *preliminary*\
   What to do: Follow each chain's post-quantum roadmap, avoid public-key reuse, and keep signers ready to add post-quantum signature schemes as chains…
2. **Medium** · Quantum-vulnerable BN254 (alt_bn128): role not determined (1 file(s)) (QSI-2026-71797) · *preliminary*\
   What to do: Classify each usage, record data lifetimes, and plan migration to the post-quantum signature scheme that the network or protocol adopts…
3. **Medium** · Quantum-vulnerable ECDSA: role not determined (1 file(s)) (QSI-2026-71798) · *preliminary*\
   What to do: Classify each usage, record data lifetimes, and plan migration to ML-DSA (FIPS 204) or SLH-DSA (FIPS 205), in a hybrid/composite form…
4. **Medium** · Quantum-vulnerable Ed25519: role not determined (4 file(s)) (QSI-2026-71799) · *preliminary*\
   What to do: Classify each usage, record data lifetimes, and plan migration to ML-DSA (FIPS 204) or SLH-DSA (FIPS 205), in a hybrid/composite form…

19 more in the full report.

## What the quantum-vulnerable cryptography protects

| Role | Algorithms | What to do |
|---|---|---|
| **Medium** · transaction and message signing | Ed25519 | Follow each chain's post-quantum roadmap, avoid public-key reuse, and keep signers ready to add post-quantum… |
| **Medium** · role not determined | Ed25519, BLS12-381, BN254 (alt_bn128), ECDSA | Classify each usage, record data lifetimes, and plan migration to the post-quantum signature scheme that the… |

## Known vulnerable components

Advisories for the versions in use: 19; unlikely to apply to this build: 11 (no call path to the affected code, a module only tests use, functions not named in the code, a Cargo feature that is off or a platform not built); to review: 8.

---

Static review of source code and manifests; files analysed: 129. No requests were sent to the owner's systems.

Full report, content SHA-256: `d7d69dbe73529668f4b2ae8d3070a4c90178812040bf72af225406a70b34bf63`

Full report signature (report.sig.json): Ed25519 key, then the ML-DSA-65 one where it co-signs, SHA-256 fingerprints `5b3cf9c9bd0fa54447e2b5dfa7a6bab569bd0c666fa46949599e5c348d17083e · ML-DSA-65 dbd4e297b3213d1d7577a565e76de14cc5ad0e409f1dc68291c67266fc95066a · SLH-DSA-SHA2-256s 6d1e94f1a2f2c7ceed060a843da4796a70d77a620ca38ecb63595b344dbfdbe5`. bundle.sig.json lists the SHA-256 of every file in this bundle and is signed too; verify-bundle checks it offline.

Preliminary findings need confirmation in the code; the full report gives the evidence, the limits of each check and how to re-test.