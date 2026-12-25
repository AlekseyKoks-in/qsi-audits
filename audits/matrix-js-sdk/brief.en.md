# Post-quantum cryptography review: matrix-js-sdk @ 61b08bd037a3

*One-page brief* · Reviewed: 2026-12-25 13:21 UTC · Risk profile: Crypto exchange, custodian or wallet · Client: Matrix.org Foundation — public repository (passive review)

Source: https://github.com/matrix-org/matrix-js-sdk/tree/61b08bd037a3b987f267e2e8ac47002c75d59d85

**Post-quantum maturity:** Level 0 of 4 — no post-quantum cryptography. **Next step:** Inventory where classical public-key cryptography protects long-lived data and keys, and choose the first migration: usually a hybrid TLS key exchange and wrapped keys.

**Findings:** Critical 0 · High 0 · Medium 1 · Low 0 · Info 1

**Quantum timeline (Mosca: x + y − z):** Key establishment 10 + 5 − 8 = 7 → too late

## What matters most

1. **Medium** · Quantum-vulnerable ECDH: channel key exchange (TLS, Noise, handshakes) (1 file(s)) (QSI-2026-75456) · *preliminary*\
   What to do: Move the handshake to a hybrid key exchange (X25519MLKEM768 in TLS 1.3; a hybrid KEM in Noise-based protocols).

## What the quantum-vulnerable cryptography protects

| Role | Algorithms | What to do |
|---|---|---|
| **Medium** · channel key exchange (TLS, Noise, handshakes) | ECDH | Move the handshake to a hybrid key exchange (X25519MLKEM768 in TLS 1.3; a hybrid KEM in Noise-based protocols) |

---

Static review of source code and manifests; files analysed: 240. No requests were sent to the owner's systems.

Full report, content SHA-256: `e58d01a71b69d7c6abd06397054f39d78e066cb083943c5ece6fb1e219b38483`

Full report signature (report.sig.json): Ed25519 key, then the ML-DSA-65 one where it co-signs, SHA-256 fingerprints `5b3cf9c9bd0fa54447e2b5dfa7a6bab569bd0c666fa46949599e5c348d17083e · ML-DSA-65 dbd4e297b3213d1d7577a565e76de14cc5ad0e409f1dc68291c67266fc95066a · SLH-DSA-SHA2-256s 6d1e94f1a2f2c7ceed060a843da4796a70d77a620ca38ecb63595b344dbfdbe5`. bundle.sig.json lists the SHA-256 of every file in this bundle and is signed too; verify-bundle checks it offline.

Preliminary findings need confirmation in the code; the full report gives the evidence, the limits of each check and how to re-test.