# Post-quantum cryptography review: krux @ 9b3a4314a205

*One-page brief* · Reviewed: 2026-12-24 20:03 UTC · Risk profile: Crypto exchange, custodian or wallet · Client: Krux (selfcustody) — public repository (passive review)

Source: https://github.com/selfcustody/krux/tree/9b3a4314a205767606b1ad9fbd1da06ad908f38e

**Post-quantum maturity:** Level 0 of 4 — no post-quantum cryptography. **Next step:** Inventory where classical public-key cryptography protects long-lived data and keys, and choose the first migration: usually a hybrid TLS key exchange and wrapped keys.

**Findings:** Critical 0 · High 0 · Medium 3 · Low 0 · Info 10

**Quantum timeline (Mosca: x + y − z):** Key establishment 10 + 5 − 8 = 7 → too late; Signatures 10 + 5 − 8 = 7 → too late

## What matters most

1. **Medium** · Quantum-vulnerable ECDSA: transaction and message signing (33 file(s)) (QSI-2026-71537) · *confirmed by the analyst*\
   What to do: Follow each chain's post-quantum roadmap, avoid public-key reuse, and keep signers ready to add post-quantum signature schemes as chains…
2. **Medium** · ECB block-cipher mode used in src/krux/kef.py (QSI-2026-71536) · *confirmed by the analyst*\
   What to do: Use an AEAD mode (GCM) with unique nonces.
3. **Medium** · Constant initialization vector in firmware/Kboot/build/ktool.py (QSI-2026-71539) · *preliminary*\
   What to do: Generate a new random IV for every encryption (SecureRandom, os.urandom, crypto.randomBytes, random_bytes) and store or send it with the…

## What the quantum-vulnerable cryptography protects

| Role | Algorithms | What to do |
|---|---|---|
| **Medium** · transaction and message signing | ECDSA | Follow each chain's post-quantum roadmap, avoid public-key reuse, and keep signers ready to add post-quantum… |

Analyst review: 7 confirmed, 4 not applicable, 0 dismissed as false positives. (QSI review, 2026-10-29)

---

Static review of source code and manifests; files analysed: 254. No requests were sent to the owner's systems.

Full report, content SHA-256: `d21056830ba207385f8a067e0a45cf9293a58ad7ce3a904b6930dd3cf01f886a`

Full report signature (report.sig.json): Ed25519 key, then the ML-DSA-65 one where it co-signs, SHA-256 fingerprints `5b3cf9c9bd0fa54447e2b5dfa7a6bab569bd0c666fa46949599e5c348d17083e · ML-DSA-65 dbd4e297b3213d1d7577a565e76de14cc5ad0e409f1dc68291c67266fc95066a · SLH-DSA-SHA2-256s 6d1e94f1a2f2c7ceed060a843da4796a70d77a620ca38ecb63595b344dbfdbe5`. bundle.sig.json lists the SHA-256 of every file in this bundle and is signed too; verify-bundle checks it offline.

Preliminary findings need confirmation in the code; the full report gives the evidence, the limits of each check and how to re-test.