# Post-quantum cryptography review: canton @ 4eab7a047040

*One-page brief* · Reviewed: 2026-12-24 19:45 UTC · Risk profile: Crypto exchange, custodian or wallet · Client: Digital Asset (Canton) — public repository (passive review)

Source: https://github.com/digital-asset/canton/tree/4eab7a047040bb61798b66abde794c8cb27f7746

**Post-quantum maturity:** Level 2 of 4 — post-quantum in use outside the critical paths. **Next step:** Extend post-quantum protection to the critical roles that stay classical, starting with what can be recorded today (wrapped keys, channel key exchange).

**Findings:** Critical 0 · High 0 · Medium 10 · Low 4 · Info 6

**Quantum timeline (Mosca: x + y − z):** Key establishment 10 + 5 − 8 = 7 → too late; Signatures 10 + 5 − 8 = 7 → too late

## What matters most

1. **Medium** · Quantum-vulnerable ECDH: key wrapping and data encryption (9 file(s)) (QSI-2026-70828) · *preliminary*\
   What to do: Encrypt to ML-KEM or a hybrid KEM (X25519 + ML-KEM-768) and re-wrap any stored keys; data that may already have been copied needs its own…
2. **Medium** · Quantum-vulnerable RSA: key wrapping and data encryption (1 file(s)) (QSI-2026-70830) · *preliminary*\
   What to do: Encrypt to ML-KEM or a hybrid KEM (X25519 + ML-KEM-768) and re-wrap any stored keys; data that may already have been copied needs its own…
3. **Medium** · Quantum-vulnerable RSA: transaction and message signing (1 file(s)) (QSI-2026-70823) · *preliminary*\
   What to do: Follow each chain's post-quantum roadmap, avoid public-key reuse, and keep signers ready to add post-quantum signature schemes as chains…
4. **Medium** · Quantum-vulnerable ECDSA: transaction and message signing (1 file(s)) (QSI-2026-70824) · *preliminary*\
   What to do: Follow each chain's post-quantum roadmap, avoid public-key reuse, and keep signers ready to add post-quantum signature schemes as chains…

10 more in the full report.

## What the quantum-vulnerable cryptography protects

| Role | Algorithms | What to do |
|---|---|---|
| **Medium** · key wrapping and data encryption | ECDH, RSA | Encrypt to ML-KEM or a hybrid KEM (X25519 + ML-KEM-768) and re-wrap any stored keys; data that may already… |
| **Medium** · transaction and message signing | ECDSA, Ed25519, RSA | Follow each chain's post-quantum roadmap, avoid public-key reuse, and keep signers ready to add post-quantum… |
| **Medium** · authentication and identity (certificates, tokens, device attestation) | ECDSA, RSA, Ed25519 | Keep credentials short-lived and plan ML-DSA certificates, tokens and keys as the ecosystem supports them |
| **Medium** · role not determined | ECDSA, RSA | Classify each usage, record data lifetimes, and plan migration to ML-DSA (FIPS 204) or SLH-DSA (FIPS 205)… |

Analyst review: 0 confirmed, 4 not applicable, 0 dismissed as false positives. (QSI review, 2026-11-24)

---

Static review of source code and manifests; files analysed: 3310. No requests were sent to the owner's systems.

Full report, content SHA-256: `ec29b1bc12cb4dab3b6460b930b438d494d640d87edc90233a66d5db5cce7316`

Full report signature (report.sig.json): Ed25519 key, then the ML-DSA-65 one where it co-signs, SHA-256 fingerprints `5b3cf9c9bd0fa54447e2b5dfa7a6bab569bd0c666fa46949599e5c348d17083e · ML-DSA-65 dbd4e297b3213d1d7577a565e76de14cc5ad0e409f1dc68291c67266fc95066a · SLH-DSA-SHA2-256s 6d1e94f1a2f2c7ceed060a843da4796a70d77a620ca38ecb63595b344dbfdbe5`. bundle.sig.json lists the SHA-256 of every file in this bundle and is signed too; verify-bundle checks it offline.

Preliminary findings need confirmation in the code; the full report gives the evidence, the limits of each check and how to re-test.