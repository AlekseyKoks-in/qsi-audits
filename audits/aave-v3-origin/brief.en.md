# Post-quantum cryptography review: aave-v3-origin @ 8305565ae342

*One-page brief* · Reviewed: 2026-12-22 09:04 UTC · Risk profile: Crypto exchange, custodian or wallet · Client: Aave DAO — public repository (passive review)

Source: https://github.com/aave-dao/aave-v3-origin/tree/8305565ae342f1773c42cd2e4593f175fe5968a0

**Post-quantum maturity:** Level 0 of 4 — no post-quantum cryptography. **Next step:** Inventory where classical public-key cryptography protects long-lived data and keys, and choose the first migration: usually a hybrid TLS key exchange and wrapped keys.

**Findings:** Critical 0 · High 0 · Medium 5 · Low 10 · Info 31

**Quantum timeline (Mosca: x + y − z):** Signatures 10 + 5 − 8 = 7 → too late

## What matters most

1. **Medium** · Chainlink price used without a freshness check (latestAnswer()) in… (QSI-2026-62094) · *preliminary*\
   What to do: Read updatedAt from latestRoundData and reject answers older than the feed's heartbeat; reject non-positive answers; on rollups consult…
2. **Medium** · Chainlink price used without a freshness check (latestAnswer()) in… (QSI-2026-62095) · *preliminary*\
   What to do: Read updatedAt from latestRoundData and reject answers older than the feed's heartbeat; reject non-positive answers; on rollups consult…
3. **Medium** · Chainlink price used without a freshness check (latestAnswer()) in src/contracts/misc/AaveOracle.sol (QSI-2026-62097) · *preliminary*\
   What to do: Read updatedAt from latestRoundData and reject answers older than the feed's heartbeat; reject non-positive answers; on rollups consult…
4. **Medium** · ERC-20 approve called directly, not through SafeERC20 (return value ignored) in… (QSI-2026-62102) · *preliminary*\
   What to do: Use OpenZeppelin SafeERC20 (safeTransfer, safeTransferFrom, forceApprove) or an equivalent that accepts both an empty return and true.

11 more in the full report.

## What the quantum-vulnerable cryptography protects

| Role | Algorithms | What to do |
|---|---|---|
| **Medium** · transaction and message signing | ECDSA | Follow each chain's post-quantum roadmap, avoid public-key reuse, and keep signers ready to add post-quantum… |

---

Static review of source code and manifests; files analysed: 571. No requests were sent to the owner's systems.

Full report, content SHA-256: `487c0b319908386c428f3de0a87bd5bcdae4c03cf849eb36b3f64bf1a3e42f8b`

Full report signature (report.sig.json): Ed25519 key, then the ML-DSA-65 one where it co-signs, SHA-256 fingerprints `5b3cf9c9bd0fa54447e2b5dfa7a6bab569bd0c666fa46949599e5c348d17083e · ML-DSA-65 dbd4e297b3213d1d7577a565e76de14cc5ad0e409f1dc68291c67266fc95066a · SLH-DSA-SHA2-256s 6d1e94f1a2f2c7ceed060a843da4796a70d77a620ca38ecb63595b344dbfdbe5`. bundle.sig.json lists the SHA-256 of every file in this bundle and is signed too; verify-bundle checks it offline.

Preliminary findings need confirmation in the code; the full report gives the evidence, the limits of each check and how to re-test.