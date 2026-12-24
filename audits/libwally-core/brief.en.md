# Post-quantum cryptography review: libwally-core @ 374df231d054

*One-page brief* · Reviewed: 2026-12-24 20:06 UTC · Risk profile: Crypto exchange, custodian or wallet · Client: Blockstream (libwally) — public repository (passive review)

Source: https://github.com/ElementsProject/libwally-core/tree/374df231d05410a31d605b31c1cc5256581381d7

**Post-quantum maturity:** Level 0 of 4 — no post-quantum cryptography. **Next step:** Inventory where classical public-key cryptography protects long-lived data and keys, and choose the first migration: usually a hybrid TLS key exchange and wrapped keys.

**Findings:** Critical 0 · High 0 · Medium 7 · Low 0 · Info 3

**Quantum timeline (Mosca: x + y − z):** Key establishment 10 + 5 − 8 = 7 → too late; Signatures 10 + 5 − 8 = 7 → too late

## What matters most

1. **Medium** · Quantum-vulnerable RSA key (4096-bit) in SECURITY.md (QSI-2026-71717)\
   What to do: Inventory and plan migration to ML-DSA (FIPS 204) where it signs or ML-KEM (FIPS 203) where it encrypts, in a hybrid form where the…
2. **Medium** · Quantum-vulnerable ECDH: key wrapping and data encryption (2 file(s)) (QSI-2026-71720) · *confirmed by the analyst*\
   What to do: Encrypt to ML-KEM or a hybrid KEM (X25519 + ML-KEM-768) and re-wrap any stored keys; data that may already have been copied needs its own…
3. **Medium** · Quantum-vulnerable ECDSA: transaction and message signing (37 file(s)) (QSI-2026-71722) · *confirmed by the analyst*\
   What to do: Follow each chain's post-quantum roadmap, avoid public-key reuse, and keep signers ready to add post-quantum signature schemes as chains…
4. **Medium** · Quantum-vulnerable Schnorr (BIP-340): transaction and message signing (7 file(s)) (QSI-2026-71724) · *confirmed by the analyst*\
   What to do: Follow each chain's post-quantum roadmap, avoid public-key reuse, and keep signers ready to add post-quantum signature schemes as chains…

3 more in the full report.

## What the quantum-vulnerable cryptography protects

| Role | Algorithms | What to do |
|---|---|---|
| **Medium** · key wrapping and data encryption | ECDH | Encrypt to ML-KEM or a hybrid KEM (X25519 + ML-KEM-768) and re-wrap any stored keys; data that may already… |
| **Medium** · threshold signing and MPC protocols | Pedersen commitment | Track post-quantum threshold signatures (NIST IR 8214C) and keep the protocol layer ready to swap the… |
| **Medium** · transaction and message signing | ECDSA, Schnorr (BIP-340) | Follow each chain's post-quantum roadmap, avoid public-key reuse, and keep signers ready to add post-quantum… |
| **Medium** · role not determined | ECDH, ECDSA, Schnorr (BIP-340) | Classify each usage, record data lifetimes, and plan migration to hybrid key establishment with ML-KEM (FIPS… |

Analyst review: 6 confirmed, 1 not applicable, 0 dismissed as false positives. (QSI review, 2026-10-29)

---

Static review of source code and manifests; files analysed: 256. No requests were sent to the owner's systems.

Full report, content SHA-256: `4a170dafe82569f57bf28765eeb6ee83022ee7c6dd510707b3b361ebc352f686`

Full report signature (report.sig.json): Ed25519 key, then the ML-DSA-65 one where it co-signs, SHA-256 fingerprints `5b3cf9c9bd0fa54447e2b5dfa7a6bab569bd0c666fa46949599e5c348d17083e · ML-DSA-65 dbd4e297b3213d1d7577a565e76de14cc5ad0e409f1dc68291c67266fc95066a · SLH-DSA-SHA2-256s 6d1e94f1a2f2c7ceed060a843da4796a70d77a620ca38ecb63595b344dbfdbe5`. bundle.sig.json lists the SHA-256 of every file in this bundle and is signed too; verify-bundle checks it offline.

Preliminary findings need confirmation in the code; the full report gives the evidence, the limits of each check and how to re-test.