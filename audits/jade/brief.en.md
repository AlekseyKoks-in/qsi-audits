# Post-quantum cryptography review: jade @ 2e8bb010d910

*One-page brief* · Reviewed: 2026-12-28 15:04 UTC · Risk profile: Crypto exchange, custodian or wallet · Client: Blockstream (Jade) — public repository (passive review)

Source: https://github.com/Blockstream/Jade/tree/2e8bb010d9108b3b599317dbcd226300ee5c0557

**Post-quantum maturity:** Level 0 of 4 — no post-quantum cryptography. **Next step:** Inventory where classical public-key cryptography protects long-lived data and keys, and choose the first migration: usually a hybrid TLS key exchange and wrapped keys.

**Findings:** Critical 0 · High 0 · Medium 18 · Low 0 · Info 14 (of them advisories unlikely to apply: 6)

**Quantum timeline (Mosca: x + y − z):** Key establishment 10 + 5 − 8 = 7 → too late; Signatures 10 + 5 − 8 = 7 → too late

## What matters most

1. **Medium** · Quantum-vulnerable RSA key (4096-bit) in SECURITY.md (QSI-2026-77596)\
   What to do: Inventory and plan migration to ML-DSA (FIPS 204) where it signs or ML-KEM (FIPS 203) where it encrypts, in a hybrid form where the…
2. **Medium** · Quantum-vulnerable RSA key (3072-bit) in release/scripts/dev_fw_pub_key_A.pub (QSI-2026-77607)\
   What to do: Inventory and plan migration to ML-DSA (FIPS 204) where it signs or ML-KEM (FIPS 203) where it encrypts, in a hybrid form where the…
3. **Medium** · Quantum-vulnerable RSA key (3072-bit) in release/scripts/dev_fw_pub_key_B.pub (QSI-2026-77608)\
   What to do: Inventory and plan migration to ML-DSA (FIPS 204) where it signs or ML-KEM (FIPS 203) where it encrypts, in a hybrid form where the…
4. **Medium** · Quantum-vulnerable RSA key (3072-bit) in release/scripts/dev_fw_pub_key_C.pub (QSI-2026-77609)\
   What to do: Inventory and plan migration to ML-DSA (FIPS 204) where it signs or ML-KEM (FIPS 203) where it encrypts, in a hybrid form where the…

14 more in the full report.

## What the quantum-vulnerable cryptography protects

| Role | Algorithms | What to do |
|---|---|---|
| **Medium** · firmware and boot verification (root of trust) | ECDSA, RSA | Plan a hybrid firmware signature (the classical one plus ML-DSA or SLH-DSA, both required) and the path to… |
| **Medium** · key wrapping and data encryption | ECDH | Encrypt to ML-KEM or a hybrid KEM (X25519 + ML-KEM-768) and re-wrap any stored keys; data that may already… |
| **Medium** · transaction and message signing | ECDSA, Schnorr (BIP-340) | Follow each chain's post-quantum roadmap, avoid public-key reuse, and keep signers ready to add post-quantum… |
| **Medium** · authentication and identity (certificates, tokens, device attestation) | RSA, ECDSA | Keep credentials short-lived and plan ML-DSA certificates, tokens and keys as the ecosystem supports them |

## Known vulnerable components

Advisories for the versions in use: 6; unlikely to apply to this build: 6 (no call path to the affected code, a module only tests use, functions not named in the code, a Cargo feature that is off or a platform not built); to review: 0.

Analyst review: 0 confirmed, 8 not applicable, 0 dismissed as false positives. (QSI review, 2026-11-24 and 2026-12-28)

---

Static review of source code and manifests; files analysed: 759. No requests were sent to the owner's systems.

Full report, content SHA-256: `8552f0c4b553b955c05d8117b4c7f89c63139b91c2cf1e9684d819f933b7e0ac`

Full report signature (report.sig.json): Ed25519 key, then the ML-DSA-65 one where it co-signs, SHA-256 fingerprints `5b3cf9c9bd0fa54447e2b5dfa7a6bab569bd0c666fa46949599e5c348d17083e · ML-DSA-65 dbd4e297b3213d1d7577a565e76de14cc5ad0e409f1dc68291c67266fc95066a · SLH-DSA-SHA2-256s 6d1e94f1a2f2c7ceed060a843da4796a70d77a620ca38ecb63595b344dbfdbe5`. bundle.sig.json lists the SHA-256 of every file in this bundle and is signed too; verify-bundle checks it offline.

Preliminary findings need confirmation in the code; the full report gives the evidence, the limits of each check and how to re-test.