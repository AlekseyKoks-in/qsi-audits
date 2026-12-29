# Correction of 29 December 2026: serious advisories that do not apply, and the wrong commit of `agave`

Two faults of the reports in this repository.

1. **Advisories nobody had read.** Eight reports on Rust projects listed 42 advisories rated critical or high, and left open for 40 of them whether they concern the project. Each of the 42 has now been read next to the code of the audited commit. **36 of the 42 do not apply**, all 5 critical ones among them; the other 6 stay open. Another 39 advisories with a medium, low or missing rating were set aside for the same reasons.
2. **A commit that is not the project's.** The report on `agave` was made from the archived repository of Solana Labs. It is made from `agave` now.

The bundles of the eight projects were made again with engine 1.62.3 at the same commits, in the same language and risk profile. Their inventories are the same, row for row. `librustzcash` has an English copy, and `arc-node` stands in two studies; the copies changed alike.

## What the words mean

- *Does not apply*: the affected function is not in any build of the project, or the project does not use it in the way the advisory is about. The reason is the one that stands in the signed report under the advisory, with the places in the source that were read.
- *Open*: the version in the lock file is affected, and nothing read here rules it out. It does not say that the project can be attacked.
- *Rated*: the rating of the advisory database, as it stood in the report that this one replaces.

The reasons were found by reading source code. No program of these projects was run, and no maintainer was asked to confirm them. Whoever finds one that is wrong: please open an issue.

## The eight projects

### `arc-node`

[`6e764023ee65`](https://github.com/circlefin/arc-node/tree/6e764023ee6515fe70573e123ed2db912a7207b4), engine 1.57.0 → 1.62.3; findings by severity (critical / high / medium / low / info) 0 / 16 / 22 / 58 / 74 → **0 / 4 / 15 / 49 / 103**

| advisories | package | rated | why it does not apply |
|---|---|---|---|
| [GHSA-3v94-mw7p-v465](https://osv.dev/vulnerability/GHSA-3v94-mw7p-v465), [RUSTSEC-2026-0505](https://osv.dev/vulnerability/RUSTSEC-2026-0505), [RUSTSEC-2026-0512](https://osv.dev/vulnerability/RUSTSEC-2026-0512), [RUSTSEC-2026-0531](https://osv.dev/vulnerability/RUSTSEC-2026-0531), [RUSTSEC-2026-0504](https://osv.dev/vulnerability/RUSTSEC-2026-0504), [RUSTSEC-2026-0511](https://osv.dev/vulnerability/RUSTSEC-2026-0511), [RUSTSEC-2026-0530](https://osv.dev/vulnerability/RUSTSEC-2026-0530), [RUSTSEC-2026-0532](https://osv.dev/vulnerability/RUSTSEC-2026-0532), [RUSTSEC-2026-0549](https://osv.dev/vulnerability/RUSTSEC-2026-0549), [RUSTSEC-2026-0550](https://osv.dev/vulnerability/RUSTSEC-2026-0550), [RUSTSEC-2026-0551](https://osv.dev/vulnerability/RUSTSEC-2026-0551) | `hickory-proto` 0.25.2 | high, medium, low | The advisory is about DNSSEC. In hickory 0.25.2 that code is behind the feature __dnssec, which would bring in bitflags, rustls-pki-types and time. Cargo.lock lists none of them for hickory-proto, so no build has it. |
| [GHSA-5j98-2g5x-46v6](https://osv.dev/vulnerability/GHSA-5j98-2g5x-46v6) | `hickory-resolver` 0.25.2 | high | The advisory is about DNSSEC validation in the resolver. In hickory 0.25.2 that code is behind a feature that switches on __dnssec in hickory-proto, which would bring in bitflags, rustls-pki-types and time. Cargo.lock lists none of them for hickory-proto, so no build has it. |
| [GHSA-8c75-8mhr-p7r9](https://osv.dev/vulnerability/GHSA-8c75-8mhr-p7r9), [GHSA-ghm9-cr32-g9qj](https://osv.dev/vulnerability/GHSA-ghm9-cr32-g9qj), [GHSA-hppc-g8h3-xhp3](https://osv.dev/vulnerability/GHSA-hppc-g8h3-xhp3), [GHSA-pqf5-4pqq-29f5](https://osv.dev/vulnerability/GHSA-pqf5-4pqq-29f5), [GHSA-xp3w-r5p5-63rr](https://osv.dev/vulnerability/GHSA-xp3w-r5p5-63rr), [GHSA-phqj-4mhp-q6mq](https://osv.dev/vulnerability/GHSA-phqj-4mhp-q6mq), [GHSA-xv59-967r-8726](https://osv.dev/vulnerability/GHSA-xv59-967r-8726), [GHSA-xmgf-hq76-4vx2](https://osv.dev/vulnerability/GHSA-xmgf-hq76-4vx2) | `openssl` 0.10.75 | high, medium, low | The advisory names one function of the crate, and nothing calls it. The only user of openssl is native-tls 0.2.18 (Cargo.lock). Its src/imp/openssl.rs uses TLS connections, certificates, PKCS #12 files, private keys and X509::digest: no AES key wrap or cipher contexts, no digest contexts, no key derivation, no PSK, cookie or password callback, no OCSP addresses. |
| [RUSTSEC-2026-0340](https://osv.dev/vulnerability/RUSTSEC-2026-0340) | `quinn-proto` 0.11.15 | high | The advisory needs TransportConfig::ack_frequency_config, which is off by default. quinn is compiled in for libp2p-quic 0.13.0 only (reqwest would use it with its feature http3, which is off), and that crate does not set it (transports/quic/src/config.rs, lines 143-154); malachite changes the idle timeout and the keep-alive interval only (code/crates/network/src/lib.rs, lines 232-239). |
| [GHSA-33f5-2c5q-wgwj](https://osv.dev/vulnerability/GHSA-33f5-2c5q-wgwj), [GHSA-9pj6-vhgr-3mwh](https://osv.dev/vulnerability/GHSA-9pj6-vhgr-3mwh), [GHSA-9g45-5xwm-f3wc](https://osv.dev/vulnerability/GHSA-9g45-5xwm-f3wc), [GHSA-c9xm-49cp-xcr9](https://osv.dev/vulnerability/GHSA-c9xm-49cp-xcr9), [RUSTSEC-2026-0462](https://osv.dev/vulnerability/RUSTSEC-2026-0462) | `rmcp` 1.4.0 | high, medium | The advisory is about the OAuth client or the HTTP transport of rmcp. Cargo.toml line 236 takes the crate with the features server, macros and transport-io only, and Cargo.lock lists none of the crates the others would bring in (oauth2, reqwest, http, sse-stream, tokio-stream). Its one user is quake, a tool for local test networks, which talks over standard input and output (crates/quake/src/mcp.rs). |
| [GHSA-vxx9-2994-q338](https://osv.dev/vulnerability/GHSA-vxx9-2994-q338) | `yamux` 0.12.1 | high | libp2p-yamux 0.47.0 holds two versions of yamux and takes 0.12 only after one of its deprecated setters was called; its default is 0.13. malachite, the network library of the node, passes the default (code/crates/network/src/lib.rs, line 361). The rows of yamux 0.13.8 stand. |
| [RUSTSEC-2026-0338](https://osv.dev/vulnerability/RUSTSEC-2026-0338) | `quinn-proto` 0.11.15 | low | The advisory needs streams that are read out of order. The one user of quinn in this build, libp2p-quic 0.13.0, reads them in order, through AsyncRead (transports/quic/src/connection/stream.rs). |
| [RUSTSEC-2026-0342](https://osv.dev/vulnerability/RUSTSEC-2026-0342) | `quinn-proto` 0.11.15 | low | The advisory spares endpoints that set datagram_receive_buffer_size to None. The one user of quinn in this build, libp2p-quic 0.13.0, does that (transports/quic/src/config.rs, line 148). |

Open:

- `libp2p-quic` 0.13.0, [GHSA-5hq8-qhww-jm7q](https://osv.dev/vulnerability/GHSA-5hq8-qhww-jm7q), high: nothing read here rules it out.
- `quinn-proto` 0.11.15, [RUSTSEC-2026-0341](https://osv.dev/vulnerability/RUSTSEC-2026-0341), high: nothing read here rules it out.
- `yamux` 0.13.8, [GHSA-4w32-2493-32g7](https://osv.dev/vulnerability/GHSA-4w32-2493-32g7), high: nothing read here rules it out.
- `yamux` 0.13.8, [GHSA-vxx9-2994-q338](https://osv.dev/vulnerability/GHSA-vxx9-2994-q338), high: nothing read here rules it out.

[Version 0.9.0](https://github.com/circlefin/arc-node/releases/tag/v0.9.0), released on 3 December 2026, pins `libp2p-quic` 0.14.0, `quinn-proto` 0.11.19 and `yamux` 0.14.1. On 29 December OSV.dev named none of these four advisories, nor any of the medium ones, for the versions in its lock file.

### `cairo`

[`68a61f6c6251`](https://github.com/starkware-libs/cairo/tree/68a61f6c6251900e0080e09c812ffaeb37fd358e), engine 1.20.0 → 1.62.3; findings by severity (critical / high / medium / low / info) 2 / 6 / 8 / 23 / 4 → **0 / 0 / 7 / 21 / 18**

| advisories | package | rated | why it does not apply |
|---|---|---|---|
| [GHSA-m665-v7pm-7grj](https://osv.dev/vulnerability/GHSA-m665-v7pm-7grj), [RUSTSEC-2026-0369](https://osv.dev/vulnerability/RUSTSEC-2026-0369), [RUSTSEC-2026-0367](https://osv.dev/vulnerability/RUSTSEC-2026-0367), [RUSTSEC-2026-0429](https://osv.dev/vulnerability/RUSTSEC-2026-0429), [RUSTSEC-2026-0368](https://osv.dev/vulnerability/RUSTSEC-2026-0368) | `zip` 0.6.6 | critical, high, low | The advisory is about extracting an archive to disk: ZipArchive::extract or ZipStreamReader. Neither is called. zip comes in through cairo-vm only, which writes a Cairo PIE with ZipWriter and reads one entry by entry with ZipArchive::by_name into memory (vm/src/vm/runners/cairo_pie.rs, lines 302-388). The compiler itself only writes such a file (crates/bin/cairo-execute/src/main.rs, line 344). |
| [RUSTSEC-2026-0414](https://osv.dev/vulnerability/RUSTSEC-2026-0414), [RUSTSEC-2026-0433](https://osv.dev/vulnerability/RUSTSEC-2026-0433) | `pulldown-cmark` 0.13.4 | high | The advisory needs Options::ENABLE_WIKILINKS, which is off by default. The one parser of this repository starts from Options::empty() and adds ENABLE_TABLES only (crates/cairo-lang-doc/src/parser.rs, lines 88-89). |
| [GHSA-8hxf-qr8p-62x4](https://osv.dev/vulnerability/GHSA-8hxf-qr8p-62x4) | `zip` 0.6.6 | medium | The advisory is about entries encrypted with AES, which zip reads only with its feature aes-crypto. cairo-vm takes zip with default-features = false and the feature deflate alone (vm/Cargo.toml, line 30), and Cargo.lock lists no AES crate for it. |
| [RUSTSEC-2026-0340](https://osv.dev/vulnerability/RUSTSEC-2026-0340), [RUSTSEC-2026-0343](https://osv.dev/vulnerability/RUSTSEC-2026-0343), [RUSTSEC-2026-0338](https://osv.dev/vulnerability/RUSTSEC-2026-0338), [RUSTSEC-2026-0523](https://osv.dev/vulnerability/RUSTSEC-2026-0523), [RUSTSEC-2026-0524](https://osv.dev/vulnerability/RUSTSEC-2026-0524), [RUSTSEC-2026-0538](https://osv.dev/vulnerability/RUSTSEC-2026-0538) | `quinn-proto` 0.11.17, `quinn-udp` 0.5.15 | high, low | In no build. `quinn` is optional in `reqwest` 0.13.4; the feature `http3` that switches it on also needs `h3` and `h3-quinn`, and Cargo.lock lists no such dependency of `reqwest`. |

### `foundry`

[`7f0a409a5c20`](https://github.com/foundry-rs/foundry/tree/7f0a409a5c2016f16cb2e8618a750cc04e13977c), engine 1.57.0 → 1.62.3; findings by severity (critical / high / medium / low / info) 1 / 2 / 9 / 38 / 9 → **0 / 0 / 9 / 38 / 12**

| advisories | package | rated | why it does not apply |
|---|---|---|---|
| [GHSA-m665-v7pm-7grj](https://osv.dev/vulnerability/GHSA-m665-v7pm-7grj) | `zip` 9.0.4 | critical | The advisory is about ZipStreamReader, which takes the names of files from another place in the archive than ZipArchive does. The two crates that use zip here call ZipArchive only: svm-rs 0.5.30 (src/install.rs, for the old Windows builds of solc, whose checksum it checks) and soldeer-core 0.12.1 (src/download.rs). |
| [RUSTSEC-2026-0194](https://osv.dev/vulnerability/RUSTSEC-2026-0194), [RUSTSEC-2026-0195](https://osv.dev/vulnerability/RUSTSEC-2026-0195) | `quick-xml` 0.39.4 | high | This version of quick-xml is a build dependency of email-address-parser 2.0.2 and of nothing else (Cargo.lock and the crates.io index). Its build script reads the test cases that come with that crate; foundry itself never parses XML with it. |

### `librustzcash`

[`8672a4b2d60f`](https://github.com/zcash/librustzcash/tree/8672a4b2d60f432664780e6a4e85f49a36805a2a), engine 1.57.0 → 1.62.3; findings by severity (critical / high / medium / low / info) 0 / 2 / 10 / 39 / 11 → **0 / 0 / 9 / 39 / 14**

| advisories | package | rated | why it does not apply |
|---|---|---|---|
| [GHSA-82j2-j2ch-gfr8](https://osv.dev/vulnerability/GHSA-82j2-j2ch-gfr8) | `rustls-webpki` 0.101.7 | high | The advisory needs a program that checks certificate revocation lists, which rustls does only when it is told to. This version serves minreq 2.12.0 alone, with which zcash_proofs downloads the proving parameters: it takes the default settings of rustls and has no option for such lists (src/connection.rs, lines 47-50). |
| [GHSA-82j2-j2ch-gfr8](https://osv.dev/vulnerability/GHSA-82j2-j2ch-gfr8), [GHSA-pwjx-qhcg-rvj4](https://osv.dev/vulnerability/GHSA-pwjx-qhcg-rvj4) | `rustls-webpki` 0.103.3 | high, medium | The advisory needs a program that checks certificate revocation lists, which rustls does only when it is told to. None of the clients in this build does: zcash_client_backend/src/tor/http.rs (lines 378-380), tonic 0.14.2 (src/transport/channel/service/tls.rs) and tor-rtcompat 0.43.0 (src/impls/rustls.rs). |

### `rage`

[`b5b68c4f4f7e`](https://github.com/str4d/rage/tree/b5b68c4f4f7ea5c368bc060f6fe0237549c3a13f), engine 1.20.0 → 1.62.3; findings by severity (critical / high / medium / low / info) 2 / 4 / 5 / 18 / 5 → **0 / 0 / 4 / 19 / 13**

| advisories | package | rated | why it does not apply |
|---|---|---|---|
| [GHSA-m665-v7pm-7grj](https://osv.dev/vulnerability/GHSA-m665-v7pm-7grj), [RUSTSEC-2026-0369](https://osv.dev/vulnerability/RUSTSEC-2026-0369), [GHSA-9hj8-73fh-9963](https://osv.dev/vulnerability/GHSA-9hj8-73fh-9963), [GHSA-hjqx-j4rw-g7xv](https://osv.dev/vulnerability/GHSA-hjqx-j4rw-g7xv), [GHSA-q7v9-x93c-xqv3](https://osv.dev/vulnerability/GHSA-q7v9-x93c-xqv3), [RUSTSEC-2026-0367](https://osv.dev/vulnerability/RUSTSEC-2026-0367), [RUSTSEC-2026-0368](https://osv.dev/vulnerability/RUSTSEC-2026-0368) | `zip` 8.6.0 | critical, high, low | The advisory is about extracting an archive to disk: ZipArchive::extract or ZipStreamReader. Neither is called. zip is used by rage-mount alone, which shows an encrypted archive as a read-only file system: it opens it with ZipArchive::new and reads single entries with by_index and by_name into memory (rage/src/bin/rage-mount/zip.rs, lines 124-262). Nothing is written to disk, and the feature legacy-zip is off (rage/Cargo.toml, lines 128-134). |
| [GHSA-8hxf-qr8p-62x4](https://osv.dev/vulnerability/GHSA-8hxf-qr8p-62x4) | `zip` 8.6.0 | medium | The advisory is about entries encrypted with a ZIP password. rage-mount never passes one: it reads entries with by_index and by_name (rage/src/bin/rage-mount/zip.rs), for which zip refuses an encrypted entry. The archive as a whole is protected by age. |

### `scroll`

[`3046bbd18a6a`](https://github.com/scroll-tech/scroll/tree/3046bbd18a6a05bf29dd3ffef7b5676203201050), engine 1.59.1 → 1.62.3; findings by severity (critical / high / medium / low / info) 0 / 3 / 17 / 60 / 154 → **0 / 3 / 17 / 54 / 160**

| advisories | package | rated | why it does not apply |
|---|---|---|---|
| [RUSTSEC-2026-0338](https://osv.dev/vulnerability/RUSTSEC-2026-0338), [RUSTSEC-2026-0339](https://osv.dev/vulnerability/RUSTSEC-2026-0339), [RUSTSEC-2026-0342](https://osv.dev/vulnerability/RUSTSEC-2026-0342), [RUSTSEC-2026-0523](https://osv.dev/vulnerability/RUSTSEC-2026-0523), [RUSTSEC-2026-0524](https://osv.dev/vulnerability/RUSTSEC-2026-0524), [RUSTSEC-2026-0538](https://osv.dev/vulnerability/RUSTSEC-2026-0538) | `quinn-proto` 0.11.16, `quinn-udp` 0.5.15 | low | In no build. `quinn` is optional in `reqwest` 0.12.28; the feature `http3` that switches it on also needs `h3` and `h3-quinn`, and Cargo.lock lists no such dependency of `reqwest`. |

Open:

- `github.com/golang-jwt/jwt/v4` v4.5.0, [GHSA-mh63-6h87-95cp](https://osv.dev/vulnerability/GHSA-mh63-6h87-95cp), high: the program calls the affected function (govulncheck).
- `github.com/klauspost/compress` v1.17.9, [GHSA-fpmh-frq8-7rj8](https://osv.dev/vulnerability/GHSA-fpmh-frq8-7rj8), high: the program calls the affected function (govulncheck).

The third high finding of that report is not an advisory; this correction does not touch it.

### `zebra`

[`147a6a8bf7d3`](https://github.com/ZcashFoundation/zebra/tree/147a6a8bf7d3b1427a9c0557f284d5bfa7b0e522), engine 1.57.0 → 1.62.3; findings by severity (critical / high / medium / low / info) 0 / 2 / 14 / 16 / 8 → **0 / 0 / 14 / 9 / 17**

| advisories | package | rated | why it does not apply |
|---|---|---|---|
| [RUSTSEC-2026-0340](https://osv.dev/vulnerability/RUSTSEC-2026-0340), [RUSTSEC-2026-0341](https://osv.dev/vulnerability/RUSTSEC-2026-0341), [RUSTSEC-2026-0338](https://osv.dev/vulnerability/RUSTSEC-2026-0338), [RUSTSEC-2026-0339](https://osv.dev/vulnerability/RUSTSEC-2026-0339), [RUSTSEC-2026-0342](https://osv.dev/vulnerability/RUSTSEC-2026-0342), [RUSTSEC-2026-0523](https://osv.dev/vulnerability/RUSTSEC-2026-0523), [RUSTSEC-2026-0524](https://osv.dev/vulnerability/RUSTSEC-2026-0524), [RUSTSEC-2026-0538](https://osv.dev/vulnerability/RUSTSEC-2026-0538) | `quinn-proto` 0.11.16, `quinn-udp` 0.5.14 | high, low | In no build. `quinn` is optional in `reqwest` 0.12.28; the feature `http3` that switches it on also needs `h3` and `h3-quinn`, and Cargo.lock lists no such dependency of `reqwest`. `reqwest` is optional in `sentry` 0.49.3; the feature `reqwest` that switches it on also needs `tokio`, and Cargo.lock lists no such dependency of `sentry`. |
| [RUSTSEC-2026-0383](https://osv.dev/vulnerability/RUSTSEC-2026-0383) | `webpki-root-certs` 1.0.7 | low | In no build. `reqwest` is optional in `sentry` 0.49.3; the feature `reqwest` that switches it on also needs `tokio`, and Cargo.lock lists no such dependency of `sentry`. |

### `zingolib`

[`81d799775f11`](https://github.com/zingolabs/zingolib/tree/81d799775f11e882896e8710e8af12d6d4d29a41), engine 1.57.0 → 1.62.3; findings by severity (critical / high / medium / low / info) 0 / 3 / 7 / 41 / 15 → **0 / 0 / 7 / 41 / 18**

| advisories | package | rated | why it does not apply |
|---|---|---|---|
| [RUSTSEC-2026-0414](https://osv.dev/vulnerability/RUSTSEC-2026-0414), [RUSTSEC-2026-0433](https://osv.dev/vulnerability/RUSTSEC-2026-0433) | `pulldown-cmark` 0.13.4 | high | pulldown-cmark is brought in by prost-build alone, a build dependency of zaino-proto and zcash_client_backend. It formats the comments of the .proto files that come with these crates while they are being built, and is in no program that is shipped. |
| [GHSA-82j2-j2ch-gfr8](https://osv.dev/vulnerability/GHSA-82j2-j2ch-gfr8) | `rustls-webpki` 0.101.7 | high | The advisory needs a program that checks certificate revocation lists, which rustls does only when it is told to. None of the clients that use this version does: minreq 2.14.1, reqwest 0.11.27, tungstenite 0.20.1 and tokio-tungstenite 0.20.1 all take the default settings and have no option for such lists. |

## `agave`

The report on Solana's validator named commit `7700cb3128c1f19820de67b81aa45d18f73d2ac0` of `anza-xyz/agave`. The commit is on no branch and no tag of that repository. It is the last commit of `solana-labs/solana`, which Solana Labs archived and `agave` was forked from:

```
git ls-remote https://github.com/solana-labs/solana HEAD
```

GitHub shows the commit under `anza-xyz/agave` too, because a fork shares its commits with the original. The last two changes in it are to the readme, in January 2025; the code under them is of 22 March 2024. `agave` left the common line on 3 March 2024 and had 10,564 more commits on 24 December 2026.

The first audit, on 22 October 2026, had read `agave` itself. A run on 25 October took the other commit, for a reason that was not recorded, and all bundles published here, from 29 October on, kept it. The commits of the other bundles have been checked now: each is on a branch or a tag of the repository it names.

| | commit | engine | parsed files | inventory rows | Shor-breakable | post-quantum | findings (critical / high / medium / low / info) |
|---|---|---|---:|---:|---:|---:|---|
| until now | `7700cb3128c1` | 1.57.0 | 1,288 | 211 | 113 | 0 | 116: 0 / 4 / 26 / 44 / 42 |
| now | [`f38fae587587`](https://github.com/anza-xyz/agave/tree/f38fae587587ac14bff370ee8dd7155e4ebfa56b) | 1.62.3 | 1,336 | 216 | 128 | 0 | 35: 0 / 0 / 10 / 8 / 17 |

The four high advisories of the old report (`quinn-proto` 0.10.6, [GHSA-4w2j-m93h-cj5j](https://osv.dev/vulnerability/GHSA-4w2j-m93h-cj5j); `quinn-proto` 0.10.6, [GHSA-6xvm-j4wr-6v98](https://osv.dev/vulnerability/GHSA-6xvm-j4wr-6v98); `rustls-webpki` 0.101.7, [GHSA-82j2-j2ch-gfr8](https://osv.dev/vulnerability/GHSA-82j2-j2ch-gfr8); `tar` 0.4.40, [GHSA-gchp-q4r4-x4ff](https://osv.dev/vulnerability/GHSA-gchp-q4r4-x4ff)) name versions that today's lock files do not hold. The statement in [L1-PQ-PLANS-VS-CODE-2026-11-06.md](L1-PQ-PLANS-VS-CODE-2026-11-06.md) that the validator client has no post-quantum algorithm holds for today's code as well: a search of its source files for the names of the NIST algorithms, for Falcon and for "post-quantum" finds one comment. Every other figure for `agave` in texts here dated before 29 December 2026 describes the code of March 2024.

One row of the new report is our own error and is listed there as a false positive: a rule on incoming token payments took `transaction-status/src/lib.rs` for code that handles orders.

## All bundles that changed

| bundle | commit | engine | findings before | findings now |
|---|---|---|---|---|
| `audits/agave` | `7700cb3128c1` → `f38fae587587` | 1.57.0 → 1.62.3 | 116: 0 / 4 / 26 / 44 / 42 | 35: 0 / 0 / 10 / 8 / 17 |
| `audits/cairo` | `68a61f6c6251` | 1.20.0 → 1.62.3 | 43: 2 / 6 / 8 / 23 / 4 | 46: 0 / 0 / 7 / 21 / 18 |
| `audits/foundry` | `7f0a409a5c20` | 1.57.0 → 1.62.3 | 59: 1 / 2 / 9 / 38 / 9 | 59: 0 / 0 / 9 / 38 / 12 |
| `audits/librustzcash` | `8672a4b2d60f` | 1.57.0 → 1.62.3 | 62: 0 / 2 / 10 / 39 / 11 | 62: 0 / 0 / 9 / 39 / 14 |
| `audits/librustzcash-en` | `8672a4b2d60f` | 1.57.0 → 1.62.3 | 62: 0 / 2 / 10 / 39 / 11 | 62: 0 / 0 / 9 / 39 / 14 |
| `audits/rage` | `b5b68c4f4f7e` | 1.20.0 → 1.62.3 | 34: 2 / 4 / 5 / 18 / 5 | 36: 0 / 0 / 4 / 19 / 13 |
| `audits/scroll` | `3046bbd18a6a` | 1.59.1 → 1.62.3 | 234: 0 / 3 / 17 / 60 / 154 | 234: 0 / 3 / 17 / 54 / 160 |
| `audits/zebra` | `147a6a8bf7d3` | 1.57.0 → 1.62.3 | 40: 0 / 2 / 14 / 16 / 8 | 40: 0 / 0 / 14 / 9 / 17 |
| `audits/zingolib` | `81d799775f11` | 1.57.0 → 1.62.3 | 66: 0 / 3 / 7 / 41 / 15 | 66: 0 / 0 / 7 / 41 / 18 |
| `studies/institutional/arc-node` | `6e764023ee65` | 1.57.0 → 1.62.3 | 170: 0 / 16 / 22 / 58 / 74 | 171: 0 / 4 / 15 / 49 / 103 |
| `studies/l1/arc-node` | `6e764023ee65` | 1.57.0 → 1.62.3 | 170: 0 / 16 / 22 / 58 / 74 | 171: 0 / 4 / 15 / 49 / 103 |
