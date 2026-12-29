# Отчёт об аудите безопасности и постквантовой готовности

**Проект:** agave @ f38fae587587 · Anza (Solana) — публичный репозиторий (пассивная проверка)
| | |
|---|---|
| Организация | QSI |
| Дата отчёта | 2026-12-29 15:59 UTC |
| Версия отчёта | 1 |
| Запуск аудита | 38818088-08b7-476d-b111-99dafc8a8ac5 (Документальный аудит) |
| Версия анализатора | qsi-engine 1.62.3 |
| Профиль риска | Криптобиржа, кастодиан или кошелёк |
| SHA-256 содержимого | `14bb32ecf9eb515efa3ed0e1b78438bfbb6304cb68f14d3927cb2a3a300619e4` |
| Ключ подписи (отпечаток SHA-256 ключа Ed25519, затем ML-DSA-65, если он подписывает вместе с ним; подпись — отдельный файл report.sig.json) | `5b3cf9c9bd0fa54447e2b5dfa7a6bab569bd0c666fa46949599e5c348d17083e · ML-DSA-65 dbd4e297b3213d1d7577a565e76de14cc5ad0e409f1dc68291c67266fc95066a · SLH-DSA-SHA2-256s 6d1e94f1a2f2c7ceed060a843da4796a70d77a620ca38ecb63595b344dbfdbe5` |
> Отчёт содержит результаты автоматизированного и документального анализа в указанных границах. Он не является юридическим заключением, сертификацией или подтверждением соответствия какому-либо стандарту.

## 1. Резюме для руководства

- Критическая: **0**
- Высокая: **0**
- Средняя: **10**
- Низкая: **8**
- Информационная: **17**

- Подтверждённая техническая уязвимость: 0
- Известная уязвимая версия компонента: 11
- Подтверждённая ошибка конфигурации: 0
- Потенциальный криптографический риск: 0
- Долгосрочный постквантовый риск: 8
- Рекомендация по улучшению: 15
- Недостаточность данных: 1

Неравенство Моски (x + y > z): x = 10, y = 5, z = 8 → при этом сценарии миграция завершится слишком поздно. _z — плановое допущение профиля риска, а не прогноз. Публично известного криптографически значимого квантового компьютера сегодня не существует._

Проверка аналитика: подтверждено — 0, не применимо — 0, отклонено как ложные срабатывания — 1.

**Постквантовая зрелость: Уровень 0 из 4 — постквантовой криптографии нет.** Следующий шаг: Проведите инвентаризацию: где классическая криптография с открытым ключом защищает долгоживущие данные и ключи, и выберите первую миграцию — обычно гибридный обмен ключами TLS и обёрнутые ключи.

## 2. Область и границы проверки

Режим: Документальный аудит

Репозиторий: <https://github.com/anza-xyz/agave> @ `f38fae587587ac14bff370ee8dd7155e4ebfa56b` — ссылки в доказательствах открывают строки на этом коммите.

1336 файлов, всего 21156503 байт, редактирований: 0; список SHA-256 по файлам — в приложении C.

## 3. Методология

| Область | Статус | Количество | Примеры |
|---|---|---|---|
| dependencies | проверено | 192 | Cargo.lock: 937 dependencies parsed (937 pinned); Cargo.toml: 381 dependencies parsed (105 pinned); account-decoder-client-types/Cargo.toml: 7 dependencies parsed (0 pinned) |
| source_code | проверено | 1135 | account-decoder-client-types/src/lib.rs: 149 lines scanned with 34 rule patterns and 547 registry patterns; 44 lines in #[cfg(test)] modules ignored; account-decoder-client-types/src/token.rs: 346 lines scanned with 34 rule patterns and 547 registry patterns; account-decoder/src/lib.rs: 308 lines scanned with 34 rule patterns and 547 registry patterns; 171 lines in #[cfg(test)] modules ignored |
| tls_code | проверено | 11 | quic-client/src/nonblocking/quic_client.rs: TLS key-exchange and version settings read; streamer/src/quic.rs: TLS key-exchange and version settings read; tls-utils/src/config.rs: TLS key-exchange and version settings read |
| certificates | проверено | 1 | storage-bigtable/src/pki-goog-roots.pem: 39 certificates, all self-signed CAs — a root trust store. Their algorithms are inventoried; their expiry and issuance properties describe those CAs, not this project, and are not reported as findings against it |
| certificates_and_keys | проверено | 1 | storage-bigtable/src/pki-goog-roots.pem: certificates/keys parsed |
| compiled_code | проверено | 1 | 10 compiled libraries read as bytes, without running or decompiling: cryptography shows in 0. A name or a table shows what a file holds, not what the application calls; nothing found is no proof of absence |
| chain_map | проверено | 1 | 3 package(s) whose namespace names Solana (solana.storage.ConfirmedBlock, solana.storage.Entries, solana.storage.TransactionByAddr): the chain's own software or an organization's protocol, not wallet messages; not counted |
| entropy | проверено | 1 | random-number generation: 1135 code files read with 58 macro definitions from the tree and 2 build file(s); 0 ineffective guard(s), 0 weak random-bytes provider(s), 0 weak key-generation site(s) |
| crediting | проверено | 1 | payment crediting: 17 file(s) read incoming transfers on TON, the XRP Ledger (Xaman sign requests included), Tron or an EVM chain, 1 credit from a Tron or EVM node, 10 from fetched Solana transactions; 1 lead(s). A wait for confirmations or finality is recognised by its words, not traced; reorganisations and duplicate crediting are not checked |
| key_storage | проверено | 1 | key settings with a fallback in the code: 0; decryption fallbacks: 0; derived nonces: 0; key columns: 0 (no KMS, HSM or vault service found); author warnings: 0 |
| size_limits | проверено | 1 | 4 place(s) in 4 of 1105 file(s) fix the size of a signature or public key without naming its algorithm |
| osv_advisories | не проверено | 1 | 4 package(s) are built from git repositories (forks or unreleased code), so registry advisories were not looked up for them: blstrs, crossbeam-epoch, librocksdb-sys, rocksdb |
| osv_advisories | проверено | 1 | 1335 pinned packages queried at OSV.dev; 24 affected (2 of them only in development or build dependencies) |
| bn254 | не проверено | 1 | the map of what rests on the BN254 curve is not part of a public report, whether or not the project uses the curve; it is made for the project itself and given to it on request |

_Длинные списки здесь сгруппированы; полный список по файлам — в JSON-версии отчёта, подписанной тем же ключом._

## 4. Проверенные и непроверенные активы

- osv_advisories — не проверено: 4 package(s) are built from git repositories (forks or unreleased code), so registry advisories were not looked up for them: blstrs, crossbeam-epoch, librocksdb-sys, rocksdb
- bn254 — не проверено: the map of what rests on the BN254 curve is not part of a public report, whether or not the project uses the curve; it is made for the project itself and given to it on request

## 5. Краткое описание архитектуры

Static review of the source tree agave at f38fae587587ac14bff370ee8dd7155e4ebfa56b. 1336 files analysed; of 1817 files, 227 are test, fuzzing, benchmark or example code and were left out, 254 are not read by any analyzer, 0 exceed the per-file limit and 0 did not fit the total limit. Files no analyzer reads include: metrics/scripts/.gitignore, programs/sbf/c/.gitignore, zk-token-sdk/.gitignore, net/.gitignore, cli/.gitignore. The tree holds 10 compiled libraries (10 so): program-binaries/src/programs/core_bpf_address_lookup_table-3.0.0.so, program-binaries/src/programs/core_bpf_config-3.0.0.so, program-binaries/src/programs/core_bpf_feature_gate-0.0.1.so, program-binaries/src/programs/core_bpf_stake-5.1.0.so and 6 more. Their bytes were read, nothing was run or decompiled: 10 libraries read, cryptography shows in 0 and is in the inventory with the path of the library. What a file holds is not what the application calls, and nothing found is no proof of absence. 30 files in build-output or dependency-cache directories (.git, .hg, .venv, __pycache__, build, dist, node_modules, target, vendor, venv) were not read. No requests were sent to the owner's systems.

## 6. Общая оценка состояния безопасности

- Ориентировочный индекс состояния: **82** / 100 — _Рассчитан по находкам в области проверки (подтверждённые и потенциальные проблемы, взвешенные по серьёзности). Ориентировочный; не сравним между аудитами с разной областью._
- Доля квантово-уязвимых элементов инвентаризации: 59.3%

## 7. Подробное описание находок

### QSI-2026-79266 — TLS без постквантового обмена ключами: rustls с криптопровайдером ring

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя · _предварительно — требует дополнительной проверки_
- Затронутый актив: `tls-code:rustls`
- Источник данных: tls-utils/src/crypto_provider.rs
- Метод обнаружения: Статическое чтение настроек TLS-библиотек в коде и манифестах: криптопровайдер, списки групп и кривых, GODEBUG.
- Анализатор: tls_code 1.62.3 · 2026-12-29 15:59 UTC
- Балл приоритета: 36.4 / 100
- CVSS v3.1: неприменимо

rustls с криптопровайдером ring в tls-utils/src/crypto_provider.rs:8: настроенный обмен ключами (ring) не содержит гибридной группы ML-KEM, например X25519MLKEM768 (RFC 10024), поэтому рукопожатие не может её согласовать.

**Возможные последствия.** Трафик, защищённый только классическим ECDHE, может быть записан сегодня и расшифрован после появления CRQC (harvest now, decrypt later). Актуально, если данные должны оставаться конфиденциальными много лет.

**Шаги воспроизведения.**

```
Откройте tls-utils/src/crypto_provider.rs:8 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [tls-utils/src/crypto_provider.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/tls-utils/src/crypto_provider.rs#L8) · line 8 · SHA-256 fd504acc293625e730b27a7b1345ae5fb6af678165b3d24b71202c696eec4da3_

```
    7 |     #[allow(deprecated)]
    8 |     let mut provider = rustls::crypto::ring::default_provider();
    9 |     // Disable all key exchange algorithms except X25519
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня. Прочитаны только код и манифесты: развёрнутые версии библиотек и настройки вне кода (окружение, флаги запуска) не определялись.

**Рекомендация.** Соберите rustls с провайдером aws-lc-rs (rustls::crypto::aws_lc_rs) и функцией prefer-post-quantum, которая ставит X25519MLKEM768 первым.

**Повторная проверка.** Подключитесь клиентом, предлагающим X25519MLKEM768 (openssl s_client -groups X25519MLKEM768 с OpenSSL 3.5+ или клиент на Go 1.24+), и проверьте согласованную группу.

### QSI-2026-79261 — Квантово-уязвимый Ed25519: подпись транзакций и сообщений (23 файл(ов))

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя · _предварительно — требует дополнительной проверки_
- Затронутый актив: `source-code:Ed25519:transaction_signing`
- Источник данных: clap-utils/src/input_validators.rs
- Метод обнаружения: Сопоставление регулярных выражений с криптографическими API; роль определяется по словам в путях, именам охватывающих функций и строкам рядом с совпадениями.
- Анализатор: source_code 1.62.3 · 2026-12-29 15:59 UTC
- Балл приоритета: 35.6 / 100
- CVSS v3.1: неприменимо

26 упоминаний Ed25519 в 23 файл(ах), например clap-utils/src/input_validators.rs:9. Роль по путям, именам функций и соседнему коду: подпись транзакций и сообщений. CRQC восстанавливает закрытый ключ по уже известному открытому (в блокчейне после первой траты, при повторном использовании адреса): средствам и подтверждениям под этими ключами нужен путь миграции.

**Возможные последствия.** Долгосрочный риск зависит от назначения: подписи (подлинность до миграции) или обмен ключами/шифрование (ретроспективная расшифровка записанных данных).

**Шаги воспроизведения.**

```
Откройте clap-utils/src/input_validators.rs:9 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [clap-utils/src/input_validators.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/clap-utils/src/input_validators.rs#L9) · line 9 · SHA-256 cdfbd6595cdc4e79e15dc2ed939e1976e76b5b641cc53fd25ad4892c22cd5ce5_

```
    8 |     solana_hash::Hash,
    9 |     solana_keypair::read_keypair_file,
   10 |     solana_pubkey::{MAX_SEED_LEN, Pubkey},
```

_file_excerpt · [clap-v3-utils/src/input_validators.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/clap-v3-utils/src/input_validators.rs#L9) · line 9 · SHA-256 cdfbd6595cdc4e79e15dc2ed939e1976e76b5b641cc53fd25ad4892c22cd5ce5_

```
    8 |     solana_hash::Hash,
    9 |     solana_keypair::read_keypair_file,
   10 |     solana_pubkey::{MAX_SEED_LEN, Pubkey},
```

_file_excerpt · [cli/src/validator_info.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/cli/src/validator_info.rs#L27) · line 27 · SHA-256 79cd769b662023b2f9fad9cfb94f07a2ccc2e2054e048c8ca38cffe478c268a4_

```
   26 |     },
   27 |     solana_keypair::Keypair,
   28 |     solana_pubkey::Pubkey,
```

_file_excerpt · [client/src/nonblocking/tpu_client.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/client/src/nonblocking/tpu_client.rs#L3) · line 3 · SHA-256 e749b39752bc3783d1d4b5976c760d38391a804b3d926ae2422390b94c18507f_

```
    2 | use {
    3 |     solana_keypair::Keypair,
    4 |     solana_net_utils::bind_to_unspecified,
```

_file_excerpt · [core/src/banking_stage/transaction_scheduler/receive_and_buffer.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/core/src/banking_stage/transaction_scheduler/receive_and_buffer.rs#L67) · line 67 · SHA-256 4b1d871caeea419f0db6e55d5d3f3e11caeb7ad93484125b3138f150b4b273e9_

```
   66 |             )
   67 |         } else if *program_id == ed25519_program::ID {
   68 |             (
```

_file_excerpt · [core/src/banking_stage/transaction_scheduler/receive_and_buffer.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/core/src/banking_stage/transaction_scheduler/receive_and_buffer.rs#L69) · line 69 · SHA-256 5a8858c36c85e447ce9d24529d854c5310d122806e3c53e509ed1f0638192afc_

```
   68 |             (
   69 |                 ed25519::SIGNATURE_OFFSETS_START,
   70 |                 ed25519::SIGNATURE_OFFSETS_SERIALIZED_SIZE,
```

_file_excerpt · [core/src/banking_stage/transaction_scheduler/receive_and_buffer.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/core/src/banking_stage/transaction_scheduler/receive_and_buffer.rs#L70) · line 70 · SHA-256 135cbc17072fbdd46e24aeebd6dc2fa046e9afb66a166b8c816fd08b82deeb79_

```
   69 |                 ed25519::SIGNATURE_OFFSETS_START,
   70 |                 ed25519::SIGNATURE_OFFSETS_SERIALIZED_SIZE,
   71 |             )
```

_file_excerpt · [core/src/forwarding_stage.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/core/src/forwarding_stage.rs#L14) · line 14 · SHA-256 0ce032e75c730a884d8156891f71790de9347a69527e8fd2eccabd7f86e15672_

```
   13 |     solana_gossip::{cluster_info::ClusterInfo, contact_info::Protocol},
   14 |     solana_keypair::Keypair,
   15 |     solana_leader_schedule::NUM_CONSECUTIVE_LEADER_SLOTS,
```

_file_excerpt · [core/src/repair/repair_service.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/core/src/repair/repair_service.rs#L22) · line 22 · SHA-256 de7b174abbafa5219ea1a6721bc94d9667c62bad910617f75c15028303a93a9a_

```
   21 |     solana_gossip::cluster_info::ClusterInfo,
   22 |     solana_keypair::Signer,
   23 |     solana_ledger::{
```

_file_excerpt · [faucet/src/faucet.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/faucet/src/faucet.rs#L13) · line 13 · SHA-256 964de444ad28b3d33154afdc9b6de956b0c4a62f4c664fdafe8d26f6efaa77fe_

```
   12 |     solana_instruction::Instruction,
   13 |     solana_keypair::Keypair,
   14 |     solana_message::Message,
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня. Эвристическое сопоставление шаблонов в исходном тексте без анализа потоков данных. Контекст использования (влияет ли на безопасность) требует ручного подтверждения; находка предварительная.

**Рекомендация.** Следите за постквантовыми планами каждой сети, не используйте открытые ключи повторно и держите подписание готовым к постквантовым схемам по мере их принятия сетями.

**Повторная проверка.** Повторите инвентаризацию после рефакторинга.

### QSI-2026-79263 — Квантово-уязвимый ECDSA: подпись транзакций и сообщений (4 файл(ов))

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя · _предварительно — требует дополнительной проверки_
- Затронутый актив: `source-code:ECDSA:transaction_signing`
- Источник данных: core/src/banking_stage/transaction_scheduler/receive_and_buffer.rs
- Метод обнаружения: Сопоставление регулярных выражений с криптографическими API; роль определяется по словам в путях, именам охватывающих функций и строкам рядом с совпадениями.
- Анализатор: source_code 1.62.3 · 2026-12-29 15:59 UTC
- Балл приоритета: 35.6 / 100
- CVSS v3.1: неприменимо

13 упоминаний ECDSA в 4 файл(ах), например core/src/banking_stage/transaction_scheduler/receive_and_buffer.rs:34. Роль по путям, именам функций и соседнему коду: подпись транзакций и сообщений. CRQC восстанавливает закрытый ключ по уже известному открытому (в блокчейне после первой траты, при повторном использовании адреса): средствам и подтверждениям под этими ключами нужен путь миграции.

**Возможные последствия.** Долгосрочный риск зависит от назначения: подписи (подлинность до миграции) или обмен ключами/шифрование (ретроспективная расшифровка записанных данных).

**Шаги воспроизведения.**

```
Откройте core/src/banking_stage/transaction_scheduler/receive_and_buffer.rs:34 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [core/src/banking_stage/transaction_scheduler/receive_and_buffer.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/core/src/banking_stage/transaction_scheduler/receive_and_buffer.rs#L34) · line 34 · SHA-256 9684fb32ea706b75cd18313bb463a1406b361c962956b05a27bf6f975928a115_

```
   33 |     solana_sdk_ids::{ed25519_program, secp256k1_program, secp256r1_program},
   34 |     solana_secp256k1_program as secp256k1, solana_secp256r1_program as secp256r1,
   35 |     solana_svm::transaction_error_metrics::TransactionErrorMetrics,
```

_file_excerpt · [core/src/banking_stage/transaction_scheduler/receive_and_buffer.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/core/src/banking_stage/transaction_scheduler/receive_and_buffer.rs#L64) · line 64 · SHA-256 3a7f676d1452e6e227757a73f0b8eb9d99b5ba7cfb85f67fa2909981bb1eb0e9_

```
   63 |             (
   64 |                 secp256k1::DATA_START - secp256k1::SIGNATURE_OFFSETS_SERIALIZED_SIZE,
   65 |                 secp256k1::SIGNATURE_OFFSETS_SERIALIZED_SIZE,
```

_file_excerpt · [core/src/banking_stage/transaction_scheduler/receive_and_buffer.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/core/src/banking_stage/transaction_scheduler/receive_and_buffer.rs#L65) · line 65 · SHA-256 157a8a5b7c1508f8f5d80bb844f28681cd5e0eeea9d05454caa651e5cb4c5bc8_

```
   64 |                 secp256k1::DATA_START - secp256k1::SIGNATURE_OFFSETS_SERIALIZED_SIZE,
   65 |                 secp256k1::SIGNATURE_OFFSETS_SERIALIZED_SIZE,
   66 |             )
```

_file_excerpt · [feature-set/src/lib.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/feature-set/src/lib.rs#L1691) · line 1691 · SHA-256 67c07fd1f7c5901a1e5610469852f81714d42f42592abdef66d716ebde0ccfa8_

```
 1690 |     [
 1691 |         (secp256k1_program_enabled::id(), "secp256k1 program"),
 1692 |         (
```

_file_excerpt · [feature-set/src/lib.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/feature-set/src/lib.rs#L1936) · line 1936 · SHA-256 999696b7fc042f9ec6effa09f290f7cff31eadb5747c29c96460e860f26f54ae_

```
 1935 |             limit_secp256k1_recovery_id::id(),
 1936 |             "limit secp256k1 recovery id",
 1937 |         ),
```

_file_excerpt · [feature-set/src/lib.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/feature-set/src/lib.rs#L2479) · line 2479 · SHA-256 adfc0465c1a789d802c15c0334507290f4733041a7487f6dc42b4b7697703597_

```
 2478 |             enable_secp256r1_precompile::id(),
 2479 |             "SIMD-0075: Enable secp256r1 precompile",
 2480 |         ),
```

_file_excerpt · [programs/sbf/c/inc/solana_sdk.h](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/programs/sbf/c/inc/solana_sdk.h#L17) · line 17 · SHA-256 5114cadb3eba587242fb1a1414c778e2f68aaa98a9f9897cd92b58e4d893d54e_

```
   16 | #include <sol/return_data.h>
   17 | #include <sol/secp256k1.h>
   18 | #include <sol/sha.h>
```

_file_excerpt · [syscalls/src/lib.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/syscalls/src/lib.rs#L906) · line 906 · SHA-256 be825ccf0b82f0782314bc199f80315c249f57949fadee93c67a49df921850af_

```
  905 |         .map_err(|_| Secp256k1RecoverError::InvalidRecoveryId)?;
  906 |     let recovery_id = k256::ecdsa::RecoveryId::try_from(adjusted_recovery_id)
  907 |         .map_err(|_| Secp256k1RecoverError::InvalidRecoveryId)?;
```

_file_excerpt · [syscalls/src/lib.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/syscalls/src/lib.rs#L908) · line 908 · SHA-256 6b7a805c0c899195787760fae97b0c46027d368c2cdc9559d842ff280d45244f_

```
  907 |         .map_err(|_| Secp256k1RecoverError::InvalidRecoveryId)?;
  908 |     let signature = k256::ecdsa::Signature::try_from(signature)
  909 |         .map_err(|_| Secp256k1RecoverError::InvalidSignature)?;
```

_file_excerpt · [syscalls/src/lib.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/syscalls/src/lib.rs#L914) · line 914 · SHA-256 a3c2dfb9867e1eac8f803eb4dc4fdd8d265b00077b7debbf08d64978e8f9921b_

```
  913 |     // just like `libsecp256k1` did.
  914 |     let public_key = k256::ecdsa::VerifyingKey::recover_from_prehash(hash, &signature, recovery_id)
  915 |         .map_err(|_| Secp256k1RecoverError::InvalidSignature)?;
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня. Эвристическое сопоставление шаблонов в исходном тексте без анализа потоков данных. Контекст использования (влияет ли на безопасность) требует ручного подтверждения; находка предварительная.

**Рекомендация.** Следите за постквантовыми планами каждой сети, не используйте открытые ключи повторно и держите подписание готовым к постквантовым схемам по мере их принятия сетями.

**Повторная проверка.** Повторите инвентаризацию после рефакторинга.

### QSI-2026-79260 — Квантово-уязвимый Ed25519: роль не определена (47 файл(ов))

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя · _предварительно — требует дополнительной проверки_
- Затронутый актив: `source-code:Ed25519:general`
- Источник данных: accounts-db/src/stake_rewards.rs
- Метод обнаружения: Сопоставление регулярных выражений с криптографическими API; роль определяется по словам в путях, именам охватывающих функций и строкам рядом с совпадениями.
- Анализатор: source_code 1.62.3 · 2026-12-29 15:59 UTC
- Балл приоритета: 34.2 / 100
- CVSS v3.1: неприменимо

56 упоминаний Ed25519 в 47 файл(ах), например accounts-db/src/stake_rewards.rs:86. Роль по путям, именам функций и соседнему коду: роль не определена. По коду не видно, что защищают ключи; приоритет определит проверка.

**Возможные последствия.** Долгосрочный риск зависит от назначения: подписи (подлинность до миграции) или обмен ключами/шифрование (ретроспективная расшифровка записанных данных).

**Шаги воспроизведения.**

```
Откройте accounts-db/src/stake_rewards.rs:86 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [accounts-db/src/stake_rewards.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/accounts-db/src/stake_rewards.rs#L86) · line 86 · SHA-256 ba037d5336c687b27be1f8a82e1d2088bf48ceaae6730f9b5a27646f4cc672b1_

```
   85 |     solana_clock::Epoch,
   86 |     solana_keypair::Keypair,
   87 |     solana_rent::Rent,
```

_file_excerpt · [builtins-default-costs/src/lib.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/builtins-default-costs/src/lib.rs#L119) · line 119 · SHA-256 b915451630ca8d6eaa906b40d3774675da75644dbb0b75855171c1b665812ea5_

```
  118 |     (secp256k1_program::id(), BuiltinCost::NotMigrating),
  119 |     (ed25519_program::id(), BuiltinCost::NotMigrating),
  120 | ];
```

_file_excerpt · [conformance/src/gossip.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/conformance/src/gossip.rs#L22) · line 22 · SHA-256 b9bb2ea3d30ee040277cf5489dbbb688555e71acfa41e3341103f97e0a978d20_

```
   21 |     },
   22 |     solana_keypair::signable::Signable,
   23 |     solana_packet::PACKET_DATA_SIZE,
```

_file_excerpt · [connection-cache/src/connection_cache.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/connection-cache/src/connection_cache.rs#L11) · line 11 · SHA-256 319f157ddb6040358d5c019c94f0a9142630086bcc999792e9317af526685b00_

```
   10 |     rand::{Rng, rng},
   11 |     solana_keypair::Keypair,
   12 |     solana_measure::measure::Measure,
```

_file_excerpt · [core/src/repair/block_id_repair_service.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/core/src/repair/block_id_repair_service.rs#L37) · line 37 · SHA-256 e1b215d240c2a360447e7c43c12e2cf2ec753acbaa85dab084da9ff519b9c76f_

```
   36 |     solana_gossip::ping_pong::{Ping, Pong},
   37 |     solana_keypair::signable::Signable,
   38 |     solana_ledger::{
```

_file_excerpt · [core/src/repair/block_id_repair_service.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/core/src/repair/block_id_repair_service.rs#L478) · line 478 · SHA-256 71f18c798757cd80285dbb9b9f53348ead22c2e81ac897b33749e59d7b30246e_

```
  477 |         throttle: &mut DynamicPacketToProcessThreshold,
  478 |         keypair: &solana_keypair::Keypair,
  479 |         block_id_repair_socket: &UdpSocket,
```

_file_excerpt · [core/src/repair/block_id_repair_service.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/core/src/repair/block_id_repair_service.rs#L530) · line 530 · SHA-256 c822d85257f14df4fb032a33377ff771da70b1a561bd47c4f3892581e7dc4abb_

```
  529 |         packet: &BytesPacket,
  530 |         keypair: &solana_keypair::Keypair,
  531 |         block_id_repair_socket: &UdpSocket,
```

_file_excerpt · [core/src/repair/repair_handler.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/core/src/repair/repair_handler.rs#L14) · line 14 · SHA-256 305a0f5ab861d3cf39b18a6949582be62ad3685d340e750cf0b8519510cd8d99_

```
   13 |     solana_hash::Hash,
   14 |     solana_keypair::Keypair,
   15 |     solana_ledger::{blockstore::Blockstore, leader_schedule_cache::LeaderScheduleCache},
```

_file_excerpt · [core/src/replay_stage.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/core/src/replay_stage.rs#L35) · line 35 · SHA-256 f19699afe61aea47598aff8ecc15f3b2d8b8b0fb30771a7b96fcb4b52b152129_

```
   34 |     solana_hash::Hash,
   35 |     solana_keypair::Keypair,
   36 |     solana_leader_schedule::{NUM_CONSECUTIVE_LEADER_SLOTS, SlotLeader},
```

_file_excerpt · [core/src/sigverify.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/core/src/sigverify.rs#L200) · line 200 · SHA-256 5f045bd8e9ce47223805ac4ef219b6ae35f1d153bc32801ca55299ab0fa6879c_

```
  199 |         let remove_transaction_v0 = working_bank.feature_set.snapshot().remove_transaction_v0;
  200 |         let (_, verify_time_us) = measure_us!(sigverify::ed25519_verify_serial(
  201 |             &mut batch,
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня. Эвристическое сопоставление шаблонов в исходном тексте без анализа потоков данных. Контекст использования (влияет ли на безопасность) требует ручного подтверждения; находка предварительная.

**Рекомендация.** Классифицируйте каждое использование, зафиксируйте сроки жизни данных и запланируйте миграцию на ML-DSA (FIPS 204) или SLH-DSA (FIPS 205), в гибридной/композитной форме, где это поддерживает экосистема; введите уровень абстракции для криптогибкости.

**Повторная проверка.** Повторите инвентаризацию после рефакторинга.

### QSI-2026-79262 — Квантово-уязвимый ElGamal: роль не определена (1 файл(ов))

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя · _предварительно — требует дополнительной проверки_
- Затронутый актив: `source-code:ElGamal:general`
- Источник данных: clap-v3-utils/src/keypair.rs
- Метод обнаружения: Сопоставление регулярных выражений с криптографическими API; роль определяется по словам в путях, именам охватывающих функций и строкам рядом с совпадениями.
- Анализатор: source_code 1.62.3 · 2026-12-29 15:59 UTC
- Балл приоритета: 34.2 / 100
- CVSS v3.1: неприменимо

3 упоминаний ElGamal в 1 файл(ах), например clap-v3-utils/src/keypair.rs:977. Роль по путям, именам функций и соседнему коду: роль не определена. По коду не видно, что защищают ключи; приоритет определит проверка.

**Возможные последствия.** Долгосрочный риск зависит от назначения: подписи (подлинность до миграции) или обмен ключами/шифрование (ретроспективная расшифровка записанных данных).

**Шаги воспроизведения.**

```
Откройте clap-v3-utils/src/keypair.rs:977 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [clap-v3-utils/src/keypair.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/clap-v3-utils/src/keypair.rs#L977) · line 977 · SHA-256 9a6675227b480421dac633578e377a69be0e7d9a1eec1931e0f2ef0f0b4212a0_

```
  976 |     if confirm_pubkey {
  977 |         confirm_encodable_keypair_pubkey(&elgamal_keypair, "ElGamal pubkey");
  978 |     }
```

_file_excerpt · [clap-v3-utils/src/keypair.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/clap-v3-utils/src/keypair.rs#L992) · line 992 · SHA-256 fc307556678fdfcd7304af54be57c433c73c55dcb2e753f8be3a335d19ff0dc8_

```
  991 |     if confirm_pubkey {
  992 |         confirm_encodable_keypair_pubkey(&elgamal_keypair, "ElGamal pubkey");
  993 |     }
```

_file_excerpt · [clap-v3-utils/src/keypair.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/clap-v3-utils/src/keypair.rs#L1146) · line 1146 · SHA-256 85628990bc333583ce03b9d17a7a40e5a73a7b580b5f56292d314894068bb8f4_

```
 1145 |     if confirm_pubkey {
 1146 |         confirm_encodable_keypair_pubkey(&elgamal_keypair, "ElGamal pubkey");
 1147 |     }
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня. Эвристическое сопоставление шаблонов в исходном тексте без анализа потоков данных. Контекст использования (влияет ли на безопасность) требует ручного подтверждения; находка предварительная.

**Рекомендация.** Классифицируйте каждое использование, зафиксируйте сроки жизни данных и запланируйте миграцию на гибридное установление ключей с ML-KEM (FIPS 203), например X25519MLKEM768 в TLS 1.3 или mlkem768x25519-sha256 в SSH; введите уровень абстракции для криптогибкости.

**Повторная проверка.** Повторите инвентаризацию после рефакторинга.

### QSI-2026-79264 — Квантово-уязвимый BN254 (alt_bn128): роль не определена (2 файл(ов))

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя · _предварительно — требует дополнительной проверки_
- Затронутый актив: `source-code:BN254 (alt_bn128):general`
- Источник данных: feature-set/src/lib.rs
- Метод обнаружения: Сопоставление регулярных выражений с криптографическими API; роль определяется по словам в путях, именам охватывающих функций и строкам рядом с совпадениями.
- Анализатор: source_code 1.62.3 · 2026-12-29 15:59 UTC
- Балл приоритета: 34.2 / 100
- CVSS v3.1: неприменимо

7 упоминаний BN254 (alt_bn128) в 2 файл(ах), например feature-set/src/lib.rs:2137. Роль по путям, именам функций и соседнему коду: роль не определена. По коду не видно, что защищают ключи; приоритет определит проверка.

**Возможные последствия.** Долгосрочный риск зависит от назначения: подписи (подлинность до миграции) или обмен ключами/шифрование (ретроспективная расшифровка записанных данных).

**Шаги воспроизведения.**

```
Откройте feature-set/src/lib.rs:2137 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [feature-set/src/lib.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/feature-set/src/lib.rs#L2137) · line 2137 · SHA-256 986b6b8430e49c78f23f99fd15a4527493aaadb08e6ef291bd8a951e45a712b0_

```
 2136 |             enable_alt_bn128_syscall::id(),
 2137 |             "add alt_bn128 syscalls #27961",
 2138 |         ),
```

_file_excerpt · [feature-set/src/lib.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/feature-set/src/lib.rs#L2141) · line 2141 · SHA-256 7b27b555bf89160f9b5061df883e96c577e06fa48bacbba0baebf3ed00fe35db_

```
 2140 |             simplify_alt_bn128_syscall_error_codes::id(),
 2141 |             "SIMD-0129: simplify alt_bn128 syscall error codes",
 2142 |         ),
```

_file_excerpt · [feature-set/src/lib.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/feature-set/src/lib.rs#L2284) · line 2284 · SHA-256 4a26efb0ec1f553c70aa24012a7f59e6df90469bf012421bc3fc04a78a34db09_

```
 2283 |             enable_alt_bn128_compression_syscall::id(),
 2284 |             "add alt_bn128 compression syscalls",
 2285 |         ),
```

_file_excerpt · [programs/sbf/rust/alt_bn128/src/lib.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/programs/sbf/rust/alt_bn128/src/lib.rs#L911) · line 911 · SHA-256 99da8b8ed9ec063ec65e9f3e53e8ea615acb522dcfb44d364e833115896be41d_

```
  910 | pub extern "C" fn entrypoint(_input: *mut u8) -> u64 {
  911 |     msg!("alt_bn128");
  912 | 
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня. Эвристическое сопоставление шаблонов в исходном тексте без анализа потоков данных. Контекст использования (влияет ли на безопасность) требует ручного подтверждения; находка предварительная.

**Рекомендация.** Классифицируйте каждое использование, зафиксируйте сроки жизни данных и запланируйте миграцию на постквантовую схему подписи, которую примет сеть или протокол; введите уровень абстракции для криптогибкости.

**Повторная проверка.** Повторите инвентаризацию после рефакторинга.

### QSI-2026-79265 — Квантово-уязвимый ECDSA: роль не определена (1 файл(ов))

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя · _предварительно — требует дополнительной проверки_
- Затронутый актив: `source-code:ECDSA:general`
- Источник данных: precompiles/src/lib.rs
- Метод обнаружения: Сопоставление регулярных выражений с криптографическими API; роль определяется по словам в путях, именам охватывающих функций и строкам рядом с совпадениями.
- Анализатор: source_code 1.62.3 · 2026-12-29 15:59 UTC
- Балл приоритета: 34.2 / 100
- CVSS v3.1: неприменимо

4 упоминаний ECDSA в 1 файл(ах), например precompiles/src/lib.rs:9. Роль по путям, именам функций и соседнему коду: роль не определена. По коду не видно, что защищают ключи; приоритет определит проверка.

**Возможные последствия.** Долгосрочный риск зависит от назначения: подписи (подлинность до миграции) или обмен ключами/шифрование (ретроспективная расшифровка записанных данных).

**Шаги воспроизведения.**

```
Откройте precompiles/src/lib.rs:9 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [precompiles/src/lib.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/precompiles/src/lib.rs#L9) · line 9 · SHA-256 bdda5621303b02c8aedefce643bb5470a93ce10c8ac4d6ddb74e50224650a152_

```
    8 | pub mod ed25519;
    9 | pub mod secp256k1;
   10 | pub mod secp256r1;
```

_file_excerpt · [precompiles/src/lib.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/precompiles/src/lib.rs#L10) · line 10 · SHA-256 76aa140d57801690520ae9735ac6301cdf5b552168ebfabd4edf377433d45c21_

```
    9 | pub mod secp256k1;
   10 | pub mod secp256r1;
   11 | 
```

_file_excerpt · [precompiles/src/lib.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/precompiles/src/lib.rs#L59) · line 59 · SHA-256 294de67d9fb3f4572ec2ef1e527bcacd81ded5c0785e8299ff2150f2eaac428d_

```
   58 |             None, // always enabled
   59 |             secp256k1::verify,
   60 |         ),
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня. Эвристическое сопоставление шаблонов в исходном тексте без анализа потоков данных. Контекст использования (влияет ли на безопасность) требует ручного подтверждения; находка предварительная.

**Рекомендация.** Классифицируйте каждое использование, зафиксируйте сроки жизни данных и запланируйте миграцию на ML-DSA (FIPS 204) или SLH-DSA (FIPS 205), в гибридной/композитной форме, где это поддерживает экосистема; введите уровень абстракции для криптогибкости.

**Повторная проверка.** Повторите инвентаризацию после рефакторинга.

### QSI-2026-79267 — Квантово-уязвимый Ed25519: аутентификация и идентификация (сертификаты, токены, аттестация устройств) (3 файл(ов))

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя · _предварительно — требует дополнительной проверки_
- Затронутый актив: `source-code:Ed25519:authentication`
- Источник данных: tls-utils/src/quic_client_certificate.rs
- Метод обнаружения: Сопоставление регулярных выражений с криптографическими API; роль определяется по словам в путях, именам охватывающих функций и строкам рядом с совпадениями.
- Анализатор: source_code 1.62.3 · 2026-12-29 15:59 UTC
- Балл приоритета: 34.2 / 100
- CVSS v3.1: неприменимо

3 упоминаний Ed25519 в 3 файл(ах), например tls-utils/src/quic_client_certificate.rs:4. Роль по путям, именам функций и соседнему коду: аутентификация и идентификация (сертификаты, токены, аттестация устройств). Краткоживущая аутентификация безопасна до появления CRQC; долгоживущим идентификаторам (аттестация устройств, ключи УЦ и SSH) план нужен раньше.

**Возможные последствия.** Долгосрочный риск зависит от назначения: подписи (подлинность до миграции) или обмен ключами/шифрование (ретроспективная расшифровка записанных данных).

**Шаги воспроизведения.**

```
Откройте tls-utils/src/quic_client_certificate.rs:4 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [tls-utils/src/quic_client_certificate.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/tls-utils/src/quic_client_certificate.rs#L4) · line 4 · SHA-256 345739ce922b651499fa2a15d878f0d0743a85d1dab42b936b42d5f0c53c3554_

```
    3 |     rustls::pki_types::{CertificateDer, PrivateKeyDer},
    4 |     solana_keypair::Keypair,
    5 | };
```

_file_excerpt · [tls-utils/src/tls_certificates.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/tls-utils/src/tls_certificates.rs#L2) · line 2 · SHA-256 5685112c435495ff72d8044589c694acee312f3b6331f6a8ee395b8198c08b6e_

```
    1 | use {
    2 |     rustls::pki_types::CertificateDer, solana_keypair::Keypair, solana_pubkey::Pubkey,
    3 |     solana_signer::Signer, std::net::SocketAddr, webpki::EndEntityCert,
```

_file_excerpt · [validator/src/commands/set_identity/mod.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/validator/src/commands/set_identity/mod.rs#L8) · line 8 · SHA-256 8fff6702ab6439cff9f3672b9b9365aeb4e47376b9e6b8ff1b77b344c088879b_

```
    7 |     solana_clap_utils::input_validators::is_keypair,
    8 |     solana_keypair::read_keypair,
    9 |     solana_signer::Signer,
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня. Эвристическое сопоставление шаблонов в исходном тексте без анализа потоков данных. Контекст использования (влияет ли на безопасность) требует ручного подтверждения; находка предварительная.

**Рекомендация.** Делайте учётные данные краткоживущими и планируйте сертификаты, токены и ключи ML-DSA по мере поддержки в экосистеме.

**Повторная проверка.** Повторите инвентаризацию после рефакторинга.

### QSI-2026-79273 — block-buffer 0.12.0 затронут GHSA-qwgh-2vcv-g2f7

- Серьёзность: **Средняя** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая
- Затронутый актив: `dependency:crates.io/block-buffer@0.12.0`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.62.3 · 2026-12-29 15:59 UTC
- Балл приоритета: 33.1 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает GHSA-qwgh-2vcv-g2f7 для пакета crates.io block-buffer версии 0.12.0: block_buffer: panic corrupts inline buffer position. Ни один исходный файл продукта не импортирует block-buffer: он приходит через другие зависимости, и как они его используют, не прослеживалось. Бюллетень не называет затронутых функций, поэтому достижимость не определена.

**Возможные последствия.** Зависит от достижимости уязвимого кода в вашем приложении.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/GHSA-qwgh-2vcv-g2f7
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev GHSA-qwgh-2vcv-g2f7](https://osv.dev/vulnerability/GHSA-qwgh-2vcv-g2f7) · manifest · SHA-256 7591b0713b64478fa8ad16a5dd54163bfd64b0d142da6666684f3debae896c25_

```
{"id": "GHSA-qwgh-2vcv-g2f7", "aliases": [], "modified": "2026-10-30T15:45:11.580215361Z", "summary": "block_buffer: panic corrupts inline buffer position", "severity": [{"type": "CVSS_V4", "score": "CVSS:4.0/AV:N/AC:L/AT:P/PR:N/UI:N/VC:L/VI:L/VA:N/SC:N/SI:N/SA:N"}], "declared_in_manifest": false}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Обновите до исправленной версии (пока не выпущена; меры смягчения — в бюллетене).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-79278 — idna 0.1.5 затронут GHSA-h97m-ww89-6jmq (CVE-2024-12224, RUSTSEC-2024-0421)

- Серьёзность: **Средняя** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая
- Затронутый актив: `dependency:crates.io/idna@0.1.5`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.62.3 · 2026-12-29 15:59 UTC
- Балл приоритета: 33.1 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает GHSA-h97m-ww89-6jmq (CVE-2024-12224, RUSTSEC-2024-0421) для пакета crates.io idna версии 0.1.5: `idna` accepts Punycode labels that do not produce any non-ASCII when decoded. Ни один исходный файл продукта не импортирует idna: он приходит через другие зависимости, и как они его используют, не прослеживалось. Бюллетень не называет затронутых функций, поэтому достижимость не определена.

**Возможные последствия.** Зависит от достижимости уязвимого кода в вашем приложении.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/GHSA-h97m-ww89-6jmq
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev GHSA-h97m-ww89-6jmq](https://osv.dev/vulnerability/GHSA-h97m-ww89-6jmq) · manifest · SHA-256 40c8af539f6e50020125000c4380931e3435fb8fa2a2435a2de73443fefae2b2_

```
{"id": "GHSA-h97m-ww89-6jmq", "aliases": ["CVE-2024-12224", "RUSTSEC-2024-0421"], "modified": "2026-09-10T03:50:21.562272915Z", "summary": "`idna` accepts Punycode labels that do not produce any non-ASCII when decoded", "severity": [{"type": "CVSS_V4", "score": "CVSS:4.0/AV:N/AC:H/AT:N/PR:N/UI:N/VC:L/VI:L/VA:N/SC:N/SI:N/SA:N"}], "declared_in_manifest": false}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Обновите до исправленной версии (1.0.0).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-79286 — rand 0.7.3 затронут GHSA-cq8v-f236-94qc (RUSTSEC-2026-0097)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Средняя
- Затронутый актив: `dependency:crates.io/rand@0.7.3`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.62.3 · 2026-12-29 15:59 UTC
- Балл приоритета: 39.2 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает GHSA-cq8v-f236-94qc (RUSTSEC-2026-0097) для пакета crates.io rand версии 0.7.3: Rand is unsound with a custom logger using rand::rng(). Проверенный код называет rand::rng, rand::thread_rng: затронутый код может быть достижим.

**Возможные последствия.** Зависит от достижимости уязвимого кода в вашем приложении.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/GHSA-cq8v-f236-94qc
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev GHSA-cq8v-f236-94qc](https://osv.dev/vulnerability/GHSA-cq8v-f236-94qc) · manifest · SHA-256 a61cde8ef254431f750cff43ce8ebe999ba61525990761c3c15b83d24b6124b6_

```
{"id": "GHSA-cq8v-f236-94qc", "aliases": ["RUSTSEC-2026-0097"], "modified": "2026-09-10T03:50:43.958966498Z", "summary": "Rand is unsound with a custom logger using rand::rng()", "severity": null, "declared_in_manifest": true}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Обновите до исправленной версии (0.10.1, 0.8.6, 0.9.3).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-79275 — curve25519-dalek 4.1.3 затронут RUSTSEC-2026-0620 (без оценки серьёзности)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/curve25519-dalek@4.1.3`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.62.3 · 2026-12-29 15:59 UTC
- Балл приоритета: 20.3 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает RUSTSEC-2026-0620 для пакета crates.io curve25519-dalek версии 4.1.3: Scalar Multiplication Arithmetic Bug in AVX-512 Backend. У бюллетеня нет ни вектора CVSS, ни оценки базы данных, поэтому QSI ставит низкую серьёзность и пометку «предварительно» до разбора. Ни один исходный файл продукта не импортирует curve25519-dalek: он приходит через другие зависимости, и как они его используют, не прослеживалось. Бюллетень не называет затронутых функций, поэтому достижимость не определена. Касается только целевых платформ x86_64.

**Возможные последствия.** Неизвестно без разбора: прочитайте бюллетень и проверьте, достижим ли затронутый код в вашей сборке.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0620
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0620](https://osv.dev/vulnerability/RUSTSEC-2026-0620) · manifest · SHA-256 d4390160a46e6f8ce3bbb66f573d9453a21621e54587305f3218f15616d0a7cb_

```
{"id": "RUSTSEC-2026-0620", "aliases": [], "modified": "2026-11-29T16:45:02.223195995Z", "summary": "Scalar Multiplication Arithmetic Bug in AVX-512 Backend", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. У бюллетеня нет оценки серьёзности. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Разберите бюллетень; если он применим, обновите до исправленной версии (5.1.0).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-79276 — event-listener 5.3.1 затронут RUSTSEC-2026-0221 (без оценки серьёзности)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/event-listener@5.3.1`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.62.3 · 2026-12-29 15:59 UTC
- Балл приоритета: 20.3 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает RUSTSEC-2026-0221 для пакета crates.io event-listener версии 5.3.1: `event-listener` allows `!Send` tags to cross thread boundaries via `StackSlot`. У бюллетеня нет ни вектора CVSS, ни оценки базы данных, поэтому QSI ставит низкую серьёзность и пометку «предварительно» до разбора. Ни один исходный файл продукта не импортирует event-listener: он приходит через другие зависимости, и как они его используют, не прослеживалось. Бюллетень не называет затронутых функций, поэтому достижимость не определена.

**Возможные последствия.** Неизвестно без разбора: прочитайте бюллетень и проверьте, достижим ли затронутый код в вашей сборке.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0221
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0221](https://osv.dev/vulnerability/RUSTSEC-2026-0221) · manifest · SHA-256 984b4e4e87b4e2cc5992a06daf6b6466ee08279d927a38dca105b75fa8546f7c_

```
{"id": "RUSTSEC-2026-0221", "aliases": [], "modified": "2026-07-31T12:15:04.629484145Z", "summary": "`event-listener` allows `!Send` tags to cross thread boundaries via `StackSlot`", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. У бюллетеня нет оценки серьёзности. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Разберите бюллетень; если он применим, обновите до исправленной версии (5.4.2).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-79279 — im 15.1.0 затронут RUSTSEC-2023-0126 (без оценки серьёзности)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/im@15.1.0`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.62.3 · 2026-12-29 15:59 UTC
- Балл приоритета: 20.3 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает RUSTSEC-2023-0126 для пакета crates.io im версии 15.1.0: Aliasing violation in `OrdSet` insertion. У бюллетеня нет ни вектора CVSS, ни оценки базы данных, поэтому QSI ставит низкую серьёзность и пометку «предварительно» до разбора. Ни один исходный файл продукта не импортирует im: он приходит через другие зависимости, и как они его используют, не прослеживалось. Бюллетень не называет затронутых функций, поэтому достижимость не определена.

**Возможные последствия.** Неизвестно без разбора: прочитайте бюллетень и проверьте, достижим ли затронутый код в вашей сборке.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2023-0126
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2023-0126](https://osv.dev/vulnerability/RUSTSEC-2023-0126) · manifest · SHA-256 f80236034d73c75ce5a3eca08d20a00aeb6ea05e7c9f8e5a4a703ed25a5406a5_

```
{"id": "RUSTSEC-2023-0126", "aliases": [], "modified": "2026-08-10T19:45:04.530371817Z", "summary": "Aliasing violation in `OrdSet` insertion", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. У бюллетеня нет оценки серьёзности. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Разберите бюллетень; если он применим, обновите до исправленной версии (пока не выпущена; меры смягчения — в бюллетене).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-79282 — lru 0.7.8 затронут RUSTSEC-2026-0253 (без оценки серьёзности)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/lru@0.7.8`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.62.3 · 2026-12-29 15:59 UTC
- Балл приоритета: 20.3 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает RUSTSEC-2026-0253 для пакета crates.io lru версии 0.7.8: Potential use-after-free due to lack of panic safety in `LruCache::pop()`. У бюллетеня нет ни вектора CVSS, ни оценки базы данных, поэтому QSI ставит низкую серьёзность и пометку «предварительно» до разбора. Бюллетень не называет затронутых функций, поэтому достижимость не определена.

**Возможные последствия.** Неизвестно без разбора: прочитайте бюллетень и проверьте, достижим ли затронутый код в вашей сборке.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0253
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0253](https://osv.dev/vulnerability/RUSTSEC-2026-0253) · manifest · SHA-256 82a341ad1e624183fd43c087afde5eb620b02fb5f5dbd7e44d5cee598aa0935c_

```
{"id": "RUSTSEC-2026-0253", "aliases": [], "modified": "2026-08-11T11:15:06.101553049Z", "summary": "Potential use-after-free due to lack of panic safety in `LruCache::pop()`", "severity": null, "declared_in_manifest": true}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. У бюллетеня нет оценки серьёзности. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Разберите бюллетень; если он применим, обновите до исправленной версии (0.18.2).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-79287 — rustix 1.1.4 затронут RUSTSEC-2026-0486 (без оценки серьёзности)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/rustix@1.1.4`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.62.3 · 2026-12-29 15:59 UTC
- Балл приоритета: 20.3 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает RUSTSEC-2026-0486 для пакета crates.io rustix версии 1.1.4: xattr functions mark unwritten bytes as initialized when given a zero-length buffer. У бюллетеня нет ни вектора CVSS, ни оценки базы данных, поэтому QSI ставит низкую серьёзность и пометку «предварительно» до разбора. Проверенный код не упоминает затронутые функции (rustix::fs::fgetxattr, rustix::fs::flistxattr, rustix::fs::getxattr, rustix::fs::lgetxattr, rustix::fs::listxattr, rustix::fs::llistxattr); rustix приходит через другие зависимости, которые могут их вызывать.

**Возможные последствия.** Неизвестно без разбора: прочитайте бюллетень и проверьте, достижим ли затронутый код в вашей сборке.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0486
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0486](https://osv.dev/vulnerability/RUSTSEC-2026-0486) · manifest · SHA-256 3a9db0a5ea2efefb678d315af96712a5f277c0e348371bd9630df7afe1635fbe_

```
{"id": "RUSTSEC-2026-0486", "aliases": ["GHSA-jh2m-fhpj-3vr7"], "modified": "2026-11-11T08:45:02.466292839Z", "summary": "xattr functions mark unwritten bytes as initialized when given a zero-length buffer", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. У бюллетеня нет оценки серьёзности. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Разберите бюллетень; если он применим, обновите до исправленной версии (1.1.6).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-79289 — sized-chunks 0.6.5 затронут RUSTSEC-2026-0255 (без оценки серьёзности)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/sized-chunks@0.6.5`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.62.3 · 2026-12-29 15:59 UTC
- Балл приоритета: 20.3 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает RUSTSEC-2026-0255 для пакета crates.io sized-chunks версии 0.6.5: Panic-safety unsoundness in `Chunk`, `RingBuffer`, and `InlineArray` (use-after-free / double-free). У бюллетеня нет ни вектора CVSS, ни оценки базы данных, поэтому QSI ставит низкую серьёзность и пометку «предварительно» до разбора. Проверенный код называет sized_chunks::Chunk::clear: затронутый код может быть достижим.

**Возможные последствия.** Неизвестно без разбора: прочитайте бюллетень и проверьте, достижим ли затронутый код в вашей сборке.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0255
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0255](https://osv.dev/vulnerability/RUSTSEC-2026-0255) · manifest · SHA-256 d9e32fa55cbe4b80cbe44d1226473818856e6e173466b8dfdd916ac62ba54618_

```
{"id": "RUSTSEC-2026-0255", "aliases": [], "modified": "2026-08-12T10:30:03.078996208Z", "summary": "Panic-safety unsoundness in `Chunk`, `RingBuffer`, and `InlineArray` (use-after-free / double-free)", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. У бюллетеня нет оценки серьёзности. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Разберите бюллетень; если он применим, обновите до исправленной версии (пока не выпущена; меры смягчения — в бюллетене).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-79291 — url 1.7.2 затронут RUSTSEC-2026-0592 (без оценки серьёзности)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/url@1.7.2`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.62.3 · 2026-12-29 15:59 UTC
- Балл приоритета: 20.3 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает RUSTSEC-2026-0592 для пакета crates.io url версии 1.7.2: Stack overflow in `Url::origin()` on nested `blob:` URLs. У бюллетеня нет ни вектора CVSS, ни оценки базы данных, поэтому QSI ставит низкую серьёзность и пометку «предварительно» до разбора. Проверенный код называет url::Url::origin, url::quirks::origin: затронутый код может быть достижим.

**Возможные последствия.** Неизвестно без разбора: прочитайте бюллетень и проверьте, достижим ли затронутый код в вашей сборке.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0592
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0592](https://osv.dev/vulnerability/RUSTSEC-2026-0592) · manifest · SHA-256 9fdeb08e523b9b634ce52d0e2982b63623de0fbbf6a079d9d20e6e24f3cc4522_

```
{"id": "RUSTSEC-2026-0592", "aliases": ["GHSA-hrj5-67jp-wqp9"], "modified": "2026-11-22T10:00:02.260974192Z", "summary": "Stack overflow in `Url::origin()` on nested `blob:` URLs", "severity": null, "declared_in_manifest": true}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. У бюллетеня нет оценки серьёзности. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Разберите бюллетень; если он применим, обновите до исправленной версии (2.5.9).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-79269 — Размеры подписей и ключей заданы без названия алгоритма: мест — 4

- Серьёзность: **Информационная** · Классификация: Рекомендация по улучшению · Уверенность: Средняя
- Затронутый актив: `source code`
- Источник данных: cli/src/program.rs
- Метод обнаружения: Классический размер рядом с именем подписи или открытого ключа: в сравнении, массиве, константе, столбце, схеме или списке параметров (v, r, s); размеры, при которых назван алгоритм, хеши, подписи HMAC и вебхуков, тесты, сгенерированный и сторонний код не учтены.
- Анализатор: size_limits 1.62.3 · 2026-12-29 15:59 UTC
- Балл приоритета: 30.4 / 100
- CVSS v3.1: неприменимо

Мест, где подпись или открытый ключ имеют постоянный классический размер (подпись — 64 или 65 байт, ключ — от 32 до 65), а алгоритм не назван: 4, файлов: 4. Уровни: код. Первое место — cli/src/program.rs:1986.

**Возможные последствия.** Подпись ML-DSA-65 занимает 3 309 байт, её открытый ключ — 1 952 (FIPS 204), подпись SLH-DSA-128s — 7 856 байт (FIPS 205). Каждое из этих мест их отклонит, поэтому библиотека под ними может быть готова, а продукт — нет. Дольше всего меняются контракты, базы данных и интерфейсы: развёрнутый контракт новой длине не научить, а от остального зависят другие системы. Это работа для плана перехода, а не слабость сегодня.

**Шаги воспроизведения.**

```
Откройте cli/src/program.rs:1986 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [cli/src/program.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/cli/src/program.rs#L1986) · line 1986 · SHA-256 b1fee732ec31e453a94fcb413d8016c0a554cf5505ae6fdecbff153255bd83c8_

```
 1986 | const PUBKEY_LEN: usize = 32;
```

_file_excerpt · [accounts-db/src/pubkey_bins.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/accounts-db/src/pubkey_bins.rs#L10) · line 10 · SHA-256 a34d2a51b224032b5c0a44f106c25a0b257f9862923b1768c88bf9b138999f60_

```
   10 | const _: () = assert!(PUBKEY_BYTES == 32);
```

_file_excerpt · [gossip/src/crds_value.rs](https://github.com/anza-xyz/agave/blob/f38fae587587ac14bff370ee8dd7155e4ebfa56b/gossip/src/crds_value.rs#L108) · line 108 · SHA-256 ff76470c6f88fdcab26e32fb9b63602ab1c2c7152310959c7ff86bbbaf158725_

```
  108 |         let sig_bytes: [u8; 64] = self.signature.into();
```

**Ограничения проверки.** Размер, который вычисляется во время работы или хранится в настройках, не виден. Размеры, заданные протоколом самой сети, меняются вместе с протоколом, а не по решению проекта.

**Рекомендация.** В контрактах принимайте подпись одним значением bytes и оставляйте проверку счёту или зарегистрированному проверяющему контракту (ERC-1271, ERC-7913). В базах и интерфейсах храните рядом с каждой подписью и каждым ключом название алгоритма, а предел длины задайте под самую большую схему, которую готовы принять. В коде берите длину по идентификатору алгоритма. Того же просят цели Circle от декабря 2026 года: проверка, которая принимает любой одобренный алгоритм, ключи и подписи с указанием схемы.

**Повторная проверка.** Повторно просканируйте код и проверьте места вызова из доказательства.

### QSI-2026-79274 — chrono 0.4.46: информационный бюллетень RUSTSEC-2026-0543 (unmaintained)

- Серьёзность: **Информационная** · Классификация: Рекомендация по улучшению · Уверенность: Высокая
- Затронутый актив: `dependency:crates.io/chrono@0.4.46`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.62.3 · 2026-12-29 15:59 UTC
- Балл приоритета: 19.8 / 100
- CVSS v3.1: неприменимо

OSV.dev отмечает RUSTSEC-2026-0543 для пакета crates.io chrono версии 0.4.46 как информационный (unmaintained): chrono is unmaintained. Уязвимости в нём нет; неподдерживаемый пакет не получит исправлений будущих уязвимостей.

**Возможные последствия.** Известной уязвимости нет. Исправления безопасности в будущем могут не выйти.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0543
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0543](https://osv.dev/vulnerability/RUSTSEC-2026-0543) · manifest · SHA-256 a8494058c018d8118c03e54ea9ad511eaba883e2c4747ef22a665ecac9a41b00_

```
{"id": "RUSTSEC-2026-0543", "aliases": [], "modified": "2026-11-17T10:15:02.344223779Z", "summary": "chrono is unmaintained", "severity": null, "declared_in_manifest": true}
```

**Ограничения проверки.** Данные получены от OSV.dev в зафиксированное время.

**Рекомендация.** Запланируйте переход на поддерживаемую альтернативу или зафиксируйте решение оставить пакет.

**Повторная проверка.** Повторите сканирование зависимостей после изменения.

### QSI-2026-79277 — humantime 2.4.0: информационный бюллетень RUSTSEC-2026-0542 (unmaintained)

- Серьёзность: **Информационная** · Классификация: Рекомендация по улучшению · Уверенность: Высокая
- Затронутый актив: `dependency:crates.io/humantime@2.4.0`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.62.3 · 2026-12-29 15:59 UTC
- Балл приоритета: 19.8 / 100
- CVSS v3.1: неприменимо

OSV.dev отмечает RUSTSEC-2026-0542 для пакета crates.io humantime версии 2.4.0 как информационный (unmaintained): humantime is unmaintained. Уязвимости в нём нет; неподдерживаемый пакет не получит исправлений будущих уязвимостей.

**Возможные последствия.** Известной уязвимости нет. Исправления безопасности в будущем могут не выйти.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0542
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0542](https://osv.dev/vulnerability/RUSTSEC-2026-0542) · manifest · SHA-256 905c92c5db6677a01605d790602eec4aaf2555ade4d264b19b18d406d81fe408_

```
{"id": "RUSTSEC-2026-0542", "aliases": [], "modified": "2026-12-23T10:15:02.839837533Z", "summary": "humantime is unmaintained", "severity": null, "declared_in_manifest": true}
```

**Ограничения проверки.** Данные получены от OSV.dev в зафиксированное время.

**Рекомендация.** Запланируйте переход на поддерживаемую альтернативу или зафиксируйте решение оставить пакет.

**Повторная проверка.** Повторите сканирование зависимостей после изменения.

### QSI-2026-79283 — memmap2 0.5.10 затронут RUSTSEC-2026-0186 (без оценки серьёзности)

- Серьёзность: **Информационная** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/memmap2@0.5.10`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.62.3 · 2026-12-29 15:59 UTC
- Балл приоритета: 17.8 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает RUSTSEC-2026-0186 для пакета crates.io memmap2 версии 0.5.10: Unchecked pointer offset in crate `memmap2`. У бюллетеня нет ни вектора CVSS, ни оценки базы данных, поэтому QSI ставит низкую серьёзность и пометку «предварительно» до разбора. Ни одна из затронутых функций (memmap2::Mmap::advise_range, memmap2::Mmap::unchecked_advise_range, memmap2::MmapMut::advise_range, memmap2::MmapMut::flush_async_range, memmap2::MmapMut::flush_range, memmap2::MmapMut::unchecked_advise_range) не упоминается в проверенном коде: бюллетень не применим, если они не вызываются косвенно (через трейты, макросы, другие зависимости).

**Возможные последствия.** Неизвестно без разбора: прочитайте бюллетень и проверьте, достижим ли затронутый код в вашей сборке.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0186
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0186](https://osv.dev/vulnerability/RUSTSEC-2026-0186) · manifest · SHA-256 abc4a56ddad0b63aae8760b21a5d27d9651dcf6482143baacadf82a8c5338590_

```
{"id": "RUSTSEC-2026-0186", "aliases": [], "modified": "2026-06-22T18:15:03.600280397Z", "summary": "Unchecked pointer offset in crate `memmap2`", "severity": null, "declared_in_manifest": true}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. У бюллетеня нет оценки серьёзности. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Разберите бюллетень; если он применим, обновите до исправленной версии (0.9.11).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-79295 — 3 бюллетеней в 2 пакет(ах) crates.io, нужных только для разработки или сборки

- Серьёзность: **Информационная** · Классификация: Рекомендация по улучшению · Уверенность: Средняя · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependencies:crates.io:non-runtime`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch по точным версиям; область применения — из devDependencies, подключений в собственном коде проекта, флагов dev в package-lock.json, графа pnpm-lock.yaml от его importers, графа Cargo.lock от таблиц Cargo.toml и — для yarn.lock, который область не записывает вовсе — графа файла блокировки, пройденного от package.json с учётом "resolutions". Если рабочее требование в файле блокировки разрешить не удалось, файл остаётся без классификации, чтобы пакет не был отложен в сторону по ошибке.
- Анализатор: dependencies 1.62.3 · 2026-12-29 15:59 UTC
- Балл приоритета: 15.5 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает 3 бюллетеней (0 с оценкой high или critical) для 2 пакет(ов) crates.io, которые подтягивают только инструменты разработки или сборки (Cargo.lock): например, curve25519-dalek@3.2.0 [dev]: GHSA-x4gp-pqpj-f43q, RUSTSEC-2026-0620; ed25519-dalek@1.0.1 [dev]: GHSA-w5vr-6qhr-36cc. Манифесты помечают их так (devDependencies, "dev": true в package-lock.json, importers в pnpm-lock.yaml и [dev-dependencies]/[build-dependencies] через граф файла блокировки, а для yarn.lock, который область не записывает, — package.json через тот же граф), поэтому в поставляемый продукт они не входят. Сюда же отнесены пакеты, нужные только примерам и тестовым проектам рабочего пространства pnpm. Пакет из devDependencies, который подключает собственный код проекта и который сборщик (webpack, Vite, esbuild и подобные) включает в продукт, сюда не входит: он поставляется, и его бюллетени стоят в отчёте по одному.

**Возможные последствия.** Пользователей продукта они не затрагивают. Они могут влиять на машины разработчиков и CI (цепочка поставки): скомпрометированный или уязвимый инструмент способен изменить сборку.

**Шаги воспроизведения.**

```
Найдите пакеты из доказательства на https://osv.dev и проверьте их область применения в Cargo.lock.
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev (crates.io)](https://osv.dev/) · Cargo.lock · SHA-256 6e0569ce593a67444f008684d5427750c26c1642497260d8ad43a4304c0330b5_

```
curve25519-dalek@3.2.0 [dev]: GHSA-x4gp-pqpj-f43q, RUSTSEC-2026-0620
ed25519-dalek@1.0.1 [dev]: GHSA-w5vr-6qhr-36cc
```

**Ограничения проверки.** Данные получены от OSV.dev в зафиксированное время. Области применения взяты из манифестов, а для npm ещё и из собственного кода проекта; собственные build-зависимости крейтов реестра в Cargo.lock не различимы, поэтому множество runtime может оказаться больше реального. Меньше оно бывает, только если сборка кладёт пакет разработки в продукт без подключения, которое QSI видит в коде, или без сборщика, названного в манифестах.

**Рекомендация.** Обновите инструменты в рамках планового обслуживания; в первую очередь пакеты, которые выполняются в CI с секретами или создают релизные артефакты.

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-79270 — Не обнаружено криптобиблиотек с поддержкой PQC

- Серьёзность: **Информационная** · Классификация: Недостаточность данных · Уверенность: Средняя · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependencies`
- Источник данных: dependency manifests
- Метод обнаружения: Сопоставление названий зависимостей.
- Анализатор: dependencies 1.62.3 · 2026-12-29 15:59 UTC
- Балл приоритета: 13.3 / 100
- CVSS v3.1: неприменимо

В 192 манифестах зависимостей QSI нашёл криптобиблиотеки (curve25519-dalek, ecdsa, ed25519-dalek, k256, openssl, ring, rustls), но ни одной из списка поддерживающих PQC.

**Возможные последствия.** Только индикатор готовности: поддержка PQC может обеспечиваться платформой (OpenSSL, ОС, облачный KMS), а не зависимостями приложения.

**Шаги воспроизведения.**

```
Изучите перечисленные в доказательстве манифесты.
```

**Подтверждающие доказательства.**

_dependency · Cargo.lock, Cargo.toml, account-decoder-client-types/Cargo.toml, account-decoder/Cargo.toml, accounts-db/Cargo.toml, accounts-db/store-histogram/Cargo.toml, accounts-db/store-tool/Cargo.toml, banking-stage-ingress-types/Cargo.toml, bloom/Cargo.toml, bls-cert-verify/Cargo.toml, bls-sigverify/Cargo.toml, bucket_map/Cargo.toml, builtins-default-costs/Cargo.toml, builtins/Cargo.toml, ci/xtask/Cargo.lock, ci/xtask/Cargo.toml, clap-utils/Cargo.toml, clap-v3-utils/Cargo.toml, cli-config/Cargo.toml, cli · SHA-256 c88ca392fb47a933b48da9661aa0f53e02c7c9c2f2f6362b5b0f980e8a154972_

```
Crypto libraries: curve25519-dalek, ecdsa, ed25519-dalek, k256, openssl, ring, rustls. PQC support depends on the version for: openssl
```

**Ограничения проверки.** Отсутствие доказательств не является доказательством отсутствия: системные библиотеки и транзитивные зависимости могут не указываться.

**Рекомендация.** Определите источник поддержки PQC (TLS-терминатор, KMS/HSM, обновление библиотек).

**Повторная проверка.** Повторите сканирование после обновлений.

### QSI-2026-79271 — bincode 1.3.3: информационный бюллетень RUSTSEC-2025-0141 (unmaintained)

- Серьёзность: **Информационная** · Классификация: Рекомендация по улучшению · Уверенность: Низкая
- Затронутый актив: `dependency:crates.io/bincode@1.3.3`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.62.3 · 2026-12-29 15:59 UTC
- Балл приоритета: 11.8 / 100
- CVSS v3.1: неприменимо

OSV.dev отмечает RUSTSEC-2025-0141 для пакета crates.io bincode версии 1.3.3 как информационный (unmaintained): Bincode is unmaintained. Уязвимости в нём нет; неподдерживаемый пакет не получит исправлений будущих уязвимостей.

**Возможные последствия.** Известной уязвимости нет. Исправления безопасности в будущем могут не выйти.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2025-0141
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2025-0141](https://osv.dev/vulnerability/RUSTSEC-2025-0141) · manifest · SHA-256 532525d6fd3f2cb4701cae8133e80ff6557554f82b919c38fb8a089b03cf57f5_

```
{"id": "RUSTSEC-2025-0141", "aliases": [], "modified": "2026-01-16T11:07:28.867553Z", "summary": "Bincode is unmaintained", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные получены от OSV.dev в зафиксированное время.

**Рекомендация.** Запланируйте переход на поддерживаемую альтернативу или зафиксируйте решение оставить пакет.

**Повторная проверка.** Повторите сканирование зависимостей после изменения.

### QSI-2026-79272 — bitmaps 2.1.0: информационный бюллетень RUSTSEC-2026-0247 (unmaintained)

- Серьёзность: **Информационная** · Классификация: Рекомендация по улучшению · Уверенность: Низкая
- Затронутый актив: `dependency:crates.io/bitmaps@2.1.0`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.62.3 · 2026-12-29 15:59 UTC
- Балл приоритета: 11.8 / 100
- CVSS v3.1: неприменимо

OSV.dev отмечает RUSTSEC-2026-0247 для пакета crates.io bitmaps версии 2.1.0 как информационный (unmaintained): bitmaps is unmaintained. Уязвимости в нём нет; неподдерживаемый пакет не получит исправлений будущих уязвимостей.

**Возможные последствия.** Известной уязвимости нет. Исправления безопасности в будущем могут не выйти.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0247
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0247](https://osv.dev/vulnerability/RUSTSEC-2026-0247) · manifest · SHA-256 0490df19bf77e9550b234acd867daf2068a02e110718d7cc15521f8ac2a12dfd_

```
{"id": "RUSTSEC-2026-0247", "aliases": [], "modified": "2026-08-10T19:45:04.540318330Z", "summary": "bitmaps is unmaintained", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные получены от OSV.dev в зафиксированное время.

**Рекомендация.** Запланируйте переход на поддерживаемую альтернативу или зафиксируйте решение оставить пакет.

**Повторная проверка.** Повторите сканирование зависимостей после изменения.

### QSI-2026-79280 — im 15.1.0: информационный бюллетень RUSTSEC-2026-0248 (unmaintained)

- Серьёзность: **Информационная** · Классификация: Рекомендация по улучшению · Уверенность: Низкая
- Затронутый актив: `dependency:crates.io/im@15.1.0`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.62.3 · 2026-12-29 15:59 UTC
- Балл приоритета: 11.8 / 100
- CVSS v3.1: неприменимо

OSV.dev отмечает RUSTSEC-2026-0248 для пакета crates.io im версии 15.1.0 как информационный (unmaintained): im is unmaintained. Уязвимости в нём нет; неподдерживаемый пакет не получит исправлений будущих уязвимостей.

**Возможные последствия.** Известной уязвимости нет. Исправления безопасности в будущем могут не выйти.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0248
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0248](https://osv.dev/vulnerability/RUSTSEC-2026-0248) · manifest · SHA-256 9596c3bc00a1d2cee320040656f2527f3d4f001141376bdd9c04f6e62b4825fd_

```
{"id": "RUSTSEC-2026-0248", "aliases": [], "modified": "2026-08-10T19:45:04.540038805Z", "summary": "im is unmaintained", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные получены от OSV.dev в зафиксированное время.

**Рекомендация.** Запланируйте переход на поддерживаемую альтернативу или зафиксируйте решение оставить пакет.

**Повторная проверка.** Повторите сканирование зависимостей после изменения.

### QSI-2026-79281 — instant 0.1.12: информационный бюллетень RUSTSEC-2024-0384 (unmaintained)

- Серьёзность: **Информационная** · Классификация: Рекомендация по улучшению · Уверенность: Низкая
- Затронутый актив: `dependency:crates.io/instant@0.1.12`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.62.3 · 2026-12-29 15:59 UTC
- Балл приоритета: 11.8 / 100
- CVSS v3.1: неприменимо

OSV.dev отмечает RUSTSEC-2024-0384 для пакета crates.io instant версии 0.1.12 как информационный (unmaintained): `instant` is unmaintained. Уязвимости в нём нет; неподдерживаемый пакет не получит исправлений будущих уязвимостей.

**Возможные последствия.** Известной уязвимости нет. Исправления безопасности в будущем могут не выйти.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2024-0384
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2024-0384](https://osv.dev/vulnerability/RUSTSEC-2024-0384) · manifest · SHA-256 7f4b719b4e4bb232235b9d7f05f5a0b3918208f119164caa2133d8b6ed869cee_

```
{"id": "RUSTSEC-2024-0384", "aliases": [], "modified": "2024-11-10T13:10:28Z", "summary": "`instant` is unmaintained", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные получены от OSV.dev в зафиксированное время.

**Рекомендация.** Запланируйте переход на поддерживаемую альтернативу или зафиксируйте решение оставить пакет.

**Повторная проверка.** Повторите сканирование зависимостей после изменения.

### QSI-2026-79284 — net2 0.2.37: информационный бюллетень RUSTSEC-2020-0016 (unmaintained)

- Серьёзность: **Информационная** · Классификация: Рекомендация по улучшению · Уверенность: Низкая
- Затронутый актив: `dependency:crates.io/net2@0.2.37`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.62.3 · 2026-12-29 15:59 UTC
- Балл приоритета: 11.8 / 100
- CVSS v3.1: неприменимо

OSV.dev отмечает RUSTSEC-2020-0016 для пакета crates.io net2 версии 0.2.37 как информационный (unmaintained): `net2` crate has been deprecated; use `socket2` instead. Уязвимости в нём нет; неподдерживаемый пакет не получит исправлений будущих уязвимостей.

**Возможные последствия.** Известной уязвимости нет. Исправления безопасности в будущем могут не выйти.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2020-0016
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2020-0016](https://osv.dev/vulnerability/RUSTSEC-2020-0016) · manifest · SHA-256 8d20aeba50ec44ec0a67e347f3a7e98d3a896267f6e29e6b392a2cbf0a630f13_

```
{"id": "RUSTSEC-2020-0016", "aliases": [], "modified": "2020-10-02T01:29:11Z", "summary": "`net2` crate has been deprecated; use `socket2` instead", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные получены от OSV.dev в зафиксированное время.

**Рекомендация.** Запланируйте переход на поддерживаемую альтернативу или зафиксируйте решение оставить пакет.

**Повторная проверка.** Повторите сканирование зависимостей после изменения.

### QSI-2026-79285 — paste 1.0.15: информационный бюллетень RUSTSEC-2024-0436 (unmaintained)

- Серьёзность: **Информационная** · Классификация: Рекомендация по улучшению · Уверенность: Низкая
- Затронутый актив: `dependency:crates.io/paste@1.0.15`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.62.3 · 2026-12-29 15:59 UTC
- Балл приоритета: 11.8 / 100
- CVSS v3.1: неприменимо

OSV.dev отмечает RUSTSEC-2024-0436 для пакета crates.io paste версии 1.0.15 как информационный (unmaintained): paste - no longer maintained. Уязвимости в нём нет; неподдерживаемый пакет не получит исправлений будущих уязвимостей.

**Возможные последствия.** Известной уязвимости нет. Исправления безопасности в будущем могут не выйти.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2024-0436
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2024-0436](https://osv.dev/vulnerability/RUSTSEC-2024-0436) · manifest · SHA-256 ea867adb8ba26c96c3779becf55b3de25d46f37f23ab55131e09c98a8b0b9975_

```
{"id": "RUSTSEC-2024-0436", "aliases": [], "modified": "2026-01-27T22:03:15.694766Z", "summary": "paste - no longer maintained", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные получены от OSV.dev в зафиксированное время.

**Рекомендация.** Запланируйте переход на поддерживаемую альтернативу или зафиксируйте решение оставить пакет.

**Повторная проверка.** Повторите сканирование зависимостей после изменения.

### QSI-2026-79288 — sized-chunks 0.6.5: информационный бюллетень RUSTSEC-2026-0251 (unmaintained)

- Серьёзность: **Информационная** · Классификация: Рекомендация по улучшению · Уверенность: Низкая
- Затронутый актив: `dependency:crates.io/sized-chunks@0.6.5`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.62.3 · 2026-12-29 15:59 UTC
- Балл приоритета: 11.8 / 100
- CVSS v3.1: неприменимо

OSV.dev отмечает RUSTSEC-2026-0251 для пакета crates.io sized-chunks версии 0.6.5 как информационный (unmaintained): sized-chunks is unmaintained. Уязвимости в нём нет; неподдерживаемый пакет не получит исправлений будущих уязвимостей.

**Возможные последствия.** Известной уязвимости нет. Исправления безопасности в будущем могут не выйти.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0251
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0251](https://osv.dev/vulnerability/RUSTSEC-2026-0251) · manifest · SHA-256 b1194118ff1622d83b3984da14414e9ccdfe6ae60a578d626deeaebd941f84a1_

```
{"id": "RUSTSEC-2026-0251", "aliases": [], "modified": "2026-08-10T19:45:04.444367447Z", "summary": "sized-chunks is unmaintained", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные получены от OSV.dev в зафиксированное время.

**Рекомендация.** Запланируйте переход на поддерживаемую альтернативу или зафиксируйте решение оставить пакет.

**Повторная проверка.** Повторите сканирование зависимостей после изменения.

### QSI-2026-79290 — unsafe-libyaml 0.2.11: информационный бюллетень RUSTSEC-2024-0449 (unmaintained)

- Серьёзность: **Информационная** · Классификация: Рекомендация по улучшению · Уверенность: Низкая
- Затронутый актив: `dependency:crates.io/unsafe-libyaml@0.2.11`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.62.3 · 2026-12-29 15:59 UTC
- Балл приоритета: 11.8 / 100
- CVSS v3.1: неприменимо

OSV.dev отмечает RUSTSEC-2024-0449 для пакета crates.io unsafe-libyaml версии 0.2.11 как информационный (unmaintained): unsafe-libyaml is unmaintained. Уязвимости в нём нет; неподдерживаемый пакет не получит исправлений будущих уязвимостей.

**Возможные последствия.** Известной уязвимости нет. Исправления безопасности в будущем могут не выйти.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2024-0449
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2024-0449](https://osv.dev/vulnerability/RUSTSEC-2024-0449) · manifest · SHA-256 26d102e813573cb2577fa623e28e26359b004df953372bdda3fd7cf447bb3d4b_

```
{"id": "RUSTSEC-2024-0449", "aliases": [], "modified": "2026-10-12T11:45:02.518189315Z", "summary": "unsafe-libyaml is unmaintained", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные получены от OSV.dev в зафиксированное время.

**Рекомендация.** Запланируйте переход на поддерживаемую альтернативу или зафиксируйте решение оставить пакет.

**Повторная проверка.** Повторите сканирование зависимостей после изменения.

### QSI-2026-79292 — instant 0.1.13: информационный бюллетень RUSTSEC-2024-0384 (unmaintained)

- Серьёзность: **Информационная** · Классификация: Рекомендация по улучшению · Уверенность: Низкая
- Затронутый актив: `dependency:crates.io/instant@0.1.13`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.62.3 · 2026-12-29 15:59 UTC
- Балл приоритета: 11.8 / 100
- CVSS v3.1: неприменимо

OSV.dev отмечает RUSTSEC-2024-0384 для пакета crates.io instant версии 0.1.13 как информационный (unmaintained): `instant` is unmaintained. Уязвимости в нём нет; неподдерживаемый пакет не получит исправлений будущих уязвимостей.

**Возможные последствия.** Известной уязвимости нет. Исправления безопасности в будущем могут не выйти.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2024-0384
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2024-0384](https://osv.dev/vulnerability/RUSTSEC-2024-0384) · manifest · SHA-256 7f4b719b4e4bb232235b9d7f05f5a0b3918208f119164caa2133d8b6ed869cee_

```
{"id": "RUSTSEC-2024-0384", "aliases": [], "modified": "2024-11-10T13:10:28Z", "summary": "`instant` is unmaintained", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные получены от OSV.dev в зафиксированное время.

**Рекомендация.** Запланируйте переход на поддерживаемую альтернативу или зафиксируйте решение оставить пакет.

**Повторная проверка.** Повторите сканирование зависимостей после изменения.

### QSI-2026-79293 — net2 0.2.39: информационный бюллетень RUSTSEC-2020-0016 (unmaintained)

- Серьёзность: **Информационная** · Классификация: Рекомендация по улучшению · Уверенность: Низкая
- Затронутый актив: `dependency:crates.io/net2@0.2.39`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.62.3 · 2026-12-29 15:59 UTC
- Балл приоритета: 11.8 / 100
- CVSS v3.1: неприменимо

OSV.dev отмечает RUSTSEC-2020-0016 для пакета crates.io net2 версии 0.2.39 как информационный (unmaintained): `net2` crate has been deprecated; use `socket2` instead. Уязвимости в нём нет; неподдерживаемый пакет не получит исправлений будущих уязвимостей.

**Возможные последствия.** Известной уязвимости нет. Исправления безопасности в будущем могут не выйти.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2020-0016
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2020-0016](https://osv.dev/vulnerability/RUSTSEC-2020-0016) · manifest · SHA-256 8d20aeba50ec44ec0a67e347f3a7e98d3a896267f6e29e6b392a2cbf0a630f13_

```
{"id": "RUSTSEC-2020-0016", "aliases": [], "modified": "2020-10-02T01:29:11Z", "summary": "`net2` crate has been deprecated; use `socket2` instead", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные получены от OSV.dev в зафиксированное время.

**Рекомендация.** Запланируйте переход на поддерживаемую альтернативу или зафиксируйте решение оставить пакет.

**Повторная проверка.** Повторите сканирование зависимостей после изменения.

### QSI-2026-79294 — instant 0.1.9: информационный бюллетень RUSTSEC-2024-0384 (unmaintained)

- Серьёзность: **Информационная** · Классификация: Рекомендация по улучшению · Уверенность: Низкая
- Затронутый актив: `dependency:crates.io/instant@0.1.9`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.62.3 · 2026-12-29 15:59 UTC
- Балл приоритета: 11.8 / 100
- CVSS v3.1: неприменимо

OSV.dev отмечает RUSTSEC-2024-0384 для пакета crates.io instant версии 0.1.9 как информационный (unmaintained): `instant` is unmaintained. Уязвимости в нём нет; неподдерживаемый пакет не получит исправлений будущих уязвимостей.

**Возможные последствия.** Известной уязвимости нет. Исправления безопасности в будущем могут не выйти.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2024-0384
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2024-0384](https://osv.dev/vulnerability/RUSTSEC-2024-0384) · manifest · SHA-256 7f4b719b4e4bb232235b9d7f05f5a0b3918208f119164caa2133d8b6ed869cee_

```
{"id": "RUSTSEC-2024-0384", "aliases": [], "modified": "2024-11-10T13:10:28Z", "summary": "`instant` is unmaintained", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные получены от OSV.dev в зафиксированное время.

**Рекомендация.** Запланируйте переход на поддерживаемую альтернативу или зафиксируйте решение оставить пакет.

**Повторная проверка.** Повторите сканирование зависимостей после изменения.

### Отклонено после проверки

_Эти находки аналитик отклонил как ложные срабатывания; в подсчётах отчёта они не учитываются._

| ID | Подробное описание находок | Проверка аналитика |
|---|---|---|
| QSI-2026-79268 | Платежи токенами Solana зачисляются без проверки mint (transaction-status/src/lib.rs) | The lines turn the validator's own TransactionStatusMeta into the UiTransactionStatusMeta that its RPC methods return. Each token balance they copy carries its mint with it, and nothing in this file credits a payment. The rule took the file for one that handles orders because a comment further down says that rows "may be listed in reverse order". |

## 8. Постквантовая оценка

| | Обмен ключами (x — сколько данные должны оставаться конфиденциальными; «собери сейчас, расшифруй потом») | Подписи (x — сколько подписи и ключи должны оставаться доверенными) |
|---|---|---|
| Срок жизни данных/ключей x | 10 | 10 |
| Время миграции y | 5 | 5 |
| Принятое число лет до CRQC z | 8 (early) | 8 |
| x + y − z | 7 → при этом сценарии миграция завершится слишком поздно | 7 → при этом сценарии миграция завершится слишком поздно |
#### Откуда взято z

Усреднённая оценка экспертов, что CRQC появится в пределах горизонта, из ежегодного опроса, который публикует автор этого неравенства. Это оценки вероятности, а не предсказание даты.

| В пределах | Вероятность | Формулировка отчёта |
|---|---|---|
| 5 лет | ~15% | усреднённая оценка |
| 10 лет | 28-49% | вполне возможно |
| 15 лет | 51-70% | вероятно |

**Почему выбран этот сценарий (early, z = 8):** Внутри 10-летнего горизонта, которому опрос даёт 28-49% («вполне возможно»), и согласуется с оценкой BSI в 15 лет, которая «может сократиться до 10 или меньше». Для данных с десятилетиями конфиденциальности, где ошибка дорога.
_Допущения планирования: x для обмена ключами, x для подписей, y — значения по умолчанию профиля риска «Криптобиржа, кастодиан или кошелёк», а не данные клиента; с фактическими сроками клиента вывод может измениться._

### Постквантовая зрелость: Уровень 0 из 4 — постквантовой криптографии нет

- Только классика — обмен ключами в канале (TLS, Noise, рукопожатия): TLS (classical groups) (1 файл(ов))

**Следующий шаг:** Проведите инвентаризацию: где классическая криптография с открытым ключом защищает долгоживущие данные и ключи, и выберите первую миграцию — обычно гибридный обмен ключами TLS и обёрнутые ключи.

_Уровни: 0 — нет; 1 — есть, но не подключено; 2 — используется вне критичных путей; 3 — гибрид в критичном пути; 4 — постквантовое по умолчанию в критичных путях (корень доверия, обёртка ключей, обмен ключами в канале). Оценка по коду и манифестам._

### Что делают квантово-уязвимые алгоритмы

| Роль | Алгоритмы (файлы) | ID | Первый шаг |
|---|---|---|---|
| **обмен ключами в канале (TLS, Noise, рукопожатия)** | TLS ECDHE (1) | QSI-2026-79266 | Переведите рукопожатие на гибридный обмен ключами (X25519MLKEM768 в TLS 1.3; гибридный KEM в протоколах на основе Noise) |
| **подпись транзакций и сообщений** | Ed25519 (23), ECDSA (4) | QSI-2026-79261, QSI-2026-79263 | Следите за постквантовыми планами каждой сети, не используйте открытые ключи повторно и держите подписание готовым к постквантовым схемам по мере их принятия сетями |
| **аутентификация и идентификация (сертификаты, токены, аттестация устройств)** | Ed25519 (3) | QSI-2026-79267 | Делайте учётные данные краткоживущими и планируйте сертификаты, токены и ключи ML-DSA по мере поддержки в экосистеме |
| **роль не определена** | Ed25519 (47), BN254 (alt_bn128) (2), ECDSA (1), ElGamal (1) | QSI-2026-79260, QSI-2026-79262, QSI-2026-79264, QSI-2026-79265 | Классифицируйте каждое использование, зафиксируйте сроки жизни данных и запланируйте миграцию на ML-DSA (FIPS 204) или SLH-DSA (FIPS 205), в гибридной/композитной форме, где это поддерживает экосистема; введите уровень абстракции для криптогибкости |

_Роль определяется по путям файлов, именам функций и коду вокруг совпадений; проверка её подтверждает. Сначала — ключи корня доверия и обёрнутые ключи: их трудно заменить или можно записать уже сегодня._
Анкета готовности для проекта не заполнялась.

### Квантовые алгоритмы, значимые для этой инвентаризации

| Квантовый алгоритм | Действие | Модель атаки | Алгоритмы из инвентаризации (строк) | Что это значит для аудита |
|---|---|---|---|---|
| Алгоритм Шора — факторизация | взламывает | Q1 | RSA (29) | Взламывает RSA при любой длине ключа: более длинный модуль лишь полиномиально повышает стоимость. Планируйте переход на ML-KEM (или гибрид) для установления ключей и ML-DSA / SLH-DSA для подписей; начинайте с ключей, защищающих данные, которые должны оставаться конфиденциальными годами («собери сейчас — расшифруй потом»), и с долгоживущих подписей. |
| Алгоритм Шора — дискретный логарифм в конечных полях | взламывает | Q1 | BN254 (alt_bn128) (4), ElGamal (1) | Взламывает Диффи–Хеллмана в конечных полях и DSA при любом размере. Переводите установление ключей на ML-KEM (на переходный период — гибрид с X25519 или ECDH), подписи — на ML-DSA или SLH-DSA. |
| Алгоритм Шора — дискретный логарифм на эллиптических кривых | взламывает | Q1 | BN254 (alt_bn128) (4), ECDSA (18), Ed25519 (76) | Ключи на эллиптических кривых, по оценкам, падут раньше ключей RSA сопоставимой классической стойкости. В блокчейнах первыми под угрозой монеты, чей открытый ключ уже опубликован (повторно используемые адреса, выходы pay-to-public-key и Taproot); планируйте переход на постквантовые подписи и до этого избегайте повторного использования ключей. |
| Алгоритм Гровера — поиск ключа и прообразов | ослабляет (более длинные ключи восстанавливают запас) | Q1 | BLAKE3 (3), Keccak-256 (1), Poseidon (9), SHA-1 (15), SHA-2 (24) | Не взлом. Ключи 256 бит (AES-256, ChaCha20) сохраняют хороший запас; AES-128 соответствует категории 1 NIST, но некоторые регуляторы требуют 256-битных ключей в квантово-устойчивых системах (см. запись AES-128). Для долгоживущих данных предпочитайте 256-битные ключи; 256-битные хеши для стойкости к прообразам менять не нужно. |
| Брассар–Хойер–Тапп — поиск коллизий | ослабляет (более длинные ключи восстанавливают запас) | Q1 | BLAKE3 (3), Keccak-256 (1), Poseidon (9), SHA-1 (15), SHA-2 (24) | 256-битные хеши (SHA-256, SHA3-256) остаются достаточными по стойкости к коллизиям; 160-битные хеши слабы уже классически (коллизии SHA-1 практичны). Где нужны категории NIST 4–5, используйте хеши на 384/512 бит. |

_Действие: взламывает — алгоритм нужно заменить; ослабляет — более длинные ключи или выходы восстанавливают запас; учтено в стандартных параметрах — при стандартных наборах действий не требуется; только при суперпозиционных запросах — к обычному применению неприменимо._

### Сколько стоила бы атака на эти ключи

**По опубликованным оценкам на взлом одного ключа нужно: для 256-битной кривой — меньше 500 000 физических кубитов и 18–23 минуты; для RSA-2048 — меньше 1 млн физических кубитов и меньше 7 дней. О машине такого размера публично не известно.**

| Ключи | В этом проекте | Логические кубиты и вентили | Сверхпроводниковый чип | Атомы или ионы |
|---|---|---|---|---|
| 256-битные кривые | Curve25519: Ed25519 (76 строк); secp256k1: ECDSA (5 строк); P-256: ECDSA (4 строки) | 835 кубитов, 2,0·10⁹ Тоффоли (Luo et al. 2026); 1 457 кубитов, 3,9·10⁷ Тоффоли (Häner et al. 2026) | < 500 000 кубитов, 18–23 минуты (Babbush et al. 2026) | 19 397 ионов, 41 день (Häner et al. 2026); 26 000 атомов, 10 дней (Cain et al. 2026) |
| RSA-2048 | RSA (22 строки) | 1 200 кубитов, 2,4·10¹⁰ Тоффоли (Chailloux et al. 2026); 2 925 кубитов, 8,4·10⁸ Тоффоли (Sharma, Lau 2026) | < 1 млн кубитов, < 7 дней (Gidney 2025); 20 млн кубитов, 8 часов (Gidney, Ekerå 2021) | 102 000 атомов, 97 дней (Cain et al. 2026) |
| 384-битные кривые | P-384: ECDSA (9 строк) | 1 219 кубитов, 6,7·10⁹ Тоффоли (Luo et al. 2026); 3 901 кубит, 7,5·10⁹ T (Häner et al. 2020) | 227 млн кубитов, 24 часа (Gheorghiu, Mosca 2019) | оценки нет |
| RSA-4096 | RSA (7 строк) | 2 692 кубита, 4,0·10¹⁰ Тоффоли (Gidney 2025); 12 386 кубитов, 2,1·10¹⁰ Тоффоли (Gidney, Ekerå 2021) | 55 млн кубитов, 23 часа (Gidney, Ekerå 2021) | оценки нет |

Размер или кривая в коде не названы: ElGamal (1 строка). Какая строка подходит, решает ключ.

- Кривые уступают раньше RSA: им хватает меньшей машины, и счёт идёт на минуты, а не на дни.
- Более длинный ключ почти не помогает: RSA на 4096 бит вместо 2048 стоит в 1,9 раза больше логических кубитов и в 6,2 раза больше вентилей (Gidney 2025); кривая на 384 бита вместо 256 — в 1,5 раза больше логических кубитов и в 3,4 раза больше вентилей (Luo et al. 2026). Помогает только другой алгоритм.
- Машина вскрывает ключи по одному: 256-битная кривая занимает 18–23 минуты, а если первую половину вычислить заранее, 9–12 (Babbush et al. 2026), то есть примерно от 60 до 160 ключей в сутки; RSA-2048 — меньше 7 дней (Gidney 2025). Первыми того стоят ключи, которые открывают больше всего: корневые, ключи подписи, казначейские, ключи валидаторов, а также ключи шифрования, которые хранят годами: один прогон открывает всё, что когда-либо зашифровано на такой ключ. Записанный сеанс с собственным ключом требует отдельного прогона. В этом проекте таблица ролей выше начинается так: обмен ключами в канале (TLS, Noise, рукопожатия).
- Платёж уязвим, пока ждёт своего блока: заранее подготовленные машины (не больше 13, связанных квантовой сетью, или 37, связанных обычной) узнали бы закрытый ключ примерно через 21 секунду после появления открытого (Khattar et al. 2026). Адрес, который скрывает открытый ключ, защищает монеты в покое, но не платёж в пути.
- Оценки продолжают снижаться. RSA-2048: 1 млрд кубитов в 2012 году, 20 млн кубитов в 2021-м, < 1 млн кубитов в 2025-м при схожих допущениях. 256-битная кривая: 317 млн кубитов на час работы в 2022 году, < 500 000 кубитов примерно на 20 минут в 2026-м. Другим конструкциям нужно ещё меньше: 22 593 cat-кубита для RSA-2048 (3,1 дня), 19 397 ионов для secp256k1 (41 день).
- Симметричные ключи и хеши — не то, с чего начинать: на ключ AES-128 нужно около 2¹¹⁷ вентилей на 8·10²⁰ машинах, которые работают рядом примерно год (Jaques et al. 2020).

_Логические кубиты — с исправлением ошибок: на чипе каждый занимает несколько сотен физических, на атомах и ионах — десятки. У чипа связи между соседями, ошибка 10⁻³ и цикл 1 мкс. Вентили — это вентили Тоффоли, а с пометкой T — вентили T. Числа 2019 и 2021 годов опираются на старые схемы: по ним сравнивают размеры, это не сегодняшняя цена. Те же работы давали 256-битной кривой 67,7 млн кубитов, а RSA-2048 — 20 млн кубитов; новейшие дают < 500 000 кубитов и < 1 млн кубитов. Число для 256-битных кривых на чипе получено для secp256k1; для других авторы ждут того же порядка, в том числе для кривых Pasta и, в более поздней работе, для Curve25519. Большинство работ 2025 и 2026 годов — препринты без рецензирования. QSI не называет год появления такой машины: год — это допущение Z на шкале сроков._


### CNSA 2.0 АНБ и эта инвентаризация

**Пока не CNSA 2.0. Строки инвентаризации: вне набора — 148; CNSA 1.0, подлежат замене — 16.**

| Алгоритм (набор параметров) | Строк | Что требует CNSA 2.0 |
|---|---|---|
| **Входит в CNSA 2.0** | | |
| SHA-2 (SHA-384) | 16 | входит в набор |
| **Только CNSA 1.0: подлежит замене** | | |
| ECDSA (P-384) | 9 | ML-DSA-87 (для подписи ПО и прошивок — LMS или XMSS) |
| RSA (RSA-4096) | 7 | ML-DSA-87 там, где это подпись (для ПО и прошивок — LMS или XMSS), ML-KEM-1024 там, где это шифрование |
| **Не входит в CNSA 2.0** | | |
| Ed25519 | 76 | ML-DSA-87 (для подписи ПО и прошивок — LMS или XMSS) |
| RSA (RSA-2048) | 22 | ML-DSA-87 там, где это подпись (для ПО и прошивок — LMS или XMSS), ML-KEM-1024 там, где это шифрование |
| SHA-1 | 15 | SHA-384 или SHA-512 |
| Poseidon | 9 | SHA-384 или SHA-512 |
| SHA-2 (SHA-256) | 8 | SHA-384 или SHA-512 |
| ECDSA (secp256k1) | 5 | ML-DSA-87 (для подписи ПО и прошивок — LMS или XMSS) |
| BN254 (alt_bn128) | 4 | ML-DSA-87 (для подписи ПО и прошивок — LMS или XMSS) |
| ECDSA (P-256) | 4 | ML-DSA-87 (для подписи ПО и прошивок — LMS или XMSS) |
| BLAKE3 | 3 | SHA-384 или SHA-512 |
| ElGamal | 1 | ML-KEM-1024 |
| Keccak-256 | 1 | SHA-384 или SHA-512 |

_Не оценивались: строк видов, для которых в наборе нет алгоритма (режимы, хеширование паролей, протоколы, форматы, системы доказательств), — 0; строк библиотек — 36: CNSA 2.0 оценивает алгоритмы, а не пакеты; строк, не сопоставленных с реестром, — 0._

**Названо в рекомендации АНБ от 2 декабря 2026.** Рекомендация просит отметить в инвентаризации, в частности, DSA, эллиптические кривые, кроме P-384 и P-521, для ECDH и ECDSA, EdDSA, устаревшие группы Диффи — Хеллмана и криптографию на спариваниях. Строк инвентаризации этих видов: 89.

| Алгоритм (набор параметров) | Строк |
|---|---|
| ECDSA (secp256k1) — ECDH или ECDSA на кривой, кроме P-384 и P-521 | 5 |
| ECDSA (P-256) — ECDH или ECDSA на кривой, кроме P-384 и P-521 | 4 |
| Ed25519 — EdDSA | 76 |
| BN254 (alt_bn128) — Криптография на спариваниях | 4 |

_Ни один алгоритм АНБ сломанным не называет. Специалисты читают перечень как предупреждение о 256-битных эллиптических кривых (P-256, Curve25519/Ed25519); временной мерой рекомендация оставляет RSA от 3072 бит и P-384 и разрешает гибриды по RFC 10024. Другие схемы на тех же кривых (Schnorr BIP-340, FROST, sr25519) не названы и здесь не считаются, хотя опираются на тот же дискретный логарифм._

**Сроки АНБ**

| Когда | Что | Источники |
|---|---|---|
| 2025 | Подпись ПО и прошивок; браузеры, серверы и облачные сервисы: поддерживать CNSA 2.0 и предпочитать его (рекомендация 2022 г.). | CNSA2 |
| 2026 | Сетевое оборудование (VPN, маршрутизаторы): поддерживать CNSA 2.0 и предпочитать его (рекомендация 2022 г.). | CNSA2 |
| 13 окт. 2026 | FAQ CNSA 2.0, версия 2.2: повторяет сроки CNSS Policy 15; хеш-подписи сужены до одноуровневых LMS и XMSS; SLH-DSA, HashML-DSA и SHA-3 общего назначения не допускаются; FN-DSA добавлять не будут. | CNSA2-FAQ |
| 2 дек. 2026 | Рекомендация «Immediate Actions to Push Toward Post-Quantum»: ускорить переход сейчас; отметить DSA, кривые кроме P-384/P-521, EdDSA, устаревшие группы DH и спаривания; гибрид по RFC 10024, где нужен; корни — RSA от 3072 бит или P-384; CNSA 1.0 как временная мера. | NSA-CSA-PQC-2026 |
| 1 янв. 2027 | Новые закупки для систем национальной безопасности — только с CNSA 2.0, если не оговорено иное; ни одного нового продукта с зашитым корнем доверия на квантово-уязвимом примитиве; NIAP принимает на оценку только продукты, соответствующие хотя бы CNSA 1.0. | CNSSP15, CNSA2-FAQ, NIAP-PL33 |
| 2027 | Операционные системы: поддерживать CNSA 2.0 и предпочитать его (рекомендация 2022 г.). | CNSA2 |
| конец 2027 | NIAP, по ожиданию АНБ, начнёт архивировать сертификаты частично квантово-стойких и квантово-уязвимых продуктов; продукты с архивными сертификатами для систем нацбезопасности больше не годятся. | CNSA2-FAQ |
| 1 янв. 2028 | NIAP принимает на оценку только продукты, у которых CNSA 2.0 во всех криптографических функциях. | NIAP-PL33 |
| 2030 | Подпись ПО и прошивок, сетевое оборудование: только CNSA 2.0; специализированное оборудование: поддерживать и предпочитать (рекомендация 2022 г.). | CNSA2 |
| 31 дек. 2030 | Оборудование и сервисы систем нацбезопасности, не поддерживающие CNSA 2.0, выводятся из эксплуатации, если нет исключения; шифрование, по ожиданию АНБ, становится квантово-стойким по умолчанию. Указ 14412: постквантовое установление ключей в федеральных гражданских системах из перечня. | CNSSP15, CNSA2-FAQ |
| 31 дек. 2031 | CNSA 2.0 обязателен, если не оговорено иное: полная квантовая стойкость систем нацбезопасности. Указ 14412: полная квантовая стойкость, включая подписи, в федеральных гражданских системах из перечня. | CNSSP15, CNSA2-FAQ |
| 2033 | Рекомендация 2022 г.: браузеры, серверы, облачные сервисы, ОС и специализированное оборудование — только CNSA 2.0; собственные приложения и унаследованное оборудование обновлены или заменены. CNSS Policy 15 теперь требует полного перехода к 31.12.2031. | CNSA2, CNSA2-FAQ |
| 2035 | Все системы национальной безопасности устойчивы к квантовым атакам (NSM-10); АНБ рассчитывает успеть заметно раньше. | CNSA2, CNSA2-FAQ |

_CNSA 2.0 обязателен для систем национальной безопасности США и, через NIAP, для продуктов, которые для них оцениваются; для остальных это самый строгий публичный профиль. Перечень закрыт: алгоритм, которого в наборе нет, в него не входит. Это взгляд на инвентаризацию, а не заключение о соответствии: отвечает ли конфигурация TLS или SSH профилям АНБ (только TLS 1.3, единственная группа ML-KEM-1024, ML-DSA-87, без early data; для SSH — mlkem1024-sha384 и ssh-mldsa-87) и прошли ли реализации валидацию, проверяется отдельно. FAQ АНБ добавляет: криптовалюты, как правило, не относятся к системам национальной безопасности — их сообщества сами оценивают риски и решают, следовать ли публичным рекомендациям АНБ._


## 9. Ограничения и допущения

- Отчёт содержит результаты автоматизированного и документального анализа в указанных границах. Он не является юридическим заключением, сертификацией или подтверждением соответствия какому-либо стандарту.
- z — плановое допущение профиля риска, а не прогноз. Публично известного криптографически значимого квантового компьютера сегодня не существует.
- osv_advisories: 4 package(s) are built from git repositories (forks or unreleased code), so registry advisories were not looked up for them: blstrs, crossbeam-epoch, librocksdb-sys, rocksdb
- bn254: the map of what rests on the BN254 curve is not part of a public report, whether or not the project uses the curve; it is made for the project itself and given to it on request

## 10. План устранения проблем / Приоритеты на 30, 60 и 90 дней

### 30 дн.

| Приоритет | ID | Действие | Тип | Условие закрытия |
|---|---|---|---|---|
| P2 | QSI-2026-79273 | Обновите block-buffer до исправленной версии (пока не выпущена; меры смягчения — в бюллетене). | устранение первопричины | Сканирование зависимостей больше не сообщает GHSA-qwgh-2vcv-g2f7. |
| P2 | QSI-2026-79278 | Обновите idna до исправленной версии (1.0.0). | устранение первопричины | Сканирование зависимостей больше не сообщает GHSA-h97m-ww89-6jmq (CVE-2024-12224, RUSTSEC-2024-0421). |
| P2 | QSI-2026-79286 | Обновите rand до исправленной версии (0.10.1, 0.8.6, 0.9.3). | устранение первопричины | Сканирование зависимостей больше не сообщает GHSA-cq8v-f236-94qc (RUSTSEC-2026-0097). |
### 60 дн.

| Приоритет | ID | Действие | Тип | Условие закрытия |
|---|---|---|---|---|
| P2 | QSI-2026-79266 | Соберите rustls с провайдером aws-lc-rs (rustls::crypto::aws_lc_rs) и функцией prefer-post-quantum, которая ставит X25519MLKEM768 первым. | устранение первопричины | PQ-клиент согласует X25519MLKEM768. |
| P3 | QSI-2026-79275 | Разберите RUSTSEC-2026-0620; при необходимости обновите curve25519-dalek до исправленной версии (5.1.0). | устранение первопричины | Сканирование больше не сообщает RUSTSEC-2026-0620 или результат разбора записан. |
| P3 | QSI-2026-79276 | Разберите RUSTSEC-2026-0221; при необходимости обновите event-listener до исправленной версии (5.4.2). | устранение первопричины | Сканирование больше не сообщает RUSTSEC-2026-0221 или результат разбора записан. |
| P3 | QSI-2026-79279 | Разберите RUSTSEC-2023-0126; при необходимости обновите im до исправленной версии (пока не выпущена; меры смягчения — в бюллетене). | устранение первопричины | Сканирование больше не сообщает RUSTSEC-2023-0126 или результат разбора записан. |
| P3 | QSI-2026-79282 | Разберите RUSTSEC-2026-0253; при необходимости обновите lru до исправленной версии (0.18.2). | устранение первопричины | Сканирование больше не сообщает RUSTSEC-2026-0253 или результат разбора записан. |
| P3 | QSI-2026-79287 | Разберите RUSTSEC-2026-0486; при необходимости обновите rustix до исправленной версии (1.1.6). | устранение первопричины | Сканирование больше не сообщает RUSTSEC-2026-0486 или результат разбора записан. |
| P3 | QSI-2026-79289 | Разберите RUSTSEC-2026-0255; при необходимости обновите sized-chunks до исправленной версии (пока не выпущена; меры смягчения — в бюллетене). | устранение первопричины | Сканирование больше не сообщает RUSTSEC-2026-0255 или результат разбора записан. |
| P3 | QSI-2026-79291 | Разберите RUSTSEC-2026-0592; при необходимости обновите url до исправленной версии (2.5.9). | устранение первопричины | Сканирование больше не сообщает RUSTSEC-2026-0592 или результат разбора записан. |
| P3 | QSI-2026-79283 | Разберите RUSTSEC-2026-0186; при необходимости обновите memmap2 до исправленной версии (0.9.11). | устранение первопричины | Сканирование больше не сообщает RUSTSEC-2026-0186 или результат разбора записан. |
### 90 дн.

| Приоритет | ID | Действие | Тип | Условие закрытия |
|---|---|---|---|---|
| P3 | QSI-2026-79261 | Внесите Ed25519 (исходный код) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-79263 | Внесите ECDSA (исходный код) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-79260 | Внесите Ed25519 (исходный код) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-79262 | Внесите ElGamal (исходный код) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-79264 | Внесите BN254 (alt_bn128) (исходный код) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-79265 | Внесите ECDSA (исходный код) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-79267 | Внесите Ed25519 (исходный код) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P4 | QSI-2026-79261 | Запланируйте переход с Ed25519 на ML-DSA (FIPS 204) или SLH-DSA (FIPS 205), в гибридной/композитной форме, где это поддерживает экосистема; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь Ed25519 только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-79263 | Запланируйте переход с ECDSA на ML-DSA (FIPS 204) или SLH-DSA (FIPS 205), в гибридной/композитной форме, где это поддерживает экосистема; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь ECDSA только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-79260 | Запланируйте переход с Ed25519 на ML-DSA (FIPS 204) или SLH-DSA (FIPS 205), в гибридной/композитной форме, где это поддерживает экосистема; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь Ed25519 только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-79262 | Запланируйте переход с ElGamal на гибридное установление ключей с ML-KEM (FIPS 203), например X25519MLKEM768 в TLS 1.3 или mlkem768x25519-sha256 в SSH; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь ElGamal только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-79264 | Запланируйте переход с BN254 (alt_bn128) на постквантовую схему подписи, которую примет сеть или протокол; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь BN254 (alt_bn128) только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-79265 | Запланируйте переход с ECDSA на ML-DSA (FIPS 204) или SLH-DSA (FIPS 205), в гибридной/композитной форме, где это поддерживает экосистема; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь ECDSA только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-79267 | Запланируйте переход с Ed25519 на ML-DSA (FIPS 204) или SLH-DSA (FIPS 205), в гибридной/композитной форме, где это поддерживает экосистема; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь Ed25519 только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-79269 | В контрактах принимайте подпись одним значением bytes и оставляйте проверку счёту или зарегистрированному проверяющему контракту (ERC-1271, ERC-7913). В базах и интерфейсах храните рядом с каждой подписью и каждым ключом название алгоритма, а предел длины задайте под самую большую схему, которую готовы принять. В коде берите длину по идентификатору алгоритма. Того же просят цели Circle от декабря 2026 года: проверка, которая принимает любой одобренный алгоритм, ключи и подписи с указанием схемы. | устранение первопричины | Повторно просканируйте код и проверьте места вызова из доказательства. |
| P4 | QSI-2026-79274 | Замените chrono поддерживаемой альтернативой или зафиксируйте, почему он остаётся. | устранение первопричины | chrono заменён или решение зафиксировано. |
| P4 | QSI-2026-79277 | Замените humantime поддерживаемой альтернативой или зафиксируйте, почему он остаётся. | устранение первопричины | humantime заменён или решение зафиксировано. |
| P4 | QSI-2026-79295 | Обновите зависимости разработки и сборки из доказательства. | устранение первопричины | Сканирование не сообщает бюллетеней для пакетов инструментов, либо оставшиеся зафиксированы. |
| P4 | QSI-2026-79271 | Замените bincode поддерживаемой альтернативой или зафиксируйте, почему он остаётся. | устранение первопричины | bincode заменён или решение зафиксировано. |
| P4 | QSI-2026-79272 | Замените bitmaps поддерживаемой альтернативой или зафиксируйте, почему он остаётся. | устранение первопричины | bitmaps заменён или решение зафиксировано. |
| P4 | QSI-2026-79280 | Замените im поддерживаемой альтернативой или зафиксируйте, почему он остаётся. | устранение первопричины | im заменён или решение зафиксировано. |
| P4 | QSI-2026-79281 | Замените instant поддерживаемой альтернативой или зафиксируйте, почему он остаётся. | устранение первопричины | instant заменён или решение зафиксировано. |
| P4 | QSI-2026-79284 | Замените net2 поддерживаемой альтернативой или зафиксируйте, почему он остаётся. | устранение первопричины | net2 заменён или решение зафиксировано. |
| P4 | QSI-2026-79285 | Замените paste поддерживаемой альтернативой или зафиксируйте, почему он остаётся. | устранение первопричины | paste заменён или решение зафиксировано. |
| P4 | QSI-2026-79288 | Замените sized-chunks поддерживаемой альтернативой или зафиксируйте, почему он остаётся. | устранение первопричины | sized-chunks заменён или решение зафиксировано. |
| P4 | QSI-2026-79290 | Замените unsafe-libyaml поддерживаемой альтернативой или зафиксируйте, почему он остаётся. | устранение первопричины | unsafe-libyaml заменён или решение зафиксировано. |
| P4 | QSI-2026-79292 | Замените instant поддерживаемой альтернативой или зафиксируйте, почему он остаётся. | устранение первопричины | instant заменён или решение зафиксировано. |
| P4 | QSI-2026-79293 | Замените net2 поддерживаемой альтернативой или зафиксируйте, почему он остаётся. | устранение первопричины | net2 заменён или решение зафиксировано. |
| P4 | QSI-2026-79294 | Замените instant поддерживаемой альтернативой или зафиксируйте, почему он остаётся. | устранение первопричины | instant заменён или решение зафиксировано. |

## 11. Использованные инструменты

- blockchain 1.0.1
- bn254 1.0.2
- certificates 1.5.0
- chain_map 1.2.5
- compiled_code 1.0.0
- configs 1.3.0
- crediting 1.5.2
- dependencies 1.10.0
- ebics 1.1.0
- hndl 1.1.1
- inventory_document 1.3.0
- jvm_crypto 1.1.0
- key_storage 1.0.0
- mpc 1.0.0
- pq_diversity 1.1.0
- reserve_keys 1.0.0
- size_limits 1.1.0
- solidity 1.12.3
- source_code 1.27.0
- tls_code 1.2.0
- tls_live 1.1.0
- token_control 1.1.0
- ton_contracts 1.0.1
- validator_keys 1.8.1
- wallet_login 1.0.0
- withdrawal_contracts 1.1.0
- zk_params 1.0.0
- qsi-engine 1.62.3
- OSV.dev API v1

## 12. Источники и нормативные документы

1. A. Becker et al. — Commercial National Security Algorithm (CNSA) Suite 2.0 Profile for SSH (draft-becker-cnsa2-ssh-profile-08) — IETF Internet-Draft by NSA's Center for Cybersecurity Standards. <https://datatracker.ietf.org/doc/draft-becker-cnsa2-ssh-profile/> (Informational draft, revision 08 of 2026-12-03; read 2026-12-04. Key exchange mlkem1024-sha384 (exchange hash SHA-384 or SHA-512), host and user keys ssh-mldsa-87, AEAD_AES_256_GCM or aes256-gcm@openssh.com, and no other algorithm negotiated; no trust on first use; no host-based, keyboard-interactive or 'none' authentication.)
2. A. Becker, M. Jenkins — Commercial National Security Algorithm (CNSA) Suite 2.0 Profile for TLS 1.3 (draft-becker-cnsa2-tls-profile-06) — IETF Internet-Draft by NSA's Center for Cybersecurity Standards. <https://datatracker.ietf.org/doc/draft-becker-cnsa2-tls-profile/> (Informational draft, revision 06 of 2026-10-30, not an IETF standard; read 2026-12-04. TLS 1.3 or DTLS 1.3 only; TLS_AES_256_GCM_SHA384 first; ML-KEM-1024 (0x0202) the only key exchange a CNSA-compliant server accepts; ML-DSA-87 (0x0906) the only signature, HashML-DSA not permitted; HKDF with SHA-384; no early data; external PSKs only alongside certificates. A connection at TLS 1.2 or lower cannot be CNSA 2.0 compliant.)
3. A. Chailloux et al. — Shor Cuts: Factoring RSA-2048 with Fewer Logical Qubits and Fewer Shots (arXiv:2612.28634) — arXiv. <https://arxiv.org/abs/2612.28634> (preprint (2026-12-17): RSA-2048 with 1,200 logical qubits and 24 billion Toffoli gates, or 1,388 and 5.5 billion)
4. A. Chailloux, M. Naya-Plasencia, A. Schrottenloher — An Efficient Quantum Collision Search Algorithm and Implications on Symmetric Cryptography (ASIACRYPT 2017; IACR ePrint 2017/847) — IACR ePrint. <https://eprint.iacr.org/2017/847> (peer-reviewed article: Õ(2^{2n/5}) time, O(n) qubits, Õ(2^{n/5}) classical memory)
5. A. G. Fowler, M. Mariantoni, J. M. Martinis, A. N. Cleland — Surface codes: Towards practical large-scale quantum computation (Phys. Rev. A 86, 032324, 2012; arXiv:1208.0928) — American Physical Society / arXiv. <https://arxiv.org/abs/1208.0928> (peer-reviewed article: the surface-code architecture the published CRQC resource estimates assume; the logical error rate falls exponentially in the code distance d while the physical qubits per logical qubit grow as about 2d², which is where the factor of hundreds between logical and physical qubit counts comes from)
6. A. Pappalardo et al. — Shor's algorithm compiled on cat qubits: 22 593 qubits for RSA-2048 in 3.14 days (arXiv:2610.37839) — arXiv. <https://arxiv.org/abs/2610.37839> (preprint (2026-10-27, v2 2026-11-19): RSA-2048 with 22,593 cat qubits in 3.14 days, a 256-bit curve with 29,588 in about an hour, if bit flips are negligible)
7. C. Chevignard, P.-A. Fouque, A. Schrottenloher — Reducing the Number of Qubits in Quantum Discrete Logarithms on Elliptic Curves (IACR ePrint 2026/280) — IACR ePrint. <https://eprint.iacr.org/2026/280> (revision of a EUROCRYPT 2026 paper: 3.12n + o(n) qubits; for n = 256, 1193 qubits and 22 runs of 2^38.98 Toffoli gates)
8. C. Gidney — How to factor 2048 bit RSA integers with less than a million noisy qubits (arXiv:2505.15917) — arXiv. <https://arxiv.org/abs/2505.15917> (preprint (2025-05-21): < 1 million noisy qubits, < 1 week, 0.1% gate error, 1 µs surface-code cycle)
9. C. Gidney, M. Ekerå — How to factor 2048 bit RSA integers in 8 hours using 20 million noisy qubits (Quantum 5, 433) — Quantum. <https://doi.org/10.22331/q-2021-04-15-433> (peer-reviewed article (2021): 10^-3 gate error, 1 µs cycle, 10 µs reaction time)
10. C. Zalka — Grover's quantum searching algorithm is optimal (Phys. Rev. A 60, 2746, 1999; arXiv:quant-ph/9711070) — APS. <https://doi.org/10.1103/PhysRevA.60.2746> (peer-reviewed article: optimal for any success probability; parallel search gains no more than splitting the space)
11. CNSS Policy 15: Use of Public Standards for Secure Information Sharing (March 2025) — Committee on National Security Systems. <https://www.cnss.gov/CNSS/issuances/Policies.cfm> (national policy that makes CNSA binding on National Security Systems, released 2025-03-04 (date from nsa.gov's Post-Quantum Cybersecurity Resources page). As NSA's FAQ v2.2 and its advisory of 2026-12-02 restate it: CNSA 2.0 in new NSS acquisitions from 2027-01-01 unless otherwise noted, equipment that cannot support CNSA 2.0 phased out by 2030-12-31, CNSA 2.0 mandated by 2031-12-31; earlier waivers revoked. The policy text itself was not read by QSI.)
12. Circle — Post-Quantum Readiness Targets: 31 March 2027 for its most sensitive keys; verification that accepts any approved algorithm instead of a single hard-coded one, keys and signatures tagged with the scheme they use, a controlled way to add verifiers — Circle. <https://www.circle.com/blog/circles-post-quantum-readiness-targets> (published 2026-12-14; asks the ecosystem to aim for the same date)
13. Common Vulnerability Scoring System v3.1: Specification Document — FIRST. <https://www.first.org/cvss/v3.1/specification-document> (final)
14. D. J. Bernstein — Cost analysis of hash collisions: Will quantum computers make SHARCS obsolete? (2009) — cr.yp.to. <https://cr.yp.to/hash/collisioncost-20090823.pdf> (paper dated 2009-08-23)
15. D. Litinski — How to compute a 256-bit elliptic curve private key with only 50 million Toffoli gates (arXiv:2306.08585) — arXiv. <https://arxiv.org/abs/2306.08585> (preprint (2023-06-14): 6000 modules × 1152 physical qubits, one key per 10 minutes under its architecture assumptions)
16. ERC-1271 — Standard Signature Validation Method for Contracts — Ethereum Improvement Proposals. <https://eips.ethereum.org/EIPS/eip-1271> (Final)
17. ERC-7913 — Signature Verifiers (keys of any length without an address, verifier || key) — Ethereum Improvement Proposals. <https://eips.ethereum.org/EIPS/eip-7913> (Final)
18. F. Valsorda — What to Make of the NSA Advisory — words.filippo.io. <https://words.filippo.io/nsa-advisory/> (expert reading of 2026-12-02 (re-affirmed 2026-12-04) that quotes the advisory: 256-bit elliptic curves (P-256, Curve25519/X25519/Ed25519) are likely broken or much weaker than thought; RSA and P-384 an interim; ML-KEM and ML-DSA fine. An interpretation: NSA has not named the affected algorithms)
19. FIPS 203 — Module-Lattice-Based Key-Encapsulation Mechanism Standard (ML-KEM) — NIST. <https://csrc.nist.gov/pubs/fips/203/final> (final (August 2024))
20. FIPS 204 — Module-Lattice-Based Digital Signature Standard (ML-DSA) — NIST. <https://csrc.nist.gov/pubs/fips/204/final> (final (August 2024))
21. FIPS 205 — Stateless Hash-Based Digital Signature Standard (SLH-DSA) — NIST. <https://csrc.nist.gov/pubs/fips/205/final> (final (August 2024))
22. G. Brassard, P. Høyer, A. Tapp — Quantum Algorithm for the Collision Problem (LATIN '98; arXiv:quant-ph/9705002) — Springer / arXiv. <https://arxiv.org/abs/quant-ph/9705002> (peer-reviewed article: collisions of r-to-one functions in O((N/r)^{1/3}) expected evaluations)
23. H. Luo et al. — Quantum Algorithm for Elliptic Curve Discrete Logarithms with Space-Efficient Point Addition (arXiv:2607.13816) — arXiv. <https://arxiv.org/abs/2607.13816> (preprint (2026-07-15, v3 2026-09-05): 3n + 6 log2 n + O(1) logical qubits; 835 qubits and 2^30.88 Toffoli gates for a 256-bit curve, gate counts for fields of 64 to 512 bits)
24. IANA — Transport Layer Security (TLS) Parameters (Supported Groups, SignatureScheme, Cipher Suites) — IANA. <https://www.iana.org/assignments/tls-parameters/> (living registry (checked 2026-10-13); 'Recommended' column Y/N/D)
25. J. Proos, C. Zalka — Shor's discrete logarithm quantum algorithm for elliptic curves (Quantum Inf. Comput. 3(4), 2003; arXiv:quant-ph/0301141) — Quantum Information & Computation. <https://doi.org/10.26421/QIC3.4-3> (peer-reviewed article)
26. L. K. Grover — A fast quantum mechanical algorithm for database search (STOC 1996) — ACM. <https://doi.org/10.1145/237814.237866> (peer-reviewed article)
27. M. Amy et al. — Estimating the cost of generic quantum pre-image attacks on SHA-2 and SHA-3 (SAC 2016; arXiv:1603.09383) — Springer / arXiv. <https://arxiv.org/abs/1603.09383> (peer-reviewed article: SHA-256 about 2^153.8 surface-code cycles on 2^12.6 logical qubits; SHA3-256 about 2^146.5 cycles on 2^20)
28. M. Cain et al. — Shor's algorithm is possible with as few as 10,000 reconfigurable atomic qubits (arXiv:2603.28627) — arXiv. <https://arxiv.org/abs/2603.28627> (preprint (2026-03-30): a 256-bit curve in about 10 days with 26,000 neutral-atom qubits, RSA-2048 in about 97 days with 102,000; preliminary by the authors' own words)
29. M. Ekerå, J. Gärtner — A high-level comparison of state-of-the-art quantum algorithms for breaking asymmetric cryptography (arXiv:2405.14381) — arXiv. <https://arxiv.org/abs/2405.14381> (preprint (2024-05-23): Regev-style algorithms show no overall advantage yet for cryptographic RSA and finite-field sizes)
30. M. Jenkins, A. Becker — CNSA Suite 2.0 Profile for Certificates and Certificate Revocation Lists (draft-jenkins-cnsa2-pkix-profile-08) — IETF Internet-Draft by NSA's Center for Cybersecurity Standards. <https://datatracker.ietf.org/doc/draft-jenkins-cnsa2-pkix-profile/> (Informational draft, revision 08 of 2026-12-02; read 2026-12-04. NSA selected ML-DSA-87 and ML-KEM-1024 from NIST's post-quantum standards; with SHA-384 (preferred) or SHA-512, AES-256 and LMS/XMSS they make up CNSA 2.0. Certificates are signed with ML-DSA-87; HashML-DSA is not permitted.)
31. M. Mosca — Cybersecurity in an Era with Quantum Computers: Will We Be Ready? (IEEE Security & Privacy, 2018) — IEEE. <https://doi.org/10.1109/MSP.2018.3761723> (peer-reviewed article; source of the x + y > z migration inequality)
32. M. Roetteler, M. Naehrig, K. Svore, K. Lauter — Quantum resource estimates for computing elliptic curve discrete logarithms (ASIACRYPT 2017) — IACR / arXiv. <https://arxiv.org/abs/1706.06752> (peer-reviewed article: at most 9n + 2⌈log2 n⌉ + 10 qubits and 448 n^3 log2 n + 4090 n^3 Toffoli gates)
33. M. Sharma, H. C. Lau — Shared Lookups and Lazy Residues: Fewer Toffoli Gates for Factoring RSA-2048 (arXiv:2611.08907) — arXiv. <https://arxiv.org/abs/2611.08907> (preprint (2026-11-06, v2 2026-11-27): RSA-2048 with 2.99 billion Toffoli gates on 1,450 logical qubits, 0.83 billion on 2,998; under a million physical qubits for 2.66 days)
34. M. Webber, V. Elfving, S. Weidt, W. K. Hensinger — The Impact of Hardware Specifications on Reaching Quantum Advantage in the Fault Tolerant Regime (AVS Quantum Science, 2022; arXiv:2108.12371) — AVS / arXiv. <https://doi.org/10.1116/5.0073075> (peer-reviewed article: a 256-bit curve key in one hour with 317 million physical qubits, in one day with 13 million; 10^-3 error, 1 µs cycle, 10 µs reaction)
35. NIAP Policy Letter #33 — CNSA transition for Common Criteria evaluations — National Information Assurance Partnership (NIAP). <https://www.niap-ccevs.org/Policy/policy-ltr-33.pdf> (as summarised by atsec on 2026-09-04 (QSI could not fetch the letter): from 2027-01-01 NIAP accepts into evaluation only products at least CNSA 1.0 compliant (non-compliant ones not posted after 2027-07-01); from 2028-01-01 only products CNSA 2.0 compliant for every cryptographic function (non-compliant ones not posted after 2029-01-01))
36. NIST IR 8547 — Transition to Post-Quantum Cryptography Standards — NIST. <https://csrc.nist.gov/pubs/ir/8547/final> (final (2026-10-27; the initial public draft of November 2024 is obsoleted). Tables 2 and 4: ECDSA, EdDSA and RSA signatures, finite-field and elliptic-curve DH and MQV, and RSA key establishment are deprecated after 2030 and disallowed after 2035 at every key size — the draft deprecated only the 112-bit level. A composite (hybrid) key establishment stays FIPS 140-validatable while one input comes from an approved scheme. Repeats the federal deadlines of OMB M-26-15: post-quantum key establishment by 2030-12-31 and signatures by 2031-12-31 for high value assets and high impact systems)
37. NIST — Post-Quantum Cryptography Standardization: Evaluation Criteria, Security (Call for Proposals, Section 4.A.5) — NIST. <https://csrc.nist.gov/Projects/Post-Quantum-Cryptography/Post-Quantum-Cryptography-Standardization/Evaluation-Criteria/Security-(Evaluation-Criteria)> (security categories: AES-128 key search 2^170/MAXDEPTH quantum gates, AES-192 2^233/MAXDEPTH, AES-256 2^298/MAXDEPTH; MAXDEPTH 2^40–2^96)
38. NSA — Announcing the Commercial National Security Algorithm Suite 2.0 (U/OO/194427-22, PP-22-1338, Ver. 1.0) — NSA. <https://media.defense.gov/2025/May/30/2003728741/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS.PDF> (cybersecurity advisory for U.S. National Security Systems; the file at this 2025 address carries the September 2022 Ver. 1.0 text (PP-22-1338). Read in full on 2026-12-07 from a copy the owner saved (automated download is refused). Table IV: AES-256, CRYSTALS-Kyber and -Dilithium at Level V (now ML-KEM-1024 and ML-DSA-87), SHA-384 or SHA-512, and LMS and XMSS for signing firmware and software ('All parameters approved for all classification levels', LMS 'SHA256/192 recommended'; 'all NIST SP 800-208 algorithms are approved for this use case', with SP 800-208's state management and signing in hardware; the FAQ v2.2 of October 2026 narrows this: 'The multi-tree algorithms HSS and XMSSMT are not allowed'). Table V, CNSA 1.0: AES-256, ECDH and ECDSA over P-384, SHA-384, DH and RSA with a 3072-bit minimum modulus. Per-category transition dates (signing 2025/2030; browsers, servers and cloud 2025/2033; networking 2026/2030; operating systems 2027/2033; niche equipment 2030/2033; custom and legacy replaced by 2033; complete by 2035), which CNSS Policy 15 of 2025 overtakes: CNSA 2.0 mandated by 31 December 2031 (FAQ v2.2). Footnote 1: hybrid solutions 'may be allowed or required due to protocol standards, product availability, or interoperability requirements', but CNSA 2.0 algorithms become mandatory to select. 'Using any cryptographic algorithms the National Manager did not approve is generally not allowed, and requires a waiver.')
39. NSA — Immediate Actions to Push Toward Post-Quantum (Cybersecurity Advisory PP-26-4956) — NSA. <https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF> (cybersecurity advisory of 2026-12-02 for National Security Systems, the Department of War and the Defense Industrial Base, cleared for broad release. Six actions: inventory; TLS 1.3 with post-quantum settings ('If needing a hybrid key exchange, configure according to IETF RFC 10024'); CAs and roots for the new algorithms ('RSA 3K or P-384 as the base size for roots', 2K only for legacy support); re-issued certificates, PKI and code signing; vendor updates; isolation and traffic monitoring, with CNSA 1.0 as the interim where CNSA 2.0 cannot run yet. The inventory is to flag 'algorithms not approved in CNSA 2.0 or CNSA 1.0 (e.g., DSA, elliptic curves other than P-384 or P-521 for ECDH or ECDSA, EdDSA, deprecated Diffie-Hellman groups, pairing-based cryptography)', and weaker curves and 'deprecated DH options (e.g., IKE groups 22-24)' are to be removed from preferences. Names no affected algorithm. Its appendix repeats CNSS Policy 15's tables: CNSA 2.0 (ML-DSA-87 'in any use case, including signing firmware and software'; LMS and XMSS; SHA3-384 or SHA3-512 'for internal hardware functionality only') and CNSA 1.0 (ECDH and ECDSA over P-384 only). Read in full on 2026-12-07 from a copy the owner saved (automated download is refused).)
40. NSA — NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems — NSA. <https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/> (press release of 2026-12-02, read 2026-12-07: 'Frontier SI companies have engaged with the U.S. government to responsibly disclose recent discoveries that impact the security of some cryptographic systems currently in use'; firmware signatures and hardware roots of trust first; CNSA 2.0 in acquisitions; inventory, assess risk, triage and implement)
41. NSA — The Commercial National Security Algorithm Suite 2.0 and Quantum Computing FAQ (Ver. 2.2, U/OO/6072712-26, PP-26-3194) — NSA. <https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0__FAQ_v2.2.PDF> (October 2026 (PDF dated 2026-10-13), the version NSA's advisory of 2026-12-02 cites; read in full on 2026-12-07 from a copy the owner saved (automated download is refused). Only single-tree LMS and XMSS ('The multi-tree algorithms HSS and XMSSMT are not allowed'), LMS SHA-256/192 preferred, signers CMVP-validated, verifiers CAVP; SLH-DSA 'not approved for any use in NSS'; validated ML-DSA for all signing uses, HashML-DSA not allowed, external mu fine; SHA3-384/512 only for integrity checks inside hardware, SHA-3 and SHAKE not general-purpose; no FN-DSA, no Ascon; hybrids not required, and NSS PKI without composite certificates. CNSS Policy 15's dates: new acquisitions CNSA 2.0 from 1 January 2027, no new product with a non-quantum-resistant burned-in root of trust from 2027, NIAP archiving from late 2027, equipment that cannot support CNSA 2.0 phased out by 31 December 2030, CNSA 2.0 mandated by 31 December 2031. Cryptocurrencies are 'typically not considered NSS' and 'may choose whether to follow NSA public guidance'.)
42. OSV advisory GHSA-cq8v-f236-94qc — OSV.dev. <https://osv.dev/vulnerability/GHSA-cq8v-f236-94qc> (modified 2026-09-10T03:50:43.958966498Z)
43. OSV advisory GHSA-h97m-ww89-6jmq — OSV.dev. <https://osv.dev/vulnerability/GHSA-h97m-ww89-6jmq> (modified 2026-09-10T03:50:21.562272915Z)
44. OSV advisory GHSA-qwgh-2vcv-g2f7 — OSV.dev. <https://osv.dev/vulnerability/GHSA-qwgh-2vcv-g2f7> (modified 2026-10-30T15:45:11.580215361Z)
45. OSV advisory RUSTSEC-2020-0016 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2020-0016> (modified 2020-10-02T01:29:11Z)
46. OSV advisory RUSTSEC-2023-0126 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2023-0126> (modified 2026-08-10T19:45:04.530371817Z)
47. OSV advisory RUSTSEC-2024-0384 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2024-0384> (modified 2024-11-10T13:10:28Z)
48. OSV advisory RUSTSEC-2024-0436 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2024-0436> (modified 2026-01-27T22:03:15.694766Z)
49. OSV advisory RUSTSEC-2024-0449 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2024-0449> (modified 2026-10-12T11:45:02.518189315Z)
50. OSV advisory RUSTSEC-2025-0141 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2025-0141> (modified 2026-01-16T11:07:28.867553Z)
51. OSV advisory RUSTSEC-2026-0186 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0186> (modified 2026-06-22T18:15:03.600280397Z)
52. OSV advisory RUSTSEC-2026-0221 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0221> (modified 2026-07-31T12:15:04.629484145Z)
53. OSV advisory RUSTSEC-2026-0247 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0247> (modified 2026-08-10T19:45:04.540318330Z)
54. OSV advisory RUSTSEC-2026-0248 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0248> (modified 2026-08-10T19:45:04.540038805Z)
55. OSV advisory RUSTSEC-2026-0251 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0251> (modified 2026-08-10T19:45:04.444367447Z)
56. OSV advisory RUSTSEC-2026-0253 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0253> (modified 2026-08-11T11:15:06.101553049Z)
57. OSV advisory RUSTSEC-2026-0255 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0255> (modified 2026-08-12T10:30:03.078996208Z)
58. OSV advisory RUSTSEC-2026-0486 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0486> (modified 2026-11-11T08:45:02.466292839Z)
59. OSV advisory RUSTSEC-2026-0542 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0542> (modified 2026-12-23T10:15:02.839837533Z)
60. OSV advisory RUSTSEC-2026-0543 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0543> (modified 2026-11-17T10:15:02.344223779Z)
61. OSV advisory RUSTSEC-2026-0592 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0592> (modified 2026-11-22T10:00:02.260974192Z)
62. OSV advisory RUSTSEC-2026-0620 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0620> (modified 2026-11-29T16:45:02.223195995Z)
63. OSV.dev — open-source vulnerability database and API — Open Source Security Foundation. <https://osv.dev/> (the database QSI queries for each exactly pinned version; every advisory id in a finding resolves at https://osv.dev/vulnerability/<id>)
64. P. W. Shor — Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer (SIAM J. Comput., 1997) — SIAM. <https://doi.org/10.1137/S0097539795293172> (peer-reviewed article)
65. P. Webster et al. — The Pinnacle Architecture: Reducing the cost of breaking RSA-2048 to 100 000 physical qubits using quantum LDPC codes (arXiv:2602.11457) — arXiv. <https://arxiv.org/abs/2602.11457> (preprint (2026-02-12, v2 2026-05-05): RSA-2048 in a month with 94,000, a week with 135,000 or a day with 381,000 physical qubits; needs links beyond neighbours)
66. R. Babbush et al. — Securing Elliptic Curve Cryptocurrencies against Quantum Vulnerabilities: Resource Estimates and Mitigations (arXiv:2603.28846) — arXiv. <https://arxiv.org/abs/2603.28846> (preprint (2026-03-30, v2 2026-04-15): 256-bit ECDLP with < 1200 logical qubits and < 90 M Toffoli gates (or < 1450 and < 70 M); < 500,000 physical qubits at 10^-3 error, minutes)
67. RFC 10024 — Post-Quantum Traditional (PQ/T) Hybrid Key Agreement Mechanisms for TLS 1.3 — IETF. <https://www.rfc-editor.org/rfc/rfc10024> (Standards Track, August 2026: defines X25519MLKEM768, SecP256r1MLKEM768 and SecP384r1MLKEM1024 (ML-KEM combined with ECDHE); title corrected after reading the RFC on 2026-12-08 (checked 2026-10-13))
68. S. Jaques, M. Naehrig, M. Roetteler, F. Virdia — Implementing Grover oracles for quantum key search on AES and LowMC (EUROCRYPT 2020; arXiv:1910.01700) — Springer / arXiv. <https://arxiv.org/abs/1910.01700> (peer-reviewed article: lower cost estimates for the AES key searches that define the NIST categories)
69. T. Häner et al. — Computing 256-bit elliptic curve discrete logarithms in 26 days on a fault-tolerant trapped-ion quantum computer with 20,000 qubits (arXiv:2609.05625) — arXiv. <https://arxiv.org/abs/2609.05625> (preprint (2026-09-04): secp256k1 with 19,397 physical ions, 25.7 days per attempt at a 63% chance of success; 1,457 logical qubits, 39 million Toffoli gates)
70. T. Häner, S. Jaques, M. Naehrig, M. Roetteler, M. Soeken — Improved quantum circuits for elliptic curve discrete logarithms (PQCrypto 2020; arXiv:2001.09580) — Springer / arXiv. <https://arxiv.org/abs/2001.09580> (peer-reviewed article: 2,124 logical qubits for a 256-bit curve, 3,151 for 384 and 4,258 for 521 bits, or fewer T gates with more qubits)
71. T. Khattar, A. Zalcman, M. Ekerå, R. Babbush, C. Gidney — Quantum attacks on elliptic curve cryptography within the block times of most cryptocurrencies (arXiv:2612.13694) — arXiv. <https://arxiv.org/abs/2612.13694> (preprint (2026-12-08): machines prepared in advance (at most 13 on a quantum network or 37 on an ordinary one) find a secp256k1 key about 21 seconds after the public key is known)
72. V. Gheorghiu, M. Mosca — Benchmarking the quantum cryptanalysis of symmetric, public-key and hash-based cryptographic schemes (arXiv:1902.02332) — arXiv. <https://arxiv.org/abs/1902.02332> (preprint (2019-02-07): physical qubits that finish in 24 hours at 10^-3 error and a 200 ns cycle, RSA of 1024 to 15360 bits and curves P-160 to P-521 on one yardstick)

## Приложения: Криптографическая инвентаризация

По происхождению: манифесты зависимостей 36 (0 уязвимы для алгоритма Шора) · ключи и сертификаты 78 (39 уязвимы для алгоритма Шора) · собственный код 102 (89 уязвимы для алгоритма Шора).

| Алгоритм | Параметр | Библиотека | Квантовый статус | Классический статус | Количество | Мест | Примеры |
|---|---|---|---|---|---|---|---|
| SHA-1 | SHA-1 |  | слаб классически | устаревший | 15 | 15 | storage-bigtable/src/pki-goog-roots.pem (line 1028); storage-bigtable/src/pki-goog-roots.pem (line 1062); storage-bigtable/src/pki-goog-roots.pem (line 156) |
| SHA-2 | SHA-384 |  | сниженный запас (Гровер), одобрен | допустимо | 16 | 16 | storage-bigtable/src/pki-goog-roots.pem (line 1006); storage-bigtable/src/pki-goog-roots.pem (line 1096); storage-bigtable/src/pki-goog-roots.pem (line 1121) |
| BLAKE3 |  |  | Гровер: допустимо по NIST, ниже рекомендаций ECCG/ANSSI | допустимо | 3 | 3 | lattice-hash/src/lt_hash.rs:55; programs/sbf/c/inc/sol/blake3.h; programs/sbf/rust/sha/src/lib.rs:39 |
| Keccak-256 | Keccak-256 |  | Гровер: допустимо по NIST, ниже рекомендаций ECCG/ANSSI | допустимо | 1 | 1 | syscalls/src/lib.rs:248 |
| Poseidon |  |  | Гровер: допустимо по NIST, ниже рекомендаций ECCG/ANSSI | допустимо | 9 | 9 | compute-budget/src/compute_budget.rs:112; feature-set/src/lib.rs:30; program-runtime/src/execution_budget.rs:173 |
| SHA-2 | SHA-256 |  | Гровер: допустимо по NIST, ниже рекомендаций ECCG/ANSSI | допустимо | 8 | 8 | storage-bigtable/src/pki-goog-roots.pem (line 101); storage-bigtable/src/pki-goog-roots.pem (line 187); storage-bigtable/src/pki-goog-roots.pem (line 407) |
| Crypto library | 0.10.82 | openssl (OpenSSL) | н/п | допустимо | 4 | 4 | Cargo.lock; Cargo.toml; dev-bins/Cargo.lock |
| Crypto library | 0.14.0 | k256 (RustCrypto elliptic curves) | н/п | допустимо | 4 | 4 | Cargo.lock; Cargo.toml; dev-bins/Cargo.lock |
| Crypto library | 0.17.1 | ecdsa (RustCrypto ecdsa) | н/п | допустимо | 3 | 3 | Cargo.lock; dev-bins/Cargo.lock; programs/sbf/Cargo.lock |
| Crypto library | 0.17.14 | ring (ring (Rust)) | н/п | допустимо | 4 | 4 | Cargo.lock; ci/xtask/Cargo.lock; dev-bins/Cargo.lock |
| Crypto library | 0.23.49 | rustls (rustls) | н/п | допустимо | 5 | 5 | Cargo.lock; Cargo.toml; ci/xtask/Cargo.lock |
| Crypto library | 1.0.1 | ed25519-dalek (ed25519-dalek) | н/п | допустимо | 1 | 1 | Cargo.lock |
| Crypto library | 3.2.0 | curve25519-dalek (ed25519-dalek) | н/п | допустимо | 1 | 1 | Cargo.lock |
| Crypto library | 4.1.3 | curve25519-dalek (ed25519-dalek) | н/п | допустимо | 3 | 3 | Cargo.lock; dev-bins/Cargo.lock; programs/sbf/Cargo.lock |
| Crypto library | workspace | rustls (rustls) | н/п | допустимо | 4 | 4 | core/Cargo.toml; streamer/Cargo.toml; tls-utils/Cargo.toml |
| Crypto library | =1.0.1 | ed25519-dalek (ed25519-dalek) | н/п | допустимо | 1 | 1 | precompiles/Cargo.toml |
| Crypto library | workspace | openssl (OpenSSL) | н/п | допустимо | 2 | 2 | precompiles/Cargo.toml; program-runtime/Cargo.toml |
| Crypto library | workspace | k256 (RustCrypto elliptic curves) | н/п | допустимо | 4 | 4 | precompiles/Cargo.toml; program-runtime/Cargo.toml; runtime/Cargo.toml |
| BN254 (alt_bn128) |  |  | уязвим (Шор) | устаревший | 4 | 4 | feature-set/src/lib.rs:2137; programs/sbf/c/inc/sol/alt_bn128.h; programs/sbf/c/inc/sol/alt_bn128_compression.h |
| ECDSA | P-256 |  | уязвим (Шор) | допустимо | 3 | 3 | core/src/banking_stage/transaction_scheduler/receive_and_buffer.rs:34; feature-set/src/lib.rs:2479; precompiles/src/lib.rs:10 |
| ECDSA | secp256k1 |  | уязвим (Шор) | допустимо | 5 | 5 | core/src/banking_stage/transaction_scheduler/receive_and_buffer.rs:34; feature-set/src/lib.rs:1691; precompiles/src/lib.rs:9 |
| ECDSA | secp384r1 |  | уязвим (Шор) | допустимо | 9 | 9 | storage-bigtable/src/pki-goog-roots.pem (line 1006) — GTS Root R4; storage-bigtable/src/pki-goog-roots.pem (line 1096) — COMODO ECC Certification Authority; storage-bigtable/src/pki-goog-roots.pem (line 1164) — USERTrust ECC Certification Authority |
| ECDSA | secp256r1 |  | уязвим (Шор) | допустимо | 1 | 1 | storage-bigtable/src/pki-goog-roots.pem (line 882) — GlobalSign |
| Ed25519 | Ed25519 |  | уязвим (Шор) | допустимо | 76 | 76 | accounts-db/src/stake_rewards.rs:86; builtins-default-costs/src/lib.rs:119; clap-utils/src/input_validators.rs:9 |
| ElGamal |  |  | уязвим (Шор) | устаревший | 1 | 1 | clap-v3-utils/src/keypair.rs:977 |
| RSA | 2048-bit |  | уязвим (Шор) | допустимо | 22 | 22 | storage-bigtable/src/pki-goog-roots.pem (line 101) — DigiCert Assured ID Root G2; storage-bigtable/src/pki-goog-roots.pem (line 1028) — AAA Certificate Services; storage-bigtable/src/pki-goog-roots.pem (line 1062) — COMODO Certification Authority |
| RSA | 4096-bit |  | уязвим (Шор) | допустимо | 7 | 7 | storage-bigtable/src/pki-goog-roots.pem (line 1121) — COMODO RSA Certification Authority; storage-bigtable/src/pki-goog-roots.pem (line 1189) — USERTrust RSA Certification Authority; storage-bigtable/src/pki-goog-roots.pem (line 274) — DigiCert Trusted Root G4 |

_Длинные списки здесь сгруппированы; полный список по файлам — в JSON-версии отчёта, подписанной тем же ключом._

## Приложения: Входные файлы

| Файл | Размер | SHA-256 | Маскирования |
|---|---|---|---|
| .cargo/config.toml | 277 | `def93a9fd1e412d36f9044ed9d545bf478fad77ee6149b26c1b6dfdac0e39d48` | 0 |
| Cargo.lock | 316080 | `171afcf135c41f3c94ef4b2b2de33b0959cb88bcf53cd855d785b96ae47f7d98` | 0 |
| Cargo.toml | 26189 | `68d3e5c97cbcb8860cfcda6186f8bdd443327c38cc74172d15d56e87535a7263` | 0 |
| account-decoder-client-types/Cargo.toml | 894 | `9b74ccf245a60c3666e506054a8cd25982a516fe104e0a60b45788f1ea87d33a` | 0 |
| account-decoder-client-types/src/lib.rs | 5343 | `94f3e85345dcbd06fe9e98facf7710c667cbc00d255b42ca9b4f570394019d3a` | 0 |
| account-decoder-client-types/src/token.rs | 10771 | `836f3b0668e8626a3f0c9aa93b20f27fd98f13505da2c9ef56f080acfad14f59` | 0 |
| account-decoder/Cargo.toml | 2621 | `70003f4cfc3af9662dcb692dcce3d74c675c863bb62e829eaff513b20daae70d` | 0 |
| account-decoder/src/lib.rs | 9968 | `f61f987019459b721c40535a31a17e6f9dbc59fe63a8752a398469906f0877fc` | 0 |
| account-decoder/src/parse_account_data.rs | 6761 | `487f5877e50b0a27092fbb37fe95fead2f2d3fa34ef402f1d14d1393da3c0d96` | 0 |
| account-decoder/src/parse_address_lookup_table.rs | 4231 | `d6c3c713092bf3ac1f028b0ba3daedbc1bd22469b9880ca577557d2ed489de63` | 0 |
| account-decoder/src/parse_bpf_loader.rs | 8894 | `e86298272386fcb9efca416d119c23d273165864382eeb31d4297f1c376f9ebe` | 0 |
| account-decoder/src/parse_config.rs | 4148 | `15a4103f1927dbd54d831fd002205d94b55efa079da1ad2db8efeac72f16e58f` | 0 |
| account-decoder/src/parse_nonce.rs | 2643 | `d3eb0c605198b69175e6041181816ecba50665dc280a6dccc18ed34f97bc4b93` | 0 |
| account-decoder/src/parse_stake.rs | 7588 | `15aef17aeac8278116af18bc8b83a9f9081f91de5314ba4938af2e4668c451ea` | 0 |
| account-decoder/src/parse_sysvar.rs | 15344 | `cc0c68df442f7777fe9ce370fde3ac3fa71af1a11137e5e5faeb7466d23c1277` | 0 |
| account-decoder/src/parse_token.rs | 53401 | `11f5cefc1e6c4a4ec31c216ce82953e87275df29aafc9f4b0d449c6275e8fe27` | 0 |
| account-decoder/src/parse_token_extension.rs | 21329 | `2ad600dd23ad9b8af8ce61e79a26c4b6a1b2bb8e50b90dd5350db3d4b02369d3` | 0 |
| account-decoder/src/parse_vote.rs | 7389 | `4b4a453be1500b82402ac960bb41f78d9075e0eb84a3ad33fcf2819d0df4733a` | 0 |
| accounts-db/Cargo.toml | 4982 | `213a65263fcc8f41a6b759a1778076be1a114d9b0bad6582e229298c5fb1293a` | 0 |
| accounts-db/src/account_info.rs | 3127 | `ffe7ecc6c926c2d8f022e173747085f17031bfc6b83ce761f7fc5e039999ec3c` | 0 |
| accounts-db/src/account_storage.rs | 35117 | `99c3f954566d7aa33758e5cf9bbf8479ea1d18d23adcbbdc08245d80ba7424cc` | 0 |
| accounts-db/src/account_storage/meta_entry_read.rs | 3219 | `cdac85a7108452875823a818f796919a2ee2fb1df22b302896c2be499815714c` | 0 |
| accounts-db/src/account_storage/stored_account_info.rs | 3880 | `a25be7f411ab967cf6a28a6b7f96fc11b016b726e233b600824365afd12bec05` | 0 |
| accounts-db/src/account_storage_entry.rs | 17153 | `1e6fc54027f84bac95cc4664cae1438d7d70693cfe001cd0380ccd75c219da3c` | 0 |
| accounts-db/src/account_storage_reader.rs | 31429 | `df257f935fc4945b9b2ac2bcc85a833f551a26a36038812f6101a6d8dcedc34a` | 0 |
| accounts-db/src/accounts.rs | 17978 | `f110d0ad9d3854bccd8318a0be2d6d4cff7ada920b34a79e706bc73d2c657f98` | 0 |
| accounts-db/src/accounts_cache.rs | 37606 | `a1f63898d96ca39dd722a74292a87fb4da8d599bb3faff844b12da3d11ebfa3c` | 0 |
| accounts-db/src/accounts_db.rs | 222053 | `8defb7b139f5e060076cb4d303e2b6a254ad1e32137de39f5950146901e79a9c` | 0 |
| accounts-db/src/accounts_db/accounts_db_config.rs | 3838 | `ee75ede4a3b96eae33cd9608a68f341d643448409fc4e0a6755a42d916d26990` | 0 |
| accounts-db/src/accounts_db/geyser_plugin_utils.rs | 12953 | `3674f3beeeaabdfd02bcad03e0199c8045a8a71f75c0ec44368431262bba61ef` | 0 |
| accounts-db/src/accounts_db/stats.rs | 27501 | `02bc4a9c4dcac533c626260619eb26decfe0c540ae08a91fa4eb471b37cf8514` | 0 |
| accounts-db/src/accounts_file.rs | 23191 | `5c789c51a422c65adc4fc23183bb23bea8b58b410fef293e5300290eaaedbea9` | 0 |
| accounts-db/src/accounts_hash.rs | 404 | `441b0b5c7c461d0104b49373b781cf5f519b6d289fc304448455e4fa73165b57` | 0 |
| accounts-db/src/accounts_index.rs | 68434 | `65cb1825cddc2864b0cec411ed1e0373abf643f5a38d1367f60e9a71746cbba5` | 0 |
| accounts-db/src/accounts_index/account_map_entry.rs | 9425 | `0244d107c18725f4599483034107bcc417499c554893c9c67533faabf7b65d0a` | 0 |
| accounts-db/src/accounts_index/accounts_index_storage.rs | 4200 | `dc8a7fb2b5f6958976b0e45df584727b1f5e60037cbedd8bc0cc27585c42b7de` | 0 |
| accounts-db/src/accounts_index/bucket_map_holder.rs | 33768 | `3412f4603db12ea26581935f816b6d5884d546fcd3af40f0b63c18a2f424b38b` | 0 |
| accounts-db/src/accounts_index/in_mem_accounts_index.rs | 115490 | `266bf7efdf07755404014d12a2ada2d5ec5108906ce09adf0474798789011589` | 0 |
| accounts-db/src/accounts_index/iter.rs | 5122 | `0b631ab20974080cdf87a7eae4ff50cf166a40b37c154ef7d7577b1a19ba825a` | 0 |
| accounts-db/src/accounts_index/stats.rs | 22141 | `12a8353c87f849190db0ece07f497b532768c4bcf7a30cdaa95d8d4bffa2d56c` | 0 |
| accounts-db/src/accounts_scan.rs | 79 | `aedef0706fd6ddcc3b311b1995f7be265748e41eb68526eab559b9cf1dc1ff98` | 0 |
| accounts-db/src/accounts_update_notifier_interface.rs | 2359 | `7ea13762a36971b4f7300ce8b3c333dc5762dbd8bac2a4be489a39df86e7c4db` | 0 |
| accounts-db/src/active_stats.rs | 3168 | `f06de02b2cd564da39f173a5ecc023053a6d0ce5c1b19fc5d12633022cb2c507` | 0 |
| accounts-db/src/ancestors.rs | 7339 | `041d13fa658127838972cb1457acd05c04620c0b2b7a56d10c6c26f0ca212194` | 0 |
| accounts-db/src/ancient_append_vecs.rs | 116473 | `ffffd93371cd2b9119ed87135ede7925613ffce3d79c41695df8fdb0f6d52fce` | 0 |
| accounts-db/src/append_vec.rs | 101814 | `250e44d6643770a82109fd5eb62c400931829a06a79301b50af5fb6229828f5b` | 0 |
| accounts-db/src/append_vec/meta.rs | 7486 | `ed2d05f2d512a5fcfa262c5e8cd2d52d75af6b5cb0b1d3deaa6e0a436210d687` | 0 |
| accounts-db/src/bank_id.rs | 1068 | `26a86f843c35473c0d64a04dd896265767f4ef4ec10d3fa95c24979d2c59cd35` | 0 |
| accounts-db/src/blockhash_queue.rs | 14429 | `dd648ef4ca723bf35c11ac793f3d9454c4db79322a0abe92d69cbd504f5464f5` | 0 |
| accounts-db/src/contains.rs | 1271 | `b02e95c030a56d1f0853710a81383c883d2d97bcd3d45a45625fc3fa18debb54` | 0 |
| accounts-db/src/is_loadable.rs | 456 | `e73e06641092b7cd1412d2450affeacc0c79abd0f951524f17aec98e4601ac89` | 0 |
| accounts-db/src/is_zero_lamport.rs | 175 | `57feb82941d7573d6f039ffc13d333d3b5fba9edab00ab42fee87280c5b373de` | 0 |
| accounts-db/src/lib.rs | 1506 | `0f27710b257c97e4002e75936ffdcb33094183e15f2c1956f781bdd0274a5bb2` | 0 |
| accounts-db/src/obsolete_accounts.rs | 5265 | `405a5c2f908cd551fc1dcc6aa508b3aedc63f56ab06cdb654ca1046daf6b5f40` | 0 |
| accounts-db/src/partitioned_rewards.rs | 1721 | `2ab84ee94680046c8bc433a3725c576cd66280499d038b9b366893231a24b304` | 0 |
| accounts-db/src/pubkey_bins.rs | 12218 | `92002812b8479721f325724994c08d576edccd893006efc56dea456176c1cb70` | 0 |
| accounts-db/src/read_only_accounts_cache.rs | 26730 | `77e711469530f71a545e5db3ed52908e3b5b0e8476a052a26356d8352e2e1eac` | 0 |
| accounts-db/src/split_file/as_bytes.rs | 1493 | `fa2af06b242839d731691da03d7b6358f17bc72fd6aee6b7cd43d586fb19066d` | 0 |
| accounts-db/src/split_file/common.rs | 1942 | `bd854390453463e8007c1b9837a49ccc03199fbc9ceb8c1220f1dffea04c809c` | 0 |
| accounts-db/src/split_file/data.rs | 22894 | `1979b0d857569bc898438b509ad6373f805fa46411449bb19c3b7228ab2f9931` | 0 |
| accounts-db/src/split_file/error.rs | 5547 | `0a69b5417bff3043c6fafed4ac790644af9a9c278406385c065df2f79c2c5f05` | 0 |
| accounts-db/src/split_file/meta.rs | 31652 | `4870d8b3fe9c73bc9fb44ae063707f9e165deedd1c774e74f952e88ae6f59813` | 0 |
| accounts-db/src/split_file/mod.rs | 85294 | `1727d991dc9fd0b8cfdd42365576d52cf32d4d086cad8c650a0251f30ecd2412` | 0 |
| accounts-db/src/split_file/utils.rs | 1526 | `36c6f4ed0547d9ef2508bbdfc4565c391c0de4cad5df5396587bdfc43ae60684` | 0 |
| accounts-db/src/stake_rewards.rs | 6331 | `5a2f1cb59a12530f731333593e93637f68efd1372cf974526053cf518b87732d` | 0 |
| accounts-db/src/storable_accounts.rs | 37065 | `62250d766cd85ee81cc704ebcfe774dd91fa8044e383aea7ddc33ea356889c9e` | 0 |
| accounts-db/src/utils.rs | 7717 | `bb99cc0443fb0e7b36aad7b259f3a939d1a4b38b5cd18d910c05871fe0d03f35` | 0 |
| accounts-db/src/waitable_condvar.rs | 2833 | `05e5a9ceecf34c1c529e8422ffabb3cc11ea0a96447c464086cd3190d51b06dc` | 0 |
| accounts-db/store-histogram/Cargo.toml | 515 | `2437ba74487ecf7d02bfb009b796e3c8629e131fdfb3ba05ecf6785637cb5388` | 0 |
| accounts-db/store-histogram/src/main.rs | 10470 | `761172af15347d4eac9bfedb83d125aea3bcf55a56bd2ec5b530451cb6967a08` | 0 |
| accounts-db/store-tool/Cargo.toml | 791 | `19313f529054d241ef994a2b1192e05eeeae57cae2654e5900701a3e0cd37434` | 0 |
| accounts-db/store-tool/src/main.rs | 8556 | `2c99c78f1537f23f38b4f8fcbbf795b37b3a96eea498b17ffe5ad5ca91d054c7` | 0 |
| banking-stage-ingress-types/Cargo.toml | 759 | `90cc3a2ed2073f612ce8d81dbf47dd8d19deeb11e5fc735fadfcb3d719a414a6` | 0 |
| banking-stage-ingress-types/src/lib.rs | 2619 | `11fd1fcf1e0a3536e82fb20c4ba4ae59b2d80a327fd45f2667aec5b189250d3d` | 0 |
| bloom/Cargo.toml | 1521 | `08743f3b122bf01526d9cea1b8f2def1ea39c8a8d06cec5c1b8a2b72afb2e777` | 0 |
| bloom/src/bloom.rs | 17161 | `b4905934ee09a36c744667ac01a5f0cd39237d7edf44a3c2ac551e659dfc0bba` | 0 |
| bloom/src/lib.rs | 55 | `acb967b3a180963d6cc683ddb360879d07956fe182b6ace0610b72e606a3ff17` | 0 |
| bls-cert-verify/Cargo.toml | 1239 | `50200862b5fd8ae39156e5da23671f957770f6c1e52ac25ccfa0fd21543b4a7a` | 0 |
| bls-cert-verify/src/cert_verify.rs | 36703 | `f8c7c93a488ec8de71db2b944452220071e20ec36dbf7cae5faef4bad54fa37b` | 0 |
| bls-cert-verify/src/lib.rs | 420 | `6dc18b6d2fcb4d818174096f6fc360b288bd0728ec1d2d7024e732b49e3a1e69` | 0 |
| bls-sigverify/Cargo.toml | 2608 | `ad0ccf3680d0c66a4b51519b9d4f4b6ddffaebaa9851937ab8263ad7c6369aa4` | 0 |
| bls-sigverify/src/bls_cert_sigverify.rs | 5575 | `50ea6457f886e36a63acfd7112fd272ec1c8214aae7b62936bbb31bcb44e0162` | 0 |
| bls-sigverify/src/bls_sigverifier.rs | 21250 | `54becaf1f1fcfe48aa47470fa436bd6fd9cb0004e6fe9916e906ca2c4fafeebb` | 0 |
| bls-sigverify/src/bls_vote_sigverify.rs | 2977 | `18a5eed86a0551b858337e58d49ba8c7a3384d0d615a21c75cd6912260917cc1` | 0 |
| bls-sigverify/src/bls_vote_sigverify/batch.rs | 4271 | `9a9590885c34ab784f9dc2b6afc82fb8805f2277123642f39afcf38a1df0e071` | 0 |
| bls-sigverify/src/errors.rs | 799 | `10a7f6e5a22ce5ca35defbc4cd0f6806a63fc40b49deb0355297d033300e87a6` | 0 |
| bls-sigverify/src/generated_cert_types.rs | 972 | `1c57d6f7500fe2e84fe1250e04432e10c8547c5f946ab9c88f3f1b5bd8d57645` | 0 |
| bls-sigverify/src/lib.rs | 368 | `99974f681086c921e8a39fd956f49994aa66704617fae7612b68eb261acaebe8` | 0 |
| bls-sigverify/src/metric_types.rs | 1794 | `77ceab2f7efcf59c0db1b93b3e91e446a87d84fa964424338d45c7d6e7d481e1` | 0 |
| bls-sigverify/src/pubkeys.rs | 793 | `9ff3626976335f0445594d8703524e1cf3215862d8b0e6886f030e1acafba2dc` | 0 |
| bls-sigverify/src/rank_map_cache.rs | 1251 | `ebfbb828cdff9a0e07da2789654e02de7c21da77e2d985e948456aebb7a86974` | 0 |
| bls-sigverify/src/rewards.rs | 1319 | `8b84e5d1df990777ceaabe3862b05235b64fde52c7300d86cc1a82e853c8e846` | 0 |
| bls-sigverify/src/sig_verified_messages.rs | 3911 | `35aed0533ec22221d2394a37c1ce7645bb9e9003e02dd801880db60b960119f7` | 0 |
| bls-sigverify/src/stats.rs | 18916 | `a9b5d566e3349a4f2fb614ada82f3a0a49070a4b0f800fbaaff918bd8ecddfda` | 0 |
| bls-sigverify/src/unverified_votes_batch.rs | 13869 | `23491bc4f4b2901aa575be0f860e69209ce319e7c86c9abb2c34ffa5c89e3f1c` | 0 |
| bls-sigverify/src/utils.rs | 5334 | `a41f6de9d71bc46c947c9178957f02841b03cca94f5061f8a038d9acc89a0f06` | 0 |
| bls-sigverify/src/verified_batch.rs | 2968 | `cb92afd443940b8f0111c06f069fcba2f07a9dec50485a669f73152fd8dbcbb0` | 0 |
| bls-sigverify/src/vote_pool.rs | 5086 | `c47439063b87e53b82bd60db476d35e40170ef299a73edbb32e80013046e91e3` | 0 |
| bucket_map/Cargo.toml | 1254 | `db2a4d07790c0cb9a7ed4d166453c94d9c572dbeaffa6bcf54a82b253483a1a3` | 0 |
| bucket_map/src/bucket.rs | 66784 | `180ade04f71b98f382b269e4426f8f32f4449a88bcceb1f59a626b1d1d77569d` | 0 |
| bucket_map/src/bucket_api.rs | 4976 | `4d8d09db6dfe9a8344599ab69ffa094b44bef17833434a5360d8c80ee8b15dfc` | 0 |
| bucket_map/src/bucket_map.rs | 26623 | `00d5905b6f95e44b60b8271391b07a864a4135dd9a593125682cc8df2017a5f6` | 0 |
| bucket_map/src/bucket_stats.rs | 1117 | `a26b144d1149b53e2bad1cb4e5ccda92a2f35bccb1c449edaf302f44028a0b7d` | 0 |
| bucket_map/src/bucket_storage.rs | 25703 | `5949aef4c124b1bbfd7efa25149a43471e2cdb5d7a8dcc6aeab31814034b75a6` | 0 |
| bucket_map/src/index_entry.rs | 18900 | `2d393f12cef31e92dc8166eb77ab171df84dc836f876a00f1c473398074bd4be` | 0 |
| bucket_map/src/lib.rs | 245 | `c045dad2769a868d279ac50a29e634cfd10631113e2880172126180418d18492` | 0 |
| bucket_map/src/restart.rs | 23402 | `1013b40325b3ad253b1fd996f527bc4e1ad6c7bbf6a4f21d29651cc6a7f8f954` | 0 |
| builtins-default-costs/Cargo.toml | 1136 | `81860d5bdc0f6a692203ba905e2d3c263c158c33d1863b069b48ff1b97726129` | 0 |
| builtins-default-costs/src/lib.rs | 9275 | `dbbbc24d26e711a3437ce69cad482f42f039d212c72c7fa0851425998495d605` | 0 |
| builtins/Cargo.toml | 1183 | `68cb14b577e59abf280ef6bcddf8e9938b08d5bb2d6ad9418cf7a7e8b92e5568` | 0 |
| builtins/src/core_bpf_migration.rs | 2012 | `d739c2272e41d676b72b3c509df898c73625a8783f40b848deffc775e5ef959b` | 0 |
| builtins/src/lib.rs | 15049 | `26ec70a7e4d0b96c40112c24292945329ae944614b481e9068c4cdc0689b2177` | 0 |
| builtins/src/prototype.rs | 1838 | `4c08581be158ab32d2362cc9a5108ac1bb42f1800d21242e9d993845461cd211` | 0 |
| ci/xtask/Cargo.lock | 73202 | `d0da3a519b14f8dc13d6cacc9f7cd2a838ea65d9fbf5af27082309a4e7e8927a` | 0 |
| ci/xtask/Cargo.toml | 1578 | `7847717b9dbfe5388d38b3852955d13cd2b76fd5e2f36275c223558c7aefe161` | 0 |
| ci/xtask/src/commands.rs | 183 | `295609e16573e8de90221308db2bca464db2202b549653cd21b2fd88e5400e61` | 0 |
| ci/xtask/src/commands/channel_info.rs | 1684 | `019744feeae7782e8f2af896c541f3d9f89cf4d21046eb4807d8c12ebee9174a` | 0 |
| ci/xtask/src/commands/channel_info/fetch.rs | 5632 | `3021905fdfc4bbeea213b0c87a2b3d572e4446e38d6a0e8d885eadab7b1117ba` | 0 |
| ci/xtask/src/commands/channel_info/resolve.rs | 13192 | `398a0f10cdc75dbf54743a0cd1430f2f9a5f630e7c5561a6c03b768cc538f687` | 0 |
| ci/xtask/src/commands/check_msrv.rs | 3815 | `921bd011c46426b0f5dbe0c7e5eb388760909ec1326ada1d930b5033348f8e38` | 0 |
| ci/xtask/src/commands/generate_pipeline.rs | 27680 | `f6b9bae9add991bf4e8d0c90ac985aa20925664cf0527305e257dce74bb724aa` | 0 |
| ci/xtask/src/commands/hello.rs | 143 | `e6457f991a86d7dbd05ea3206e9b7c7524ea85c812488361c60668661b4e92e9` | 0 |
| ci/xtask/src/commands/publish_installer.rs | 1265 | `40b3ce269a4de6df7c12bb293667cb80e9a23fb15025b9b8948f5eb6e70b48a9` | 0 |
| ci/xtask/src/commands/release_check.rs | 5104 | `8ab75e5a39796663e6b431adcfdd1a5eb535a0360baf31774cf65780500a554d` | 0 |
| ci/xtask/src/commands/sync_release_channels.rs | 3686 | `0737a460cd244f621d9079cdc9e18a47f8acda304480d2eed13cc7b35eebcd69` | 0 |
| ci/xtask/src/github.rs | 10153 | `2c72e0f828180e940ba685e4c33090bfd619629cf85715d52cee51297294b5af` | 0 |
| ci/xtask/src/main.rs | 4075 | `0bd8410f01c6089c2bf89f478faccd7770942f292c670bb903c71afc9c88ff83` | 0 |
| ci/xtask/src/release_bucket.rs | 3205 | `708b26512b2e36f6be320bec89fe6b6ab7a10d596927a58a900ea51ea10ad482` | 0 |
| clap-utils/Cargo.toml | 1811 | `b30cda6bd7124aedd90ce1ac948de85bf6b84b5f0622c4e1edb95b1e2e0690a1` | 0 |
| clap-utils/src/compute_budget.rs | 1722 | `fad27dafaedf23e64f284f0da82a165ab94e91b2e2945b15668c6f874106fa31` | 0 |
| clap-utils/src/fee_payer.rs | 690 | `c5c2de790ccea57240b3ed618c6097cedad0639134fbfd94d5a16a215379d79e` | 0 |
| clap-utils/src/input_parsers.rs | 20952 | `7d3b56bf6c2fe54b0fb579f943d644689867593bd1b1fca7e0482d6fab43e5cf` | 0 |
| clap-utils/src/input_validators.rs | 14276 | `c4abe1580c5603376f67add013e61b202fd9a18485d67fcc6e11f1930ff50ae8` | 0 |
| clap-utils/src/keypair.rs | 49254 | `c9851958a4df1cbe85d3f46323606c60125be2a594bdf95a6304d3263d440dce` | 0 |
| clap-utils/src/lib.rs | 909 | `25104b5426218a8a015586907ff4dfab4ee5dd7ea179b5d791fbe783960cf307` | 0 |
| clap-utils/src/memo.rs | 400 | `c5dad9ebb83dd441c4a85619883bd8269868ce5e8faa81618a8fc9082a5ab76e` | 0 |
| clap-utils/src/nonce.rs | 1600 | `1e398aa177cae069643672e61f91419f29c150b34fb72b8170b5009183fcf18a` | 0 |
| clap-utils/src/offline.rs | 2919 | `99206dac0deecb3f53523387d592f65df214688a21dcb5b67a61edf7d4ed73af` | 0 |
| clap-v3-utils/Cargo.toml | 2104 | `903cadba965e7a105e4204f0172676fcce4da1d827fcc80eb3a4cc64ed6dc35d` | 0 |
| clap-v3-utils/src/compute_budget.rs | 1110 | `1e631ea222d025df6ebb23c4e07ccf6bfacb8e95d7c193e9910483cef4f6cbad` | 0 |
| clap-v3-utils/src/fee_payer.rs | 704 | `3bf67ef06974528fa098f82e1837011960559cac380fc98f30a5dde36c2cf4de` | 0 |
| clap-v3-utils/src/input_parsers/mod.rs | 21740 | `2cf486a8bd2d6ea77cbad1354675a869e02670a0d65d38fb5c5ef4618227e05c` | 0 |
| clap-v3-utils/src/input_parsers/signer.rs | 42114 | `244545491a4b6c623e65f640224e04b663794d37ed6a7f69422ca0967520b02f` | 0 |
| clap-v3-utils/src/input_validators.rs | 13843 | `fb7921b44ca952bb25ee0e9d9219aa8625c672b207c29f771e4a48d1e22719d9` | 0 |
| clap-v3-utils/src/keygen/derivation_path.rs | 1123 | `54cfb07adb81944ffbece9155d424af46f3ec9ae3e2b293338c1e7ad225f453b` | 0 |
| clap-v3-utils/src/keygen/mnemonic.rs | 4655 | `e5f9c7a24a26c352bf0f283f1fb548e0273912fe366fb7d65c2fb7c8f36211e8` | 0 |
| clap-v3-utils/src/keygen/mod.rs | 1236 | `01bfd1ff75a670418244b327c080a04de5a29387739241b545b4032f63944dd3` | 0 |
| clap-v3-utils/src/keypair.rs | 55096 | `b5474dcfe52a1a0a6599f30ab7d94229349a675d8525bfda3f3323e30b6e165f` | 0 |
| clap-v3-utils/src/lib.rs | 826 | `9afced3ad05175841406b1a7cb4dc28007bfa8b0c4cd73548b9ee1ce940c752d` | 0 |
| clap-v3-utils/src/memo.rs | 386 | `6ab3a68e781acafe1003e8045c74b01fb2ff6555a5af5d7dd82039a35621c2bd` | 0 |
| clap-v3-utils/src/nonce.rs | 1570 | `525f446948eb312e3e52735f487927424331b1ebf6c46f0824a9e61425761593` | 0 |
| clap-v3-utils/src/offline.rs | 2935 | `58c4419a88a3b3b0277019d6130a62a95c1f54f30eafdc3621af8b12dca2ae9a` | 0 |
| cli-config/Cargo.toml | 768 | `979ade1b4e4d9df6ac062f14e71108ed74d7b6c7bca3f5070b433121fe3e340e` | 0 |
| cli-config/src/config.rs | 6820 | `079970b027ae05e6dc406bc1b6b881059b0a9bad63285935ae8ea547d5aa2ae6` | 0 |
| cli-config/src/config_input.rs | 5225 | `f259d284ff31d978bfa5504592c0adee4ea0f33748d0ffcf80019cf3c89a6412` | 0 |
| cli-config/src/lib.rs | 3713 | `1ed62063ec52cc341d21c4b48bf8275d4faffb34a3b7e4813c80375e2e498ae7` | 0 |
| cli-output/Cargo.toml | 2602 | `30f71651e0e41dc2dbaa30ce8a5e5104d0e95cfa360a2895b009b95475a9b354` | 0 |
| cli-output/src/cli_clientid.rs | 1159 | `aed2db20ae55c335420922a79475ed45e56a5db181649e1ad5f175cdfa3b0871` | 0 |
| cli-output/src/cli_output.rs | 122677 | `0dba3ec7aa644c112d3fe3d42c3c436134debade326642afed4c7f6edf515925` | 0 |
| cli-output/src/cli_version.rs | 1498 | `f5358be282cffdc534e1984cd22d7b5a50df8199de0ea542169a05b47aff10ba` | 0 |
| cli-output/src/display.rs | 38071 | `b05b4f064fb07f5abf1e9abd48f425ec9f105e0e50228d0a59f4eb19fee639c1` | 0 |
| cli-output/src/lib.rs | 512 | `11d6de861804b0eeed4ebd0b8dfea6e19274bd55de0c8cbed929796810e7b1e3` | 0 |
| cli-output/src/stdout.rs | 429 | `2b59e7e1eeee087930bc7b88b96fb9984a496eaedc7b2bdeee05d6078e145686` | 0 |
| cli/Cargo.toml | 5857 | `e02ef9ec49e5020799878a2abbbb14aa233ccb5ca6fb442a69a15cf997217e4c` | 0 |
| cli/src/address_lookup_table.rs | 36092 | `a3de8768a418d11ca1711ceafb4f36b46d1f7b9f8afd2f664bc742ff5f10fbd7` | 0 |
| cli/src/checks.rs | 11785 | `5e40379635d2fa1c3369402d96817cdc6e44e33427165b520ca4b8e093eade49` | 0 |
| cli/src/clap_app.rs | 8679 | `152acce01b1f89c25f2d8ceeb7b20156e7b4c421cac42ec619acf64f40f97ac4` | 0 |
| cli/src/cli.rs | 107028 | `902e75ca0480a7b297c56201bbb3f2c6ac1e98217b5ba90f67599ca0c4655dfa` | 0 |
| cli/src/cluster_query.rs | 85916 | `1373a3cf5383b7ef1d7749f2cfe356a50190af6f815ea5384e203b0dc5e3393c` | 0 |
| cli/src/compute_budget.rs | 11616 | `c7fd0d7462c2d3a462dad9271ec1205f70929069ac1c7c63833c5cb76618d351` | 0 |
| cli/src/feature.rs | 38536 | `bfd508e29ebc3c117e6dfde6b06d21aa8586f7ef8d03e1d31edfc73aaba8bf36` | 0 |
| cli/src/inflation.rs | 5589 | `649f3b6c5aeadf451af9cb753d06713b3e72d5a11ae594cfa606132b38614d78` | 0 |
| cli/src/json.rs | 553 | `25f991ae9a3578ff2a7ff010679b5f814f7527ee4686097de08394585198731f` | 0 |
| cli/src/lib.rs | 840 | `75d89ee5e0ad589051147b7bb37f6b3e0332312d76c556b6d276fc282e2e4439` | 0 |
| cli/src/main.rs | 11527 | `7fcbcae7f48b73edce92ea22837ead475e836acc67b9901aab5a2e8991881fdf` | 0 |
| cli/src/message_builder.rs | 8482 | `4c17face0eecc0e6300b257a1170d398ae82ebb67a7aaf5fbc1a7ddb96a28fcf` | 0 |
| cli/src/nonce.rs | 44601 | `60a53255f4369a556c3c2059d523d3d88fe14c26f4c4aa69722b5b591715436b` | 0 |
| cli/src/program.rs | 197116 | `4264b6d69c88b0fa263529c3313ae28e7468c257b8a59b7abfcb01a74f4c9a2a` | 0 |
| cli/src/spend_utils.rs | 18644 | `061c7677517600ce2a443b11174fc436c107869d60912e8074968dcbe42de806` | 0 |
| cli/src/stake.rs | 205554 | `fb5743b68fe923d11947391b1c73a67338a7e64a2282b4cd2fa946ea9e0caef8` | 0 |
| cli/src/validator_info.rs | 25118 | `ae4e060fe129d8311f8d4f9cfd3496a247aa9b5e408bcb8b148d5269a20936e1` | 0 |
| cli/src/vote.rs | 148765 | `858fe570a6714898ba5b10579035c857102656ecdafe58a6a51f0cc01a48a166` | 0 |
| cli/src/wallet.rs | 42781 | `f6c724664718d6f5680fa6c5e34bd976718b3701f24c964118db6b0e691a6162` | 0 |
| client/Cargo.toml | 1667 | `e5870fdf8a36bf8f02de6b0b101e9b02f1bae548edaac7487f3c245253886a50` | 0 |
| client/src/lib.rs | 1566 | `71eef7f6c33a773cf482fe79a69a2f4b2a22ebb8101ef292d9fdc2bb16d7048e` | 0 |
| client/src/nonblocking/mod.rs | 804 | `6149d246d6951aaec037b8f3150daa537c493e470cb479415964ba9e248cdd70` | 0 |
| client/src/nonblocking/tpu_client.rs | 5340 | `699c27c6d2c5b78ce57477af9444dd5bafbf2fd63cddbd5370656798759b8a1a` | 0 |
| client/src/send_and_confirm_transactions_in_parallel.rs | 23488 | `83ccf92edad3e55f2b14eeb5336de985508bc59971e17aa3615c1749bfab7c72` | 0 |
| client/src/transaction_executor.rs | 6569 | `55bad8c2151fadda531944922d3b4afdbf667519f81b5037ed27748c556ce761` | 0 |
| compute-budget-instruction/Cargo.toml | 1893 | `ce4b9196e6b5128a3a07c74eb26bef2469b3d03f3af2ca3daa062d906a14b2d0` | 0 |
| compute-budget-instruction/src/builtin_programs_filter.rs | 7310 | `57a4ae3e0057fe02a4eb9779d807012bcc1cae770d70b14083c6f195fe701767` | 0 |
| compute-budget-instruction/src/compute_budget_instruction_details.rs | 25536 | `10d115baec521f13dbc47cd8827ecd44f3613a1d3623415e961979e7c23d7ef5` | 0 |
| compute-budget-instruction/src/compute_budget_program_id_filter.rs | 1193 | `2a62fb607fbf815f3cb4a385df968137cf402ac50225caf0f0c6eea85931b177` | 0 |
| compute-budget-instruction/src/instructions_processor.rs | 17609 | `e8c515a6a28efb60e4d7a600b2d3e756271a74238ef8c61cd519f93ae1f3a709` | 0 |
| compute-budget-instruction/src/lib.rs | 227 | `ca3c5642506824ab8e57119093f19bfd6a799355a1b58b5923a34aea9a4b4f2e` | 0 |
| compute-budget/Cargo.toml | 890 | `611eff16efcf8b69f5c54a00f54f1e254a411023f1c6d580211b84871e49e1f4` | 0 |
| compute-budget/src/compute_budget.rs | 20286 | `06f72208406ab7981f13744a94381a669b87fae24c2dc84ea4539dcbaeb0460c` | 0 |
| compute-budget/src/compute_budget_limits.rs | 3493 | `2d945ab0c88f2f0964f1468ea4f3fa49d3acf066ba89a33aa84f7c3cad073d9c` | 0 |
| compute-budget/src/lib.rs | 156 | `4cd51246ed79b412705633fa77dfbc8977d5e4048e947183e572719fa366e50a` | 0 |
| conformance/Cargo.toml | 3431 | `d1de53bf7800fffc2b2bd7475641e5caee58c63ddaac21afd2e8f69bcf424453` | 0 |
| conformance/src/block.rs | 46008 | `ea348be6905b2b2027301f6e0b652a1b218c158b410c8268866ee8000bfcef69` | 0 |
| conformance/src/cost.rs | 12861 | `7dd3ea51d233be7339e3f2e6772f625d9221ad05633fd8980f8e8a35eab04d05` | 0 |
| conformance/src/elf_loader.rs | 4403 | `eb17b9803dfbfc6cb92dc3d53dfff020c11f5fae45b7769cfbf4d0692d6f3f76` | 0 |
| conformance/src/exec.rs | 3427 | `ed523927b7b4162a066daee9a279449686db6ec2f50155091437ad7b150b3d6e` | 0 |
| conformance/src/gossip.rs | 10665 | `3983b5feaa84eb08339e0b093aec73cb08bb5fe69d507a656090d8cc07148163` | 0 |
| conformance/src/instr.rs | 4899 | `d12c68fbf857f8ec52ca1d6ae88a85b4373e31d363efb5a569f5acce6c370928` | 0 |
| conformance/src/lib.rs | 1457 | `0e6659e1fad8b5320340f3f011fd00e1b8d52a4cd2590f380158b34efb6e16d5` | 0 |
| conformance/src/serialization.rs | 8219 | `93a50b3f0d776ad5661c60f36cdf7d039752e43a6bb62f07c520c1e4603e6e66` | 0 |
| conformance/src/shred.rs | 18563 | `93b82c80c5a88bbb2eeb314ba7cda065ea88d825d46c9df4e585e064c1579a62` | 0 |
| conformance/src/svm_txn.rs | 7572 | `ccf7c5094d7519295d845d94a0efe6e402bf4d56947be1010ec44432f7534497` | 0 |
| conformance/src/syscall.rs | 15980 | `f24952b9c39ccbd58486ed320cbcacd1717f4db34cfd35ea79e7904223bbbe46` | 0 |
| conformance/src/txn.rs | 35954 | `a83f54e60df9b70f4f007fe2e0d455b5e58f70accfc719100ce3aa1411c9f47d` | 0 |
| connection-cache/Cargo.toml | 1145 | `a2633e6e3ad0a40fc40f771004a336c29eb82ff4eed77005a9f4f42d9ff0d0a2` | 0 |
| connection-cache/src/client_connection.rs | 1656 | `b195fc72b48f92db047f2e6a02548c2056ba613b0f8e1cbf596f573d8e4d5058` | 0 |
| connection-cache/src/connection_cache.rs | 18334 | `b07bda9877a2587ec09902968010199b035bb94db311b56361dfd58829fdd47a` | 0 |
| connection-cache/src/connection_cache_stats.rs | 7703 | `c5edca4f4a6fc7ca46105368d64873e83322eb49107fe9db838afe2ba3223f5b` | 0 |
| connection-cache/src/lib.rs | 233 | `c4224d5aa998e5681e45734077cedcfe120c601af0ca0eeb4657e01d2d725a24` | 0 |
| connection-cache/src/nonblocking/client_connection.rs | 415 | `3d7271d8369f89812fb3d4bd3acf31b8bc56b38cd600a20eb14c846532c32b29` | 0 |
| connection-cache/src/nonblocking/mod.rs | 27 | `2a27a2e74b31f9ad5a22c844771ccae8eb0b29c5e089df2aefc4a1da6c77c0a7` | 0 |
| core/Cargo.toml | 9891 | `cf03a78166be73f42c63a65422e99728c483ac74162e7a3f75e65f5c8c14ce96` | 0 |
| core/src/admin_rpc_post_init.rs | 2582 | `9ec9beb7e134245d8c486a61678db1943183b62c497164a5bafb96844e11cda9` | 0 |
| core/src/banking_channels.rs | 3681 | `ab77374f67fac3ba41f4fd947aed1cf1d89376bb1da22c7eaa8740d62d09f7c1` | 0 |
| core/src/banking_stage.rs | 38662 | `48e1edcd1d9e15f45ac3eaeaa3a0efbe7b0725f6fab0081749012c179c2e118d` | 0 |
| core/src/banking_stage/alpenglow_timing.rs | 3500 | `05477037a98f7aeab34e884dba13ab8f4c7811e577090d1e4fb27f370c756a24` | 0 |
| core/src/banking_stage/committer.rs | 7380 | `9d4b8a4d670c8fae12226cb85e8d45da4df9d528ea9239251a9dd1123fedda4c` | 0 |
| core/src/banking_stage/consume_worker.rs | 115166 | `aeaa43c5dcbbcaf8dc32d571adcd34f05137eb2f869855deb524cdd460ce77d4` | 0 |
| core/src/banking_stage/consumer.rs | 57022 | `dd449cee7b925fbdc66f5551fbd3b6b9ee6d96fb9b10333c14f5d9d6d3458620` | 0 |
| core/src/banking_stage/decision_maker.rs | 7079 | `ce462484fac1e44dfedc87223939b8ea5236209b36590a06f561ebce1ea71323` | 0 |
| core/src/banking_stage/leader_slot_timing_metrics.rs | 411 | `d88659f67c258957d81da670bb99466ae89f88872d76988b0c84112990888fda` | 0 |
| core/src/banking_stage/progress_tracker.rs | 27437 | `03f140b0f466a3292a42da6c935fb8ad255c2b1f9507774010c4af006d938f32` | 0 |
| core/src/banking_stage/qos_service.rs | 28832 | `f644d6ede1bb5e817272557fb3f76b357313711e7979e492313d5231a45a6377` | 0 |
| core/src/banking_stage/scheduler_messages.rs | 1295 | `65dff9e38d121e38e0b7ec066d45bc082c19ad2d01ea9daed45d467972cfb24f` | 0 |
| core/src/banking_stage/tpu_to_pack.rs | 7578 | `08723318e69110394ea66b8d4a2dfded8bfca077d94b70db65512303a3e27ea4` | 0 |
| core/src/banking_stage/transaction_scheduler/batch_id_generator.rs | 340 | `231065d7da16b95eabcd5f7af2c98317fbac7908eef6ee22144782ad780e2736` | 0 |
| core/src/banking_stage/transaction_scheduler/check_worker.rs | 59300 | `891a1b55e0039cf824a259e71f602b031010ad1117cd0356d74f380e325ab50f` | 0 |
| core/src/banking_stage/transaction_scheduler/greedy_scheduler.rs | 36000 | `72c42b3abc7a6eea0f20a06bd13dd8c16e97d524426a884fe831791ca93c9fbf` | 0 |
| core/src/banking_stage/transaction_scheduler/in_flight_tracker.rs | 6112 | `6caa5f4d2ba774bb78146ebde8ea24d6e8dea6fdc83c3678bf7de573d3691c54` | 0 |
| core/src/banking_stage/transaction_scheduler/mod.rs | 395 | `43dd697123f3a767fdd38df864a7b856b2c09dc425cdd3b4dfa97e9d0eec7791` | 0 |
| core/src/banking_stage/transaction_scheduler/receive_and_buffer.rs | 79442 | `55d6e96cbe874203213e7be6d38f607a62e3ecf9dfe177debff512bf17802cf8` | 0 |
| core/src/banking_stage/transaction_scheduler/scheduler.rs | 2792 | `eb0e4558eae759515e885c81ce663a74b61d4bee1a952406b2482f2d547d01dc` | 0 |
| core/src/banking_stage/transaction_scheduler/scheduler_common.rs | 23267 | `eff8355d50397222cea8346754d9f6581459ddac6b3265f61bcdf6b299c6395a` | 0 |
| core/src/banking_stage/transaction_scheduler/scheduler_controller.rs | 57358 | `46606d98992bac52ef3b5059eb79cd3cecad0c92e06fb33694d40ad5c85904b1` | 0 |
| core/src/banking_stage/transaction_scheduler/scheduler_error.rs | 258 | `dea16f2f824c65c62f76f3fdcf5503c05981f9ba49d1869322927af9f5daaeef` | 0 |
| core/src/banking_stage/transaction_scheduler/scheduler_metrics.rs | 20247 | `e7b57dbace4bae5af76ca067a5e9421e582ed83a17279f1528e2a49d77c338c4` | 0 |
| core/src/banking_stage/transaction_scheduler/transaction_priority_id.rs | 2433 | `8c368a57cb8758c6b782eef0c67d1c71ab9c451ff9f9f9dd7a22ecd47705d82f` | 0 |
| core/src/banking_stage/transaction_scheduler/transaction_state.rs | 8635 | `b75bb90a2e9f8715b0df794c09d09f84f49cd3f05c5af41a22a6dd7be5894537` | 0 |
| core/src/banking_stage/transaction_scheduler/transaction_state_container.rs | 23777 | `e5ccba99e2bfe44b269a55a70229db4391ebf09c789e53484c444ab315174c77` | 0 |
| core/src/block_creation_loop.rs | 82412 | `9d6c05caccdb7e53b4b260ec95fea64f0d53753aa54b3c92577e135b11c44a88` | 0 |
| core/src/block_creation_loop/rewards/certs_builder.rs | 7494 | `9ef852377cbc9d347150f48601b686b1437c5d8d6b26caa59793e77c10ef7b1d` | 0 |
| core/src/block_creation_loop/rewards/certs_builder/entry.rs | 13463 | `d7ad60e37c4c351f81237c83d134a55b5a48f9788cf92c9a222b694fd97b04e6` | 0 |
| core/src/block_creation_loop/rewards/certs_builder/entry/notar_entry.rs | 8563 | `70c9bde005781090f4587431271b051acc00f0cdb920e98cd1c789d5894ca998` | 0 |
| core/src/block_creation_loop/rewards/certs_builder/entry/partial_cert.rs | 5487 | `75e15dab31ed15055419af7d0fd2b9f33615000961420ff5bd213f054c4be176` | 0 |
| core/src/block_creation_loop/rewards/certs_requestor.rs | 6028 | `e7aa5d9a78a4c436aafbb589f0df3e0e5e41cd61658f9696391211a04b75dc86` | 0 |
| core/src/block_creation_loop/rewards/mod.rs | 125 | `f3c462aec541a67c8ed6c8203076b7880545690a06a471c882df52c9e27c72fc` | 0 |
| core/src/block_creation_loop/rewards/msg_types.rs | 1627 | `8e50e090f1539a0f90efd61fcb0f2d34649dfc13dfa3be15b126b1906fa07cd4` | 0 |
| core/src/block_creation_loop/rewards/reward_certs_service.rs | 3863 | `a221848ba2c7189b49f6d13b5a0f1b03c5995c8280c57a6a78d6babb2bf58f1c` | 0 |
| core/src/block_creation_loop/stats.rs | 5918 | `9ac58f4a40ca2d0212f235bc76bfb06f326ddb53c6188cfa25621934795644fd` | 0 |
| core/src/commitment_service.rs | 5301 | `8648ed5e015b07be7fae7773c7f70fb65374fac152ad1d2458c49ee001b55c72` | 0 |
| core/src/completed_data_sets_service.rs | 34965 | `2f00ad24b4f50e494ce79c1928bc6537ed7315d0470641e30ee032b98e57f9c7` | 0 |
| core/src/consensus.rs | 79 | `8f013d3ff3513759003baca062d9f1d0abd5d80941eae02d2fe5376c3227a31a` | 0 |
| core/src/consensus/heaviest_subtree_fork_choice.rs | 35573 | `1a4055ab9881279fc610b398d7f19dbcf9d2f7c7955b45956c4f40dc164a37db` | 0 |
| core/src/consensus/progress_map.rs | 3884 | `ab17f6188cfef12de5250864f5c0b14deb952b02b15844e64ac8f5bfe43180e6` | 0 |
| core/src/consensus/tree_diff.rs | 1099 | `aca5d3f3fecefc8982b338f9ec4cea080705b3e130b1975e9eb4aeb0da03a7c4` | 0 |
| core/src/cost_update_service.rs | 4825 | `c21e11ca3dc14d42f8c865e3965e9509f60914a6e727d8322f0c8378e31b06f0` | 0 |
| core/src/drop_bank_service.rs | 1621 | `f5014bf95c5a30dce8eb7279e70ee4f3e6f730f3fc3a07751bb11bd430e32e26` | 0 |
| core/src/epoch_specs.rs | 4836 | `c957336ff9f323c0332c16c291d506e6e09fcebef1f99a0a2a2b02a916ea107c` | 0 |
| core/src/fetch_stage.rs | 5760 | `e2c4d166b5d513947a090134ded6f7d7d363982d0b5d91d4c59dc259b36fccde` | 0 |
| core/src/forwarding_stage.rs | 24848 | `0f6d004ad286a026591213bf3ac21131758617155c320ddee5c6030cd302a7b5` | 0 |
| core/src/forwarding_stage/packet_container.rs | 3519 | `da6a2dca3e8b5736c871546746c6f651ebaed5645be603cd17dde60182fb8357` | 0 |
| core/src/gen_keys.rs | 2343 | `e5f6c809b06b968d14f0a8f2bbb6164ff3fcbca754f4d8beb641320c14c47dab` | 0 |
| core/src/lib.rs | 1356 | `85b5c7273d6d844dd7ae67c1a12e4e864dfea79d59094f9a8894b479c1de0079` | 0 |
| core/src/record_channels.rs | 20527 | `6bd2d402346926aad3906ffb0fee78d33f629b78d7ca163f18ca35ebaf176a72` | 0 |
| core/src/repair/block_id_repair_service.rs | 78134 | `86fe70aa1a9ad55de358ed894887d0d2947b7f25e9da22c2880c38ce7607ee0f` | 0 |
| core/src/repair/block_id_repair_service/stats.rs | 2961 | `07438bb92a2e6e665f04c2eae09ee9770649015374cf6c833dbda55290124940` | 0 |
| core/src/repair/mod.rs | 465 | `35c22318743e7437a9b43008917d1a1144d02bcb9276f7cd499c970b75cc0275` | 0 |
| core/src/repair/outstanding_requests.rs | 10527 | `a83262be078f13d78e70f1f2ba38d3d24590c9f901e2c21c13146807a32cce1c` | 0 |
| core/src/repair/packet_threshold.rs | 2362 | `b62deb31e5c6770e9633f9a1d93293d5fb8419e537ea5c383817e732d8ebfe2d` | 0 |
| core/src/repair/repair_generic_traversal.rs | 19387 | `719c1f6538589401987defb91839f144cb0b8f8628f22ef302ed75b40dfc5459` | 0 |
| core/src/repair/repair_handler.rs | 15623 | `00fd7f1a16916fc1ea658e36700a337fa19e8bca0ef441eda2826f53a2fb4b98` | 0 |
| core/src/repair/repair_response.rs | 2900 | `968a9db92af34661ef22eb70fc21326bb938655e96819d53a8938723ea558272` | 0 |
| core/src/repair/repair_service.rs | 62839 | `538d0efa6f9801c6677818c8e5ecaeda7124cec4457216e0b24802e078ee26af` | 0 |
| core/src/repair/repair_weight.rs | 62923 | `525530b796ee4b35b2e11a9d81b236373997f29333459f3ed3207581c95dc0a6` | 0 |
| core/src/repair/repair_weighted_traversal.rs | 26385 | `48dd1a824f52d5139492999accea5fdd9fb44b1068a3ef6c96a6cf06adf7e96c` | 0 |
| core/src/repair/request_response.rs | 168 | `a1a5fb8ac315fd28bfe27156caf6dcc7808589d2babf99a98ad64445b1bd5bda` | 0 |
| core/src/repair/result.rs | 1137 | `278a4ac26a1d776bfba39b1e6103c73669a6fa7113e9ef1347ab4d9ebafd48d9` | 0 |
| core/src/repair/serve_repair.rs | 135765 | `915814b00a2064e4b2623bf99859688a9ee25527afcae4af1045e1fbe2d20d71` | 0 |
| core/src/repair/serve_repair_service.rs | 3523 | `1ba5f97e8328f1cbf6f3b3e4797ed2cbbff67133f198089a053279fc9d946d43` | 0 |
| core/src/repair/standard_repair_handler.rs | 1874 | `60f18b4fe5ec5437b074500a833a7740912ae779c3894b6f9cb515549b8cde08` | 0 |
| core/src/replay_stage.rs | 102552 | `beebd25e6456f7c0d47de1f6c90e66e1405f3828d33090c7033b835950c51584` | 0 |
| core/src/replay_stage/dead_slots.rs | 9483 | `72950dc40f19d105cc56352570872be082e6c028b7365f5249f2dd98fd8c8d35` | 0 |
| core/src/replay_stage/finalized_chain.rs | 18706 | `3d68a967fe30a6c07e0fbce63528fd00c017dfb2bed7a9e3f0b9b45f269de4ab` | 0 |
| core/src/replay_stage/update_parent.rs | 18250 | `f205c07a400966d8b3635aed35f06e35a48aa1d40dcf42b4dfc94a99f5e6ba32` | 0 |
| core/src/resource_limits.rs | 3927 | `a55bb0615a49caee7bd2124cc6f06aed61378d394f71021b0ac7cb611d26571d` | 0 |
| core/src/result.rs | 2458 | `8c20c4311f1f02ecae92c4daf87c09b2e30ba1b89287c517ed5502a802803932` | 0 |
| core/src/sample_performance_service.rs | 3425 | `46f7010aa00512cc8f96f7e3455867e75e8dc85d284789717d948780d326b5e3` | 0 |
| core/src/scheduler_bindings_server.rs | 1031 | `4fe98c19e7c63f0e1296d0098f5be288cb49586da64d295c7a22bbc0973a2aab` | 0 |
| core/src/shred_fetch_stage.rs | 10593 | `b8ddfe7685ceeba9b9b2608703b2ec524562f793683c01b9714849ab585bdd74` | 0 |
| core/src/sigverify.rs | 9995 | `e1f3e8045d513d3a1c232bf58d5a1a361b68f4881b544f5970db83794f28ab66` | 0 |
| core/src/sigverify_stage.rs | 15223 | `b80b538ae102a9c6e110bc88e5209b05460d03efa6a7f248baee2cfe1b4ad999` | 0 |
| core/src/snapshot_packager_service.rs | 16957 | `b96bd5abc5c1e282e700212e5397d97a43631e9d26e4bb80b2518eaead7bb331` | 0 |
| core/src/snapshot_packager_service/snapshot_gossip_manager.rs | 6171 | `367f6e3bbb776c3a31000f6e9d235f56ed23219461bb4317f563700a19d5b1cf` | 0 |
| core/src/staked_nodes_updater_service.rs | 1514 | `9781e90bb229ac2ebbdf7106c563302009671b174ef753dd90b3b60caccd9309` | 0 |
| core/src/stats_reporter_service.rs | 1468 | `34167217de06557325d228c4691031a08297f3bd321ba57ef1511dafa08f4d96` | 0 |
| core/src/system_monitor_service.rs | 53524 | `7199fa3cc654a693582877dd05ddf6bf1e1646c8e505d8e3400705df576ff090` | 0 |
| core/src/tpu.rs | 12629 | `bf4c29d96e642e93c186d49bb1450da5b8155fa9f3a378948bb0494438bdf55d` | 0 |
| core/src/tpu_entry_notifier.rs | 9609 | `3eb0e2745dfe69ec41bce481fc9ed725b4c692a668fb6f173c311c7a77413ae5` | 0 |
| core/src/transaction_priority.rs | 8129 | `f52bd8b18feb30c24a8297d1ec4d2bafaefe3836c803ded7941138d7af29c735` | 0 |
| core/src/transaction_recorder.rs | 4129 | `fb4e45b1c26a1a7a580d50b5173e75c5f86565a199d3c6ec852bd50b5d57cc90` | 0 |
| core/src/tvu.rs | 33053 | `82e2449c02b367a26ec37b72b7f6135e1a6bbcfbe9828f2e3d380d39e311810a` | 0 |
| core/src/validator.rs | 142383 | `a10c431f33a9917676ae0473b164c514f6c29c34f8c12e716e6f0cc7adf29613` | 0 |
| core/src/window_service.rs | 50761 | `41db08f05c3fc5db02cc0392616a9afa2ededbc450d97acd9f9bed10633131b5` | 0 |
| cost-model/Cargo.toml | 2343 | `06066d4117e8ffa6a5028262d5f01f8520409c310c9475fe55bd0325dc513103` | 0 |
| cost-model/src/block_cost_limits.rs | 2220 | `77e24a3e25eca88da8d6e78bf18a48902614becf4fd2cc266036eb6a2247a54e` | 0 |
| cost-model/src/cost_model.rs | 35831 | `b1a7e0606a0029312cf1a0db10338ab1c1d468e090b2725745e06ffbbff45acc` | 0 |
| cost-model/src/cost_tracker.rs | 44322 | `3182267bb83b4991052d05680369cea464fad1224d564e3852bbbb8b43c1b03d` | 0 |
| cost-model/src/cost_tracker_post_analysis.rs | 332 | `64dd1f1e0f445f9a225a81b5797dd702f38eea505f71d8ec7ab0c7e975a303f6` | 0 |
| cost-model/src/lib.rs | 236 | `a92b876d793e0b596c4edfe9505c2e479fe25378b2bee3aae83afda7614cb955` | 0 |
| cost-model/src/shred_limit.rs | 507 | `e5289c46368db74b6484993a602cb323bd3f90738cf8a3dd86e401101651710e` | 0 |
| cost-model/src/transaction_cost.rs | 5189 | `2db593aecb186ddeeedcb3e5322d41502c7aef6c9241b1fb2a089bea0a27d97d` | 0 |
| cpu-utils/Cargo.toml | 487 | `eb1639fb6d0f38daf833024b1be30311c0f8a1e510147ba39e8f2aa2068367f3` | 0 |
| cpu-utils/src/affinity.rs | 4005 | `669ca7a61afc53488a72d1c5778eba1b431583fcd0d1756def9e7d6382dee0a5` | 0 |
| cpu-utils/src/lib.rs | 677 | `cd718fc98fa9b564997aadcdd11ca448b314bd2a3b46cc508c3140d6afba552a` | 0 |
| dev-bins/Cargo.lock | 256638 | `ca03deca3187c1cc5b4ff28e29e0a5cdd95786814c30fb7025f3a4e1df7aa25f` | 0 |
| dev-bins/Cargo.toml | 9041 | `1b08a811ee91d8eaa014adac1915bbac235d92c450165ab23464ee93dae176f6` | 0 |
| download-utils/Cargo.toml | 968 | `78090dd127953a228b9f2bf4f0e156c8beecfba2e7ef9a55c8328e45a018cfae` | 0 |
| download-utils/src/lib.rs | 3983 | `a651db8a91b7fc60419cc0ff7db3c51fca4fca4667c3616ea03a73148f1768d0` | 0 |
| entry/Cargo.toml | 2547 | `5b2166b0fd255331477a73967c3ea373381bbcd438654183adf7156c6885d224` | 0 |
| entry/src/block_component.rs | 32228 | `be70aa4809fe35af3b12ebc7a4872f84572f76983ad7448831301c3819a54f45` | 0 |
| entry/src/block_component_parser.rs | 19757 | `b0d78601b7fa950b085d79a5621fa76954cc217afc19d61158293106cd7390d5` | 0 |
| entry/src/entry.rs | 48290 | `c29c9614b63219f7254193a807f3dc6add3ece053cb09ee9dc9a11948fa3ecfd` | 0 |
| entry/src/lib.rs | 194 | `dccc84ac9131fe69f95b15cb81ce85ae886c4849dabc0d861f6eef280a7a7f62` | 0 |
| entry/src/poh.rs | 11762 | `fe90218415fa69912a43e270e3de71edeba70488a15bc6f07669e5c53d341007` | 0 |
| entry/src/recorder_message.rs | 1685 | `3b7591098d311d8aa6eef75fbb95f073e31982d37065af976ff143a048b0c768` | 0 |
| event-types/Cargo.toml | 673 | `afac11368f22af597bafdaf056e2501c7bc2470ec4cd7459004d655f59b156b1` | 0 |
| event-types/src/lib.rs | 1030 | `1f69920acffa3c4b7a670d36df81505d7af9b7408957de43453b53f08b15e45d` | 0 |
| event-types/src/replay.rs | 2305 | `f31f6a1625751b69c60f4aca2c1347d4cd4cbaca55046a8f8075c5ed0b388e2e` | 0 |
| faucet-cli/Cargo.toml | 951 | `d54130ab7961b2606691775daaafe6798898d139fcad8b1c581b7fd737560bba` | 0 |
| faucet-cli/src/main.rs | 3601 | `d8d1da70202aea5409cce7d1f2efa1fe168f246a59aff73cdbc4e230938d426d` | 0 |
| faucet/Cargo.toml | 1539 | `8cf119eceec0360425695f48e319af7f423ac64ddb5d5264df4b2905e08aabec` | 0 |
| faucet/src/faucet.rs | 24766 | `e45f5c2e62b4b270b890551797e49faee58006d063bab2f710f09905eaeaa4bd` | 0 |
| faucet/src/faucet_mock.rs | 647 | `3ada732b5883b95226a07e1f78b1d415089218565da5452f155faf7e0ce95674` | 0 |
| faucet/src/lib.rs | 77 | `24c72f881a3827cac5a2d1d7c8a7aba7755996048f5ad43aef39cfb58f9f5106` | 0 |
| feature-set/Cargo.toml | 975 | `23cc0e261088376acb5e938c0730cb29f3114be1241f0ea63bda3b037ccb26f0` | 0 |
| feature-set/src/lib.rs | 103292 | `f948c20ec656f68276246024c1b195abdfabb67fc309537d90abc77d2bdca930` | 0 |
| fee/Cargo.toml | 710 | `6b11c45513f9d2385243056090e85292b7b39c48311d469b49afb9248b997f29` | 0 |
| fee/src/lib.rs | 3837 | `ef2edccd6b5a4f8095e8473eb0ec0cc5afff3e60c07493194c95c10780ef1349` | 0 |
| fs/Cargo.toml | 1057 | `092f67cef5e9b196b9e6e534319633b61844220259d07114f4665cae10ab17c6` | 0 |
| fs/src/buffered_reader.rs | 35513 | `febd22cf2ff2774d34aa27b1761f29a697ebc70f9d8d1f519df6fc21f0e9ee4a` | 0 |
| fs/src/buffered_writer.rs | 5406 | `1b2ca1eb1b268fc70781907d3c1743f141b27e0a62c3dc21a086505657a9973d` | 0 |
| fs/src/dirs.rs | 2128 | `98d23be0e309e3c18b5f6c9cbc7b67ed0a4f73487777347417215f7545f52dfb` | 0 |
| fs/src/file_info.rs | 1178 | `901f0a94fceb9da6fd02cbd230a1d9930db7415067db7be3609b0b176c7159a9` | 0 |
| fs/src/file_io.rs | 26722 | `dccf2373493eff2d83bef8b74467713f5d91fc92fdf0f43d7508d9609ea9f3a1` | 0 |
| fs/src/io_setup.rs | 5420 | `544ef39d6a81f439160530a66bad380d83f3fe6984e280b4e3ef512ab4465197` | 0 |
| fs/src/io_uring/dir_remover.rs | 7651 | `ef587b093102029651d0c53bd9b033d6459a4bea177b1caf106922182f33c5b3` | 0 |
| fs/src/io_uring/file_creator.rs | 37462 | `2d6fecc64d112edc4bfbb9182589f01e4fb089af06103fd2a337c5d7e8ea5235` | 0 |
| fs/src/io_uring/file_writer.rs | 9143 | `3790f5fffd5feba3498dac93a9bfac2c9e569cff2783839f5507a6d7c06b6de0` | 0 |
| fs/src/io_uring/memory.rs | 5270 | `a483779f414ba0df114d1a4ea7c4e2b0e0916815ae1d871ea026dd694c2ea796` | 0 |
| fs/src/io_uring/mod.rs | 411 | `d6507ced76c0f0a642a9300b12a2a5bc0cd888abd807a3dec493db803ddf814f` | 0 |
| fs/src/io_uring/sequential_file_reader.rs | 50232 | `e132e8b5955a18d7fb3b9a14db910ce2ad1a2dbdacfdbfffccdb3fe97915142a` | 0 |
| fs/src/io_uring/sqpoll.rs | 1551 | `cb02c390ec56ada3ae6a57d3292b5a981c56bd97e9be3db52a684f1ae71e8b71` | 0 |
| fs/src/lib.rs | 612 | `510a76250d4a05d974c4075778f67aae8ad5ee3e55fe98f95d604a1b70759cb0` | 0 |
| fs/src/metadata.rs | 11132 | `234ac176866eca93ffeb9f32fe2aa2f0459479c192d7bbd8fa813e6a7803f6ab` | 0 |
| genesis-utils/Cargo.toml | 879 | `077ed6aa6b14657e100707585df618c60b050f918d96638ca9799c21e4a484c4` | 0 |
| genesis-utils/src/lib.rs | 4124 | `ef08612e8c6396d3ec6c33ffa37b82921a56a4977e5c51d96debbafe61bb00fe` | 0 |
| genesis-utils/src/open.rs | 1298 | `85b6338da480abee7e787439f2ab963beb7523e78ef2f93f43dca4cc7aaa01d6` | 0 |
| genesis/Cargo.toml | 2763 | `cdc4703983d87640d4665f9feddd2a760f83f1ec355c095a48da8b6a278fd561` | 0 |
| genesis/src/address_generator.rs | 681 | `318b76d1deffe694aaacdb9ddc160cc4672ca6e315a97640082f955da96ecfb6` | 0 |
| genesis/src/genesis_accounts.rs | 10734 | `0e6b134ab523e7339c6d2be513d5d8b0f372856a7807f6916ef0502a243aecef` | 0 |
| genesis/src/lib.rs | 971 | `02c31c1bb09ae1355c6536946bea4322dcd9b6549114a02a0b8c94480f2b67bc` | 0 |
| genesis/src/main.rs | 58150 | `ece42d10bcafc76e3bb53523c41ea14d57c09882ac7c5e778981c1e5d8e31682` | 0 |
| genesis/src/stakes.rs | 12046 | `d8ed06d81c6dfc9a3824882782169eab192e098e30d6cef94c6020298a83595e` | 0 |
| genesis/src/unlocks.rs | 6662 | `ea18b4fbb6abc3ddbb9eaba5515c185118df229955059445082d8e633528c50b` | 0 |
| geyser-plugin-host/Cargo.toml | 972 | `b592f3e2b1315ca37f11a1132c53d18fda5b365b2f74d46a1a54b713c622fd6f` | 0 |
| geyser-plugin-host/build.rs | 1323 | `e0a15dc8212e6a6b66e847dbcd31a8ccaa206af136db0ee3add7ba0191dfccb4` | 0 |
| geyser-plugin-host/src/lib.rs | 24181 | `a432653b6348491629c84b18b4eee1d1371eaa5bac81f1fd86bf374a0391e200` | 0 |
| geyser-plugin-manager/Cargo.toml | 2361 | `992975e709560a5e1635a11dd4dfab953819d0f3770f9a0ca8cde02e7fb5e8aa` | 0 |
| geyser-plugin-manager/src/accounts_update_notifier.rs | 17235 | `693f8af32b78b2edf975d71bb6a14c97daf21fe5783fd81708cd27e57afe18c5` | 0 |
| geyser-plugin-manager/src/block_metadata_notifier.rs | 10683 | `bf838a5812be3e4a229f68424df770e306ed97b3745ca68386d7dbab2d04f8da` | 0 |
| geyser-plugin-manager/src/block_metadata_notifier_interface.rs | 746 | `c3bd0d0a9a54c82b6a47bd8b0688b120c5a9d465050a1f5ae1570ecd690810c8` | 0 |
| geyser-plugin-manager/src/contact_info_notifier.rs | 25942 | `b075f884969bb8ce96e17e329d6249b963fc41e46f3c7bee41f51eb954aadbb2` | 0 |
| geyser-plugin-manager/src/deshred_transaction_notifier.rs | 4307 | `4b4d20dfa177ccefb46903d10b99b7b1d0da92f5fa8447f6dadf2b06de2cf33b` | 0 |
| geyser-plugin-manager/src/entry_notifier.rs | 16075 | `ec99464cc4b3518177889ccfbc97cb0786f891db83654c58f50126f67016ffaa` | 0 |
| geyser-plugin-manager/src/geyser_plugin_manager.rs | 33480 | `aaf0a78587b8e79f9993d2e1fc6f9a2f901109810d5f8d0f1909591437a2887b` | 0 |
| geyser-plugin-manager/src/geyser_plugin_service.rs | 18619 | `8225dddb61c834433d47022ff783e2775c8196741ca0aa4bc6c55279ba609680` | 0 |
| geyser-plugin-manager/src/lib.rs | 508 | `1498e3784fa5ee6a324f62422c7147c08de6ec9171ef939486a26b74596711ac` | 0 |
| geyser-plugin-manager/src/slot_status_notifier.rs | 9876 | `9c7233826b1cf22cbee6e9bcb95d30067ee05d93a824536eabc270d9a15bbe62` | 0 |
| geyser-plugin-manager/src/slot_status_observer.rs | 9399 | `b4cb57708f32e7094bf62e405dba42d5adacaa07d0bbf31b4379a0a85fcbc2be` | 0 |
| geyser-plugin-manager/src/transaction_notifier.rs | 19972 | `a67f89c2bf86a66699dfb9add04bdc5c6cf94d51ccd054a0960d9f6460844442` | 0 |
| gossip-cli/Cargo.toml | 962 | `014f8deaa071466e3017d0e26bcf5542e6a3fc66bf54073d06b9e2100989ccd2` | 0 |
| gossip-cli/src/main.rs | 14608 | `af38ee45450c6a49cf37d8cd7ffa8e61fe0613e4b66f58f6ae2e7db586c6216a` | 0 |
| gossip/Cargo.toml | 3790 | `01f621c7064f2c01dc1acf6af7e37cb81f6f724bf96e5aa47c0ebab3492d01f9` | 0 |
| gossip/src/cluster_info.rs | 140802 | `7752436d9a72cef3b12801a05cabeaa6168c6a50ac8d7a01d3061747183ed4ba` | 0 |
| gossip/src/cluster_info_metrics.rs | 22031 | `ac67e67809d72370d6e48873e3d32cc92ebaf97a7765729fa78dc6c4ea212c25` | 0 |
| gossip/src/contact_info.rs | 41007 | `75e4ed24fe538a6a0a35c7220b68e706561e24863cbd60d2f35fe4a5c6edf5e6` | 0 |
| gossip/src/contact_info_notifier.rs | 8634 | `95e65fc3ecaf6be1f0b7d260578e5d1e0da5467b32e0579de33349967f505f8a` | 0 |
| gossip/src/crds.rs | 68390 | `397d78eb0de314b5a3e2b8578dd0025c1487ca0230743e78e8f4f2fd8264b7f1` | 0 |
| gossip/src/crds_data.rs | 10571 | `78572d228716688686ec24a7e86b26634b866b8eeb4f1969577aa75a2aee31a5` | 0 |
| gossip/src/crds_entry.rs | 3671 | `0a6714dd9fffeb6ba2753d92ef4476794acca0c424ff38545e59a2c852c3f077` | 0 |
| gossip/src/crds_filter.rs | 974 | `2457da656faaabec3982ce1b36ed85447c6abde6f725b67c640c125df03c0c42` | 0 |
| gossip/src/crds_gossip.rs | 15497 | `26a1afa7c0d22eceba7c69942b6eb634edb4c2d4288499d22b22c1daec4aaad6` | 0 |
| gossip/src/crds_gossip_error.rs | 175 | `fdda087f68756fcbeeb92d9825cdf9ebded3404cd1a3909261b9dd6d9c12255b` | 0 |
| gossip/src/crds_gossip_pull.rs | 58833 | `526da726c6d85ca97bdaca9ccbb981e63b5c7b5ca8385ea5f6e9cfc27682b08f` | 0 |
| gossip/src/crds_gossip_push.rs | 23484 | `0c41c8862e3c7ca4be24806c9a20afb9fd0c5e5b000d1599172b71a42f1c10b1` | 0 |
| gossip/src/crds_shards.rs | 11735 | `f72812e1e6df13596daa985fc66db528252dae9706ede4b5a41276e52a3d554d` | 0 |
| gossip/src/crds_value.rs | 15538 | `fe21331facc0d3e79a38e041259aa3f46a060f73bdc48efb789396ea560ca05f` | 0 |
| gossip/src/epoch_specs.rs | 253 | `8a2f8631d67ed5dd0f2a1547bacfcd603071b48d60698c84988450090e451610` | 0 |
| gossip/src/gossip_error.rs | 688 | `365b8c4016a6d5ad0f4315f160feacadb16ee5fde7028803dff10d5f95b23666` | 0 |
| gossip/src/gossip_service.rs | 18385 | `aa7c19a420ac64c70a0abcaab08377401b4381bf671c952c1b7d77965738196a` | 0 |
| gossip/src/lib.rs | 812 | `c7bf73263f2ed9b8284fe29b50fe259d14057deefa80aa921f96ed94eea8467a` | 0 |
| gossip/src/node.rs | 13499 | `94728f13914fb36652a1d1c6f47fbb6f166ffef9b3826232981a3894e187b4fe` | 0 |
| gossip/src/ping_pong.rs | 26529 | `ffdc8b39ac850e2a5b668ec3e1e42683f78e26de1026479f4fc48ec51833ea1d` | 0 |
| gossip/src/protocol.rs | 29770 | `e0cb43f366e2ca1f49ca7fabfa1508d02e29c5ff644562397b12de6cc0509117` | 0 |
| gossip/src/push_active_set.rs | 13548 | `d09f807e7b39dc777ab8ae624284848158681c1fb6f7e0fe3a9ce454adc4db52` | 0 |
| gossip/src/received_cache.rs | 9227 | `bd2358387663d73cd6538821688b8336296425846bc97457238cd1c85ff7ab9c` | 0 |
| gossip/src/sigverify_cache.rs | 2825 | `4850b718bc0153b6000bcfef5f52449984ea39a332e59db8133feea46bd1429c` | 0 |
| gossip/src/tlv.rs | 6920 | `9dc9bf7934d9e1003d816ad5a4b38d5d8541c9317c72c3abd6ab5b7dc9fd2704` | 0 |
| gossip/src/weighted_shuffle.rs | 22304 | `a7baeb394cf394ff478dc41316bf9d91ce1c8147ec7b5737fee37ff1ee56059c` | 0 |
| install/Cargo.toml | 1456 | `16b08bf0025d17c4ddcd95818967ee4b7c133c709a66c3aaf7139f3081b7e447` | 0 |
| install/build.rs | 113 | `e7a36e6991810cea31c9b47dfbb4575129ea695e8dacaa9d2dd93ed15c3c3642` | 0 |
| install/src/bin/agave-install-init.rs | 731 | `3022e7e376d9bf0441da2797a535c85fcbbb349f79e350e61736c6345b93ce7e` | 0 |
| install/src/build_env.rs | 41 | `e3276320a12d8302398f299414b6ed47e91bb353dde3f1df85e2ff45fbde869b` | 0 |
| install/src/command.rs | 35734 | `2c1b86df24ce64ac5af733288de7b3345a4d535f56208ca9d2d9e1a959421074` | 0 |
| install/src/config.rs | 3103 | `780e1ceb3a004b9271e252d2346295e9b3f7b366bba7ede94e8a7756b8c12660` | 0 |
| install/src/defaults.rs | 490 | `ff3a8d7d961724e4ba3fb49f253e7a4cced4066b44ceac692a0ba8dfb7133c2a` | 0 |
| install/src/lib.rs | 8505 | `4a3a169033dde34150253b25f5d471d589443ffe3f5a8bea9c9a6d4d6b76bf3e` | 0 |
| install/src/main.rs | 62 | `7dff33906e15cf09e2145206ffcc1445068825b5679b4137bd6a6d5e79145460` | 0 |
| install/src/stop_process.rs | 1978 | `25053140190e710d39f5c90dabec866ca7ec80da81470093e0e42cb33ef7b570` | 0 |
| io-uring/Cargo.toml | 742 | `c9c9ebbaf8df6cf3ca85e053c5c9a1f372a9087621af2b2ed85a0d02462c27f1` | 0 |
| io-uring/src/lib.rs | 1166 | `546eb78c4de482f6fe7ff3db8895d2fee62dec271636a3989330f68b5a1516ef` | 0 |
| io-uring/src/ring.rs | 13558 | `b7b265ca0e4849188308b07ab781df6b2c55ec9ca522a654aa10fbf8da0d38c8` | 0 |
| io-uring/src/slab.rs | 890 | `99901dd51a5e8ac2770a76819c7830269c2dd7a8ca869c20071f0b730b1fd526` | 0 |
| jemalloc/Cargo.toml | 942 | `62fc22bb274b6723cac736c099739905bc5f1f33c69fc1cf25cfa1fb00a2fa12` | 0 |
| jemalloc/src/group.rs | 1160 | `4b372bd8da56f74036ec8ec134fff06a6b517ba0f70697a73848f0fc78b92359` | 0 |
| jemalloc/src/jemalloc.rs | 20097 | `63e67a95379f5747ddae768672fa96f79d189b81445965b9669efa886d580b77` | 0 |
| jemalloc/src/lib.rs | 624 | `7f8e98b04e85ef3633a95132afd805588e544f69a5d2051052cda391b08d90d5` | 0 |
| keygen/Cargo.toml | 2022 | `907d23e7cc9a5af2d628a60db85ef18e2f06778cfeea5e1137a52357f6f8a744` | 0 |
| keygen/src/keygen.rs | 52946 | `955273a8fc96b732fde18652ed6567e71b21c6ebba2e39477a94d16719b22a79` | 0 |
| lattice-hash/Cargo.toml | 962 | `b115f759433175e3bb61b4dd97abe45b14e0fcc2062b8206d886e36f42eff95d` | 0 |
| lattice-hash/src/batch.rs | 28158 | `2f2fc68abbecf2982bf036f725fac99ed67a509ed35dd4b6cdd990bbd263ac4d` | 0 |
| lattice-hash/src/batch/arch.rs | 28261 | `8ecb6de7eac1704618acd8b470182f4167c260448bd13df8770df0d7909590b6` | 0 |
| lattice-hash/src/lib.rs | 72 | `81a007868d0bece4ebaf17a69e23ae70a4b064579d333397b3cdd9cb415da4aa` | 0 |
| lattice-hash/src/lt_hash.rs | 29858 | `fd631e4a9d6decd7520480b935e0dbbe58d892b3e6fc467ad9f3637602c358f2` | 0 |
| leader-schedule/Cargo.toml | 1171 | `fd57a37a9a098997a42cbe3b632505db5b460a4e62a2bc586ce41c2af5d127e7` | 0 |
| leader-schedule/src/lib.rs | 10467 | `6aa58c63955e13e7a7ed21025e1b7746c46d1e8e2aa151c0f5380fcd8b4f9a8f` | 0 |
| leader-schedule/src/vote_keyed.rs | 16444 | `c1ec5d979b9d59bee43482a9792811db8df0cc0d4ae597cd6c1391785debe597` | 0 |
| ledger-tool/Cargo.toml | 4252 | `47548d2d6fb71e00253e30c281b9694413040b8e99c3d2f6c3613e2a792087c9` | 0 |
| ledger-tool/src/args.rs | 20516 | `7a4e17ebb7c0f1cfe39cd9ad033b38f57f5e4bc1027200910fa840fd4cc49b24` | 0 |
| ledger-tool/src/bigtable.rs | 81951 | `0088f44f745034251c879becc5d28a2ef681a128bae14f4d67aedf3aa9fa6a85` | 0 |
| ledger-tool/src/blockstore.rs | 45561 | `39dce0705b372803916046cf9bca1d0f3c31259bb9e3b7a568ec660f46da54f6` | 0 |
| ledger-tool/src/error.rs | 589 | `76f863a58a25a8507c99e13f283bf5c626b3123c42043fa98fb8235f02f80f5e` | 0 |
| ledger-tool/src/ledger_path.rs | 473 | `3d84dde0218c8f8992d3b0d5a334df4ab50bf86a44fa2e4f66f2e9011c8466e9` | 0 |
| ledger-tool/src/ledger_utils.rs | 27911 | `98b930f0cd372756a2bbc516e95183b79f7caee90cd98d10d3989dfb1ecd179f` | 0 |
| ledger-tool/src/main.rs | 138190 | `a37b9d9b7b61957939257b304303448b9c495839d940d548f2aad9feb06cf8b1` | 0 |
| ledger-tool/src/output.rs | 43322 | `6c41bc2a672218eaf324116cc754a4b55c5492ca770237885beafa4cf3911247` | 0 |
| ledger-tool/src/program.rs | 24172 | `96f990f638f68d3715fe19cd0885d22f1c2e5ceb264fbacf021ba9439f862a9b` | 0 |
| ledger/Cargo.toml | 5985 | `aa21ff10da8ce77cb25253ae43d8063b4a9751640a007dee54b859857b7ffa5b` | 0 |
| ledger/src/ancestor_iterator.rs | 5513 | `a92892b2dfb4ceea6706817caab1be689de6be93a02f40d555377d32f5b4ba06` | 0 |
| ledger/src/bank_forks_utils.rs | 11772 | `8018192cbefdb44ab77916bb188267ec68f0c3b043c217699f8d1a565fb6e1cc` | 0 |
| ledger/src/bigtable_delete.rs | 1660 | `2fc802bec757d8856ecceb58932863b3db8e2511dfc84a13e8433ffdf8ada126` | 0 |
| ledger/src/bigtable_upload.rs | 14910 | `3d92d45084e5712f634d59ecdef5a9b87a4f57b29d8f5699be7ede7e5a269cbb` | 0 |
| ledger/src/bigtable_upload_service.rs | 6693 | `b0014457a2738dc3cb9710d84272fb55929e1ea97b48cf199b1ce3f4a35db66b` | 0 |
| ledger/src/bit_vec.rs | 37735 | `cb4591df30cd2a3d8bc9ff7005f7564be96c1d5293de97a941ca27c1de181851` | 0 |
| ledger/src/block_error.rs | 1265 | `25fae5c2d466897c162129c3feccf5692887ca11df6a190078afe31af71bc528` | 0 |
| ledger/src/blockstore.rs | 303301 | `cae0014d37f01e5b963dfef60773a92eda0e9253843f5a1552d2a247b2773f3a` | 0 |
| ledger/src/blockstore/blockstore_purge.rs | 68833 | `ceadf667eb7f526fa9f377d58d5c4e178d0feca74612c0d9881e2501d042f370` | 0 |
| ledger/src/blockstore/cleanup_service.rs | 24642 | `e9fb44b78a8757d7f4e4001442719e40b5af52a5dbc9bc2b3012f57fdf854826` | 0 |
| ledger/src/blockstore/column.rs | 29726 | `aeba96642ae87d9079ea3544061f323565b8c52bf9b466bfe6b51aaba8cccb1d` | 0 |
| ledger/src/blockstore/deferral.rs | 7688 | `aa5cfb80ab27e6abbb7a2a1760827d9fb84dee48e494dbff0327b6373ab5ffd3` | 0 |
| ledger/src/blockstore/error.rs | 5160 | `add5043d97a2e5394997bc0b3aa17e45e48213ae9366bf6f8d072c2c6d1083ef` | 0 |
| ledger/src/blockstore_db.rs | 53253 | `94e9e3d120d98d062607f977e23eda475d93f75a4479c892d6a52a99220efb97` | 0 |
| ledger/src/blockstore_meta.rs | 46200 | `faed1786f56af00795e6d260a16bca868d0e44cc4e9514cb65d9f51a5ffd508b` | 0 |
| ledger/src/blockstore_metric_report_service.rs | 1744 | `3f59e4b6aad591a92c343698910605b73d7623a8ab839654d6bde282115dc519` | 0 |
| ledger/src/blockstore_metrics.rs | 26121 | `8c230ade809e5e5e48766d0ef6280bd5612c8ec695a3ca0a4f84f9d6df032e1b` | 0 |
| ledger/src/blockstore_options.rs | 5453 | `34a9be9a5f627b895c97b0359779712c148ae11b2872d845b319fad133ecd3d0` | 0 |
| ledger/src/blockstore_processor.rs | 181647 | `6a190ad0ebd8638b677d368ef2300449a23c959ff2b696a9040c3ddba9054c2a` | 0 |
| ledger/src/deshred_transaction_notifier_interface.rs | 1378 | `46e0c2500b4caafe874ac5941083d348c949b5d4f96d581442c120ff3a85de04` | 0 |
| ledger/src/entry_notifier_interface.rs | 1191 | `d73fa8f8f22d28bf10ea6051ecb78b2fad3cc32600831396af56adb3e2db6738` | 0 |
| ledger/src/entry_notifier_service.rs | 8592 | `b83c0b148b25dbadadde68ee1d5e4b6277cc363148d58dcd8bda3dd6e2dc904a` | 0 |
| ledger/src/genesis_utils.rs | 941 | `acc8f0b04096f08cefdd788509cd3dfab1fe2cb45f6f21d13ab768cf5f60d497` | 0 |
| ledger/src/leader_schedule_cache.rs | 22515 | `fe54c33c1946551b60ae8a8663a518b454193aa3e25ec494773d77ca6fa41315` | 0 |
| ledger/src/lib.rs | 1127 | `edcc009bbea7bdd621dc25ab362834fa069ca34e5430b12ceee4d1c71252a039` | 0 |
| ledger/src/next_slots_iterator.rs | 3204 | `4ae17beca3a7c3ec09ab444ebec59fd68eb66659c0975b350452dfb5ede23ee0` | 0 |
| ledger/src/rooted_slot_iterator.rs | 7032 | `a898ff819324fecdcba59bdaea567dc2290eea88d1d884d7d1c29ff19489ee21` | 0 |
| ledger/src/shred.rs | 57160 | `e554f7f242315954942a711f115efb5b68f92cf34a284069c85a9fcfdd94beb3` | 0 |
| ledger/src/shred/common.rs | 632 | `2569d12e3ce6d881ee8e0263cf8e75cb894457a17b29ed455c15f4fdde96fe1a` | 0 |
| ledger/src/shred/filter.rs | 65649 | `813c1a22977e3b0517e5772effb3c86fda0db94c854655db4da6a1f230eb4322` | 0 |
| ledger/src/shred/merkle.rs | 119421 | `9280e6a307ef676cf9910d7e14ba93048967b76e619b7c87419c78436deb1649` | 0 |
| ledger/src/shred/merkle_tree.rs | 11117 | `8d56d452558cf1fb0c1641d7bd2619f80ab61c22f96eb9468546b47018eafbdf` | 0 |
| ledger/src/shred/payload.rs | 8914 | `927bf7e94c54681072e620b75fdebb75c23809af350687faf23a066178781850` | 0 |
| ledger/src/shred/shred_code.rs | 2164 | `242d9bcbdf16596a4598a246593103d9f75a9e84ffce3a317643cf0da8386b45` | 0 |
| ledger/src/shred/shred_data.rs | 1155 | `94dc148d17e2d11bccf9734030e8a79e910312f600dd7f293b1dba7731400f6c` | 0 |
| ledger/src/shred/stats.rs | 10799 | `f81afeb24dc5a3f58f8ee3ae5998a735e9cf77c0af7c43fab9bcc7e9abca85ec` | 0 |
| ledger/src/shred/traits.rs | 2986 | `c0dcaef14bed633482ef0f7b496fa027a86ee8368de790ce1991052be1303ffb` | 0 |
| ledger/src/shred/wire.rs | 23402 | `9e3731f3be28034c9c4c66c79d19f1a923a2b97407e37e2127c797ffd2288f60` | 0 |
| ledger/src/shredder.rs | 25374 | `707f1261e9d197a7c7032a92e5e3c3e4a7c1ab323b6b811fb12df81cf8825bd4` | 0 |
| ledger/src/sigverify_shreds.rs | 14477 | `25143b26de8ecaa1ebbcd717a1133fec63fb95649c8860a682190a86b731b648` | 0 |
| ledger/src/slot_stats.rs | 8272 | `8dda01e2428420cdfd4a504f1cf768c13798e926992e039f0a155d97c6844375` | 0 |
| ledger/src/staking_utils.rs | 5979 | `a37108e098c4868fef7634aeb0f022d0b3c45d08fc10283d90beec98ea9a4617` | 0 |
| ledger/src/transaction_address_lookup_table_scanner.rs | 1501 | `677e95e2bf70c90fe29a80010f043dfe5731f4e51e555008fef56c690a5a32e6` | 0 |
| ledger/src/use_snapshot_archives_at_startup.rs | 2705 | `cbbbb76371e11ac17f19a26cb383ba984bf7e3537abf369b00ff946b87a5cffc` | 0 |
| local-cluster/Cargo.toml | 3868 | `e1f3dc724cefe8abbb15b92f7385e8f8c692d89c5ebd1c180d667cf1db0064d7` | 0 |
| local-cluster/src/cluster.rs | 2377 | `e01720b0ceefdbd9f63e8c8826d7b3fc193dd62acd3d0015d700e6bbc020b156` | 0 |
| local-cluster/src/lib.rs | 234 | `10527f9f0d084b8d14ada879e812a0806f5d463f38780887eadaf625526f5cef` | 0 |
| local-cluster/src/local_cluster.rs | 47593 | `f1bf603a924b89035f690fb37b8592f6bfe2cfa01924d0e0e53ea8bf98bf2f44` | 0 |
| local-cluster/src/local_cluster_snapshot_utils.rs | 5521 | `cc3d9f6b012684789c0687d6db72bc8219962e98bb3b92232e3f1e9bd6b7ccbc` | 0 |
| local-cluster/src/validator_configs.rs | 4928 | `d2963f6b053684e685c88f28094e758dc9ec07550b82f8755f59dda6d016a5f7` | 0 |
| logger/Cargo.toml | 928 | `27e1a45487de9c923f869078b06f54ce9f02bdf6b56b3741e7d21af3cb468bce` | 0 |
| logger/src/lib.rs | 8080 | `5926298d5f3b7bfa3291667dbaf60f80f7576b49464a32f8f33875b355581612` | 0 |
| math-utils/Cargo.toml | 708 | `f88a4af486071a676ddf7a898bb5f19a49d20d38d9af74051ab3107e71e91c7a` | 0 |
| math-utils/src/inflation.rs | 10089 | `114163b315acc8b7cddab36df7065b6cfa769037a5d5b3d6b69907ffd241de57` | 0 |
| math-utils/src/lib.rs | 83 | `8079d8e9169ee4ca04778dfcb3e3c5ef19e5d6b570169fcd07f72ac774cca23a` | 0 |
| math-utils/src/welford_stats.rs | 16775 | `0772ccb4f910a6a3a3ba2b50d1bce9d7795f4c11083dfb1558cd0891c8b411ba` | 0 |
| measure/Cargo.toml | 612 | `9feea437a93c2e2b77aa461c34ee1d23f3b0c397289df7d955518a9ed78ea88b` | 0 |
| measure/src/lib.rs | 116 | `fc2aa4da8b926b77cd5ab308e8e845fbfcde05de72bb84b0d8acf042b8400d0f` | 0 |
| measure/src/macros.rs | 7100 | `8e7831000766bf82a87d159580eb8cef5e94a24991a260f7a4f066b7312aa38b` | 0 |
| measure/src/measure.rs | 3694 | `a2f3da3f364f2589ccbb537bd621891f6e41659ec77f317741a3d0172e5a2136` | 0 |
| memory/Cargo.toml | 776 | `760fb8f4c02353d27403a776bebaff9b666ccf6ab68154868c0245062ed5d0df` | 0 |
| memory/src/aligned_buffer.rs | 4714 | `af2c7fecdaae06237f504cdf59e2b5e4dc33f8ffd1203754871891c7590357a8` | 0 |
| memory/src/lib.rs | 336 | `d36fcd5ca8af55c6266d23bbe6c43db10f9b4d7a0441df17206333d43abe76e0` | 0 |
| memory/src/mmap.rs | 11787 | `c90e5a552758702e8d7990f131095020d482527338178d3957c1f09dbba822ac` | 0 |
| memory/src/page_allocator.rs | 8723 | `49b738db819e05de5cafa72a375bde514d21cfce08f6caf613933a78680805d7` | 0 |
| memory/src/page_options.rs | 3533 | `3d72617ebd9b9e6546aaf597f554758f0ac075dfad6d98167df0b88faa2e3e0f` | 0 |
| merkle-tree/Cargo.toml | 867 | `ff50053388c864231ac9c00a8964ffefd6dc07f4988e268417d3ab70c7c34cb5` | 0 |
| merkle-tree/src/lib.rs | 138 | `8d6e4a4d2c96b82794a6af5f542419d29dcb3e23de9fb1e162a1d15927b459a0` | 0 |
| merkle-tree/src/merkle_tree.rs | 9978 | `89a9ee0026457654b907faef5a20b79aa14c84d2b1708232d24ade3442c54701` | 0 |
| metrics/Cargo.toml | 1290 | `e3ecd789c279a3bf1f71ebd62621a8868b4bb6e7ad90e097fa0ea556c3088a99` | 0 |
| metrics/scripts/adjust-dashboard-for-channel.py | 8642 | `aa2537a5a2336ea9c9403cb039ebd11d368a14aa496808f5c739aa4b469afcbc` | 0 |
| metrics/src/counter.rs | 10534 | `312a000a05ccea5ef0d8a40ec1720b5c4ab994b7bf1aca2fb12ac5844d5d5156` | 0 |
| metrics/src/datapoint.rs | 12263 | `cbf467dacb29820ca7a2fa60c486ba14f9116d847d84ba9af9dd0584b2e0f50d` | 0 |
| metrics/src/lib.rs | 2449 | `09407d9b48a0d1561668316443d9e3d0fde476b91a1b6037218757a003e306de` | 0 |
| metrics/src/metrics.rs | 23880 | `b32ea151e439bd69c70818873bc5087e006e8a72c94cfc8eab4c703ddbe608c1` | 0 |
| net-utils/Cargo.toml | 1766 | `3b53d7e55e2b66369941f576be377eb54acb7e0bc9d1a670f2eb59b38c938a96` | 0 |
| net-utils/src/banlist.rs | 2912 | `335ea9e6292f004dd1cf2bc115ad393a727e143557dd53513fc2c0d82cb0f1f8` | 0 |
| net-utils/src/ip_echo_client.rs | 13880 | `82142f9f2461546e7dfaf667d30ec11dbfcbc0313183266bc07c905484d19e59` | 0 |
| net-utils/src/ip_echo_server.rs | 9639 | `38c10c9d7439515c0a815021701ba4020d559c676d07e4e2379aa55bec23721c` | 0 |
| net-utils/src/lib.rs | 16972 | `223a6922f8fec401e274e98e67a228da9d6731638dc2182a855b9fd0a31af855` | 0 |
| net-utils/src/pinned_xdp_sender.rs | 937 | `fbb791b27a98bea317aeafe4628fd42518eee37e777070afee86d72bbee31938` | 0 |
| net-utils/src/quic_socket.rs | 12887 | `fa6d2f097a51a8ef7b584c20fe2ca8202ec2bf0b91ea81858f4aace368a00401` | 0 |
| net-utils/src/socket_addr_space.rs | 1145 | `f5feaddffe51cb30b7e1f47132f970506f8e504e61e2a935c4104f57b1b787cf` | 0 |
| net-utils/src/sockets.rs | 23825 | `bcd6ee95793d2cd117107d099b6fa4578543e274d8bc6bc83d5638341d599102` | 0 |
| net-utils/src/token_bucket.rs | 26902 | `b0d84a18a30bd550192f9d42fe8d52650df3b53f3070b630e62c29e72ef6fc42` | 0 |
| notifier/Cargo.toml | 893 | `e407736a3658165c55fcad8fcb845823a90f68e8ada755c15ea9e20a108e8ab0` | 0 |
| notifier/src/lib.rs | 8717 | `f5cd9051a22dc8cc9fe43bb2306ccf4908f7c14b5a4b20bbef6d42d05bfb3643` | 0 |
| perf/Cargo.toml | 3797 | `efdd28251bad9884f05eac281e1c80cd13d2dcc0b5bf3403c38e9460dc7a18b2` | 0 |
| perf/build.rs | 331 | `85930d58099d6f172eabb079f9a970e8021c4e79b445c71e162d457c5d4e23b4` | 0 |
| perf/src/data_budget.rs | 4113 | `35a954e2459a98b815e91ee9c23a7f09a96928a12540cbf2b91eada4649f05a2` | 0 |
| perf/src/deduper.rs | 12399 | `3e24a36834c0daf1656e41e63f78f5f37a68469f04bf1eda8048a27fdf118816` | 0 |
| perf/src/lib.rs | 2052 | `4ab1b3ced05c9c4c5a55c52c6e3a9bec8d932c8aba4d3d02769966b6ebd2f9a2` | 0 |
| perf/src/packet.rs | 10991 | `e019277896a8f7cf1dd86c3e1e55811d1f207de45f93c5721d5c4805fa381728` | 0 |
| perf/src/packet/meta.rs | 3919 | `acae5a8e41908ca3fb207207f30bfa76f6077c6ac651db9885b927fb7980c0a4` | 0 |
| perf/src/sigverify.rs | 16958 | `f854ab9da515a64508090eee2270be0ede0915da1c6a8ea83aa2b6a5e9f6f8bc` | 0 |
| perf/src/thread.rs | 4585 | `8dd5bac6e120fb10aae970802e82c9a256ff92bec6ad735c9d6692bfd2c8ec6b` | 0 |
| poh/Cargo.toml | 2023 | `a0a47c1e6556d9f47175c4f3b349e3cf3d08921c7e80ef5efed1877adda7a981` | 0 |
| poh/src/lib.rs | 148 | `b093ae696d95995563efbdd888eeb5d1ec4d80992357cb0b79a9ab71d74b5e0e` | 0 |
| poh/src/poh_recorder.rs | 42800 | `7ac93b2f9cf3fb111129a73a1bf2ecac1cf78b90df2a100e7a57ce810f96f072` | 0 |
| precompiles/Cargo.toml | 1833 | `115855206606d7b5ef037b461d6052972443d4dac8b1c48b319bdc7fb46ddb94` | 0 |
| precompiles/src/ed25519.rs | 23282 | `c27750f0c775c61f15f0ccc4b5090067bb3e01062325e27ab8d0e4cced873a0e` | 0 |
| precompiles/src/lib.rs | 4508 | `51c94534938f144d4a458f10efbd51c9e1a14873fa25ba4a3a0dffd9ba3d4af4` | 0 |
| precompiles/src/secp256k1.rs | 30099 | `9fd2c041384cfe2cc64443d9a1b3119d2aaff1bb283ead625be7f19ea1a322a0` | 0 |
| precompiles/src/secp256r1.rs | 21470 | `a6cc5dd7b0ca2feebd0db960ec34674b29b8411e903d66ffcfce307be4d22c28` | 0 |
| program-binaries/Cargo.toml | 811 | `8d81b99dbea9d8c01613fcbcfbe4e4d82a02da73a1a5a9890ec953d8f34b38f8` | 0 |
| program-binaries/src/lib.rs | 7283 | `55ec3f4a828801d0076aa98442f7732b1b70f34f261a341342973e52b50065a0` | 0 |
| program-runtime/Cargo.toml | 4193 | `eb8bc67be41877b226c1980279093668090668d47ced36467b5931d807d7b976` | 0 |
| program-runtime/src/abi.rs | 2591 | `f4909192b84200dc992931557e2fcd7585106e6d7df19a5164d16c2e34d31e0e` | 0 |
| program-runtime/src/cpi.rs | 87339 | `721ec5566d4ffe8be9163105616a95751019e7e53506d4f071ab1dfbea2cbb96` | 0 |
| program-runtime/src/deploy.rs | 11713 | `ec05ec8b49b588126f25987960d757bbbf5f4e5ebfa630a4ecd89a507e202f0a` | 0 |
| program-runtime/src/execution_budget.rs | 20879 | `a89c233b0088c6bc6a6e006815d278c04cd898037428125af1bb5aaae7fe96c0` | 0 |
| program-runtime/src/invoke_context.rs | 109087 | `13e6c70e653f075411f8c434c4ec361e7e92bb8505dc934ffc4487f30dcb3467` | 0 |
| program-runtime/src/lib.rs | 808 | `41b2aa62393d3472e2ed898eda78265989e01fedc90f10cef18af69f9f729638` | 0 |
| program-runtime/src/mem_pool.rs | 6214 | `f1164ebc700b6c618ceb5d4f4ad6899dee3d9cc9ff4ee13d6f6897830444da6b` | 0 |
| program-runtime/src/memory.rs | 9316 | `6eeb93805941724aaaf73b9224b48da89856af52a20451346a4aa7b1c93af7eb` | 0 |
| program-runtime/src/memory_context.rs | 4169 | `9f99a9e929058223e049a78edde242d5c0f1e794245783e5cbe0dea3ffa9d532` | 0 |
| program-runtime/src/program_cache/ebpp.rs | 2815 | `a61a2b80bc8ab35630129e3c728c10592da4c9bb06b8d754eabbe96157261906` | 0 |
| program-runtime/src/program_cache/entry.rs | 18937 | `ca8dae7b62f65408d221726f747840071723c2ecb68bfacc7d4ad0a3f677ad26` | 0 |
| program-runtime/src/program_cache/env.rs | 3784 | `42328d2472a0ab6fdc15703b1d84230120dff8f5077c54f904ec39f5af1e7718` | 0 |
| program-runtime/src/program_cache/fork_graph.rs | 769 | `434a753dcb086af72a44df4b0a2d6da4c2871ee1d91989d9e1814cba939a6226` | 0 |
| program-runtime/src/program_cache/global.rs | 164403 | `204260ca3ccf3ff267bd003ab98accb34ce2ae7054936694c9e048e48a091f1f` | 0 |
| program-runtime/src/program_cache/loading_task.rs | 1216 | `a07c8a84bd83bb851924c2955365ebb2664910d80f2ec3ec120d0db96cea5af9` | 0 |
| program-runtime/src/program_cache/metrics.rs | 14814 | `120e9c7c0d55fba4ff6bb0ebf297e87039a8fd1d5b2f769a7bc44347703560db` | 0 |
| program-runtime/src/program_cache/mod.rs | 838 | `ed111e69ee261c39f118259380f34897497729090c0afd496a2d39d71abed8b1` | 0 |
| program-runtime/src/program_cache/owner.rs | 1681 | `5c324357d906c8583007a8415e00520cfa018a3228333bc980aa7edf0247fc43` | 0 |
| program-runtime/src/program_cache/tx_batch.rs | 4813 | `d563265e3eb1cf490aeaf690529e01159a534b42368c820bfa02e4c63c3be54d` | 0 |
| program-runtime/src/serialization.rs | 67151 | `6086f84c070e54f29aa61f16d0c831f1dd4874b68a800ccd7183f3fa82aa26e8` | 0 |
| program-runtime/src/stable_log.rs | 2903 | `89ff27082e046f047012b41df377ba456caeab960fb7e749b806b4261a79a6c1` | 0 |
| program-runtime/src/sysvar_cache.rs | 14821 | `0dea3d141cb3a4fc17ed2c7e31da82b04c3061b02cc38146f8e896cec8e0bc6c` | 0 |
| program-runtime/src/vm.rs | 22060 | `a8db1e37a6ddba04848308c511875867f6a50c777016fc83fab66a908f0c28a5` | 0 |
| programs/bpf_loader/Cargo.toml | 3261 | `f61520a78de7c774d33e16a389f7da7f5d51b43b15fcba754f08e8df66ec052a` | 0 |
| programs/bpf_loader/src/lib.rs | 56613 | `754bc2248e7a11d5f5c4a4c1c87040c527eb2ea1a882b3b78aa0293ef75d76fc` | 0 |
| programs/compute-budget/Cargo.toml | 695 | `3af09ba66f577629fa0532df3eb1645684db9af8dbe3ed055a49c5e6565290dc` | 0 |
| programs/compute-budget/src/lib.rs | 312 | `fdadf3940b95f5573550e321dc4a664b15840f3a9796eda7c93406bc7f3b0243` | 0 |
| programs/sbf/Cargo.lock | 273926 | `430b182f77a6a81bff18ff219d41e59f668fc7405b1d7b7e47b0d9d64b516912` | 0 |
| programs/sbf/Cargo.toml | 9753 | `aed15fd8087a1a379bcb066a26aa9fca7d31cecae072f604d3b845c32d6c2ee1` | 0 |
| programs/sbf/Makefile | 1039 | `e00f701cb7d1588334d91483b600983d3d51206681c54c09e5eb14d560132fe4` | 0 |
| programs/sbf/c/inc/deserialize_deprecated.h | 39 | `76c96c25637df160388fac89f265c0af946dae909fa37fbb0d979cb35946b03e` | 0 |
| programs/sbf/c/inc/sol/alt_bn128.h | 1625 | `aa05959b4147805bc08fc64d46c125bfdff127d8b442fb4bfd99067ee46e4145` | 0 |
| programs/sbf/c/inc/sol/alt_bn128_compression.h | 2056 | `047178eb076f59cb09c3780b2e18c1c1946829e0b4953cd686dacd8240b52c75` | 0 |
| programs/sbf/c/inc/sol/assert.h | 1299 | `d488f2eb8453488e298482a0db2daf7f40dfcecc939a3a7253e680503feca36e` | 0 |
| programs/sbf/c/inc/sol/big_mod_exp.h | 1119 | `d3000bec6f5514610e3b1fb2f52f755e707534b8692eb83bfa33c5873a8018d5` | 0 |
| programs/sbf/c/inc/sol/blake3.h | 921 | `1685b4195b4e83a9e0c7cd0bb22cd1e02a4a3dc7fac364be77609c59c977e204` | 0 |
| programs/sbf/c/inc/sol/constants.h | 801 | `7dd040c41526b0676d0f2ab7e2a9137065106e83a4d83a375b95d28d52307b5b` | 0 |
| programs/sbf/c/inc/sol/cpi.h | 3841 | `96c75b02b43a4aa7e90696e5812e9772174a5b1f80fa229874a4437b2ffb8384` | 0 |
| programs/sbf/c/inc/sol/deserialize.h | 4137 | `505785cdbc64d74372ab71791adcd2a8305fb298c201dbca979e0dfca291bb53` | 0 |
| programs/sbf/c/inc/sol/deserialize_deprecated.h | 3420 | `113d2f4577684caa2ff6f4607e98537079c597349db145aab6c457715076feaa` | 0 |
| programs/sbf/c/inc/sol/entrypoint.h | 1663 | `2f99d265e925adf204041008ccfae84844a486bfe456f75ee03e2c04ee9374ab` | 0 |
| programs/sbf/c/inc/sol/inc/big_mod_exp.inc | 652 | `200f8dcaae7ad613342da05be156d4693edfbd7c0fd2091ceeb8c00f8ad4f83b` | 0 |
| programs/sbf/c/inc/sol/keccak.h | 925 | `0058f9ef7e2de1be77a3b713dbd355ed00a4ef4afd88ba971b76aa11d69da5f4` | 0 |
| programs/sbf/c/inc/sol/last_restart_slot.h | 750 | `dd66d2188ec0e7cd88654e9fed0167c6a40252db54417042ad3f20584cb85585` | 0 |
| programs/sbf/c/inc/sol/log.h | 4308 | `aabc490bc3e40512d6aa57a47eb90b9fcffe6dd30acf5a7f9b021040df681dd0` | 0 |
| programs/sbf/c/inc/sol/poseidon.h | 1916 | `8bb9c176f125545b73af9a7723ca1a8fd5eb8f428452592f9a9aa8ad84e21596` | 0 |
| programs/sbf/c/inc/sol/pubkey.h | 4021 | `e7490aecae4ccc3a5f1dab8f4c64907e97f3def927ffedd7eb61d760b50bfd2b` | 0 |
| programs/sbf/c/inc/sol/return_data.h | 1863 | `4595e26096f93cf97939747a6d74978cfd0be74303c13aca3dc641cc4921ac2d` | 0 |
| programs/sbf/c/inc/sol/secp256k1.h | 1781 | `fd580acfc83b513b4f1593bfd6e6ae2eae1fea3bfe6ae5ce3e62b7865ef58da4` | 0 |
| programs/sbf/c/inc/sol/sha.h | 897 | `4683a97894efea38058b602edacceeaac045baba12c2bdf70530168a41047bc4` | 0 |
| programs/sbf/c/inc/sol/string.h | 2069 | `1fb1db89fba24801dc0c014fdd6543c96ebddd051787f768005e069122df5461` | 0 |
| programs/sbf/c/inc/sol/types.h | 3883 | `e52965f8bd283e8ac7b504022d394b718dd2ba77270e9ce34f6b64acd555326e` | 0 |
| programs/sbf/c/inc/solana_sdk.h | 484 | `e5c561adb28888a46ee8533bc5b81b84233461babad81014f4dde418af62c567` | 0 |
| programs/sbf/c/inc/stdio.h | 81 | `b05557a562439eb2981507f79f90855a72aaf716cc068a4d96727b958162fdf1` | 0 |
| programs/sbf/c/inc/stdlib.h | 37 | `866e40d29930b07886fba1a881cf11cb43a1e19ce00e656d67c6f6e528afdf83` | 0 |
| programs/sbf/c/inc/string.h | 116 | `1fa8b80022c45e01274e452964efad09dd7e7951e060874a3c8ca03bab320635` | 0 |
| programs/sbf/c/inc/sys/param.h | 13 | `b3adf106d95b8934f690943f2921308b90be5b766c4c8ba250c792de56400201` | 0 |
| programs/sbf/c/inc/wchar.h | 13 | `b3adf106d95b8934f690943f2921308b90be5b766c4c8ba250c792de56400201` | 0 |
| programs/sbf/c/sbf.mk | 9587 | `a7616e7e369b92cdb8ce7d70de4945112a21a1498e6d152d38cfc73c3b64bd8a` | 0 |
| programs/sbf/c/src/deprecated_loader/deprecated_loader.c | 697 | `472ddfea2271698ae513e99351648d76b0cb84bb367e671133a0b793f56af635` | 0 |
| programs/sbf/c/src/dup_accounts/dup_accounts.c | 3025 | `e55d44403133b27f75da5e560cf8ce89bc9d09475f070f8e4fc00cb9ecc5a436` | 0 |
| programs/sbf/c/src/error_handling/error_handling.c | 1172 | `08ba00e13022c3a0b9301fb7415d66f3e253e8e804515e029d07cec3a143c358` | 0 |
| programs/sbf/c/src/invoke/invoke.c | 44201 | `93ad9440cd79d4a1f41186fd54f6baa9224e208818996d8890700e04e6460c6f` | 0 |
| programs/sbf/c/src/invoked/instruction.h | 799 | `6168bfea8f727c57c5d8ec94fe1f309c4e9703d6c5c19437bba294ce977d4f7b` | 0 |
| programs/sbf/c/src/invoked/invoked.c | 10625 | `c6ab833fd80bca5b63557935c21ca38d58f1fd7c847ddaaf558b2bb4f523c8e5` | 0 |
| programs/sbf/c/src/log_data/log_data.c | 766 | `752a37ea54e178dc6027904956eeed1d672842020b705144c4aa7ab8c4136114` | 0 |
| programs/sbf/c/src/move_funds/move_funds.c | 987 | `54c18cfa75858754d59fd988f0f1181d92a519320182d3ae0413c11e76f973f0` | 0 |
| programs/sbf/c/src/multiple_static/multiple_static.c | 249 | `d3ba8d888d8aee7e67482a1c623545a26541c6b484c48c8b2ca0f296b9a6efc8` | 0 |
| programs/sbf/c/src/noop++/noop++.cc | 373 | `6d8431ef27d88a75633e5d9d43e87925cbf0d5368ec08065a894575a0ab763da` | 0 |
| programs/sbf/c/src/noop/noop.c | 377 | `a1dee57f82c05725d9f5d55199de0c19e5bf9740b1a28b10ef045c4f91398d57` | 0 |
| programs/sbf/c/src/panic/panic.c | 204 | `dfb2c74da15cc1a807c0bfaa2c116d5f0d4d3404e67bf9187b8fb006cc976634` | 0 |
| programs/sbf/c/src/poseidon/poseidon.c | 12104 | `de1ed4a17fe15ee48bdacf9737216abba430878860d2a356cd4b321eb3fb9493` | 0 |
| programs/sbf/c/src/read_program/read_program.c | 551 | `fae0dd7725746f931421e2e82de7c8e082b6d7d0e97dee97b4b59be6e86b64be` | 0 |
| programs/sbf/c/src/relative_call/relative_call.c | 276 | `5e1f0e88ef495e28634f1675f280d1dffff37525321df5ea2d192b787b20c77f` | 0 |
| programs/sbf/c/src/return_data/return_data.c | 910 | `6c66de66745fb2768c8f18299d230a4229eda7f47b270462c3532f001d823ded` | 0 |
| programs/sbf/c/src/sanity++/sanity++.cc | 712 | `44d37f141eae13e81103b689c77497abe7147ec93350ace158463eb00f99c369` | 0 |
| programs/sbf/c/src/sanity/sanity.c | 660 | `a9ae499460886abb78370fe15b3cef1791f24cce4ee76b40279ea1a94ddcddaf` | 0 |
| programs/sbf/c/src/sbf_to_sbf/entrypoint.c | 272 | `7096c55f4cbbe601784da8dd438ea8d91b768ffdde6d7ffde89048bc311f5db8` | 0 |
| programs/sbf/c/src/sbf_to_sbf/helper.c | 190 | `06b5e2889170a1c261ea450cfb154ffe77b3a58425eb599e9c74120747ee885b` | 0 |
| programs/sbf/c/src/sbf_to_sbf/helper.h | 146 | `e3a70558caff4874565354394ced121bd5aba472bba1bb47f8cc89135bb8c064` | 0 |
| programs/sbf/c/src/secp256k1_recover/secp256k1_recover.c | 1887 | `20e4afe6e9fe22957dda8c3edf441b11944aa50843ceac329786a9dc409264e9` | 0 |
| programs/sbf/c/src/ser/ser.c | 1021 | `69a63629dca785a838c536fd66feb8f24e6e1687204a4995cdce31b18da0a9ff` | 0 |
| programs/sbf/c/src/sha/sha.c | 2652 | `ad8056c9c799393442055bc0de841ec689ef753309a50dbb57c7148db4d9b4a9` | 0 |
| programs/sbf/c/src/stdlib/stdlib.c | 625 | `41a7cabc3b413cbf813ee35227f15143442091440cdc5e29ede0463d73399f46` | 0 |
| programs/sbf/c/src/struct_pass/struct_pass.c | 381 | `732067c2f04d266a4c8d995151edfda082b2b8e6e491bc71c20fac139fad7dbd` | 0 |
| programs/sbf/c/src/struct_ret/struct_ret.c | 511 | `56eb16ed1df4c4842d9f1dae04d275c00da2e97430c7915de3ad727029e7ce98` | 0 |
| programs/sbf/c/src/tuner-variable-iterations/tuner-variable-iterations.c | 1108 | `2a4edde4c053383940314acd395bddc3de61432bb7029ded755bb9bbe4cbf318` | 0 |
| programs/sbf/c/src/tuner/tuner.c | 1217 | `73d0a6ab770fbaae8c35571cc1e45a44791e612533f48807fcacd9f54a592f78` | 0 |
| programs/sbf/rust/128bit/Cargo.toml | 439 | `76e80711b18cb57fd597dc7c7090336ec3cf561b073f15effbe420ff97ed8355` | 0 |
| programs/sbf/rust/128bit/src/lib.rs | 2064 | `1e8aa3c822cca9f24ff851c5a5a8751c90a0f6577f6e8962081cbb6b97cdb0ec` | 0 |
| programs/sbf/rust/128bit_dep/Cargo.toml | 313 | `b535ca5963ddd58bd3c74aee835bca2a5a03eca3649e86e6057c7884b9f84360` | 0 |
| programs/sbf/rust/128bit_dep/src/lib.rs | 655 | `1c42b977b85980f806940a7e91c48209ed4a993417dd6403eed4639c4f7840ad` | 0 |
| programs/sbf/rust/account_mem/Cargo.toml | 563 | `2acd412939e095e31bfb29bd6443eb69286330f5ddda4bc889729a7dd4f2c0fc` | 0 |
| programs/sbf/rust/account_mem/src/lib.rs | 4431 | `7de645060a4b29ece4d6aca41c56b37e4974fb64306cb84f8678fb30a084e8bf` | 0 |
| programs/sbf/rust/account_mem_deprecated/Cargo.toml | 563 | `9afe7d288c49e4614c23b5c940efe412ea9dd880fa8497f8abbc470645e2bf74` | 0 |
| programs/sbf/rust/account_mem_deprecated/src/lib.rs | 4178 | `28ac935fc2cf1ddab8e1c0e5690a8436ffc8381b34e7ccea96e6fb6df5b9f686` | 0 |
| programs/sbf/rust/alloc/Cargo.toml | 460 | `9b18436447d55af7dfad76d14ac44750262e366e36fa513727d565a6fd61905a` | 0 |
| programs/sbf/rust/alloc/src/lib.rs | 3627 | `c8f18b65c98b0414104f22110e5339bd456652051a8fa5f13060d938c996f384` | 0 |
| programs/sbf/rust/alt_bn128/Cargo.toml | 483 | `94899336559b2838ea303f1ea999f6bc4d367088fcd61c458942d08d4718692d` | 0 |
| programs/sbf/rust/alt_bn128/src/lib.rs | 64288 | `9bd3098b178afef83d1e8b8550b0fa06b6690ff13869e50c4bd3c900ba03e05b` | 0 |
| programs/sbf/rust/alt_bn128_compression/Cargo.toml | 495 | `3273c6cbca0b00ac2d18d1f501702a910d5a820c7d87db9b26124185d5cb5825` | 0 |
| programs/sbf/rust/alt_bn128_compression/src/lib.rs | 6398 | `bf6a1d0361fd98056bd725624d3b52b3e4dae2bef05125079526ddad0e7eed14` | 0 |
| programs/sbf/rust/big_mod_exp/Cargo.toml | 505 | `95e1f28f2df959363c9d92ff506e69eed231bbf5f4fed95d952ee6572c98be3f` | 0 |
| programs/sbf/rust/big_mod_exp/src/lib.rs | 4653 | `b55a1360e90e69f2abaf7fcd3b731034672c635a56ea9552f3694d8d0873134c` | 0 |
| programs/sbf/rust/call_args/Cargo.toml | 583 | `5ce415e44678fb13350ea08167f6e1688a9e7aa4ab4cdc6aefb3dffcbba7f3f7` | 0 |
| programs/sbf/rust/call_args/src/lib.rs | 4363 | `4de4f818b783676a5b7070a064b8dc87750dca3e1caf2cbe0e735e753abb55fd` | 0 |
| programs/sbf/rust/call_depth/Cargo.toml | 465 | `6c2f9fe88dc679f2f49037460694b7ec35c4b6285ad7cefd839cd755daea1f5a` | 0 |
| programs/sbf/rust/call_depth/src/lib.rs | 846 | `63d14ef79b95ff55fff7c506d282edd68fcbcbf91987c8ff93e2fece318b98d3` | 0 |
| programs/sbf/rust/caller_access/Cargo.toml | 634 | `c3835ac58123217afc22231d8164da02f6411b4c340b851e0b57b6ab2b0eba6e` | 0 |
| programs/sbf/rust/caller_access/src/lib.rs | 1469 | `2d3d876ad7f910494840d6c436f710e35d3476c7292440783000d0dd90016ac5` | 0 |
| programs/sbf/rust/curve25519/Cargo.toml | 468 | `d3ccae111b54aa3acee578eb2a262e8850a861db83d3c4dc90c3ebac151e9041` | 0 |
| programs/sbf/rust/curve25519/src/lib.rs | 2703 | `ccb81de188dace65be8085cf1eb81c215ef6d9a9da56dd9bca18813d8b65d961` | 0 |
| programs/sbf/rust/custom_heap/Cargo.toml | 607 | `7ca35dc61d71c380ba02f950b83fdc42e40d3aa6d772dd139ee19dcf129728e8` | 0 |
| programs/sbf/rust/custom_heap/src/lib.rs | 2364 | `452d8e366a5f123accd0204a415b2947dc5856c658d156c02838ed3ae45837d8` | 0 |
| programs/sbf/rust/dep_crate/Cargo.toml | 425 | `d543e32cc113c88ea02f14f2c23f2b9a9989d3c22ff93b08862162f9c311e8b8` | 0 |
| programs/sbf/rust/dep_crate/src/lib.rs | 729 | `58aeea64bf3a72ddc95c292667efa638237822e25f64c995fb5fda7a7ca7ab80` | 0 |
| programs/sbf/rust/deprecated_loader/Cargo.toml | 728 | `9c685ab6abd647d510d19178c0eedb49f89fea3466593122a30164ad215f2123` | 0 |
| programs/sbf/rust/deprecated_loader/src/lib.rs | 10719 | `9038045bc002f6fd9c55d1f6899f86d93ce83e3494b43c2aede0e2e3364bb6a0` | 0 |
| programs/sbf/rust/direct_account_pointers_in_program_input/Cargo.toml | 608 | `78fd12d425b6fab643bcb7554eeca03b44802908230ca615e4f39740978e91f6` | 0 |
| programs/sbf/rust/direct_account_pointers_in_program_input/src/lib.rs | 2733 | `06c846baf0f241e1a93f4cad15bd92fecaae46de511e4ab6f84a93f87c760a27` | 0 |
| programs/sbf/rust/divide_by_zero/Cargo.toml | 521 | `2adb4c0ce78bf890c1e585508e9ce4d18bbf95a62d9514ad7995d2df95b9eb56` | 0 |
| programs/sbf/rust/divide_by_zero/src/lib.rs | 618 | `ff0a74ce6ff5e4a67074dbfa7da8d29db386e6c7069ae56ab7bf695893226ffc` | 0 |
| programs/sbf/rust/dup_accounts/Cargo.toml | 633 | `33ccef9a88b3fb7e9f9d8c39fb04362e2a1b71fcf4a6889e0193b0b13267c624` | 0 |
| programs/sbf/rust/dup_accounts/src/lib.rs | 3416 | `36a7d352fcf33c10608d58dbcdbf837ceb0a805b9b95f452c0a9e03474129f18` | 0 |
| programs/sbf/rust/error_handling/Cargo.toml | 656 | `86dd365acbd6d5192746791065b8ce9515e825d8025826cb158ae50a2e12095a` | 0 |
| programs/sbf/rust/error_handling/src/lib.rs | 1959 | `de5a8ca8c8091d60d1cdf55f91041c449604ecbf06c9ca02b45a966b743cc78a` | 0 |
| programs/sbf/rust/external_spend/Cargo.toml | 521 | `a7eed2a931eb79a3101b1e36e83be5fefb04fa190d1bcd284b21973b790752d2` | 0 |
| programs/sbf/rust/external_spend/src/lib.rs | 720 | `69f0143471fe99df71858fbce98ff9c140695f76d585824bfe11a28c14e1e2de` | 0 |
| programs/sbf/rust/float/Cargo.toml | 512 | `5d1ec5de95e3790d47d0c2ffff955d504414fa99e1f1dafc7b760618bb668dc4` | 0 |
| programs/sbf/rust/float/src/lib.rs | 1245 | `b583ebb097d1f9fbb3e5264d2ee2ed4223c237c0fe0dfc63e95fdd2d4caca55c` | 0 |
| programs/sbf/rust/inner_instruction_alignment_check/Cargo.toml | 654 | `5b7f8b818727858dd3d4d189409d4e4130082b67667067ffb0a980a5138f5b3a` | 0 |
| programs/sbf/rust/inner_instruction_alignment_check/src/lib.rs | 1127 | `e5f1ae9ff6e402b512ac16f8c2aad2a7e38223b66c94435be6e8966d3d63bdf9` | 0 |
| programs/sbf/rust/input_metadata_r3_r5/Cargo.toml | 605 | `2d4d5f1fc747dc1a3b3862add409631cbd0cf9b7d13c5c04c2c91af7e62e4aac` | 0 |
| programs/sbf/rust/input_metadata_r3_r5/src/lib.rs | 2537 | `4a988ded6ab72f3dfbf1eb544ee92a465692b0976566afb7f28e12433b5a240a` | 0 |
| programs/sbf/rust/instruction_introspection/Cargo.toml | 696 | `7f5835b340d4dd7bdf1ed47cc8117968e0813a83647464d1ab1babd1489bf1e5` | 0 |
| programs/sbf/rust/instruction_introspection/src/lib.rs | 2023 | `93bd2d1507410182c244a26272360a302ffac2d8443e8521b06d77080d412225` | 0 |
| programs/sbf/rust/invoke/Cargo.toml | 934 | `9df81c0f2c0d5a46f8556f02e282089b2e7295633017cd00dd5224b3e10e1c26` | 0 |
| programs/sbf/rust/invoke/src/lib.rs | 67323 | `b6f34dc203fb0e54da14a777ca323f23ec488ef50c3a69b4b1e28c95bbc73a71` | 0 |
| programs/sbf/rust/invoke_and_error/Cargo.toml | 603 | `3a73783ce917c79c39812e1ff44a11ab204c32f60257f999354e3033447ecb59` | 0 |
| programs/sbf/rust/invoke_and_error/src/lib.rs | 1029 | `53843878d76dea3a8b9bc75823bc5d48692ad5357e65b0e333a2f324322cc46c` | 0 |
| programs/sbf/rust/invoke_and_ok/Cargo.toml | 600 | `f44c9f223580510472f1aad56cb4ab887d227f85fde25175021246b9851c3464` | 0 |
| programs/sbf/rust/invoke_and_ok/src/lib.rs | 1029 | `e28f0c43b63cfbb56ed674894b2020b1eecc2581e42858d4c1b39ae2c4cb6b83` | 0 |
| programs/sbf/rust/invoke_and_return/Cargo.toml | 604 | `3479dbf9d4dcf2521ca2598bf39433b21126d407eb0dd3bcdca716176d11d8d8` | 0 |
| programs/sbf/rust/invoke_and_return/src/lib.rs | 1120 | `0cb9dde6669eb6f0d6e315bc67eeb9fd6c686be8bb66d67fe2c48b2cb0f643c2` | 0 |
| programs/sbf/rust/invoke_dep/Cargo.toml | 325 | `2aab4bbe68799f4bee75014f082b54f6b684c2f5b24a260b414b5e851a46d107` | 0 |
| programs/sbf/rust/invoke_dep/src/lib.rs | 3730 | `763d7e366078ac273bba7ede0ff0a0cb197bcc207788cb7cb8e48fe6635e9ad8` | 0 |
| programs/sbf/rust/invoke_signed_v2/Cargo.toml | 568 | `0d9ec2a793b39eeda9e5b5dcd085f1fa4871b634611053cf14d484f3e7f72e5e` | 0 |
| programs/sbf/rust/invoke_signed_v2/src/lib.rs | 3997 | `8c8dad5c4f9705311ff6836b1f90401df83a24e653591aafdbc3c268c57ae82f` | 0 |
| programs/sbf/rust/invoked/Cargo.toml | 722 | `59b974210d06917dea25818f73e9a643343c4ff684b08a464752175066c2d401` | 0 |
| programs/sbf/rust/invoked/src/lib.rs | 12671 | `2e7e579f6f257e922c069b242be6a66d5344e4282d8bf11fcd9d3de78d08aac6` | 0 |
| programs/sbf/rust/invoked_dep/Cargo.toml | 421 | `5fb37ce5baf9dd0aebe534ef93396934c219face26bbc476c66dc6aa05c3ba50` | 0 |
| programs/sbf/rust/invoked_dep/src/lib.rs | 1456 | `ea3a064dbd5efbb0781acb8a4ad7b35bef837b5689fd88801cc69da2a50a56d7` | 0 |
| programs/sbf/rust/iter/Cargo.toml | 425 | `3da1f3fda39b0e0470a5af7df7dd4c7ea5a0bba5230be7c5a056f0361bedeb66` | 0 |
| programs/sbf/rust/iter/src/lib.rs | 739 | `b865227902d003b19cc3bdeb2086a014a063bf80c8ff4d65861fa3838df2d0ba` | 0 |
| programs/sbf/rust/log_data/Cargo.toml | 553 | `d3a7166c8854acbd62bd2c806eadba4d4046548dedeed6e0763ef777f16a77c9` | 0 |
| programs/sbf/rust/log_data/src/lib.rs | 651 | `1af5081200b012a26bcb6410ad89a1bbc0adcbb0a361e515b8dcce32d763a5a1` | 0 |
| programs/sbf/rust/many_args/Cargo.toml | 517 | `5a370bf5137b05ab0af578d1c7c88d29916c00834e1a222baf4ea7e152e80abe` | 0 |
| programs/sbf/rust/many_args/src/helper.rs | 499 | `bcf17dd36fb369dc7a22836bc4e028087e883f87db44407aa9f71564490907f3` | 0 |
| programs/sbf/rust/many_args/src/lib.rs | 960 | `35383aea41cec58fc3176a668a126855eb9f4718e5236ee34c0b9b40ece0e917` | 0 |
| programs/sbf/rust/many_args_dep/Cargo.toml | 388 | `7450b15e53430a49ace7cad63c390af9d283cbc2a38245d33ce91c2766b96b51` | 0 |
| programs/sbf/rust/many_args_dep/src/lib.rs | 1570 | `a89852604cc90d48eed22f1782867e192562445bfb61c132165718f4c922fec4` | 0 |
| programs/sbf/rust/mem/Cargo.toml | 602 | `78d79bc624c2e6b740c0a98d1a7636b5435b757a363f9c64b781278a703ee9be` | 0 |
| programs/sbf/rust/mem/src/lib.rs | 1156 | `4a7c300379d45545cc711236378ac14924c512eab1f7153d75b46a304a68739c` | 0 |
| programs/sbf/rust/mem_dep/Cargo.toml | 338 | `6ebb5c5672f79505df80b470e42da7b13e3661df7125d4ccf83fea6800724a97` | 0 |
| programs/sbf/rust/mem_dep/src/lib.rs | 6897 | `461f8929c08ff13cf9f22cf3f8e40a58dd83b5a99299cec02b2fb6b989b2f627` | 0 |
| programs/sbf/rust/membuiltins/Cargo.toml | 476 | `9d8ff42b25c9cf324efc1249314abe0e3c146f4f113f1324ba6c35dba73b3858` | 0 |
| programs/sbf/rust/membuiltins/src/lib.rs | 1311 | `3e669f2242942e022aa9838ef990b62350359479c2e2032f85578fb073b6a1db` | 0 |
| programs/sbf/rust/noop/Cargo.toml | 511 | `af3cca0c70f95d5f7c4b8d80654dbb6b13a0c30c1c3bb889363925f25848843f` | 0 |
| programs/sbf/rust/noop/src/lib.rs | 475 | `d0f9200589a7ef00de041ce8c9fa7a96857f1bb03cb2c4c62db052b0262c1de5` | 0 |
| programs/sbf/rust/panic/Cargo.toml | 654 | `18754b45615b50b2ae048f476432ed79ce2f7229b8b709e66ffb41fbab5446b1` | 0 |
| programs/sbf/rust/panic/src/lib.rs | 698 | `5a0d4a97dc92b4fae9a3aa3db58ea8c896a938e4dde04a32643941b53fb4e8a2` | 0 |
| programs/sbf/rust/param_passing/Cargo.toml | 491 | `2b944127e27a81b23f7305d5c1d12c1ef9995cbca928e9767429e8bad02bc286` | 0 |
| programs/sbf/rust/param_passing/src/lib.rs | 918 | `5ac7a90f8d463a2a769b5b1a6c21a4b5e37f0c8853afc699105dbe6120c2e4b9` | 0 |
| programs/sbf/rust/param_passing_dep/Cargo.toml | 320 | `4beafb1007024405410dad790aa1560b7092bcdd512e6f991a6b6fd474245dba` | 0 |
| programs/sbf/rust/param_passing_dep/src/lib.rs | 997 | `3abe600992c9aa7e894ebbcf052256217e38554decf1031f0409650cbffd11e4` | 0 |
| programs/sbf/rust/poseidon/Cargo.toml | 485 | `f744b0afa08c0e1a8c6c5c8f47786fe5a09176afbb568580ac593e0dfa4c6252` | 0 |
| programs/sbf/rust/poseidon/src/lib.rs | 6433 | `7d4a47e8c19ead2a04ebab24d222bd6f76414b56e04fc05d34b3bb52b53146f0` | 0 |
| programs/sbf/rust/r2_instruction_data_pointer/Cargo.toml | 444 | `eabe5bc3081e8c1468eb46b79374dace7e0a472a88c2924c64b6ab04d907ce28` | 0 |
| programs/sbf/rust/r2_instruction_data_pointer/src/lib.rs | 695 | `0ed8bdf30c289a186553bbdc3ac021bd89a0b2ff2bd5ab5ee42feeee6962d396` | 0 |
| programs/sbf/rust/rand/Cargo.toml | 545 | `9102c02fa406c298a2387ddaf82e541de45ed2ec2c9ec05985ea147d8ca90406` | 0 |
| programs/sbf/rust/rand/src/lib.rs | 452 | `25183e325fae89fb493de75d8955fbb9a9da78cca6bccb2fa4eecd1be2d0d244` | 0 |
| programs/sbf/rust/realloc/Cargo.toml | 684 | `a5435e24bf1b2944e79ba3d8058d278ee3b347042d171c544bb2c5022eebb822` | 0 |
| programs/sbf/rust/realloc/src/lib.rs | 7400 | `7a990c82eaefc4675abc667fec1f3479b0b5cbf349afb633cd55b7e78a9ab951` | 0 |
| programs/sbf/rust/realloc_dep/Cargo.toml | 421 | `f6676390e8c6456278344708854d7544b875f1601bcca0302981fd9c67d67528` | 0 |
| programs/sbf/rust/realloc_dep/src/lib.rs | 2782 | `3afabb63fa3ea245e6a50738617dd7f7a28c0e5ca5ba1d428eef2c405edfef59` | 0 |
| programs/sbf/rust/realloc_invoke/Cargo.toml | 791 | `2a11f83ed39019f779b5fe9e1ba4a9ee465841da04eca651cd2dfcc728cdce5b` | 0 |
| programs/sbf/rust/realloc_invoke/src/lib.rs | 14648 | `30bd74993676c435abaad23d3a5dd505b12cadb2eb8efa6163eb64399411cdf9` | 0 |
| programs/sbf/rust/realloc_invoke_dep/Cargo.toml | 333 | `9d696f1e225d4aae921a0d8785360ec287777dee31b8d0fa1719760b8a696b1f` | 0 |
| programs/sbf/rust/realloc_invoke_dep/src/lib.rs | 951 | `de68fa53cc01fb379d76e8cfa89e871af04c09ea3bf9b472ed0e0ba1280eba42` | 0 |
| programs/sbf/rust/ro_account_modify/Cargo.toml | 638 | `267924803be8a3019ba630e96cd2778a12cb6fdfe1a2f430186f3266bfe44021` | 0 |
| programs/sbf/rust/ro_account_modify/src/lib.rs | 2280 | `3ddee8ac860e4be2ae1734595d7c9f91057b2641f0229a6a18fa748597a3b34f` | 0 |
| programs/sbf/rust/ro_modify/Cargo.toml | 670 | `0ee660a8b993a96c3453080f748888f740e6a2d709d1a7fc7ce5f373c78f6b64` | 0 |
| programs/sbf/rust/ro_modify/src/lib.rs | 6135 | `1f73b5b42432a0b2063e0257d4541a8feb13420e94a0bb34b17d9b9890d72309` | 0 |
| programs/sbf/rust/sanity/Cargo.toml | 623 | `ac9e7b7b34ff2df60a2acc44398404b2aeeae1fad9da604b29af2bb63114638e` | 0 |
| programs/sbf/rust/sanity/src/lib.rs | 2862 | `824cc33f308830ad6cf02b309391e68d5c0cfdcd62f9bb013f52ded6b91ec487` | 0 |
| programs/sbf/rust/secp256k1_recover/Cargo.toml | 517 | `48ce6eaad88052d924505cb4c2dca2fc2c58318ee81cb2e61b95b278c5015dab` | 0 |
| programs/sbf/rust/secp256k1_recover/src/lib.rs | 4332 | `9a8c0d88203e4bd97271ee19c5c7b06352c40c3a519e6ad73141dae27046afaa` | 0 |
| programs/sbf/rust/sha/Cargo.toml | 682 | `f1b322abcd34ccb0d78dc50d6b2afa8d8bbe50f3d0e0f1abc5d06f5b2cb00c88` | 0 |
| programs/sbf/rust/sha/src/lib.rs | 1730 | `2f8e298b8d414adc46d9126ba7066e285be1afa0f18487ae8b7e2d5a8195d9fb` | 0 |
| programs/sbf/rust/sibling_inner_instructions/Cargo.toml | 634 | `7740ddeebe72fe9aab5648225757f67ee7f6907cd56599f3ab5561843330cf99` | 0 |
| programs/sbf/rust/sibling_inner_instructions/src/lib.rs | 1926 | `0c52c2116eb66c101a552727c5457c3f2666a8d8ecf3b60da4a1cdcfde41002b` | 0 |
| programs/sbf/rust/sibling_instructions/Cargo.toml | 641 | `50a3d1941c9a8c8d3ff1bc5ba7d93fd9fd4ad4a92f7624cbef3ea551e4fba63b` | 0 |
| programs/sbf/rust/sibling_instructions/src/lib.rs | 2889 | `4c6b960721a03b9a850bdcb8313cc79701fdca7d8d5cd2b78209c9a60fb56ef6` | 0 |
| programs/sbf/rust/simulation/Cargo.toml | 679 | `55002bae2dfcbb8421e36efd71df1657d9a445ce49d9e83b82c94ce6653e05cd` | 0 |
| programs/sbf/rust/simulation/src/lib.rs | 1857 | `cd11268c232aa8a87ac8f09fa45ba635b19db668e832e08f47af772a08369e66` | 0 |
| programs/sbf/rust/spoof1/Cargo.toml | 698 | `1ac3566e1fa4bd1cfa754494e2440171302cca1bafc433247a9687cd95dcf1c0` | 0 |
| programs/sbf/rust/spoof1/src/lib.rs | 1339 | `a0df0025248607eab1133e88ee58d351c8beeb6dfae887103c8ab604e7a7ca8e` | 0 |
| programs/sbf/rust/spoof1_system/Cargo.toml | 520 | `64e971a7027f2828934163c9a3609b050b3f468f1f7b118abb608a0936beefdd` | 0 |
| programs/sbf/rust/spoof1_system/src/lib.rs | 564 | `a00a86f389c4f795490045e29c346b31fc397b40f9c99311818456ef2c2707d6` | 0 |
| programs/sbf/rust/syscall-get-epoch-stake/Cargo.toml | 597 | `da3ba551f2ed04a63d95593998f45c078270368ef2773bab04a296a28513c3df` | 0 |
| programs/sbf/rust/syscall-get-epoch-stake/src/lib.rs | 1195 | `0bcb524a2b379620dac27c5cb1122f28b71e10a5547ea102c17c8aaf0fc73082` | 0 |
| programs/sbf/rust/syscall-get-leaders/Cargo.toml | 604 | `fec72db0c82023e58d370029c232885814305a75666e6c5e7590aacb9ba443ec` | 0 |
| programs/sbf/rust/syscall-get-leaders/src/lib.rs | 1426 | `24461586e4cfb7aa9eb04afb63317e96df18923c79458be53bab1c3670510884` | 0 |
| programs/sbf/rust/sysvar/Cargo.toml | 930 | `24438800ea89e4aa79f235fad8a3e5e02552f543f83f4cccd2977a1ac765026c` | 0 |
| programs/sbf/rust/sysvar/src/lib.rs | 8938 | `4d9d918864faa2b32ae3d81847e54f29c5e9abc3850e07e3729e97cb79218aea` | 0 |
| programs/sbf/rust/upgradeable/Cargo.toml | 626 | `1dc78c63ccffbad9798c1879769482426fb08e44403cbc204e1d04744121e1f0` | 0 |
| programs/sbf/rust/upgradeable/src/lib.rs | 536 | `51bfbd88126c3dcc04c27a986b3257c57c54723685b7ecc08ee5624fc21320be` | 0 |
| programs/sbf/rust/upgraded/Cargo.toml | 620 | `83b401afd6eb60c0edc042a76bf56f84d92621ec15d65d743fa2e9a8f7f472b8` | 0 |
| programs/sbf/rust/upgraded/src/lib.rs | 530 | `503ce1bde16a555cbe69ea4c9181f232bdd2f191c4900a7e302a4b67107a87f2` | 0 |
| programs/system/Cargo.toml | 2359 | `50f32c35199197a823512adcf81f2f6d53ca003495fd17acbd9aabb75559486b` | 0 |
| programs/system/src/lib.rs | 283 | `fe722d8aac12cefd8603a622c9871cc3162bd1e47758eec4eed4ab04fdee526e` | 0 |
| programs/system/src/system_instruction.rs | 46949 | `8b899d23e210836230eccfa2adea577db8fd468ad9eb55d068e97dcf723354f7` | 0 |
| programs/system/src/system_processor.rs | 80389 | `4170d668ff60e9e2b3f944700ed59514e6555a4678df450cd2798c692abf392f` | 0 |
| programs/vote/Cargo.toml | 3325 | `ab35739f4ea3721e1252c67b6dd3a25f8fffe090c2382a6cc1af8daf3abcf6e6` | 0 |
| programs/vote/src/lib.rs | 228 | `fdceac9485b1b2144af45259d909f4ee1090efad414ce7e9f4bc86e629f7710b` | 0 |
| programs/vote/src/vote_processor.rs | 10314 | `c98f79cf4ebc73d038704b37c890fa65ac1a5637b1cc0127547f6c82988b5036` | 0 |
| programs/vote/src/vote_state/handler.rs | 30814 | `2fd28b396a38d19a725391d5835e70d4a7d7b2a42ced99c80d9cc81b8111718d` | 0 |
| programs/vote/src/vote_state/mod.rs | 57450 | `2e995c2c02c621be953ab4de76a24d661e2c136e399206e970f5f22b90ccc817` | 0 |
| programs/vote/src/vote_state/v4.rs | 23309 | `ed93d04137da980122e94021871a2f3c5f983caaadb8a48fa04d385629a08623` | 0 |
| programs/zk-elgamal-proof/Cargo.toml | 1419 | `2055d9ba707ec4adb11589fe3dbadd38ead298017f9078981f52b7c5f85d49d8` | 0 |
| programs/zk-elgamal-proof/src/lib.rs | 14644 | `ec04d6f2bd4f000004ef211099fd8f3369f1b4dfdc53e90521117be004773c3e` | 0 |
| programs/zk-token-proof/Cargo.toml | 564 | `aa1ff06aa4cbccecab658c8e36bdacd64060c46759284fd1b2903ab24869f21e` | 0 |
| programs/zk-token-proof/src/lib.rs | 198 | `0d929759173bf63a81d6b570556dc4b7c3dfeec9603d14d53e0dd9e5d171feb6` | 0 |
| pubsub-client/Cargo.toml | 1399 | `f3070f02bb1e2f46cac91d651929fe93e10709cd960eb852c65e5a4d07c79c45` | 0 |
| pubsub-client/src/lib.rs | 88 | `d34cdf0d4349fe51089aec1a25d899adbe18c8e970dff84eae0cc571d39ce4aa` | 0 |
| pubsub-client/src/nonblocking/mod.rs | 23 | `8cb744f31cb343b5734cecedca5f08547f1e3da2f78abf672c21a22185a44f39` | 0 |
| pubsub-client/src/nonblocking/pubsub_client.rs | 29171 | `d3154dce58c571b79355d871b32d4a625d24b3fe34a4bec20d44913e8dc27ea7` | 0 |
| pubsub-client/src/pubsub_client.rs | 26986 | `153dca65e7f0db9a3b5f421955d9df27b6b9f4ee678c80ede6039090ec5a27df` | 0 |
| quic-client/Cargo.toml | 1831 | `8f4b8c7b8102d12421c2873c0a287874a09c3c994cc9995ab16573e401f0aa15` | 0 |
| quic-client/src/lib.rs | 7887 | `cdf7b97c5e0ad1385ef23dd3c0c0347702cf7377c78aa4b3ea68629d29908106` | 0 |
| quic-client/src/nonblocking/mod.rs | 21 | `46539172217670f3400f381437ea5bf5e4d1ff9acf628739f5d327fb7bbc0fe8` | 0 |
| quic-client/src/nonblocking/quic_client.rs | 21826 | `0e967e40bd4f79ee1108edeb425472b186b9b64cce8b4add0be5f0aa4b7c00b5` | 0 |
| quic-client/src/quic_client.rs | 6458 | `d216c80faebd809afeb3d8bfcf7795e9a43e57ba582f932bc4e55bd31464ece8` | 0 |
| random/Cargo.toml | 898 | `c07cc3e730ab9f8775641cf338935284900ce1beda7db363359cbf7c1b66c5e5` | 0 |
| random/src/lib.rs | 74 | `9ac3ca5dcef78290751cdc3b539a89824cc8dfa80c27c2668621db58fa6c6ce2` | 0 |
| random/src/range.rs | 10246 | `e7647ee71fcee213e618f0307bc432dcedb114972a9c16f4bea4300adb71607a` | 0 |
| random/src/weighted.rs | 4472 | `d582e775849d394798437f0b395a7c998e16ef08fe3fd129448a10d32bf1e01a` | 0 |
| rayon-threadlimit/Cargo.toml | 723 | `2e264c124abb48067ec4a08879008afffe7c7fdedecb9a7f84ee3400a60c150c` | 0 |
| rayon-threadlimit/src/lib.rs | 796 | `fa278b2b01bcb81c5c3ee135c18a8c78f1c9ff1882bad2527a1820c5f93b94b2` | 0 |
| rbpf-cli/Cargo.toml | 457 | `55b674ea173b43ce6975937c97eb88e22a4f31c67fb723c117807dddd0935281` | 0 |
| rbpf-cli/src/main.rs | 189 | `c601c87a0e70a54bf227e07feacb5ff1f396dd87882c7be353b750b51cde4299` | 0 |
| remote-wallet/Cargo.toml | 2219 | `4c645c7150f5f3767944e41f1daf4daf926f563f32bb7fdabf7fcdb80a455a8e` | 0 |
| remote-wallet/src/keystone.rs | 29142 | `d608fc0ca99cc6118c9848645515706ca0a6c72f6b3101a3bc2309cf897f51a8` | 0 |
| remote-wallet/src/ledger.rs | 25686 | `2eff73675de897e1961df4b18e1925b17c51150e5085a6b3a031a40b3f3bda98` | 0 |
| remote-wallet/src/ledger_error.rs | 2520 | `71a0b93e2abc9f2809bbd872151e542d440aa915cb2c4754605599035187d470` | 0 |
| remote-wallet/src/lib.rs | 269 | `e8a2b4a2f3d25b247eadfb1c01291c9ee92bcbf404759d2fba97b86e6ceb1692` | 0 |
| remote-wallet/src/locator.rs | 18185 | `050fff06cd6052022df8859da181d9512374b38977b2a80e391f1dbd60fc6b50` | 0 |
| remote-wallet/src/remote_keypair.rs | 2036 | `b20762005a7c8c0dc225131e0ec854be408a5960a4d32b54c86126a1263b1735` | 0 |
| remote-wallet/src/remote_wallet.rs | 22247 | `9a3e8039f7be152f52c2f5dbcdda68adddcb987bb334df83f4766b6613b2e7de` | 0 |
| remote-wallet/src/trezor.rs | 7570 | `8c6a69305d7cc5031478eaf96a682c00949f1c8f0aaa9f5a6c7a04c8fe42fa0d` | 0 |
| reserved-account-keys/Cargo.toml | 977 | `cf0f8eaf9f369456e62bab107545e2d05a48292caaaa7bb9c4bfe7b764e862c6` | 0 |
| reserved-account-keys/src/lib.rs | 10256 | `accbdef70d55a10bd010382ff1e36c4f2009b5cc37def7b210e894dfafc68678` | 0 |
| rpc-client-api/Cargo.toml | 1138 | `8ae3d7433a7662da04592c03572b052acd00d857f27b093e622f83f66967b95b` | 0 |
| rpc-client-api/src/client_error.rs | 5419 | `09bffe5551f1794820d5b08c6854a0b54ca856f6cd1a865baa69b3e878ee8212` | 0 |
| rpc-client-api/src/custom_error.rs | 14729 | `e0c6dd8279cde929303dff8bd51bc3752ea536dbe2b04d4360c95579ccff6971` | 0 |
| rpc-client-api/src/lib.rs | 180 | `8baf6fdc6bdb7be1163563b814415be79f9e7008a34fa00936c382f7de9d9eb8` | 0 |
| rpc-client-api/src/response.rs | 1717 | `9859b8b90f7fd7c877effe2486e90f41aedbf6bdaf09f09bc4e05597164bf48e` | 0 |
| rpc-client-nonce-utils/Cargo.toml | 1773 | `959a0bad805cddabff4d6d3d2d1d0f3e6de496d9bc12dc154e4fb5c60d01bc32` | 0 |
| rpc-client-nonce-utils/src/blockhash_query.rs | 14123 | `a49f6f58dcbc069f779089c54001471c9ec2ae5378bd811581bc94b3efe80a70` | 0 |
| rpc-client-nonce-utils/src/lib.rs | 1604 | `2194dc4a29869d4e46384cd197a194d69481540d9297fa4c6e6d4a0cb14b66a1` | 0 |
| rpc-client-nonce-utils/src/nonblocking/blockhash_query.rs | 14686 | `74d720ec0f0526ddeb612568c3ba8385d22cbb7c4374b926d93de1badca85d48` | 0 |
| rpc-client-nonce-utils/src/nonblocking/mod.rs | 7764 | `476b8462bd6b00e3e7128badae23bcb018bbcede612cae46d6365ccef8577a62` | 0 |
| rpc-client-types/Cargo.toml | 1428 | `373ccfa4f5e2e78f0ce57d54d49b319e172b1ceb2230057a8bde041ef2c7b65b` | 0 |
| rpc-client-types/src/config.rs | 12352 | `ca424ba614cff4c70d6383a0b5029f7d603ce554a96344438f94f5087576d0e4` | 0 |
| rpc-client-types/src/error_object.rs | 111 | `4e2c9448a26f36a203c9eb1024e3e328d87a14d8792847023715dfa2a9d31d86` | 0 |
| rpc-client-types/src/filter.rs | 14355 | `062fa7127760071c8a01b423b11590356db00b994b2b2683255e22d6e70288b9` | 0 |
| rpc-client-types/src/lib.rs | 133 | `2702a76a2d0b1332238239edc6a4c8f2cc7d5714d70913536185378ffd4f035a` | 0 |
| rpc-client-types/src/request.rs | 12192 | `1a453a87b73255862fa66bde4c513c3e3a6d82cd2b24b462d43bb91db0b51431` | 0 |
| rpc-client-types/src/response.rs | 22716 | `53dca6053c4240f097572fd191b1fdccbde66582cd8183205026eca25c268529` | 0 |
| rpc-client/Cargo.toml | 2781 | `0fa926a60f03afc1ba5abf5ebbac1bde7347c23c2985a9b9a9b1567db6476526` | 0 |
| rpc-client/src/http_sender.rs | 10900 | `9b58f2ca3c4f6598bb717c71f43153ea0efda328c03518a300f291631484a8ba` | 0 |
| rpc-client/src/lib.rs | 472 | `beb5a4e45aac6eda116e74ca8101ca41732d9781711a4d5e2457c0ccae3c7c01` | 0 |
| rpc-client/src/mock_sender.rs | 25541 | `a931ccb1ae1980ee21084e422f286a4a15f75f17a2b08447c878ef148aef6c01` | 0 |
| rpc-client/src/nonblocking/mod.rs | 20 | `fd1374dbc7df7ff6b81503320120ed726b38c8d6393b9307357a656fba93d573` | 0 |
| rpc-client/src/nonblocking/rpc_client.rs | 204441 | `f1d9006407b38be6d9a474234683e22fa55e48d4b19d9904778a2459bd26edde` | 0 |
| rpc-client/src/rpc_client.rs | 213512 | `0088a57ce18d1929d1468102c4fac6f956720565dda99f1cbc6170ea7bf76c1d` | 0 |
| rpc-client/src/rpc_sender.rs | 1032 | `19f91ee5248941356e4201bad01453b9cb2a9fb4fdd35121c4d7c84234cbc30d` | 0 |
| rpc-client/src/spinner.rs | 1401 | `47bbcd97759abd3d26c73e571fad99cd094a69ab26ad2d352d07b4a826dfdbca` | 0 |
| rpc/Cargo.toml | 6071 | `a170b931117006d084048d4dbed1542d2cc33385508773381ccb863e7196f20d` | 0 |
| rpc/src/cluster_tpu_info.rs | 13508 | `275f4ea5ea42610afef6274f969a42ccdc4213b3a45a90fe4f12ad18ecbb1e0a` | 0 |
| rpc/src/filter.rs | 550 | `32ea066202875a66a8ddd592606b63b5e6c8e8acb338c2fa8abf99219f742064` | 0 |
| rpc/src/lib.rs | 666 | `b8073bc9fca6b8a69d93a60f630722dfaba023b5808b09554f2a0ae5832a8212` | 0 |
| rpc/src/max_slots.rs | 142 | `9e31dcdd3bd0b8947cc1e2057c4d29adfffcd29ee5dcae865b4814a91bcb66a2` | 0 |
| rpc/src/optimistically_confirmed_bank_tracker.rs | 49212 | `e5d2395bb8b69d0ff3031bb0cabaf965ec1d1ffd6f2f67cb493b2ea7e5a8a4ac` | 0 |
| rpc/src/parsed_token_accounts.rs | 4553 | `c3b5c19c0160cbc94a58614adae93d2a4cde6f228c4f77873aa18f57cb07e79e` | 0 |
| rpc/src/rpc.rs | 403341 | `f986f0e232b3be50f81090d0cea37e5c02839c2d99fe6a14783500c76f2faa67` | 0 |
| rpc/src/rpc/account_resolver.rs | 453 | `6e87adb24d26a294ac1da126fce1dbdda79fd1dc934b03ee57e0a9f55271b276` | 0 |
| rpc/src/rpc_cache.rs | 5388 | `8e62b84b7581c7baef52613fc49a8331b81602601e61dec128d47944da0c7b49` | 0 |
| rpc/src/rpc_completed_slots_service.rs | 2238 | `e73f5ddb934a4cd7eb6fb968ab26c26b8c114592dd62844544bf85f5ce7d7aea` | 0 |
| rpc/src/rpc_health.rs | 6403 | `d4f35ca1c7cac71cc3b8f7711118b281e76d5f83deabda5d1652999320804a0c` | 0 |
| rpc/src/rpc_pubsub.rs | 53096 | `0dc87261fa90be3111c76a90a911310c49948d3eae7fbe8cfe6320d9d987cdca` | 0 |
| rpc/src/rpc_pubsub_service.rs | 21045 | `6447370c8c461741c42b902f20f85c5f4e77a761326d0f85726a8c0947c91529` | 0 |
| rpc/src/rpc_service.rs | 57555 | `7a0c68db605c55afe50eaeaefe95fcf8035b66f642620eed0fe26fc609dc24f9` | 0 |
| rpc/src/rpc_subscription_tracker.rs | 32812 | `45516ef73f441570e3927aafc31738fcd86b101080bff64d7fb0ac511e317891` | 0 |
| rpc/src/rpc_subscriptions.rs | 152417 | `5844615b5a6c284b21abeebf3807fcb880e58137e70ca6a9eb646ecfcc9bc150` | 0 |
| rpc/src/slot_status_notifier.rs | 1199 | `38f87f5c5637d282259a0cf983430cde0ce348829563af12dfd1581888d572f9` | 0 |
| rpc/src/transaction_notifier_interface.rs | 646 | `ce65bac26a85e9f3f3e95009bab75d757bafeeb3893055e6ed32daaa545e96e2` | 0 |
| rpc/src/transaction_status_service.rs | 42408 | `5ea2a7626712eb13f0682722accabe92917627787f21851b07bfc236cdd7bd10` | 0 |
| runtime-transaction/Cargo.toml | 2560 | `5c0e07f3540c6189920576bb40a99becd4b586c035465e588d7d0614800c1b6b` | 0 |
| runtime-transaction/src/instruction_data_len.rs | 434 | `c4f89f388c5b53ba9db825e88e4519d0f2359f96b1f7562803d313d82cf35e4c` | 0 |
| runtime-transaction/src/instruction_meta.rs | 1245 | `0a993b4eb0108b4312b425c933b0abf9de3ac54fe28476978d920ced955d7158` | 0 |
| runtime-transaction/src/lib.rs | 284 | `fff2bed7bdb710d645647e280c84e72c8ec75b55ebe28bc093d38589007d2485` | 0 |
| runtime-transaction/src/runtime_transaction.rs | 5696 | `aad53d1d3c9123eb30e16bf4e6d5b0e05da6a1f2de21fac4586862adee39c261` | 0 |
| runtime-transaction/src/runtime_transaction/sdk_transactions.rs | 16867 | `f08d2e599669cc8f430911b0155768b46d34f818008647404f3346827098cb9f` | 0 |
| runtime-transaction/src/runtime_transaction/transaction_view.rs | 20345 | `e10eb8774eeefafd67e5da5ccb5f127fdee7ae9e61ac5213c4d5ae16acabe358` | 0 |
| runtime-transaction/src/signature_details.rs | 8260 | `50c278469034d5fb09fb3b4ed2c690d5e0fd7ff5f06ecd65a5f46a766da9f67b` | 0 |
| runtime-transaction/src/transaction_limits.rs | 26784 | `a873e0976fdf0da4632ca7f1671f0970b75807c9f877d0f7e768b8388f4a90de` | 0 |
| runtime-transaction/src/transaction_meta.rs | 18286 | `fc037830b1ee837e8eceae4d1911f4d94ceb42c7dc94d4082421217202129f84` | 0 |
| runtime-transaction/src/transaction_with_meta.rs | 1626 | `7858fe1122e57c1cd2f54ec4892ee8d77442badd434a464a3f0f7c307d10a9d5` | 0 |
| runtime/Cargo.toml | 9892 | `e2ff754d2459924512c658f8c5e27b45e555add3fdd1e346bf1ece36445c63cb` | 0 |
| runtime/src/account_saver.rs | 30647 | `2557cd51b9bc1971d5e38a907f981b366bb317be769cfa8e05564a041fd22ce9` | 0 |
| runtime/src/accounts_background_service.rs | 47420 | `ffba0a2b4ed7adaf2c5a1b09ce06349348281feb3bdcfa6919bad37ef87379a2` | 0 |
| runtime/src/accounts_background_service/pending_snapshot_packages.rs | 16477 | `576a23a59484f80d38f44170e732fecf7b70ef90ad40771ac4a6141269fdfc62` | 0 |
| runtime/src/accounts_background_service/stats.rs | 5319 | `94fb387408969cdc6481d0fd1c7079356308e91940246b5248cf7bec8d225198` | 0 |
| runtime/src/bank.rs | 295000 | `80af4b7b62bc4481da2e4fc1e342068d1dc022cbc10784cdeb9814deda6bed8b` | 0 |
| runtime/src/bank/accounts_lt_hash.rs | 76815 | `c7317b6bd936c14bdd6032816dc4a23b552bd8f29d0e5d2f768973b50449697d` | 0 |
| runtime/src/bank/address_lookup_table.rs | 2550 | `10b67605125a852fa6fa1c9caa26779c8a3c7adda81dd8bfb2572dc5f3aae243` | 0 |
| runtime/src/bank/bank_hash_details.rs | 11788 | `4e5ebfbd777f7c319538e84604ac23345e3f3eb0247ee5680bfe64ddafee9704` | 0 |
| runtime/src/bank/builtins/core_bpf_migration/error.rs | 2070 | `649876a0444778b4ad37f19e3876dbea3333a145773bd33a0923de63531b2755` | 0 |
| runtime/src/bank/builtins/core_bpf_migration/mod.rs | 88962 | `d4dd0d66df94aaff6ea8199b9521ff9b664ee29b92b3ea74b4949aa0761e17ae` | 0 |
| runtime/src/bank/builtins/core_bpf_migration/source_buffer.rs | 8400 | `48c90542df5117d9c6ee0dfb8643f24bf13af7736e3ad091a7eafb7dfc6ab827` | 0 |
| runtime/src/bank/builtins/core_bpf_migration/target_bpf_v2.rs | 6959 | `6e5bf2aa0d5805ff1e905ff9b69de36d628c4813af6859b179ed17b48385df4e` | 0 |
| runtime/src/bank/builtins/core_bpf_migration/target_builtin.rs | 11562 | `6d3780f1cbbdd52c3c2f2dc0c6336312b5683be48bafcf1244e5fa03af335fc8` | 0 |
| runtime/src/bank/builtins/core_bpf_migration/target_core_bpf.rs | 11785 | `2cabfbb237a61765ff6c4b32c27cd7cd688776608ab52a6986ccce9bbdfd9635` | 0 |
| runtime/src/bank/builtins/mod.rs | 35 | `e073eb191b1786d5114ec30969ef012420ad36295c0cdabc86c0e914ab12bbec` | 0 |
| runtime/src/bank/check_transactions.rs | 34688 | `dd658f8d93a0d292ed126c1128f5c7df55aee2daf2f03d505fc9697a9fa6a9cc` | 0 |
| runtime/src/bank/entry_bytes_budget.rs | 2090 | `163e1df7a4df51299dbfb8a503e055e93be935484ba6c2088eaca185b4add7e4` | 0 |
| runtime/src/bank/fee_distribution.rs | 38383 | `bae26987c4d9ade9a9da1266bca1e932ab169af23371ca728926f658849f969e` | 0 |
| runtime/src/bank/metrics.rs | 8683 | `278e51da3f1119032aa939227d0dcfd1633072d6472cf2f18ba4c4dce0934d55` | 0 |
| runtime/src/bank/partitioned_epoch_rewards/calculation.rs | 163459 | `7517793e094f28a7b2c9c27af8bfec03ae3f60bd2150f84e8d9984e14aa5be84` | 0 |
| runtime/src/bank/partitioned_epoch_rewards/distribution.rs | 60488 | `00ecb65d8409ccb044884591a2e1ed3a60222e1470546e3e5695b442ce55969a` | 0 |
| runtime/src/bank/partitioned_epoch_rewards/epoch_rewards_hasher.rs | 3740 | `2c02fb0c82635c1304f5acbca0c3b6d6091a063d00755f4e3320081063e2cfd6` | 0 |
| runtime/src/bank/partitioned_epoch_rewards/mod.rs | 80999 | `1815aa30b47e528c7fcba36ba8e4de72c82d40c575d703384c84c227bbf74cad` | 0 |
| runtime/src/bank/partitioned_epoch_rewards/sysvar.rs | 12168 | `e758e0caff9122a3abaf2ce15bf847cba1368eabfed6a2eca403c12796369b4e` | 0 |
| runtime/src/bank/recent_blockhashes_account.rs | 4515 | `d16aa0f79d14eb84584da74c1e48927845ee854474182caa48d2a4251c0a5235` | 0 |
| runtime/src/bank/sysvar_cache.rs | 10391 | `a82c408e8406eab0f098fb029e175563ae34c3dc35585d44cb493096d125fbc5` | 0 |
| runtime/src/bank_client.rs | 10981 | `c8b7754f8bd7449f712ad95b32b98dbde6b85843beee3833658a19f86b748baa` | 0 |
| runtime/src/bank_forks.rs | 57989 | `f3da1334f8936c1781ed570e2e66652c95907f1a9339b52f0f053498e4e7969c` | 0 |
| runtime/src/bank_forks_controller.rs | 18195 | `3c1220e2968e16dd0db7b35bf8f8f1c2a2701d6092387ebdcac4499f957c492d` | 0 |
| runtime/src/block_component_processor.rs | 53711 | `2028f393582afde338a69d7e04ca2e51a88afd4ac4ce9c1abecce633b9be676c` | 0 |
| runtime/src/block_component_processor/vote_reward.rs | 67153 | `7e2214baeb0bfd0043c9d2d5bd9d75397a35c8dc09f9dd6b2088f1c2d8fadcc9` | 0 |
| runtime/src/block_component_processor/vote_reward/epoch_inflation_account_state.rs | 13619 | `4e6a85df64eef7c21b7303f16dcc37b097ddbbb41cc51d4edb11bb132e860cae` | 0 |
| runtime/src/commitment.rs | 14499 | `abf9904047561ce76f41a9338859c11c96d95f9b62f6e31f70e9cf554254568e` | 0 |
| runtime/src/dependency_tracker.rs | 4949 | `2bb7036acd3e76fb1438a1acb4dab93e744ec91aed0ac10131eae73d2b9c5126` | 0 |
| runtime/src/epoch_stakes.rs | 37840 | `ea94869b32f48958a157886350bcc5f287a5eebe6951caf96b3c872c8b1ff303` | 0 |
| runtime/src/genesis_utils.rs | 28989 | `807adccbff2145947960d749e4ba5e4ceabdd9af963e0a9726453547c2883cf1` | 0 |
| runtime/src/inflation_rewards/mod.rs | 45984 | `62a87cba91240c71e80e99e0aed3a76f3d2f4c3dd3bc7436f74ecb0f5ba20f2f` | 0 |
| runtime/src/inflation_rewards/points.rs | 21324 | `bd8fb3306077386152c113515efa9dfb5ab7109bde6bd8e83eefa9bf67299fcd` | 0 |
| runtime/src/installed_scheduler_pool.rs | 39887 | `bb85507406d9a6074f4173e3470fdc38b5de76b24c1d1eda94211126baa5fefe` | 0 |
| runtime/src/leader_schedule_utils.rs | 5972 | `4540f675005638f3baa36d348795e8a7a1d1365c957fbd1fa865b660cb10dcc7` | 0 |
| runtime/src/lib.rs | 1719 | `d0407a398a253f0049ebf6d992828d842f4652804c28b0f8a6724033969f1385` | 0 |
| runtime/src/prioritization_fee.rs | 14559 | `6a7b3d6cee97b684cda861a52d57bd1a884a243e8998366996029a12ed1d3578` | 0 |
| runtime/src/prioritization_fee_cache.rs | 37449 | `eb80e221a8ee16eb3f1de5ba86180a3e22a78b67431ef163dc2f656402d74b75` | 0 |
| runtime/src/read_optimized_dashmap.rs | 9284 | `668ba707aa7564cb2b302cb49cbbae67882ef0c71f435a49a169cdb859d82736` | 0 |
| runtime/src/rent_collector.rs | 1107 | `62a33c618f3cdd9ead20bbbbaf37b2817f20cca4191aa7a6e1a208df57292829` | 0 |
| runtime/src/reward_epoch_delegated_stakes.rs | 5815 | `50cd1b43b0a7cdcd765d88c6a64011059d01947b50dba914e6e1d2a69adadf24` | 0 |
| runtime/src/reward_info.rs | 598 | `dde2dbbd0add718dfab58d5d42b3195920feb3da442653ada1b60fb6ee55dae1` | 0 |
| runtime/src/runtime_config.rs | 562 | `9b6fb2604d0c993d54c19ae7b9acaa750fe243cfe0dc90ad51968da10d4cfbfe` | 0 |
| runtime/src/serde_snapshot.rs | 34020 | `578e2a7f3c09edba163a469d29cd79cd1cec3b1b4af04901a36cb3ba4bea2e32` | 0 |
| runtime/src/serde_snapshot/obsolete_accounts.rs | 12595 | `0eeb71d08cafc1f49322758f4a1b03e10f6c78fba28e73d97280e14aa1ce0651` | 0 |
| runtime/src/serde_snapshot/startup_hints.rs | 3733 | `3a707426cd655148dfdb71036a6b885acf7d98255d7d5050aab86c5e599a6b7f` | 0 |
| runtime/src/serde_snapshot/status_cache.rs | 28166 | `fc45ee0aa7bf5aa93dcf9de51d7b94ec8562891fcb2457dda9874698cf9be0f1` | 0 |
| runtime/src/serde_snapshot/storage.rs | 885 | `1e2d564c29c4959c1db5879e687ea7e9e615f4495009bb2b9b5d51a89c2e1f10` | 0 |
| runtime/src/serde_snapshot/storages_list.rs | 5596 | `6e38dcb1ad20079247bbcbed4c49149a6c621e34264c6ee046072616f750f1c8` | 0 |
| runtime/src/serde_snapshot/types.rs | 3620 | `1d2989bfcf97734496ac842db5aff789c748e69c10f3bf76b6bfd0b2ce40c7de` | 0 |
| runtime/src/slot_params.rs | 13838 | `d3c953d032eb3bc60eebc9bd28589c436585df84672049b51534b2a71392e0f8` | 0 |
| runtime/src/snapshot_bank_utils.rs | 120287 | `00c745c307154d6cee810508e345088ff3749005af1ec7cbcdbb6a8c8ce08918` | 0 |
| runtime/src/snapshot_controller.rs | 15202 | `8a7bf3e5093675f47a7203050de42cdc26733ed3e9937763dbb4e553f798b893` | 0 |
| runtime/src/snapshot_package.rs | 3647 | `5e1736c768d4cc46f3979f161251225b1fd8bab23b197089af3742260bc865c8` | 0 |
| runtime/src/snapshot_package/compare.rs | 16089 | `a4103261502202671abc41890e9e89da045c777af0a2d20bc384df0f58f207cd` | 0 |
| runtime/src/snapshot_utils.rs | 113372 | `3c815cc3329f9af9d64fe38baefa4fec4c9c8fe05eb21b199a7b6ab5b7d173eb` | 0 |
| runtime/src/snapshot_utils/snapshot_storage_rebuilder.rs | 15129 | `501bbc6f186cb7d06d0797639e3fb082754afcd901574cfb1e028f109782a31b` | 0 |
| runtime/src/stake_account.rs | 3250 | `72eb001f635ea7936490274d4444dcac3315cd52e6ed0076257337b6fe8bed4c` | 0 |
| runtime/src/stake_history.rs | 4804 | `16ea1000f654b66904017d2e895a7fdc48b398a1e0664a900a6c37ff1df70d88` | 0 |
| runtime/src/stake_utils.rs | 2690 | `fd4a0cd3d669d210a9d945a9b55dcb9f33427394c396a538e928168171758d73` | 0 |
| runtime/src/stake_weighted_timestamp.rs | 27274 | `31ff084535cc51fa186692a39047b6bcf102a366f7d8c175ce635eeb65bf0e6f` | 0 |
| runtime/src/stakes.rs | 64446 | `005b00b195cf3e58c9ba35321843e3b6351884acd00679bf043a4414f3d46ad3` | 0 |
| runtime/src/stakes/serde_stakes.rs | 1729 | `25ed42e21a7fd696bf27929802ca0135280f90c8b87fb85a606f38d4ee5ad7f3` | 0 |
| runtime/src/static_ids.rs | 374 | `2f6f01323ac1fe6c96ab3cbb9a7904347b35a709e1fedeb094b76258b5c26ab9` | 0 |
| runtime/src/status_cache.rs | 33666 | `a29b9737a4b3529b373094868abd206addab5e50d099e7ed72df659757947817` | 0 |
| runtime/src/sysvar_account.rs | 2944 | `4d31acb00cf9fbfdc91f675c5fe878b9763e21ba2d03d261d60db58d5153f751` | 0 |
| runtime/src/transaction_balances.rs | 5278 | `2d2ff584f087f23b6bf513a0a8fe0ffb6292606bd0877e3e235b5389e7793967` | 0 |
| runtime/src/transaction_batch.rs | 1346 | `be2baa5b086db6a61bd9df1fd07cc3e3d974e46d82f7bb7352bf34bb12c0e7b8` | 0 |
| runtime/src/transaction_execution.rs | 19282 | `049046fd97a98911aa0facb1f76a261d8aae5ccde6d945ef156d4b7a56f7dad6` | 0 |
| runtime/src/validated_block_finalization.rs | 30935 | `bce858dba2509996c185c579304ce326f22660467df2cd76dd1aed8223b731c7` | 0 |
| runtime/src/validated_reward_certificate.rs | 10559 | `1922c309dd4d68a17237595df7f74d643d886c74f0cdd7faadee69bc674c9bd4` | 0 |
| rust-toolchain.toml | 32 | `c4c36013e4c16a3bf43f4327ef036df55374b5c97ffeeaf7254c25f21ed468bb` | 0 |
| scheduling-utils/Cargo.toml | 1144 | `35a6178688a12cfc0d69d8769a5f3c29141c571a197912bd84d4635362a36205` | 0 |
| scheduling-utils/src/error.rs | 6954 | `e521fb50fc69f72db147c75c449eeba4ee744d3269ee6d0aaa6ae548d9bc6f9b` | 0 |
| scheduling-utils/src/lib.rs | 165 | `47945448ec114ddbddb7b2a283ae34fbc79e1eb4cf362829c8dd1dd5c8775872` | 0 |
| scheduling-utils/src/pubkeys_ptr.rs | 2219 | `631107d64eccf25bcde328f6b9875006de3b5e170e4f9265ea460c8c7f12dfe9` | 0 |
| scheduling-utils/src/responses_region.rs | 7153 | `c4b4c2077d407c2f3796e674ec7091ad23e27f394699288c65e90d70c91b87e1` | 0 |
| scheduling-utils/src/thread_aware_account_locks.rs | 25888 | `ed1b5813fbbd5103c012a42b8c6d100a4a03fe659b47f9c7ce6e1fa1bc58aaf2` | 0 |
| scheduling-utils/src/transaction_ptr.rs | 6081 | `dc20d51eed206265132e7a1f237810a7caa5a26480c3723099b47508a656bbad` | 0 |
| scripts/perf-plot.py | 1090 | `20ecb266262149a7c94d86f7b7240bb21aa84f3807651fb087244ca3f9d03993` | 0 |
| scripts/perf-stats.py | 3201 | `22c82b101411e87419d2661d3cb75df79aa664ce96d6b95f437fb8ba98bcfd11` | 0 |
| send-transaction-service/Cargo.toml | 2103 | `6aac4978966910762c5f993c16691bc9b184257514f89b52d70c6cecdfed5dc1` | 0 |
| send-transaction-service/src/lib.rs | 473 | `8af9cebf3e8f823c58dfcb3485762b45da52f607930aba8ce4cb593dc0faaade` | 0 |
| send-transaction-service/src/send_transaction_service.rs | 44575 | `fab725589047ffe55997f9c867cbba2d9e069f8bfb06f6dc896b2060f68c9ae1` | 0 |
| send-transaction-service/src/send_transaction_service_stats.rs | 4630 | `fb58c83d415d2e9bd109aee9f36f5d26b655ea35378a637d306ac35248a267f3` | 0 |
| send-transaction-service/src/tpu_info.rs | 1322 | `12689aa6511a0b347d3eea0ec4464c2a8f015e3963bb5df251a910cf30c504cd` | 0 |
| send-transaction-service/src/transaction_client.rs | 6403 | `9569c7a99fc8014e55f0d0abbd35eec02f7df52be27d14a681881a3f3e003a23` | 0 |
| shred/wire-format/Cargo.toml | 1002 | `8dd8b58ac6bcee5eea98c8fe87328768d761cfe62642afdca105e28178a78123` | 0 |
| shred/wire-format/src/constants.rs | 14039 | `645dbc8fde5cc9002a4c519279002b497bcd751ac25ad77d31a889a60c1a0b04` | 0 |
| shred/wire-format/src/error.rs | 306 | `5ef07aa9cdf5b5dcf3cabfd35be972053e310cf4cfbd48604c5811029e2f06ce` | 0 |
| shred/wire-format/src/headers.rs | 2761 | `f3c728ce2b5ba6a84643c999a5e89b2dbc3e2ab2884ff5292a026beaccd63d24` | 0 |
| shred/wire-format/src/kind.rs | 2345 | `ae7e17a5467ec94c1e0a1e53bcaeee44019455bdb6f75279880c32b326621c1f` | 0 |
| shred/wire-format/src/lib.rs | 338 | `2048b420038ecb3f525af44e360a0877012fd3703d39a0e6f208f44bee5205f6` | 0 |
| shred/wire-format/src/shred_variant.rs | 829 | `0edf026878af059d3bb4e7cde6adc8474762a1f28dbd14373e153ac25e08448d` | 0 |
| snapshots/Cargo.toml | 1595 | `25f76e4bfa334e6c62b469f8495151adfe80ae822192e6575626a8e277ffa6b5` | 0 |
| snapshots/src/archive.rs | 19857 | `2c073d3d94618a32881cc3debd38a7fcafff6761b21ebed8c6bca9648f0aec63` | 0 |
| snapshots/src/archive_format.rs | 5343 | `4295b8f153a9013acca351c4b10c91ff70eaf21f14697210d8f67c78ce4ac552` | 0 |
| snapshots/src/error.rs | 9138 | `ff1cf0015d29e9deffaa1dcdb3a41815fb44564c2b984d77910268ec55cbf905` | 0 |
| snapshots/src/hardened_unpack.rs | 34723 | `9891974c741875cfafb1ab62638f6ff7d60c75b2471798388bb0be0ad81ff8ec` | 0 |
| snapshots/src/kind.rs | 891 | `23791df37766c5359765ead841b9ee9d2519587976db38041daec97af6a52789` | 0 |
| snapshots/src/lib.rs | 647 | `17cd138a8ea88753464fd64520d4fa64bb319f52914e2553ebf7c2520a925a68` | 0 |
| snapshots/src/multiframe.rs | 7716 | `13b3f6e7f63ceb0f6ca0c25ecbfb5894f70f5db5f5b8acbe0309e12a0f3bab48` | 0 |
| snapshots/src/parallel_zstd.rs | 15026 | `b9332accfe23d6a059c07c1189b0872c02a361b27aa88dd52fbfc38d6cd26f93` | 0 |
| snapshots/src/paths.rs | 14440 | `987a7d5f8251984c5547ae16f126d282b5ef9b70da992f01a360a6d6cab676fb` | 0 |
| snapshots/src/snapshot_archive_info.rs | 4787 | `cc70e85b65467890ee35793f1fc986099bd9693933d90bad1de8f55d1c934ec5` | 0 |
| snapshots/src/snapshot_config.rs | 7090 | `bb9e79b73fd4b70621e68433a49b24c2f93b52b568c7587e1d24766a2f99a132` | 0 |
| snapshots/src/snapshot_hash.rs | 1608 | `9af956633d8e5816404413f65ea7e694457b6b93831837d883b66f5a2b8db355` | 0 |
| snapshots/src/snapshot_interval.rs | 265 | `a8ed46b6c5287abca9c52683e685bc3d1c704ec61804b4a7d74311c69e52b122` | 0 |
| snapshots/src/snapshot_version.rs | 1249 | `e777fb91d2a66c0a2178dca134543255660174ef7af619193d7c69bc1eed704b` | 0 |
| snapshots/src/unarchive.rs | 4879 | `79a7f6ed5106423ea8c567d35401851eae93647e858093387b2574bc5f940b3d` | 0 |
| stake-accounts/Cargo.toml | 2208 | `80ad3b4db360ae044427eba821f791685246d830d5f77c2d432c34d210f9ed1e` | 0 |
| stake-accounts/src/arg_parser.rs | 15015 | `921ced378e11a2e2bbe7fb54390b30c9037701882b4000e5ddb33ee4085e8b4f` | 0 |
| stake-accounts/src/args.rs | 10174 | `bee6d7d6fe4a40732e26a4c3ff2462fd6704b5dcdbc85ac74dcd1997a81ccaa8` | 0 |
| stake-accounts/src/main.rs | 9190 | `12da4f56e734a65f69f9b9726e46252e4470769ce8e7466ac82c07cbe6f4b7a7` | 0 |
| stake-accounts/src/stake_accounts.rs | 24323 | `448c5103cb2289101ea970f775719ae161742f48ff94b00aabad60419c230181` | 0 |
| storage-bigtable/Cargo.toml | 2639 | `2c63a78044ca90c3866af1fe9f79fe97cdce44c1d97699a4d12cf2315b19b629` | 0 |
| storage-bigtable/build-proto/Cargo.toml | 622 | `068dc9bbf67cc5f4ba72b68930e5c5e0d538d9ef27f5052b9651779e3b4223aa` | 0 |
| storage-bigtable/build-proto/src/main.rs | 1066 | `e003b8258da6039ee49789b431540d3a7c9f391f1831241c4704393a4791c361` | 0 |
| storage-bigtable/proto/google.api.rs | 19425 | `9c5c2cba65b17c8cad28befa5ced276afae2041ff04bf667f77f8c37751176d4` | 0 |
| storage-bigtable/proto/google.bigtable.v2.rs | 63352 | `d62238d72fa8c4f04efbdc1c0a6509978419829fbe914dec4f0339feb3efb42b` | 0 |
| storage-bigtable/proto/google.protobuf.rs | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | 0 |
| storage-bigtable/proto/google.r#type.rs | 275 | `3b3927ce957cabfeec4c3bcb158339d0da5a0b3a317a206b9cd895c6aaa421ee` | 0 |
| storage-bigtable/proto/google.rpc.rs | 348 | `e7299f4c7b62c117d23ea6f3ab5b3a607842d3e743e9d5dea3b3389c0921a406` | 0 |
| storage-bigtable/src/access_token.rs | 5110 | `f02f2f27dd915d0e9986ccc26f3abe95452e971b550fa573e4187c9c44524931` | 0 |
| storage-bigtable/src/bigtable.rs | 41530 | `f8308b6e4fd944f7188aae970871ad898d7009191d5ac5b05eb75a3bc5312ff2` | 0 |
| storage-bigtable/src/compression.rs | 3576 | `8f67c9274570cb5c93000a6c3616888b476539fd8c731e3502a16d31730cc67b` | 0 |
| storage-bigtable/src/lib.rs | 52614 | `4fc4171c2174934c1f3a7fbc09dbae1b2f1d35cea87f12e8a9b25d535e07347b` | 0 |
| storage-bigtable/src/pki-goog-roots.pem | 72865 | `6b1ad80fb0b67022b23a965429740c7643c50583d0f16e0a9f1357cd16d2255a` | 0 |
| storage-bigtable/src/root_ca_certificate.rs | 828 | `3d9cf5db73ea380a6112535ea46eaf8329da052940ddb311bbd1fd362ee86861` | 0 |
| storage-proto/Cargo.toml | 1857 | `db93c3363d3014395af80642f1443c93432cb39ac8dd963183b6787a0c379081` | 0 |
| storage-proto/build.rs | 1269 | `13e796c7779f8d8fd6dd3c2859b1ab42bb8f1452ee28b59532d51fb1bfcdc5ef` | 0 |
| storage-proto/proto/confirmed_block.proto | 3938 | `de20f385e31334a152fdc88e89e82602092ab28260609101572c01445c5a51a4` | 0 |
| storage-proto/proto/entries.proto | 269 | `d7bd865af74fdb0bc412de83c6d5fc710f86c5330b282080bfb775af94361940` | 0 |
| storage-proto/proto/transaction_by_addr.proto | 4087 | `31759c56f50105830d13f9a20e4b0a479d0247edb59c4422f607a97bed2baefd` | 0 |
| storage-proto/src/convert.rs | 90428 | `139c677171c8782c12e49c705a318a50de7d071c24a0662d73f70b3bc65d32be` | 0 |
| storage-proto/src/lib.rs | 13572 | `04a146987aa2ad817c0ed46095e15c889e193af651382ec111ad4332b195d347` | 0 |
| streamer/Cargo.toml | 2337 | `8bc458d437d296816d7d8af49af43bb5350ccfbea4334aeb4235b10c9defd52b` | 0 |
| streamer/src/evicting_sender.rs | 3695 | `8da47269ae7e158f8eef394378e74358370997d31fbb94a73f4ac9e728c1bf42` | 0 |
| streamer/src/lib.rs | 300 | `c14adc524731d431912e39127d119b3f3ff22a0673da4aa2d523b035f8e56f99` | 0 |
| streamer/src/msghdr.rs | 789 | `66c19f3d3c3a6e2a422ac229f2bbf3a65bb6cdf065ba4d87678224320ea2636c` | 0 |
| streamer/src/nonblocking/connection_rate_limiter.rs | 3174 | `64b3bed08bad5786157ded7b7e43c415089140d7dacaad474986b95c70646322` | 0 |
| streamer/src/nonblocking/mod.rs | 166 | `7c40bcc4ce7dd0c396e6b041da254abd27bd497be554095895aace2829b4dcad` | 0 |
| streamer/src/nonblocking/qos.rs | 6277 | `221591aeba49b2af9bfe1f17d43ee4e6638763a58b33ec03e1aa77e32fa6f56f` | 0 |
| streamer/src/nonblocking/quic.rs | 89258 | `eceab665326784198ee7843e640697895e38dcbaa545bace4ec1285226300425` | 0 |
| streamer/src/nonblocking/stream_throttle.rs | 29973 | `4be0948118313ee88d7d66d8191be5bd85c2eed05414023505327dbdb6443c99` | 0 |
| streamer/src/nonblocking/swqos.rs | 23247 | `9dae7b67be183f0e2e057a85d11c758a65a621cc45a2ce8ed84eef82afd842cc` | 0 |
| streamer/src/packet.rs | 14842 | `46e2ae6f149eb702a3190c0fb0ab5a8d42fcb69441a0be8a3adcae9715f15c8c` | 0 |
| streamer/src/quic.rs | 29561 | `2a54f1cec5da23df8acbaad2c344e6b113f3766ec937de57760355bb1234bcdb` | 0 |
| streamer/src/recvmmsg.rs | 17639 | `6e5556a900fb99496e24ef732425209648866240e82f8f58a1500eb916fbe592` | 0 |
| streamer/src/sendmmsg.rs | 18959 | `fbed800bb1eecd468cffef8b34ea58c03b6134ecffe071238b7aecd98a269b52` | 0 |
| streamer/src/streamer.rs | 20537 | `0d62a64e87e1cc1bc5b70882c352e45a06422383dd24f34ed1df96f1dca6f0bd` | 0 |
| svm-callback/Cargo.toml | 699 | `724f8a0e02803f48d72f2023049c6d086501d17c7c8c77fe131baac3366d4f12` | 0 |
| svm-callback/src/lib.rs | 2386 | `3b6175a7d12b30d72226ee467efc3fadc2c1cf40ea1cd56ddf4f5ca32d5a93d9` | 0 |
| svm-feature-set/Cargo.toml | 547 | `029a39acbc50702bf10f0cab73b58bd3c54b975ddcb00b16551a75f4dc72852f` | 0 |
| svm-feature-set/src/lib.rs | 4631 | `a633a37cc2bfd42c3ce65bdb4716bca28d06b2a6999b44721a68b94ebaee6868` | 0 |
| svm-log-collector/Cargo.toml | 687 | `b7429b7ddc7bc81ce08cfe161eeaf1b6e85a34ae8f50e437b5edf7c019294f56` | 0 |
| svm-log-collector/src/lib.rs | 4092 | `5a0e95fe03a82ee79dc52ad2a1fa44716697a7141f8c96dcde229a143c2e4bb8` | 0 |
| svm-measure/Cargo.toml | 642 | `24f79d5b189b1cd720430c46fdc715c0f5c01a70b3c2487d9b1fcb4b51930dd4` | 0 |
| svm-measure/src/lib.rs | 116 | `fc2aa4da8b926b77cd5ab308e8e845fbfcde05de72bb84b0d8acf042b8400d0f` | 0 |
| svm-measure/src/macros.rs | 7120 | `3e0cf0004484c3fee9a96582acadcd935604fc1a729e6f98e4d30150b6b810dc` | 0 |
| svm-measure/src/measure.rs | 3694 | `a2f3da3f364f2589ccbb537bd621891f6e41659ec77f317741a3d0172e5a2136` | 0 |
| svm-timings/Cargo.toml | 824 | `cb82e6ec235599b218936882aeb5a37fd8f494f0948b5e7364c1fce0bcfc074e` | 0 |
| svm-timings/src/lib.rs | 18088 | `2d402435df81ecc91f8260cc5d02c98e7c9c634e8042ecacba5dabe38260b9e7` | 0 |
| svm-type-overrides/Cargo.toml | 705 | `8b92ad140c2005e90b37641e136b878b4133def23f65a502424e59ef7eeb0a95` | 0 |
| svm-type-overrides/src/lib.rs | 1309 | `7259b861518b7bff3aeb2fc357cc185fd12e5672ff40670e2a25091aad49fd30` | 0 |
| svm/Cargo.toml | 7105 | `935b8782c7377b48031dcdefd6b1990f3529e7a293ff2b6d57ec4241ae5bf0a2` | 0 |
| svm/src/account_loader.rs | 96772 | `76ce682ef19a7f2914399339e0a4bb3fda87dca4f15b01e68f1bb8789643d30c` | 0 |
| svm/src/account_overrides.rs | 2204 | `7e3c6cd63fc857cd25612314c214230bd81cd7febbc72d6378320464db003685` | 0 |
| svm/src/conformance/account_state.rs | 1683 | `bb8bbb74c54717efce2f4bb898d8a50a52b2c22e6af665593508ca466048ab1a` | 0 |
| svm/src/conformance/callback.rs | 1100 | `ed5633e94f43a10f6aa74596dbb3f2a10d67c2cce537e8e840934c8fcb536132` | 0 |
| svm/src/conformance/direct_mapping.rs | 616 | `9c0b0cb74296f2456190953afc23f64272c254cd464c395eafdf57533b59f0ba` | 0 |
| svm/src/conformance/err.rs | 3727 | `616599029b4e9e5707aa0df57757824c09e61c0cee7784e47786403a1508f881` | 0 |
| svm/src/conformance/fd_hash.rs | 1175 | `de94c888c5a5647e84c4589c98ee973adae4af357cfb3cec1cd8c988c1722133` | 0 |
| svm/src/conformance/feature_set.rs | 2712 | `91f516b17d8a0be06b773ded53845b3b22538d84ff4f646d4dca2bad5c013292` | 0 |
| svm/src/conformance/fixture.rs | 4951 | `856cab9d78827a4a085b07fa3c62eee15889c39b227d66328affc3b91183dda6` | 0 |
| svm/src/conformance/instr/context.rs | 4714 | `217a39d4a89526c30f51e583e4d0cc85e87cd589121e8db85215e3f4ed319a07` | 0 |
| svm/src/conformance/instr/effects.rs | 3463 | `b109d8e3ada14a7b8d1dc25e425a0ee0e98ac3b5db2b9abd3caf118192411ec3` | 0 |
| svm/src/conformance/instr/harness.rs | 12990 | `5daa6c4d1cb798f38ce5392a05c10250251cfc23f9d025155e34e6d0a594d6ae` | 0 |
| svm/src/conformance/instr/mod.rs | 89 | `f8922bc846050d0609a0196fe14bb8ad0737ccd6e3b60500fc7175f234bcf4b1` | 0 |
| svm/src/conformance/mod.rs | 704 | `6d3c36bca7542e658586434f57e9cb01cb4db63eca3f0a68b25814267de0dd71` | 0 |
| svm/src/conformance/nonce_fields.rs | 123 | `37204f3ca32d3816d9135bb4048b7f928a11d98e3369737c5fb06781477e141f` | 0 |
| svm/src/conformance/programs.rs | 5784 | `44f4a2b0766f2a513255c0c7c4216696eac7023e654e47abcc10d4f9fb4f589d` | 0 |
| svm/src/conformance/serialization.rs | 1298 | `9f8945b34dd9f1aac6f9fa4ad5e92d340ed8136e044385f97987da01aa4d7d0d` | 0 |
| svm/src/conformance/setup.rs | 9520 | `6f295afd1b7e2c0bedfd9d4873a32418e061ed6fe1366eefc6f2db1e9d92e39d` | 0 |
| svm/src/conformance/transaction_address_loader.rs | 2802 | `4bba269284c89f3f3a25dd04d7da61d355d8c64f4a47b154d45c5ca8f8f6a384` | 0 |
| svm/src/conformance/transaction_meta.rs | 2217 | `5b244b3df331378456ff34bb0f79dc16aa37ac81671841839c085cd39474ebf9` | 0 |
| svm/src/conformance/txn/context.rs | 2968 | `efea54fa883acb46c739e35ed118bb1fd66cf59d0d49c3c1f932d7357cdcefae` | 0 |
| svm/src/conformance/txn/effects.rs | 5394 | `f3583468f87dd146e93077f3b4197c83c1644dee87b89ce75cf30955e228d035` | 0 |
| svm/src/conformance/txn/harness.rs | 16792 | `1e4444c7d0cda9e225f28813908f2312f2962593ed05607fc98e7985361dc66e` | 0 |
| svm/src/conformance/txn/mod.rs | 93 | `c0808405e994175065ef22bec4cb78843bb1e5e5654e2cffe10115c6ce2332c7` | 0 |
| svm/src/conformance/versioned_message.rs | 4067 | `31c8c3e6ba0188684ff9bbb8138be316c618ae565aa8e1cf98e05bf74f0095b4` | 0 |
| svm/src/conformance/versioned_transaction.rs | 1354 | `572693b17d6f7149c20c99b231bcccc6ecc68c389ce58b1ab458fbbfff436849` | 0 |
| svm/src/lib.rs | 614 | `d517b177d164b9d6c4e22a625937e003e5e607d26166584281ec0855068c6fd4` | 0 |
| svm/src/nonce_info.rs | 5042 | `c19cfe3acb9025668f495d223d4c3aef9dfa50edc5376bb802d23d3d47618374` | 0 |
| svm/src/program_loader.rs | 57146 | `0bbe6b8d5e49871f55898b3f279fa7ba589638c6b66fdb79ba64506e012dc996` | 0 |
| svm/src/rent_calculator.rs | 6314 | `b6a21eea4068e730936bce9f93f9a1cabc5129144aa2a813a8b7493ba9a28559` | 0 |
| svm/src/rollback_accounts.rs | 7562 | `bd3d252060ff861cc955ace12fcd3d6792a05b0ea3ba2877c9ed803cadaf732c` | 0 |
| svm/src/transaction_account_state_info.rs | 26149 | `7169976804a04bbd74954b4022edffcb443d611919450d251c21ae88478810d2` | 0 |
| svm/src/transaction_balances.rs | 6920 | `09542bd401eeb58ba669cbca7a7fb5d21e2c24783334a538e9b56ad56e87beb6` | 0 |
| svm/src/transaction_commit_result.rs | 1530 | `53c12d01d4d495ef32aa7df593f10e337e94c03bb97a1596558947ead5eee742` | 0 |
| svm/src/transaction_error_metrics.rs | 3318 | `a058a4a86b270623ff06d065a9d0c7be70fef9e0fd0521107ea9216e7f4c6fbc` | 0 |
| svm/src/transaction_execution_result.rs | 1817 | `1556be80497acf313ce12c0eb95d4d020882738cadbb31d14d3a271c92df408b` | 0 |
| svm/src/transaction_processing_callback.rs | 83 | `ced6f59247e82d2beb74a73fbfec31ead27e4278f09939121bce4710668446f7` | 0 |
| svm/src/transaction_processing_result.rs | 4453 | `72e23d02807720d64fdee13263fc3775e223582963b9d7fddcd817f9aaf328b8` | 0 |
| svm/src/transaction_processor.rs | 151099 | `13f0b494ed7c0063c734713e6798753c98d6cb7b12a992d94c12f747ea753706` | 0 |
| syscalls/Cargo.toml | 3395 | `81f6715ef9e480dc00a0d784e00ef3a96a6df48097dde094d72601d5fdca2383` | 0 |
| syscalls/src/cpi.rs | 4349 | `d9233c1ae8b5bc8c3d9b6f1f2eabf0118d04f5c621dde225239ca4780ba26ccd` | 0 |
| syscalls/src/lib.rs | 383746 | `6f5d8ac9edc25fa374cf421574dc6f63558e368dea63b69e36ff24bea8d9b67d` | 0 |
| syscalls/src/logging.rs | 4557 | `4df26b777338ad8c77b51686e43dfb2d478e2289a97d43b3b436978455197039` | 0 |
| syscalls/src/mem_ops.rs | 8012 | `aeef70722ffe9e4fa2d1c9676068e500a2f555cc70339acbec2880e21af82442` | 0 |
| syscalls/src/sysvar.rs | 8730 | `d10e5a5bee425290d5a176fb888a9ef49a3afa5042c5f4a40aada379b9c2b184` | 0 |
| tls-utils/Cargo.toml | 865 | `f12efa338f0f95c94f12d194696190f5ed3d275f9a490cb3da4b5ce7a812697a` | 0 |
| tls-utils/src/config.rs | 783 | `701f21dbe4274858f09e68815bcb6fd46c8b599e542aa2f259dea889ec91d5bf` | 0 |
| tls-utils/src/crypto_provider.rs | 579 | `43dff56ccc0cb0faa8de576ef4718bcd50162d249757057e98832fbf06942f10` | 0 |
| tls-utils/src/lib.rs | 685 | `b35465067c699f5bfc065e931998e70d63cd8cf14c0ae60da769274cc62f6e40` | 0 |
| tls-utils/src/notify_key_update.rs | 429 | `3ff9b2b33aa5c34c00557381828fdb635108c86b4d54a1f93cfcbdc09efe89c7` | 0 |
| tls-utils/src/quic_client_certificate.rs | 579 | `71208c034e60fd54e40f05ca661a73d199e4daced42b4e5ae85f801644d398d7` | 0 |
| tls-utils/src/skip_client_verification.rs | 2080 | `cc8e2f246bf709d47cf4daae54ede8f88df5bf931901ef8f502abc59b4bfa95f` | 0 |
| tls-utils/src/skip_server_verification.rs | 2269 | `1cc67f421d89276a44b01ffbb58c7b39a938f9f56f0156456f5f249de6f18585` | 0 |
| tls-utils/src/tls_certificates.rs | 10041 | `e350a729f0032e47e18f1ebe40039eb707fb292eb664976c2ee19efc2ae1807e` | 0 |
| tokens/Cargo.toml | 2974 | `34519c1441e33d5aa4e94ed5f15e90d97aeaa05597e60a73628a8d3562c52534` | 0 |
| tokens/src/arg_parser.rs | 26085 | `e897b965ce1c7f8929b30cd35dfb187f0cc9c8b2619a2172e169d478ee73a12d` | 0 |
| tokens/src/args.rs | 1411 | `491eabab60ee11479a7eacdc0bfd078c317c82ffd4d6f96dac37fb4ac3966849` | 0 |
| tokens/src/commands.rs | 98887 | `864e05f15432faf61e5413de29c5f80b0a0803f6c2fb36ed202eecd049cb9d4f` | 0 |
| tokens/src/db.rs | 14441 | `6616af86d4d332b98c358c3dd30a49ff4df24d98edb6e2a4f6e64f2f88151533` | 0 |
| tokens/src/lib.rs | 160 | `aed62dc5511002bbbdc957b788d7c47fdd15edab416b395fc97731395686b46b` | 0 |
| tokens/src/main.rs | 2003 | `825eac88edffeb38cfbc235c85ef37a6fca2d43b134676f810cc4121de29b0bb` | 0 |
| tokens/src/spl_token.rs | 7006 | `d1d6cfccf88b28488dc21284657eb0938a464745368368fe7e1c0cf3f47a27a9` | 0 |
| tokens/src/stake.rs | 525 | `0ee65c50b4d340118106b4f8afb84de2b76d49c9c80a4ef97363ba3c18a54e3a` | 0 |
| tokens/src/token_display.rs | 1816 | `c7ebafb603367614e76282e88756d933ce8f57e2a9012f06978e7179ae0eec6d` | 0 |
| tpu-client-next/Cargo.toml | 2378 | `2483205a85a44ce8caa5275c8bb960ff3767058c53f9b2213bd3cb5d5f468ea6` | 0 |
| tpu-client-next/src/client_builder.rs | 13488 | `da07b785ad15f03fcf63482c50ec899596baf1283f323e3eaf2278ad0f34a58a` | 0 |
| tpu-client-next/src/connection_worker.rs | 15111 | `55b7c6e4d961061d93a8b68d0be846a7b6121d418d86d33276f2a6f7599259c7` | 0 |
| tpu-client-next/src/connection_workers_scheduler.rs | 16358 | `289fc2c15a3d75ecdbe6aea07589a6c911e77a61d7f3eedfaa8ddb4b1e032d18` | 0 |
| tpu-client-next/src/leader_updater.rs | 2362 | `c8942a4b841a8b200a735a91fb281a39170b6a3a30c70913561e1eeba48ca702` | 0 |
| tpu-client-next/src/lib.rs | 1442 | `0f98bc8f8dc53977e46ae8ad22ccee7f0af014dd7f362cd1cdeef8c664cec8cf` | 0 |
| tpu-client-next/src/logging.rs | 161 | `53929397055e2156f6299e0b6b8aa2ef6d833ad5ca113fb4b460f0f610938844` | 0 |
| tpu-client-next/src/metrics.rs | 2355 | `336f2edddb24ef2467cb1344beb5db59c99869310b53ca9ade419ab73211ae74` | 0 |
| tpu-client-next/src/node_address_service.rs | 7047 | `95034e1a20e7134ebf730d76d90fd116a9c12ecbb44c1a2f0ac7c9230066c469` | 0 |
| tpu-client-next/src/node_address_service/leader_tpu_cache_service.rs | 24484 | `3e143adfc8015fe599b54bca9a14a2a2d8f40e9e8b667e45761b021ce22eda0b` | 0 |
| tpu-client-next/src/node_address_service/recent_leader_slots.rs | 4474 | `98b7dabb7d78aba83437f081f05cbd069db3f37d4fe94a65763879dfa0b9e9f1` | 0 |
| tpu-client-next/src/node_address_service/slot_event.rs | 787 | `52f89c6037dccfce99cd7c97b730c7fdccd990adc8a77a87d1a8d7ab8b4ded7b` | 0 |
| tpu-client-next/src/node_address_service/slot_receiver.rs | 732 | `fdb1c7a879451ad5641f3611748e8fc39588ea099e04b212f12213a0086d4c3a` | 0 |
| tpu-client-next/src/node_address_service/slot_update_service.rs | 2909 | `a0b22c5b839714af4ab203afacc819111d84678042fc49a2387e2c62e7a229e8` | 0 |
| tpu-client-next/src/quic_networking.rs | 4437 | `e52b593ae6b6b913d7e2ae61ce179fc8f2cf110b38efdcdd06e86604e0750d7b` | 0 |
| tpu-client-next/src/quic_networking/error.rs | 1438 | `0f1bf78125393f7974add6d4b229193e399cded03a49efd6b189f2152f7ac263` | 0 |
| tpu-client-next/src/send_transaction_stats.rs | 8201 | `d510c34245a64b93c95c7798b70de3587adbe148b0559121cdd14149d6ac6280` | 0 |
| tpu-client-next/src/websocket_node_address_service.rs | 4345 | `69bc6e47402fc693aed03ba0cdfcd60bf381f061a63e579d2080c9149594ab7d` | 0 |
| tpu-client-next/src/workers_cache.rs | 20387 | `cedadea41ced6e5aa1e0ab87528f97706a32a629d117480e4458bb78531505fa` | 0 |
| tpu-client/Cargo.toml | 1769 | `eac1ecfaa13f172fb892f175294882821e5ecfb12cdfc42d2e8a8cc5d3e7aea8` | 0 |
| tpu-client/src/lib.rs | 125 | `4ed7558afaad9a1d83a99d2a7138ecbb49ad9dceae66e09bf47126f1d14dd33a` | 0 |
| tpu-client/src/nonblocking/mod.rs | 20 | `381b22cc10e162b8da76240ee85f0a99b41dbe1873bd4d499f70e963da8189a5` | 0 |
| tpu-client/src/nonblocking/tpu_client.rs | 37545 | `bab0cafb26da045c1e9089aca4a788a95551a9a56c2b01aa584e81cf926f51ed` | 0 |
| tpu-client/src/tpu_client.rs | 12750 | `4ce80216c5ad85a911faf8beeda54a937f6c4fbc66173f87bafe1607cf3955a0` | 0 |
| transaction-context/Cargo.toml | 1846 | `854542289fcf3d554c7aa43a0f6f5b80f29216d747c03e56afc85e417bc904b0` | 0 |
| transaction-context/src/instruction.rs | 9979 | `cad0e5debd93adaa8f0f5f18d5dee7ade8f457b660c547ae7d3629d5b8235159` | 0 |
| transaction-context/src/instruction_accounts.rs | 17350 | `3d3c3457bcb48b62220e9b1c12dd1394db235553525e5dafa22f6a3dce9b889a` | 0 |
| transaction-context/src/lib.rs | 2274 | `95987c10b7d9e787b0c80270d3ceb2642b34942fd44cc80c916f9911399348ab` | 0 |
| transaction-context/src/transaction.rs | 78921 | `9bb45c00c59ed57609d790442811b4c9a4c1ef5db2fe558f1a126b93102974e7` | 0 |
| transaction-context/src/transaction_accounts.rs | 26161 | `d1b9bf1d6e0ba01191c8c5c9ac8284eabc03592aa1cf3ff005f85788cd97fed0` | 0 |
| transaction-context/src/vm_addresses.rs | 376 | `025f0e0a1c83b354d802165f17ce6138e1daf9f113251630cc0614348909c309` | 0 |
| transaction-context/src/vm_slice.rs | 1812 | `d75ae30ae7bd170c271306a5bbb4c1dc5a91f070bf888707df84d7a2ea3d3991` | 0 |
| transaction-status-client-types/Cargo.toml | 1672 | `f5bc4a4911ab109aa622884f8990102972418d780aec9cf30a76cc07f04ee33b` | 0 |
| transaction-status-client-types/src/base58.rs | 6355 | `84a5ceb2c5a214c721f7ed3961393ce34897a790e81e6ea42524f2bad9f8b540` | 0 |
| transaction-status-client-types/src/lib.rs | 44290 | `adfe5135c328339e22e9f50203ec85a08bf29b34ffece229c207e8727926d007` | 0 |
| transaction-status-client-types/src/option_serializer.rs | 4691 | `f195a4365509ba0dc53b60783127a56657d31b5d07042d042a03338a082f988b` | 0 |
| transaction-status/Cargo.toml | 2667 | `1e4358e419ab57de2b8cd266d3b3ef61b79e7d9843ffa30d47d9f935c52e2424` | 0 |
| transaction-status/src/extract_memos.rs | 4282 | `65b1a17ddd654eb80657483f8e662a23df84698c06a858b85745ca4a8b7ecc28` | 0 |
| transaction-status/src/lib.rs | 45105 | `c2b2d80926d2d830a924889f1111177350b44942766b2fadc62045c328914c34` | 0 |
| transaction-status/src/parse_accounts.rs | 6494 | `1e20e47bdc57a37a8bcd172fc64390e46454b3ecbaf35ac4ae350e08ef2e19de` | 0 |
| transaction-status/src/parse_address_lookup_table.rs | 14333 | `06be212ab44f8f4b63496e8c537834dc77a8c1c50d1c5f105db85786ec2c45e0` | 0 |
| transaction-status/src/parse_associated_token.rs | 27434 | `f4fbd04147be03c5987c59d2ec9d3bf8c92debcb91726b35547578c1ab38da1f` | 0 |
| transaction-status/src/parse_bpf_loader.rs | 31635 | `b8512dc80b4ca93dab8a99bd9556a08cabff73837972e7754fd8b28270f9482c` | 0 |
| transaction-status/src/parse_instruction.rs | 9430 | `fefa3d044da370a1950f127d81afad42140c308e484b088c8ec1736ca414761c` | 0 |
| transaction-status/src/parse_stake.rs | 61343 | `f730d7da31ddd74f85a16bf59096c3e0be584b86809938c6a91cc88737e5d17d` | 0 |
| transaction-status/src/parse_system.rs | 30981 | `770bc7f55b452d9ed48073bc87c4439aae6a4259cca453e5975e5754de39723a` | 0 |
| transaction-status/src/parse_token.rs | 97725 | `e1f73cd78012146b5b8315724310b549fee7678d66cb3b23ed3395fd439a464e` | 0 |
| transaction-status/src/parse_token/extension/confidential_mint_burn.rs | 33221 | `6df019f7fc2f00a1a368b49c09f678b4fc9357d3de766e875d79d5ddcc0f6132` | 0 |
| transaction-status/src/parse_token/extension/confidential_transfer.rs | 60250 | `5583f059fbf5ab0d979172d6609617988332418d55f967c2b5d9aedb09c7f294` | 0 |
| transaction-status/src/parse_token/extension/confidential_transfer_fee.rs | 18112 | `4e539942b353932c4edbca68aaa0b405b122f22bbf18261666ac5df939f4e426` | 0 |
| transaction-status/src/parse_token/extension/cpi_guard.rs | 5678 | `8d3abfa93f96ab1a2950662a4103ff45ce9be3100be08dbca05cb6abcef53244` | 0 |
| transaction-status/src/parse_token/extension/default_account_state.rs | 5761 | `130646d2196a25b32e577d4e3c49daa0f2ffa758f0fc51119b14bd2038868fc8` | 0 |
| transaction-status/src/parse_token/extension/group_member_pointer.rs | 7038 | `c9942c1d9cffeb4dd9bb1be2f9330bc4391447c94768278eaf32a72b9c180717` | 0 |
| transaction-status/src/parse_token/extension/group_pointer.rs | 6831 | `ea50777c0f5ea0499754983d0679032d52b95c5b5016b5236bc891b851fe9d1a` | 0 |
| transaction-status/src/parse_token/extension/interest_bearing_mint.rs | 2589 | `ddc9dae5674436781f160fc3b13a6d2bbdf84acd0f6e809e73d5085dd285948b` | 0 |
| transaction-status/src/parse_token/extension/memo_transfer.rs | 5922 | `3a45aeafbbb6c2d7b69cd82120a78aa0423086db151f6a52593e43b2d41c5fa5` | 0 |
| transaction-status/src/parse_token/extension/metadata_pointer.rs | 7042 | `55301652a6dd376e480eeb7c2d0e2a62a4bf9c8c604dcb1242565436c171795e` | 0 |
| transaction-status/src/parse_token/extension/mint_close_authority.rs | 2636 | `587e1649cba652afd987093c2d6b223e0a221d7ffd24969407bc235f2200a05d` | 0 |
| transaction-status/src/parse_token/extension/mod.rs | 675 | `b8149e23007ac520ab959a9ccb8a91911f74d7b299abb4b6c805a9ed6376eea0` | 0 |
| transaction-status/src/parse_token/extension/pausable.rs | 2740 | `4b40f1a09ddda8996caa4a3ff4e47f4f6ab78bad2e9fd51c3768fb394cba5afc` | 0 |
| transaction-status/src/parse_token/extension/permanent_delegate.rs | 1713 | `c8724e392c946b3a4b462870c4c1969424262b48d147526b465bdb3299869318` | 0 |
| transaction-status/src/parse_token/extension/permissioned_burn.rs | 18149 | `5b492a926c6f545f67066c4e69f9bee8fa3bffe34b3cf1b81c37f6a63fd07744` | 0 |
| transaction-status/src/parse_token/extension/reallocate.rs | 4146 | `b7295c54643a429cbe6588e2107a5b3f31ed07a49e27fe5b9b16f8b4aee005bc` | 0 |
| transaction-status/src/parse_token/extension/scaled_ui_amount.rs | 2743 | `28b35fdea6394c1c082cb9bac6b009bc8d69e33ff3df0f4577d11c3a75813f52` | 0 |
| transaction-status/src/parse_token/extension/token_group.rs | 10492 | `460cdb80d86bb4d6d17b594c4013f7eb26e556e6afd7526100a5712c85b3884d` | 0 |
| transaction-status/src/parse_token/extension/token_metadata.rs | 14408 | `9b522fefa7c292437a44dccc2519671e116b303f7402b7bca472c92ac172da32` | 0 |
| transaction-status/src/parse_token/extension/transfer_fee.rs | 22095 | `1931cff98a67bfbba034259985b535c42840db506f2d2b2ea3ee3e85b782d076` | 0 |
| transaction-status/src/parse_token/extension/transfer_hook.rs | 6764 | `30d62d4bfe37e6b735b261de5ae003074db96c725cc74e65f9bb4558a827308e` | 0 |
| transaction-status/src/parse_vote.rs | 31939 | `fc31c791ace8911332f3a1fe5455fd34957389650cb2bbf866163bb503c5d4bd` | 0 |
| transaction-status/src/token_balances.rs | 626 | `cc2ab8700539b1db54e5718081dcddf87832859d8dc1059894173d201c1e0da8` | 0 |
| turbine/Cargo.toml | 2990 | `0cfbf3c474869efc08e6582b8b06aa17b34f848b40c46d0665dd5d74caac349f` | 0 |
| turbine/src/broadcast_stage.rs | 25230 | `1976e5c5e0eadb4bf0fbefed007f7ceadfeb6f9052c222980020a0ce70bc4e6c` | 0 |
| turbine/src/broadcast_stage/broadcast_metrics.rs | 12819 | `60068784a1b9867be8f85e281fd18ac818f63ae8d0c81043067da3e3385c2ca3` | 0 |
| turbine/src/broadcast_stage/broadcast_utils.rs | 26181 | `e881ca44daeea2983bfb859bc2c7c3f2d91776b6ccbf85c52c1a8825ec456aa8` | 0 |
| turbine/src/broadcast_stage/standard_broadcast_run.rs | 55912 | `274d270a21b08dcb4fc49a69a669ed6d8d2859e63fddf3f47f7a8d5f316298ce` | 0 |
| turbine/src/cluster_nodes.rs | 38540 | `0f3383a5d977bbed6550fe262d58befdfc20dbce48323c6cccbdfb681459f458` | 0 |
| turbine/src/lib.rs | 319 | `e1907e424606be4e9672b67d8c256c6976d44594a8ed602915e85190752ed845` | 0 |
| turbine/src/retransmit_stage.rs | 33612 | `3c23911a6b91fcc6189b4cc5fdaf0098794e53dc5f9f8dd2661b33ff05acb499` | 0 |
| turbine/src/sigverify_shreds.rs | 46061 | `44b0d10daf4b4eaa002e873a74d87fe7e8a337a506a9c7f288a0330589f5ba96` | 0 |
| unified-scheduler-logic/Cargo.toml | 1529 | `ea5c66acc1906632f99f62efa468d163fcdf2919870bcf20b5088c5142af7791` | 0 |
| unified-scheduler-logic/src/lib.rs | 114150 | `9597aebb5000f355b2ff1caf2ac976be2fa6b1c76671d0c990071caa46873152` | 0 |
| unified-scheduler-pool/Cargo.toml | 2078 | `9e1d57d34dfb2e8184bfa8e3fe521e6b3ec308de97d21d8af80509cbc5c0e020` | 0 |
| unified-scheduler-pool/src/lib.rs | 177614 | `69a60005ba920e94766aae9cbf0d071773618f88082b8f5f5167d88e35b76fbd` | 0 |
| unified-scheduler-pool/src/sleepless_testing.rs | 13747 | `4390dd26021ac67b5ce77f8a0657b4bb3c56df66d996f13f4e77b4250c712774` | 0 |
| validator/Cargo.toml | 4364 | `1b8982e8589ce7db3a1290a6fef4d4a2eadbdcbf236f078182000e54ab07dce5` | 0 |
| validator/src/admin_rpc_service.rs | 74659 | `7d027c5f94523e0335596ec1abd478459f297856060816c2b0972aa510c7f7de` | 0 |
| validator/src/bin/solana-test-validator.rs | 22820 | `e82efe724ed2e94ca034a457d099af185d7b74e6ed55f5892bdb6aa63530a0f9` | 0 |
| validator/src/bootstrap.rs | 64489 | `9e6a935c7de0d3998aea1b1bf0d0235408e035019ab7f4109a686275126e9907` | 0 |
| validator/src/cli.rs | 39331 | `f425c74e6bd546a5605a92ace0fe25ded4e13375973582faae66044348c54afa` | 0 |
| validator/src/cli/thread_args.rs | 14797 | `07ebf737fa3a97e806322e3b2fba0b8987b9f108465f8342065eb0156908cf22` | 0 |
| validator/src/commands/authorized_voter/mod.rs | 5571 | `c98abfb4ce0a776226b3e93aafeb6854218791fdbe0d17f44a67f81bd70f8a00` | 0 |
| validator/src/commands/blockstore/mod.rs | 2366 | `b6aedbf7ab2830f5dd07e4cd756754ef66cd9dfb7eca215f4bfcd34f1a747eb4` | 0 |
| validator/src/commands/contact_info/mod.rs | 2766 | `c2c227f29885931d9075ff7a9afaec55bcba1ada31709360b9a02a6b7ec2a364` | 0 |
| validator/src/commands/exit/mod.rs | 9708 | `9fedbeda9e8ca09f59b8027b31fdd911fa4a3b751dae047c5344fc828ec3c392` | 0 |
| validator/src/commands/manage_block_production/mod.rs | 7496 | `06e9ffa29542081fe396bb51189241c72b490b5c136ec7e389b2ad4639c651d2` | 0 |
| validator/src/commands/mod.rs | 1680 | `4d56dbf67ebd87b4485b3686d666a9e20a7de204fadd1ddf72ba1211bda29f60` | 0 |
| validator/src/commands/monitor/mod.rs | 543 | `d2dba04de1e0418a633ec3759ab6b3b51469f40887dbd5403dafa9eab797b48c` | 0 |
| validator/src/commands/plugin/mod.rs | 7270 | `85eeed8b04204be60480b1eb65a99f7d7e8c8e5c4675d81d6cb5e3bd5d2ccc90` | 0 |
| validator/src/commands/repair_shred_from_peer/mod.rs | 3892 | `80f61b71241ff3e3c79367a4b061eb65bf6364211ec7ba5ff9b58ee3e2d30b9c` | 0 |
| validator/src/commands/repair_whitelist/mod.rs | 7389 | `ca208a183bf157b08be65784ecb50f9cea79d299f6e7b59713c830f573faf6c0` | 0 |
| validator/src/commands/run/args.rs | 47911 | `a127f1da6a62b4646ce16284429fa1f7e03a729f7576aae9aa629800a48050ed` | 0 |
| validator/src/commands/run/args/accounts_db_config.rs | 17987 | `b720a929e8d3797f7f96309d64acdbb0d0ecacb3e7a5a079faab6b7044484462` | 0 |
| validator/src/commands/run/args/blockstore_options.rs | 15552 | `f019dd5100d4aa405c9d0b93f30a2719e34f481c03d21e82edf539b21e53ef18` | 0 |
| validator/src/commands/run/args/json_rpc_config.rs | 19381 | `5efeef6935337b3752fed89f37ef48427651a934e485257d2bea6da800e08ce5` | 0 |
| validator/src/commands/run/args/pub_sub_config.rs | 11865 | `4dabe98cf6c308a8b620e9e8b03bd9f8c1a32a1dd2ebdf132bb57358850ca44e` | 0 |
| validator/src/commands/run/args/rpc_bigtable_config.rs | 10714 | `a457d0b458781bf795d78d44c48932314733703e6e05e06592fa6b2cc5c4da44` | 0 |
| validator/src/commands/run/args/rpc_bootstrap_config.rs | 9142 | `019d1f3bdfd4fc3ac5e0e6a0949196bc1b757e6105b2038c19dd6e07c45f3078` | 0 |
| validator/src/commands/run/args/send_transaction_config.rs | 19333 | `af5b5a482225e46dd45b6e91cb0ece7470b6d69d8a1ccc8834ba9e8a5dff4e23` | 0 |
| validator/src/commands/run/args/snapshot_config.rs | 15365 | `7b8ec71955cbedd0f08cc4dd59018b9c755588715686759d30977b9d0e7fb37e` | 0 |
| validator/src/commands/run/args/tpu_config.rs | 10047 | `fe819915776eb68452ba884e22dd28313d61dfcaf0a414b633d73972722d9249` | 0 |
| validator/src/commands/run/args/xdp_config.rs | 5908 | `34046979de6057025b2d313d590b6f97d2dfeea55e817415a233452be822a9cf` | 0 |
| validator/src/commands/run/capabilities.rs | 4910 | `8c4cc2a82e27c33f4da8c6f9a9fdba2e921ea02963525e3c66f3f5d5a9fd6db2` | 0 |
| validator/src/commands/run/execute.rs | 29966 | `1d464b3b13b9063c0c077dafe11ac4cbffeb571598a08bbb89e72dd6449d656d` | 0 |
| validator/src/commands/run/mod.rs | 271 | `b314f6c03f92d104e0d122fdd6809f12f375ded3402713b3f2f292c9becff6c7` | 0 |
| validator/src/commands/run/storage.rs | 4642 | `852a6eb6aa40e597ddaf7ed21ccfd9108bdf1028e4f348a989130249bbde5753` | 0 |
| validator/src/commands/run/xdp.rs | 5358 | `4545dae0fdb739da5f657405deaf5cfabaf0a424ffa72f2f733574e25fa943e4` | 0 |
| validator/src/commands/set_event_filter.rs | 1066 | `96886dd9423d0023f8fe59745738e0aae27e8d95ef527e8c61860ffc24666477` | 0 |
| validator/src/commands/set_identity/mod.rs | 4672 | `25b0fcf6b5b908231f7288eeeff9c9f9e3ba340dd237ddc6d4c0ba142913a53e` | 0 |
| validator/src/commands/set_log_filter/mod.rs | 2030 | `f2e9a23ffaae44f93c8e0c2f1ba4691eb896906add0edfa0d57cd54d8815ea21` | 0 |
| validator/src/commands/set_public_address/mod.rs | 5649 | `6d8dd3e4a968ad9de151cb12f679002d3e6e07d82e5afd3ce2081981590bb17e` | 0 |
| validator/src/commands/staked_nodes_overrides/mod.rs | 2427 | `eaeb142dfba9be005113d5bdcb62a960fe347abb91dd8371a20494e38333a015` | 0 |
| validator/src/commands/wait_for_restart_window/mod.rs | 22107 | `f4d7c2a51d3f2a8de0365c5e3fcd010620c7966496c9a779b74f13d3e0c6846d` | 0 |
| validator/src/dashboard.rs | 18451 | `52545bccd27b221a6d5114a72078b9dd6eff8611deca0122083517f152600f23` | 0 |
| validator/src/lib.rs | 3248 | `a70d6666515bcfb5235d749cc3c98586944763d898cdac1d274fe3ea73888885` | 0 |
| validator/src/main.rs | 6064 | `97e84fa152f3cdd4677f00a4b7c0fb504898ddcdd26757132e5977edd9be78af` | 0 |
| version/Cargo.toml | 1147 | `2191128276991a65e8f2c8c6512be2764d5cf57da5a2bdf0223af0c9e5262758` | 0 |
| version/build.rs | 1018 | `a330f379c86853c321e3fc9ad7f72b0acda4d6355d1c9fcc00ea5eedd7b443a0` | 0 |
| version/src/client_ids.rs | 6823 | `db1037a44a5b3a89eb6b39aec6ee8ba0422329bca2d30fbc06cc98f0e120fe62` | 0 |
| version/src/lib.rs | 821 | `9a12d375a60b7caff2edc2ca44daccabe2a7dd28966a02cadffa5ddb3afa21c4` | 0 |
| version/src/v4.rs | 22719 | `92bb4beb46184f2302c80868342fff5a8480854fe3fc9e1a767429a787a82830` | 0 |
| vote/Cargo.toml | 2523 | `e9ac09a5f3a6bd4fc1c4be9f1250055e460af9c5c5e646ce7d2d25ae2e9018aa` | 0 |
| vote/src/lib.rs | 160 | `5f333bb286e481fd798472a99cbf9495be8ba4406693113c6baee935ddbf7477` | 0 |
| vote/src/vote_account.rs | 21704 | `2050d49ffa3aec2bb31de38fff23e121404c578da97042900a8080a799ad1abd` | 0 |
| vote/src/vote_state_view.rs | 34887 | `dc51e46749e8d1b3a84f19526a528747f693a81b68dced3195ec51a23773ad29` | 0 |
| vote/src/vote_state_view/field_frames.rs | 14150 | `376a6c12fb6fb6121ff350d8d67400f71a4b7472c3a6f02238563533310f7ed4` | 0 |
| vote/src/vote_state_view/frame_v1_14_11.rs | 8171 | `78ff025d40dd0771e730cbe6eff4dbb95bde9cddf387d49648226f954adec1f2` | 0 |
| vote/src/vote_state_view/frame_v3.rs | 8065 | `3e3cc8ea566c9c496018fa0487c7740cbf1542320194a744791df8283e92eec0` | 0 |
| vote/src/vote_state_view/frame_v4.rs | 18509 | `63dc2c7505dff08f00eb4e5584b0e1009d62900caa102f7c7e4a2e4ceb7d0120` | 0 |
| vote/src/vote_state_view/list_view.rs | 7588 | `c1a7d90f3327d9cd791a30edad372c1ac58dc8e2486c3987fdc517dd98efa0a9` | 0 |
| vote/src/vote_state_view_mut.rs | 22777 | `37cdffd391434c9f87d79f1d3cd2da46a624482a1a0db8d0a2affd7ca45cc742` | 0 |
| vote/src/vote_state_view_mut/epoch_credits.rs | 4710 | `1af0dd7f8113b2b6b51517626aafafdfb493b21e1b6148bb35392bdc41e31856` | 0 |
| vote/src/vote_state_view_mut/latest_slot.rs | 2829 | `c3cc5292ea50f5e5ee621a83bb7ff41d9daab38f8fadede084235738d1a07f7d` | 0 |
| votor-messages/Cargo.toml | 1614 | `5bada2b0eef10e38edab71cb539a3ce800682e55b3cb7406783e10d4ffa88a32` | 0 |
| votor-messages/src/certificate.rs | 4976 | `66b32a12b200970951305e9bf8b4464863d999fca3d0476cabe5379b3fece4cd` | 0 |
| votor-messages/src/consensus_message.rs | 3701 | `dd73dbdbf39a3843bb7ce7690e6349c0f42d22fd5f95f4058b82f0ac19be6823` | 0 |
| votor-messages/src/finalized_slot.rs | 2347 | `35fedcc992da9b593d48a2a037270506859122905a01a1c09578c92fb215be01` | 0 |
| votor-messages/src/fraction.rs | 2902 | `4acf075dd9b1381e8705f1738df48491d48c12acafcf20b920dda3307d3ae777` | 0 |
| votor-messages/src/lib.rs | 310 | `9b0be4711d221964a06eec72488a99595e0c42d16d031aae3d04890fa13269df` | 0 |
| votor-messages/src/migration.rs | 28623 | `26c387a0e5b0054b24380a30a7a9603a723b71cd695677f9c3948de9a2465c16` | 0 |
| votor-messages/src/reward_certificate.rs | 4843 | `ac2142ae4ef49df54bf226987e26fa130ebbc8c01be30584ed4db76921e1a921` | 0 |
| votor-messages/src/stake.rs | 5309 | `aeeef21fc6e6d617a797b252f58fc88870763bddfe38808f6c938c1e72670744` | 0 |
| votor-messages/src/unverified_vote_message.rs | 7615 | `60e41dd463bc409783361a91753ee366b75e4c352b218ea3b025a3206e4d4e8b` | 0 |
| votor-messages/src/vote.rs | 5473 | `1dadf8336807b5a2ab0244fa9f36147ccddafee48b7be979c83ae00cbd87b819` | 0 |
| votor-messages/src/wire.rs | 22462 | `4e89cfc359b02662983f063d8bc880449ed8aa3fe6ad2ab9ce58c6ed349549db` | 0 |
| votor-transport/Cargo.toml | 1391 | `c77b5bc9fa6bfe5354e2b41b6f81f2bf39b766c378abc899755ea9c93c79986d` | 0 |
| votor-transport/src/client.rs | 25473 | `eea8d9ca0b5b4dda8edd26f15bc183fa924cd3b2998f786bf6b217ceb567bc21` | 0 |
| votor-transport/src/endpoint.rs | 76350 | `d5c360d53c17f7345504d0a51cca2a8fee829b50a5a6ae6172750ad07e7e3fbd` | 0 |
| votor-transport/src/error.rs | 4284 | `4ae18b853d9dbea3dd60f3c8077ab87d1f9b3bd7d683f9f1423854702ec483b9` | 0 |
| votor-transport/src/lib.rs | 6383 | `4111ec0d8e73a78626c06ab670db1a03df7058ae27278caf9eea7946af14efcc` | 0 |
| votor-transport/src/server.rs | 42762 | `ee321ba7062227e19e12a6ebe4c1ee1cdcf0970c403cf458727ef562d47183f0` | 0 |
| votor-transport/src/stats.rs | 12054 | `6d13eda230fe1dcbf77088bec8b4b683e125fdb5e7aaaa59e534520c0b9682f7` | 0 |
| votor-transport/src/transport.rs | 7767 | `686a465c4da332173f3ea89eec7fa9583aa6696acd84ffdb136fbef970c1f484` | 0 |
| votor/Cargo.toml | 4218 | `c533925fe99dd18124b87c33b50874d62443c24c33d9317e14e30fff197054b0` | 0 |
| votor/src/aggregate_accumulator.rs | 11333 | `2c37546c0c77f553ea64568ac32111dc95a0fd49ff34fc7612e2b2c45a4e21ab` | 0 |
| votor/src/commitment.rs | 2465 | `852ff354725087ad557bc82203f15afc5d454c687bb1e8dfbb6eea8598ce8f12` | 0 |
| votor/src/common.rs | 2317 | `d50fd8012dcfae408af24a9afc54bfeacd9e6d10dddd77ac3fc8ccd15bfbdf88` | 0 |
| votor/src/consensus_metrics.rs | 18517 | `5c2985b1b3faf2b2bd19beb082b4006261f77c4c634fbfbcaabce9a6d36c13e8` | 0 |
| votor/src/consensus_pool.rs | 75508 | `fc47030b3b96fa7d41aba01d97fbea94edcc4c75d4a4e7235b2ac280edc43c01` | 0 |
| votor/src/consensus_pool/parent_ready_tracker.rs | 18737 | `54ec4c750ab011503fc7b2ddd3f310062b99dc0077735353aea5a5a336ee3987` | 0 |
| votor/src/consensus_pool/slot_stake_counters.rs | 15135 | `8adab9068ec0efa751b509064bdcd49fbd5d9e3396b4747df8d4b1411f5accf4` | 0 |
| votor/src/consensus_pool/stats.rs | 6326 | `b035edc93382d15f7fdab4dde84d3b6cba3a573bd8f34ea5cd176a1bf9e00725` | 0 |
| votor/src/consensus_pool/vote_pool.rs | 20038 | `6d400ee201c6a91be097c30f8c7361ebef64db293534db9e79fd94d2714a7523` | 0 |
| votor/src/consensus_pool_service.rs | 54719 | `ae9f329c24b9aa9f85fabf079e9229acb97aa2a10e1a5d62308becbbfed1d05f` | 0 |
| votor/src/consensus_pool_service/staked_status.rs | 2524 | `5ea1841e3d7cf2bcf91bd66169fba6caae5b7398d95bd2b28b9e7310e0f2a1d4` | 0 |
| votor/src/consensus_pool_service/stats.rs | 5179 | `885538df7ca01c26d1fe1ae82199bf214049ab4723e036688b3e18c29396d377` | 0 |
| votor/src/event.rs | 8007 | `cd3ac1e023a699359f73b9e9a49641c4de4c7914fb8042ffd8867e948d5d14f5` | 0 |
| votor/src/event_handler.rs | 112386 | `bc35181dba223115fa17ed958a941a4167a112689b0d6c455c64198457b342fd` | 0 |
| votor/src/event_handler/stats.rs | 12046 | `25a27a4ee49eb6336f59a79f88b54a87956fd41e0fa39dc1ac386df4d37c4f18` | 0 |
| votor/src/lib.rs | 1513 | `040429ea3023945866125cc331a4a2e4bd911376b966d75fc13f8d13809732b5` | 0 |
| votor/src/peer_list_updater.rs | 25403 | `175402cad3650ba3bb1ce646bbc6abe723c4bd73f5e65f6664950e12152dc19d` | 0 |
| votor/src/root_utils.rs | 25889 | `122b66355bdb564c6a92358bb054c0647f07819b36dbb97c5711d46360ae145a` | 0 |
| votor/src/slot_clock.rs | 5394 | `60c7582946fa9fd92a28c7398685a001cea12628d107d64de20114319a654148` | 0 |
| votor/src/timer_manager.rs | 6901 | `ab48f96649e48051a726231582834a96794a28911abbfc2f3c54b1d65c136ca1` | 0 |
| votor/src/timer_manager/stats.rs | 2109 | `a127395aaa435dc884cf5cc71c53ab8ec99df0553947de16f4d3f0257afd90ef` | 0 |
| votor/src/timer_manager/timers.rs | 18913 | `585687329a06815d870fb4434047d05155a988dac94042b84e0fef471145ccca` | 0 |
| votor/src/vote_history.rs | 21804 | `74f49712e93116e92a1cdd69fca97277a8b0dc3ecefc15f9ebb698dfc9b5fc74` | 0 |
| votor/src/vote_history_service.rs | 21611 | `adc73838e739947dfcf4a03f89c9ced086889c06a3bfd15e8d3def43aee5dfbe` | 0 |
| votor/src/vote_history_storage.rs | 15507 | `da2551cd4ec57c076f81a347b181ce938f4bbb7f55aa80ec02b414814289f3e3` | 0 |
| votor/src/voting_service.rs | 39929 | `fa211a151e9276c3850f6ecebb4568ee3288e1082853fcbc534156252a3e8126` | 0 |
| votor/src/voting_utils.rs | 28824 | `1f61d78048700b49a194a7af1710b6ad898f0d9eafa569ddf3d63f030b658ec3` | 0 |
| votor/src/votor.rs | 16804 | `75df64a491da5c4992aa30b142833914d9a5595b5337ac84e579894d8ccef682` | 0 |
| wake-channel/Cargo.toml | 893 | `7eb8721a0da91b4d2776dc83a4277b7a3f06a94cb8ecfefe5db47b92f3888868` | 0 |
| wake-channel/src/lib.rs | 24076 | `8d1fbbabd6bacb7e13211260b23714621643d89198b7417d3af1613d182e8f71` | 0 |
| watchtower/Cargo.toml | 1198 | `b77d41ec31fd3b70f8244148cba8338c2ef40eac97d862e399202968fab6e296` | 0 |
| watchtower/src/main.rs | 27542 | `28c3b634dc258e3e5fb145df1ea41757b6a3984cc4a25ef2bb70db8f020689b9` | 0 |
| worker-pool/Cargo.toml | 748 | `b9a58ca87f6cbcaf65be92bee9a41efc142f703e5ee1cf8fa4c2761a4e40d4f3` | 0 |
| worker-pool/src/lib.rs | 14566 | `b5539c7710b63cda921e396ffb9d755d3550d8ac15c1883fa11b57e60a2cb4a8` | 0 |
| worker-pool/src/results.rs | 6087 | `8b879c0b1bbbd1954eee765b1b23c986fc6a428aa933c687d7b24bb3fa2ad940` | 0 |
| xdp-ebpf/Cargo.toml | 728 | `ff4eb077387a9a1d6f35df0a67bb181e7b172d14cd5cf9e4197dc28905706bd6` | 0 |
| xdp-ebpf/src/bin/agave-xdp-prog.rs | 1578 | `dbab625d3a6724a0172659fe5e149edecbf6abe3b94c7b6153448e90361b6b1e` | 0 |
| xdp-ebpf/src/lib.rs | 488 | `b78ed975a719fc391402e432cf24220eaf22285a2877c176d09b2efaa0cb9906` | 0 |
| xdp/Cargo.toml | 1666 | `d6c23b9bf45492fff69167e7575a8db8b026a422d1bbbd34f65d15c5cb68832d` | 0 |
| xdp/src/device.rs | 18229 | `33b978692e5e4296b2c0ff554f72ea06d5ac6d9b3c9e08d1a5fd59474ffe8e3a` | 0 |
| xdp/src/ecn_codepoint.rs | 590 | `d74e0d1e0ee7cf28d734b9b599687c7803e75a8ef7cd23848991b6939b25af6c` | 0 |
| xdp/src/gre/mod.rs | 793 | `cca9004d7f37c5691c587ebacebaf6fab7b283231d5e2c75d70126ab48908c2e` | 0 |
| xdp/src/gre/packet.rs | 6086 | `ba8e5a4b7cbfed58f91c73216d32ee3f34c63b9f13d1cd27d2dd3d1d0c26575f` | 0 |
| xdp/src/lib.rs | 2551 | `71f9bfe2538cdd1d43a29acc98d790f27befdd76f0cfb7cffe35cd41bc06dca0` | 0 |
| xdp/src/lpm.rs | 11374 | `150ba44654b617c1dee92ef7ff0fb78f2156d84bff07a8ef686830e183061c15` | 0 |
| xdp/src/neighbors.rs | 9013 | `1ac939da51eefe1c22c9b5694b62d21b20cca9ef06331d8b8d33d0aab9f67289` | 0 |
| xdp/src/netlink.rs | 29974 | `924698b9a43ccefe72444b1779c1471dbc94cd479ec08d2d494b0637e3d8611a` | 0 |
| xdp/src/packet.rs | 14209 | `2401143c1196815294ab1daea5ffffa310976544c38c3e0d1cbc6bf8d400d277` | 0 |
| xdp/src/program.rs | 6720 | `753307f33e40e67202d767a880aa58f0085b51207a4e66d98bb0a1d11a18bdda` | 0 |
| xdp/src/route.rs | 60633 | `9f9c4e77391f9acf000e6c2041ef8655ebf96d0fb6ed8e3dd3b6bc97224c6f77` | 0 |
| xdp/src/route_monitor.rs | 12103 | `8725b4968bad80b250d375afaf785455e72c34633d09fe6df44eb59f91025a7e` | 0 |
| xdp/src/socket.rs | 13690 | `11471a05d5c2010b88a95d8a73f92281d0c09bc1b00c5734eb7b7acba04453fc` | 0 |
| xdp/src/transmitter.rs | 30531 | `0bf9e01a7521e67b053bfa769f956f9c470ac5662af6d32f2527a2ba2c06fb40` | 0 |
| xdp/src/tx_loop.rs | 28022 | `d8acd70c90cbc8cfa58dbbc01f19feb306914400e471d2679f3003c91951fbb3` | 0 |
| xdp/src/umem.rs | 11336 | `585d5f9279ff713122f57db207115ffcf39c11d97b2981e2484cf71200c29a6e` | 0 |
