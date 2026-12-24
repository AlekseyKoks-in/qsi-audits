# Post-quantum cryptography review: besu @ 1f1ebc2573e1

*One-page brief* · Reviewed: 2026-12-24 19:36 UTC · Risk profile: Crypto exchange, custodian or wallet · Client: Hyperledger Besu — public repository (passive review)

Source: https://github.com/besu-eth/besu/tree/1f1ebc2573e187a1339887fbc2a859f095029f21

**Post-quantum maturity:** Level 0 of 4 — no post-quantum cryptography. **Next step:** Inventory where classical public-key cryptography protects long-lived data and keys, and choose the first migration: usually a hybrid TLS key exchange and wrapped keys.

**Findings:** Critical 0 · High 0 · Medium 9 · Low 0 · Info 1

**Quantum timeline (Mosca: x + y − z):** Key establishment 10 + 5 − 8 = 7 → too late; Signatures 10 + 5 − 8 = 7 → too late

## What matters most

1. **Medium** · Transaction signing for 1 chain(s) relies on elliptic-curve signatures (QSI-2026-70199)\
   What to do: Follow each chain's post-quantum roadmap, avoid public-key reuse, and keep signers ready to add post-quantum signature schemes as chains…
2. **Medium** · Quantum-vulnerable ECDH: key wrapping and data encryption (1 file(s)) (QSI-2026-70198) · *preliminary*\
   What to do: Encrypt to ML-KEM or a hybrid KEM (X25519 + ML-KEM-768) and re-wrap any stored keys; data that may already have been copied needs its own…
3. **Medium** · Quantum-vulnerable ECDSA: transaction and message signing (6 file(s)) (QSI-2026-70195) · *preliminary*\
   What to do: Follow each chain's post-quantum roadmap, avoid public-key reuse, and keep signers ready to add post-quantum signature schemes as chains…
4. **Medium** · Constant IV or nonce next to a stream or AEAD cipher in… (QSI-2026-70200) · *confirmed by the analyst*\
   What to do: Draw a fresh random nonce per message (96 bits for GCM, or XChaCha20 with 192-bit nonces), or use a misuse-resistant mode (AES-GCM-SIV)…

5 more in the full report.

## What the quantum-vulnerable cryptography protects

| Role | Algorithms | What to do |
|---|---|---|
| **Medium** · key wrapping and data encryption | ECDH | Encrypt to ML-KEM or a hybrid KEM (X25519 + ML-KEM-768) and re-wrap any stored keys; data that may already… |
| **Medium** · transaction and message signing | BLS12-381, ECDSA, RSA | Follow each chain's post-quantum roadmap, avoid public-key reuse, and keep signers ready to add post-quantum… |
| **Medium** · role not determined | ECDSA, ECDH, BN254 (alt_bn128) | Classify each usage, record data lifetimes, and plan migration to ML-DSA (FIPS 204) or SLH-DSA (FIPS 205)… |

Analyst review: 1 confirmed, 0 not applicable, 0 dismissed as false positives. (QSI review, 2026-12-24)

---

Static review of source code and manifests; files analysed: 2792. No requests were sent to the owner's systems.

Full report, content SHA-256: `3add155e8f8397fa12f9cc711d24303cab5e07de9feeb537001e9f90181c3001`

Full report signature (report.sig.json): Ed25519 key, then the ML-DSA-65 one where it co-signs, SHA-256 fingerprints `5b3cf9c9bd0fa54447e2b5dfa7a6bab569bd0c666fa46949599e5c348d17083e · ML-DSA-65 dbd4e297b3213d1d7577a565e76de14cc5ad0e409f1dc68291c67266fc95066a · SLH-DSA-SHA2-256s 6d1e94f1a2f2c7ceed060a843da4796a70d77a620ca38ecb63595b344dbfdbe5`. bundle.sig.json lists the SHA-256 of every file in this bundle and is signed too; verify-bundle checks it offline.

Preliminary findings need confirmation in the code; the full report gives the evidence, the limits of each check and how to re-test.