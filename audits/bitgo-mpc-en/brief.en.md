# Post-quantum cryptography review: bitgo-mpc-en @ 3c892fd6a388

*One-page brief* · Reviewed: 2026-12-24 20:06 UTC · Risk profile: Crypto exchange, custodian or wallet · Client: BitGo — public repository (passive review)

Source: https://github.com/BitGo/BitGoJS/tree/3c892fd6a388da22a046a8470f0e1f35999e4ed4

**Post-quantum maturity:** Level 0 of 4 — no post-quantum cryptography. **Next step:** Inventory where classical public-key cryptography protects long-lived data and keys, and choose the first migration: usually a hybrid TLS key exchange and wrapped keys.

**Findings:** Critical 0 · High 1 · Medium 16 · Low 0 · Info 1

**Quantum timeline (Mosca: x + y − z):** Key establishment 10 + 5 − 8 = 7 → too late; Signatures 10 + 5 − 8 = 7 → too late

## What matters most

1. **High** · axios 1.20.0 is affected by GHSA-6746-99mh-37fc (CVE-2026-139876) (QSI-2026-71716)\
   What to do: Upgrade to a fixed version (1.21.0).
2. **Medium** · OpenPGP envelope to a classical public key (pgp.encrypt) in… (QSI-2026-71710) · *preliminary*\
   What to do: Give the envelopes a post-quantum recipient: in CMS a KEMRecipientInfo (RFC 9629) with ML-KEM (RFC 9936), next to the classical recipient…
3. **Medium** · OpenPGP envelope to a classical public key (encrypt) in… (QSI-2026-71711) · *preliminary*\
   What to do: Give the envelopes a post-quantum recipient: in CMS a KEMRecipientInfo (RFC 9629) with ML-KEM (RFC 9936), next to the classical recipient…
4. **Medium** · OpenPGP envelope to a classical public key (openpgp.encrypt) in… (QSI-2026-71712) · *preliminary*\
   What to do: Give the envelopes a post-quantum recipient: in CMS a KEMRecipientInfo (RFC 9629) with ML-KEM (RFC 9936), next to the classical recipient…

13 more in the full report.

## What the quantum-vulnerable cryptography protects

| Role | Algorithms | What to do |
|---|---|---|
| **Medium** · key wrapping and data encryption | RSA | Encrypt to ML-KEM or a hybrid KEM (X25519 + ML-KEM-768) and re-wrap any stored keys; data that may already… |
| **Medium** · threshold signing and MPC protocols | Threshold ECDSA, Paillier, ECDSA, Ed25519 … | Track post-quantum threshold signatures (NIST IR 8214C) and keep the protocol layer ready to swap the… |
| **Medium** · transaction and message signing | ECDSA, Ed25519 | Follow each chain's post-quantum roadmap, avoid public-key reuse, and keep signers ready to add post-quantum… |
| **Medium** · role not determined | ECDSA, Ed25519 | Classify each usage, record data lifetimes, and plan migration to ML-DSA (FIPS 204) or SLH-DSA (FIPS 205)… |

## Known vulnerable components

Advisories for the versions in use: 2; each needs checking against the code.

Analyst review: 11 confirmed, 0 not applicable, 0 dismissed as false positives. (QSI review, 2026-10-28)

---

Static review of source code and manifests; files analysed: 271. No requests were sent to the owner's systems.

Full report, content SHA-256: `3363beaa0a7b4ee5a6e31d3c6227075c8dcdfaca520ba00f883adfdebfbcd0c0`

Full report signature (report.sig.json): Ed25519 key, then the ML-DSA-65 one where it co-signs, SHA-256 fingerprints `5b3cf9c9bd0fa54447e2b5dfa7a6bab569bd0c666fa46949599e5c348d17083e · ML-DSA-65 dbd4e297b3213d1d7577a565e76de14cc5ad0e409f1dc68291c67266fc95066a · SLH-DSA-SHA2-256s 6d1e94f1a2f2c7ceed060a843da4796a70d77a620ca38ecb63595b344dbfdbe5`. bundle.sig.json lists the SHA-256 of every file in this bundle and is signed too; verify-bundle checks it offline.

Preliminary findings need confirmation in the code; the full report gives the evidence, the limits of each check and how to re-test.