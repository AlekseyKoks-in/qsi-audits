# Отчёт об аудите безопасности и постквантовой готовности

**Проект:** secp256k1 @ 1b4181f93f7a · Bitcoin Core (libsecp256k1) — публичный репозиторий (пассивная проверка)
| | |
|---|---|
| Организация | QSI |
| Дата отчёта | 2026-12-24 20:13 UTC |
| Версия отчёта | 1 |
| Запуск аудита | ef56a2c6-1f20-4644-8d7c-40885db84a4b (Документальный аудит) |
| Версия анализатора | qsi-engine 1.57.0 |
| Профиль риска | Криптобиржа, кастодиан или кошелёк |
| SHA-256 содержимого | `73d8d427ec673478e737299a5d22995b5cf19db597cc262cd233ad56e3147106` |
| Ключ подписи (отпечаток SHA-256 ключа Ed25519, затем ML-DSA-65, если он подписывает вместе с ним; подпись — отдельный файл report.sig.json) | `5b3cf9c9bd0fa54447e2b5dfa7a6bab569bd0c666fa46949599e5c348d17083e · ML-DSA-65 dbd4e297b3213d1d7577a565e76de14cc5ad0e409f1dc68291c67266fc95066a · SLH-DSA-SHA2-256s 6d1e94f1a2f2c7ceed060a843da4796a70d77a620ca38ecb63595b344dbfdbe5` |
> Отчёт содержит результаты автоматизированного и документального анализа в указанных границах. Он не является юридическим заключением, сертификацией или подтверждением соответствия какому-либо стандарту.

## 1. Резюме для руководства

- Критическая: **0**
- Высокая: **0**
- Средняя: **3**
- Низкая: **0**
- Информационная: **2**

- Подтверждённая техническая уязвимость: 0
- Известная уязвимая версия компонента: 0
- Подтверждённая ошибка конфигурации: 0
- Потенциальный криптографический риск: 0
- Долгосрочный постквантовый риск: 4
- Рекомендация по улучшению: 1
- Недостаточность данных: 0

Неравенство Моски (x + y > z): x = 10, y = 5, z = 8 → при этом сценарии миграция завершится слишком поздно. _z — плановое допущение профиля риска, а не прогноз. Публично известного криптографически значимого квантового компьютера сегодня не существует._

Проверка аналитика: подтверждено — 4, не применимо — 0, отклонено как ложные срабатывания — 0.

**Постквантовая зрелость: Уровень 0 из 4 — постквантовой криптографии нет.** Следующий шаг: Проведите инвентаризацию: где классическая криптография с открытым ключом защищает долгоживущие данные и ключи, и выберите первую миграцию — обычно гибридный обмен ключами TLS и обёрнутые ключи.

## 2. Область и границы проверки

Режим: Документальный аудит

Репозиторий: <https://github.com/bitcoin-core/secp256k1> @ `1b4181f93f7a53639223ced4c347d0d0d2c2ff9c` — ссылки в доказательствах открывают строки на этом коммите.

96 файлов, всего 3531225 байт, редактирований: 0; список SHA-256 по файлам — в приложении C.

## 3. Методология

| Область | Статус | Количество | Примеры |
|---|---|---|---|
| source_code | проверено | 85 | contrib/lax_der_parsing.c: 148 lines scanned with 34 rule patterns and 547 registry patterns; contrib/lax_der_parsing.h: 97 lines scanned with 34 rule patterns and 547 registry patterns; contrib/lax_der_privatekey_parsing.c: 112 lines scanned with 34 rule patterns and 547 registry patterns |
| entropy | проверено | 1 | random-number generation: 85 code files read with 147 macro definitions from the tree and 11 build file(s); 0 ineffective guard(s), 0 weak random-bytes provider(s), 0 weak key-generation site(s) |
| mpc | проверено | 1 | Paillier in 1 file(s), 0 in a multi-party context; modulus proofs absent |
| key_storage | проверено | 1 | key settings with a fallback in the code: 0; decryption fallbacks: 0; derived nonces: 0; key columns: 0 (no KMS, HSM or vault service found); author warnings: 0 |
| size_limits | проверено | 1 | 1 place(s) in 1 of 60 file(s) fix the size of a signature or public key without naming its algorithm |
| bn254 | не проверено | 1 | the map of what rests on the BN254 curve is not part of a public report, whether or not the project uses the curve; it is made for the project itself and given to it on request |

_Длинные списки здесь сгруппированы; полный список по файлам — в JSON-версии отчёта, подписанной тем же ключом._

## 4. Проверенные и непроверенные активы

- bn254 — не проверено: the map of what rests on the BN254 curve is not part of a public report, whether or not the project uses the curve; it is made for the project itself and given to it on request

## 5. Краткое описание архитектуры

Static review of the source tree secp256k1 at 1b4181f93f7a53639223ced4c347d0d0d2c2ff9c. 96 files analysed; of 189 files, 51 are test, fuzzing, benchmark or example code and were left out, 42 are not read by any analyzer, 0 exceed the per-file limit and 0 did not fit the total limit. Files no analyzer reads include: autogen.sh, .gitattributes, cmake/source_arm32.s, cmake/config.cmake.in, src/modules/extrakeys/Makefile.am.include. 92 files in build-output or dependency-cache directories (.git, .hg, .venv, __pycache__, build, dist, node_modules, target, vendor, venv) were not read. No requests were sent to the owner's systems.

## 6. Общая оценка состояния безопасности

- Ориентировочный индекс состояния: **100** / 100 — _Рассчитан по находкам в области проверки (подтверждённые и потенциальные проблемы, взвешенные по серьёзности). Ориентировочный; не сравним между аудитами с разной областью._
- Доля квантово-уязвимых элементов инвентаризации: 97.5%

## 7. Подробное описание находок

### QSI-2026-71941 — Квантово-уязвимый ECDSA: подпись транзакций и сообщений (10 файл(ов))

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя
> **Проверка аналитика (QSI review, 2026-10-29): подтверждено аналитиком.** The row that matters more than any other in the portfolio. This is the implementation every audited self-custody wallet reaches in the end: Jade vendors libwally, which vendors this; Krux pins embit, which nests a zkp fork of this; SeedSigner pins embit from PyPI, which binds to this through ctypes; rust-bitcoin reaches it through rust-secp256k1's secp256k1-sys. The anchors are the public surface rather than internals — include/secp256k1.h:75, src/secp256k1.c:20 and :373, src/ecdsa.h and src/ecdsa_impl.h, and the recovery module at src/modules/recovery/main_impl.h:74. Exposure is forward-only for a key never used, and retroactive in the practical sense for any key whose public form is already on chain, which is most of them. A post-quantum signature standard does replace this, by consensus change rather than by a library release — so the library is not where the fix happens, which is exactly why knowing its shape matters.
- Затронутый актив: `source-code:ECDSA:transaction_signing`
- Источник данных: include/secp256k1.h
- Метод обнаружения: Сопоставление регулярных выражений с криптографическими API; роль определяется по словам в путях, именам охватывающих функций и строкам рядом с совпадениями.
- Анализатор: source_code 1.57.0 · 2026-12-24 20:13 UTC
- Балл приоритета: 41.8 / 100
- CVSS v3.1: неприменимо

51 упоминаний ECDSA в 10 файл(ах), например include/secp256k1.h:75. Роль по путям, именам функций и соседнему коду: подпись транзакций и сообщений. CRQC восстанавливает закрытый ключ по уже известному открытому (в блокчейне после первой траты, при повторном использовании адреса): средствам и подтверждениям под этими ключами нужен путь миграции.

**Возможные последствия.** Долгосрочный риск зависит от назначения: подписи (подлинность до миграции) или обмен ключами/шифрование (ретроспективная расшифровка записанных данных).

**Шаги воспроизведения.**

```
Откройте include/secp256k1.h:75 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [include/secp256k1.h](https://github.com/bitcoin-core/secp256k1/blob/1b4181f93f7a53639223ced4c347d0d0d2c2ff9c/include/secp256k1.h#L75) · line 75 · SHA-256 b6351800fde3e84aa8aa2cf6b4bf534c2ea5100a379c226f948721e44e0a9df1_

```
   74 |  */
   75 | typedef struct secp256k1_ecdsa_signature {
   76 |     unsigned char data[64];
```

_file_excerpt · [include/secp256k1.h](https://github.com/bitcoin-core/secp256k1/blob/1b4181f93f7a53639223ced4c347d0d0d2c2ff9c/include/secp256k1.h#L77) · line 77 · SHA-256 05e9164b839b31860fab9fa6dbbca49c52da2519809b7b247e37032176c76905_

```
   76 |     unsigned char data[64];
   77 | } secp256k1_ecdsa_signature;
   78 | 
```

_file_excerpt · [include/secp256k1.h](https://github.com/bitcoin-core/secp256k1/blob/1b4181f93f7a53639223ced4c347d0d0d2c2ff9c/include/secp256k1.h#L541) · line 541 · SHA-256 d969cc0b74d4282326ee212faae09f740473600f0b9b3ca20b9352229ddc1593_

```
  540 |  */
  541 | SECP256K1_API int secp256k1_ecdsa_signature_parse_compact(
  542 |     const secp256k1_context *ctx,
```

_file_excerpt · [include/secp256k1_ecdh.h](https://github.com/bitcoin-core/secp256k1/blob/1b4181f93f7a53639223ced4c347d0d0d2c2ff9c/include/secp256k1_ecdh.h#L4) · line 4 · SHA-256 1b629d577e7d70d59383b1579315be3bf12eeca54bf16ca67903eecec13b55a4_

```
    3 | 
    4 | #include "secp256k1.h"
    5 | 
```

_file_excerpt · [include/secp256k1_ellswift.h](https://github.com/bitcoin-core/secp256k1/blob/1b4181f93f7a53639223ced4c347d0d0d2c2ff9c/include/secp256k1_ellswift.h#L4) · line 4 · SHA-256 1b629d577e7d70d59383b1579315be3bf12eeca54bf16ca67903eecec13b55a4_

```
    3 | 
    4 | #include "secp256k1.h"
    5 | 
```

_file_excerpt · [include/secp256k1_extrakeys.h](https://github.com/bitcoin-core/secp256k1/blob/1b4181f93f7a53639223ced4c347d0d0d2c2ff9c/include/secp256k1_extrakeys.h#L4) · line 4 · SHA-256 1b629d577e7d70d59383b1579315be3bf12eeca54bf16ca67903eecec13b55a4_

```
    3 | 
    4 | #include "secp256k1.h"
    5 | 
```

_file_excerpt · [include/secp256k1_preallocated.h](https://github.com/bitcoin-core/secp256k1/blob/1b4181f93f7a53639223ced4c347d0d0d2c2ff9c/include/secp256k1_preallocated.h#L4) · line 4 · SHA-256 1b629d577e7d70d59383b1579315be3bf12eeca54bf16ca67903eecec13b55a4_

```
    3 | 
    4 | #include "secp256k1.h"
    5 | 
```

_file_excerpt · [include/secp256k1_recovery.h](https://github.com/bitcoin-core/secp256k1/blob/1b4181f93f7a53639223ced4c347d0d0d2c2ff9c/include/secp256k1_recovery.h#L4) · line 4 · SHA-256 1b629d577e7d70d59383b1579315be3bf12eeca54bf16ca67903eecec13b55a4_

```
    3 | 
    4 | #include "secp256k1.h"
    5 | 
```

_file_excerpt · [include/secp256k1_recovery.h](https://github.com/bitcoin-core/secp256k1/blob/1b4181f93f7a53639223ced4c347d0d0d2c2ff9c/include/secp256k1_recovery.h#L52) · line 52 · SHA-256 995bb88bfce1fba4d66a56f3a87a98cd29136c0be9615f1b82a3199c812c4092_

```
   51 |     const secp256k1_context *ctx,
   52 |     secp256k1_ecdsa_signature *sig,
   53 |     const secp256k1_ecdsa_recoverable_signature *sigin
```

_file_excerpt · [include/secp256k1_recovery.h](https://github.com/bitcoin-core/secp256k1/blob/1b4181f93f7a53639223ced4c347d0d0d2c2ff9c/include/secp256k1_recovery.h#L84) · line 84 · SHA-256 c272ad9ed8375232acd4b7ccfcbb427af2bb07e4707e2f0c473309ffda296a45_

```
   83 |  */
   84 | SECP256K1_API int secp256k1_ecdsa_sign_recoverable(
   85 |     const secp256k1_context *ctx,
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня. Эвристическое сопоставление шаблонов в исходном тексте без анализа потоков данных. Контекст использования (влияет ли на безопасность) требует ручного подтверждения; находка предварительная.

**Рекомендация.** Следите за постквантовыми планами каждой сети, не используйте открытые ключи повторно и держите подписание готовым к постквантовым схемам по мере их принятия сетями.

**Повторная проверка.** Повторите инвентаризацию после рефакторинга.

### QSI-2026-71943 — Квантово-уязвимый Schnorr (BIP-340): подпись транзакций и сообщений (3 файл(ов))

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя
> **Проверка аналитика (QSI review, 2026-10-29): подтверждено аналитиком.** Correct. include/secp256k1_schnorrsig.h:82, src/modules/schnorrsig/main_impl.h:98 and the MuSig session at src/modules/musig/session_impl.h:583. Taproot and MuSig sit on the same hardness assumption as ECDSA: BIP-340 fixed malleability and enabled aggregation, not quantum resistance. MuSig is worth naming separately because key aggregation publishes an aggregate public key early in the protocol, so a multi-party wallet exposes a key before it is spent from.
- Затронутый актив: `source-code:Schnorr (BIP-340):transaction_signing`
- Источник данных: include/secp256k1_schnorrsig.h
- Метод обнаружения: Сопоставление регулярных выражений с криптографическими API; роль определяется по словам в путях, именам охватывающих функций и строкам рядом с совпадениями.
- Анализатор: source_code 1.57.0 · 2026-12-24 20:13 UTC
- Балл приоритета: 41.8 / 100
- CVSS v3.1: неприменимо

18 упоминаний Schnorr (BIP-340) в 3 файл(ах), например include/secp256k1_schnorrsig.h:82. Роль по путям, именам функций и соседнему коду: подпись транзакций и сообщений. CRQC восстанавливает закрытый ключ по уже известному открытому (в блокчейне после первой траты, при повторном использовании адреса): средствам и подтверждениям под этими ключами нужен путь миграции.

**Возможные последствия.** Долгосрочный риск зависит от назначения: подписи (подлинность до миграции) или обмен ключами/шифрование (ретроспективная расшифровка записанных данных).

**Шаги воспроизведения.**

```
Откройте include/secp256k1_schnorrsig.h:82 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [include/secp256k1_schnorrsig.h](https://github.com/bitcoin-core/secp256k1/blob/1b4181f93f7a53639223ced4c347d0d0d2c2ff9c/include/secp256k1_schnorrsig.h#L82) · line 82 · SHA-256 6aae3b20f8f8b503597acb97fe491246b6777b5a9660b8a41542605d18aab6f4_

```
   81 |  */
   82 | typedef struct secp256k1_schnorrsig_extraparams {
   83 |     unsigned char magic[4];
```

_file_excerpt · [include/secp256k1_schnorrsig.h](https://github.com/bitcoin-core/secp256k1/blob/1b4181f93f7a53639223ced4c347d0d0d2c2ff9c/include/secp256k1_schnorrsig.h#L86) · line 86 · SHA-256 43d5f6045ac4e6b23daf11fd6c10022dca16ca76afd775c3ee898ddbef44d5bd_

```
   85 |     void *ndata;
   86 | } secp256k1_schnorrsig_extraparams;
   87 | 
```

_file_excerpt · [include/secp256k1_schnorrsig.h](https://github.com/bitcoin-core/secp256k1/blob/1b4181f93f7a53639223ced4c347d0d0d2c2ff9c/include/secp256k1_schnorrsig.h#L119) · line 119 · SHA-256 1e555d327421285c8a81345e58876f5f2f017571adb2f2168aafc7c44770594c_

```
  118 |  */
  119 | SECP256K1_API int secp256k1_schnorrsig_sign32(
  120 |     const secp256k1_context *ctx,
```

_file_excerpt · [src/modules/musig/session_impl.h](https://github.com/bitcoin-core/secp256k1/blob/1b4181f93f7a53639223ced4c347d0d0d2c2ff9c/src/modules/musig/session_impl.h#L583) · line 583 · SHA-256 2e03141f0127e0e58b8914535733b1f53be2291dc17ff0e8aaecf8ecc7e27d15_

```
  582 |     secp256k1_musig_nonce_process_internal(ctx, &session_i.fin_nonce_parity, fin_nonce, &session_i.noncecoef, aggnonce_pts, agg_pk32, msg32);
  583 |     secp256k1_schnorrsig_challenge(&ctx->hash_ctx, &session_i.challenge, fin_nonce, msg32, 32, agg_pk32);
  584 | 
```

_file_excerpt · [src/modules/schnorrsig/main_impl.h](https://github.com/bitcoin-core/secp256k1/blob/1b4181f93f7a53639223ced4c347d0d0d2c2ff9c/src/modules/schnorrsig/main_impl.h#L98) · line 98 · SHA-256 a1153ae2ef17b61baf8d2585aa893927fd88f650b34ce0d8166071a4d0fd904f_

```
   97 |  * SHA256 to SHA256("BIP0340/challenge")||SHA256("BIP0340/challenge"). */
   98 | static void secp256k1_schnorrsig_sha256_tagged(secp256k1_sha256 *sha) {
   99 |     static const uint32_t midstate[8] = {
```

_file_excerpt · [src/modules/schnorrsig/main_impl.h](https://github.com/bitcoin-core/secp256k1/blob/1b4181f93f7a53639223ced4c347d0d0d2c2ff9c/src/modules/schnorrsig/main_impl.h#L106) · line 106 · SHA-256 f299d1f78d3628291910977b1ab869c1f4322bf525ee5240bf39f43fcf9a3411_

```
  105 | 
  106 | static void secp256k1_schnorrsig_challenge(const secp256k1_hash_ctx *hash_ctx, secp256k1_scalar* e, const unsigned char *r32, const unsigned char *msg, size_t msglen, const unsigned char *pubkey32)
  107 | {
```

_file_excerpt · [src/modules/schnorrsig/main_impl.h](https://github.com/bitcoin-core/secp256k1/blob/1b4181f93f7a53639223ced4c347d0d0d2c2ff9c/src/modules/schnorrsig/main_impl.h#L112) · line 112 · SHA-256 a0a16dc204430e96c9903e6ee6ef21caae66df417cf75c5030f669edff995e9b_

```
  111 |     /* tagged hash(r.x, pk.x, msg) */
  112 |     secp256k1_schnorrsig_sha256_tagged(&sha);
  113 |     secp256k1_sha256_write(hash_ctx, &sha, r32, 32);
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня. Эвристическое сопоставление шаблонов в исходном тексте без анализа потоков данных. Контекст использования (влияет ли на безопасность) требует ручного подтверждения; находка предварительная.

**Рекомендация.** Следите за постквантовыми планами каждой сети, не используйте открытые ключи повторно и держите подписание готовым к постквантовым схемам по мере их принятия сетями.

**Повторная проверка.** Повторите инвентаризацию после рефакторинга.

### QSI-2026-71942 — Квантово-уязвимый ECDH: роль не определена (4 файл(ов))

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя
> **Проверка аналитика (QSI review, 2026-10-29): подтверждено аналитиком.** The only row in this repository with a *retroactive* character, which is why it should not be read as one more signing row. include/secp256k1_ecdh.h is the key-agreement module, used by BIP-47 payment codes, silent payments and ECIES-style encryption built on top of this library. Where a shared secret derived through it protects stored or recorded data, harvest-now-decrypt-later applies: the ciphertext kept today becomes readable once a CRQC exists, and no later migration undoes that. Unlike the signature rows, that half can be fixed without a consensus change, by wrapping the agreed secret under a hybrid KEM. One row, and the first one anybody building on this library should act on.
- Затронутый актив: `source-code:ECDH:general`
- Источник данных: include/secp256k1_ecdh.h
- Метод обнаружения: Сопоставление регулярных выражений с криптографическими API; роль определяется по словам в путях, именам охватывающих функций и строкам рядом с совпадениями.
- Анализатор: source_code 1.57.0 · 2026-12-24 20:13 UTC
- Балл приоритета: 40.2 / 100
- CVSS v3.1: неприменимо

5 упоминаний ECDH в 4 файл(ах), например include/secp256k1_ecdh.h:50. Роль по путям, именам функций и соседнему коду: роль не определена. По коду не видно, что защищают ключи; приоритет определит проверка.

**Возможные последствия.** Долгосрочный риск зависит от назначения: подписи (подлинность до миграции) или обмен ключами/шифрование (ретроспективная расшифровка записанных данных).

**Шаги воспроизведения.**

```
Откройте include/secp256k1_ecdh.h:50 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [include/secp256k1_ecdh.h](https://github.com/bitcoin-core/secp256k1/blob/1b4181f93f7a53639223ced4c347d0d0d2c2ff9c/include/secp256k1_ecdh.h#L50) · line 50 · SHA-256 641884d8d53d3f43ec90d963426eda40966aae93ee201bbf706e33e7537f4b7b_

```
   49 |  */
   50 | SECP256K1_API SECP256K1_WARN_UNUSED_RESULT int secp256k1_ecdh(
   51 |   const secp256k1_context *ctx,
```

_file_excerpt · [include/secp256k1_ellswift.h](https://github.com/bitcoin-core/secp256k1/blob/1b4181f93f7a53639223ced4c347d0d0d2c2ff9c/include/secp256k1_ellswift.h#L185) · line 185 · SHA-256 8d490ffc4815c2dafa571febfad7fdc9daec24e68abb60bbbe6b5ba4b16682fd_

```
  184 |  */
  185 | SECP256K1_API SECP256K1_WARN_UNUSED_RESULT int secp256k1_ellswift_xdh(
  186 |   const secp256k1_context *ctx,
```

_file_excerpt · [src/modules/ecdh/main_impl.h](https://github.com/bitcoin-core/secp256k1/blob/1b4181f93f7a53639223ced4c347d0d0d2c2ff9c/src/modules/ecdh/main_impl.h#L10) · line 10 · SHA-256 65d8983e01c7b44d6401a1272abfba2e129f3af0eaaa88497c0a871435e4b134_

```
    9 | 
   10 | #include "../../../include/secp256k1_ecdh.h"
   11 | #include "../../ecmult_const_impl.h"
```

_file_excerpt · [src/modules/ecdh/main_impl.h](https://github.com/bitcoin-core/secp256k1/blob/1b4181f93f7a53639223ced4c347d0d0d2c2ff9c/src/modules/ecdh/main_impl.h#L34) · line 34 · SHA-256 ac3946003039187b7456e5d15a38ba2eaf4d0fd3561977c68503dc905bc42125_

```
   33 | 
   34 | int secp256k1_ecdh(const secp256k1_context* ctx, unsigned char *output, const secp256k1_pubkey *point, const unsigned char *scalar, secp256k1_ecdh_hash_function hashfp, void *data) {
   35 |     int ret = 0;
```

_file_excerpt · [src/modules/ellswift/main_impl.h](https://github.com/bitcoin-core/secp256k1/blob/1b4181f93f7a53639223ced4c347d0d0d2c2ff9c/src/modules/ellswift/main_impl.h#L536) · line 536 · SHA-256 1cf2bfcf58034a3e05e2b2902c067a78b504ed69a6d8b58a7c8c176eaa745cdc_

```
  535 | 
  536 | int secp256k1_ellswift_xdh(const secp256k1_context *ctx, unsigned char *output, const unsigned char *ell_a64, const unsigned char *ell_b64, const unsigned char *seckey32, int party, secp256k1_ellswift_xdh_hash_function hashfp, void *data) {
  537 |     int ret = 0;
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня. Эвристическое сопоставление шаблонов в исходном тексте без анализа потоков данных. Контекст использования (влияет ли на безопасность) требует ручного подтверждения; находка предварительная.

**Рекомендация.** Классифицируйте каждое использование, зафиксируйте сроки жизни данных и запланируйте миграцию на гибридное установление ключей с ML-KEM (FIPS 203), например X25519MLKEM768 в TLS 1.3 или mlkem768x25519-sha256 в SSH; введите уровень абстракции для криптогибкости.

**Повторная проверка.** Повторите инвентаризацию после рефакторинга.

### QSI-2026-71940 — Квантово-уязвимый ECDSA: роль не определена (13 файл(ов))

- Серьёзность: **Информационная** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя
> **Проверка аналитика (QSI review, 2026-10-29): подтверждено аналитиком.** Severity dropped to informational, and this is the honest part of the result. Sixteen of the ECDSA rows and one Schnorr row could not be assigned a role because they are not uses: contrib/lax_der_parsing.{c,h} is a DER leniency helper for historical signatures, src/bench*.c and src/modules/schnorrsig/bench_impl.h are benchmarks, src/precompute_ecmult*.c generate static tables at build time, and several hits are the one-line "#include" banner at the top of include/secp256k1_*.h, which names ECDSA because every header in the family does. They are correct inventory — the primitive genuinely appears at those lines — and they are not exposure. Keeping them visible at info rather than deleting them is deliberate: a reader who checks the file list should find the same rows the tool found, and a report that silently drops the uninteresting ones cannot be reproduced. _автоматическая серьёзность: Средняя._
- Затронутый актив: `source-code:ECDSA:general`
- Источник данных: contrib/lax_der_parsing.c
- Метод обнаружения: Сопоставление регулярных выражений с криптографическими API; роль определяется по словам в путях, именам охватывающих функций и строкам рядом с совпадениями.
- Анализатор: source_code 1.57.0 · 2026-12-24 20:13 UTC
- Балл приоритета: 31.2 / 100
- CVSS v3.1: неприменимо

19 упоминаний ECDSA в 13 файл(ах), например contrib/lax_der_parsing.c:11. Роль по путям, именам функций и соседнему коду: роль не определена. По коду не видно, что защищают ключи; приоритет определит проверка.

**Возможные последствия.** Долгосрочный риск зависит от назначения: подписи (подлинность до миграции) или обмен ключами/шифрование (ретроспективная расшифровка записанных данных).

**Шаги воспроизведения.**

```
Откройте contrib/lax_der_parsing.c:11 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [contrib/lax_der_parsing.c](https://github.com/bitcoin-core/secp256k1/blob/1b4181f93f7a53639223ced4c347d0d0d2c2ff9c/contrib/lax_der_parsing.c#L11) · line 11 · SHA-256 9197354c850cb53bbc475b348c0f97bb3f550706fcced8bf483336d626575330_

```
   10 | 
   11 | int ecdsa_signature_parse_der_lax(const secp256k1_context* ctx, secp256k1_ecdsa_signature* sig, const unsigned char *input, size_t inputlen) {
   12 |     size_t rpos, rlen, spos, slen;
```

_file_excerpt · [contrib/lax_der_parsing.c](https://github.com/bitcoin-core/secp256k1/blob/1b4181f93f7a53639223ced4c347d0d0d2c2ff9c/contrib/lax_der_parsing.c#L19) · line 19 · SHA-256 234aeaaf6b28e1d2ff43854e60a3119e3c3f55229e18841e2dc766404eab65d0_

```
   18 |     /* Hack to initialize sig with a correctly-parsed but invalid signature. */
   19 |     secp256k1_ecdsa_signature_parse_compact(ctx, sig, tmpsig);
   20 | 
```

_file_excerpt · [contrib/lax_der_parsing.c](https://github.com/bitcoin-core/secp256k1/blob/1b4181f93f7a53639223ced4c347d0d0d2c2ff9c/contrib/lax_der_parsing.c#L140) · line 140 · SHA-256 75ad5d0cba25ca64adb6d971da937879704b4abc8845c17dc1da9fa1eb773e5e_

```
  139 |     if (!overflow) {
  140 |         overflow = !secp256k1_ecdsa_signature_parse_compact(ctx, sig, tmpsig);
  141 |     }
```

_file_excerpt · [contrib/lax_der_parsing.h](https://github.com/bitcoin-core/secp256k1/blob/1b4181f93f7a53639223ced4c347d0d0d2c2ff9c/contrib/lax_der_parsing.h#L57) · line 57 · SHA-256 25af7e242d92af0d3c46ae8d8a48030e247c4bfdeba65068030e64eb4c88c912_

```
   56 |    files (such as tests.c) without the need to set an explicit -I flag,
   57 |    which would be necessary to locate secp256k1.h. */
   58 | #ifndef SECP256K1_H
```

_file_excerpt · [contrib/lax_der_parsing.h](https://github.com/bitcoin-core/secp256k1/blob/1b4181f93f7a53639223ced4c347d0d0d2c2ff9c/contrib/lax_der_parsing.h#L59) · line 59 · SHA-256 4c35a81e99a7eaf5ea7315346f3b8cacb0832f7c4a3b1a3d003ff0bd3b6a82c1_

```
   58 | #ifndef SECP256K1_H
   59 | #include <secp256k1.h>
   60 | #endif
```

_file_excerpt · [contrib/lax_der_parsing.h](https://github.com/bitcoin-core/secp256k1/blob/1b4181f93f7a53639223ced4c347d0d0d2c2ff9c/contrib/lax_der_parsing.h#L88) · line 88 · SHA-256 85efcade66268dd4d0b42e8f31b634ea4cd93d9d55cdc2e036715108d8697665_

```
   87 |     const secp256k1_context* ctx,
   88 |     secp256k1_ecdsa_signature* sig,
   89 |     const unsigned char *input,
```

_file_excerpt · [contrib/lax_der_privatekey_parsing.h](https://github.com/bitcoin-core/secp256k1/blob/1b4181f93f7a53639223ced4c347d0d0d2c2ff9c/contrib/lax_der_privatekey_parsing.h#L34) · line 34 · SHA-256 163cac24f6b60e798317e2383fb603da718e728035262dc9759d7cf3fbd47b4f_

```
   33 |    files (such as tests.c) without the need to set an explicit -I flag,
   34 |    which would be necessary to locate secp256k1.h. */
   35 | #ifndef SECP256K1_H
```

_file_excerpt · [contrib/lax_der_privatekey_parsing.h](https://github.com/bitcoin-core/secp256k1/blob/1b4181f93f7a53639223ced4c347d0d0d2c2ff9c/contrib/lax_der_privatekey_parsing.h#L36) · line 36 · SHA-256 2741d1869779ddac4f151ac1740c338ba299b2bed7b98a38e6042acb62fca350_

```
   35 | #ifndef SECP256K1_H
   36 | #include <secp256k1.h>
   37 | #endif
```

_file_excerpt · [src/hash.h](https://github.com/bitcoin-core/secp256k1/blob/1b4181f93f7a53639223ced4c347d0d0d2c2ff9c/src/hash.h#L13) · line 13 · SHA-256 61f85bd18d379195f21a0c30c8cd92f4b059f0d2b0cd5bf011746062d05a279c_

```
   12 | 
   13 | #include "../include/secp256k1.h"
   14 | 
```

_file_excerpt · [src/modules/ellswift/main_impl.h](https://github.com/bitcoin-core/secp256k1/blob/1b4181f93f7a53639223ced4c347d0d0d2c2ff9c/src/modules/ellswift/main_impl.h#L9) · line 9 · SHA-256 8fa6b9f415ac1794e5b54b7b69fe2278bcaf5d885b59bc227dda4f5a01c0796b_

```
    8 | 
    9 | #include "../../../include/secp256k1.h"
   10 | #include "../../../include/secp256k1_ellswift.h"
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня. Эвристическое сопоставление шаблонов в исходном тексте без анализа потоков данных. Контекст использования (влияет ли на безопасность) требует ручного подтверждения; находка предварительная.

**Рекомендация.** Классифицируйте каждое использование, зафиксируйте сроки жизни данных и запланируйте миграцию на ML-DSA (FIPS 204) или SLH-DSA (FIPS 205), в гибридной/композитной форме, где это поддерживает экосистема; введите уровень абстракции для криптогибкости.

**Повторная проверка.** Повторите инвентаризацию после рефакторинга.

### QSI-2026-71944 — Размеры подписей и ключей заданы без названия алгоритма: мест — 1

- Серьёзность: **Информационная** · Классификация: Рекомендация по улучшению · Уверенность: Средняя
- Затронутый актив: `source code`
- Источник данных: src/modules/silentpayments/main_impl.h
- Метод обнаружения: Классический размер рядом с именем подписи или открытого ключа: в сравнении, массиве, константе, столбце, схеме или списке параметров (v, r, s); размеры, при которых назван алгоритм, хеши, подписи HMAC и вебхуков, тесты, сгенерированный и сторонний код не учтены.
- Анализатор: size_limits 1.57.0 · 2026-12-24 20:13 UTC
- Балл приоритета: 30.4 / 100
- CVSS v3.1: неприменимо

Мест, где подпись или открытый ключ имеют постоянный классический размер (подпись — 64 или 65 байт, ключ — от 32 до 65), а алгоритм не назван: 1, файлов: 1. Уровни: код. Первое место — src/modules/silentpayments/main_impl.h:68.

**Возможные последствия.** Подпись ML-DSA-65 занимает 3 309 байт, её открытый ключ — 1 952 (FIPS 204), подпись SLH-DSA-128s — 7 856 байт (FIPS 205). Каждое из этих мест их отклонит, поэтому библиотека под ними может быть готова, а продукт — нет. Дольше всего меняются контракты, базы данных и интерфейсы: развёрнутый контракт новой длине не научить, а от остального зависят другие системы. Это работа для плана перехода, а не слабость сегодня.

**Шаги воспроизведения.**

```
Откройте src/modules/silentpayments/main_impl.h:68 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [src/modules/silentpayments/main_impl.h](https://github.com/bitcoin-core/secp256k1/blob/1b4181f93f7a53639223ced4c347d0d0d2c2ff9c/src/modules/silentpayments/main_impl.h#L68) · line 68 · SHA-256 42002379abfb0073cd418d193e5f48addfc8217bc541cc513ef388fa1917ffc7_

```
   68 |     unsigned char pubkey_sum_ser[33];
```

**Ограничения проверки.** Размер, который вычисляется во время работы или хранится в настройках, не виден. Размеры, заданные протоколом самой сети, меняются вместе с протоколом, а не по решению проекта.

**Рекомендация.** В контрактах принимайте подпись одним значением bytes и оставляйте проверку счёту или зарегистрированному проверяющему контракту (ERC-1271, ERC-7913). В базах и интерфейсах храните рядом с каждой подписью и каждым ключом название алгоритма, а предел длины задайте под самую большую схему, которую готовы принять. В коде берите длину по идентификатору алгоритма. Того же просят цели Circle от декабря 2026 года: проверка, которая принимает любой одобренный алгоритм, ключи и подписи с указанием схемы.

**Повторная проверка.** Повторно просканируйте код и проверьте места вызова из доказательства.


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


**Следующий шаг:** Проведите инвентаризацию: где классическая криптография с открытым ключом защищает долгоживущие данные и ключи, и выберите первую миграцию — обычно гибридный обмен ключами TLS и обёрнутые ключи.

_Уровни: 0 — нет; 1 — есть, но не подключено; 2 — используется вне критичных путей; 3 — гибрид в критичном пути; 4 — постквантовое по умолчанию в критичных путях (корень доверия, обёртка ключей, обмен ключами в канале). Оценка по коду и манифестам._

### Что делают квантово-уязвимые алгоритмы

| Роль | Алгоритмы (файлы) | ID | Первый шаг |
|---|---|---|---|
| **подпись транзакций и сообщений** | ECDSA (10), Schnorr (BIP-340) (3) | QSI-2026-71941, QSI-2026-71943 | Следите за постквантовыми планами каждой сети, не используйте открытые ключи повторно и держите подписание готовым к постквантовым схемам по мере их принятия сетями |
| **роль не определена** | ECDSA (13), ECDH (4) | QSI-2026-71940, QSI-2026-71942 | Классифицируйте каждое использование, зафиксируйте сроки жизни данных и запланируйте миграцию на гибридное установление ключей с ML-KEM (FIPS 203), например X25519MLKEM768 в TLS 1.3 или mlkem768x25519-sha256 в SSH; введите уровень абстракции для криптогибкости |

_Роль определяется по путям файлов, именам функций и коду вокруг совпадений; проверка её подтверждает. Сначала — ключи корня доверия и обёрнутые ключи: их трудно заменить или можно записать уже сегодня._
Анкета готовности для проекта не заполнялась.

### Квантовые алгоритмы, значимые для этой инвентаризации

| Квантовый алгоритм | Действие | Модель атаки | Алгоритмы из инвентаризации (строк) | Что это значит для аудита |
|---|---|---|---|---|
| Алгоритм Шора — дискретный логарифм на эллиптических кривых | взламывает | Q1 | ECDH (4), ECDSA (32), Schnorr (BIP-340) (3) | Ключи на эллиптических кривых, по оценкам, падут раньше ключей RSA сопоставимой классической стойкости. В блокчейнах первыми под угрозой монеты, чей открытый ключ уже опубликован (повторно используемые адреса, выходы pay-to-public-key и Taproot); планируйте переход на постквантовые подписи и до этого избегайте повторного использования ключей. |
| Алгоритм Гровера — поиск ключа и прообразов | ослабляет (более длинные ключи восстанавливают запас) | Q1 | SHA-2 (1) | Не взлом. Ключи 256 бит (AES-256, ChaCha20) сохраняют хороший запас; AES-128 соответствует категории 1 NIST, но некоторые регуляторы требуют 256-битных ключей в квантово-устойчивых системах (см. запись AES-128). Для долгоживущих данных предпочитайте 256-битные ключи; 256-битные хеши для стойкости к прообразам менять не нужно. |
| Брассар–Хойер–Тапп — поиск коллизий | ослабляет (более длинные ключи восстанавливают запас) | Q1 | SHA-2 (1) | 256-битные хеши (SHA-256, SHA3-256) остаются достаточными по стойкости к коллизиям; 160-битные хеши слабы уже классически (коллизии SHA-1 практичны). Где нужны категории NIST 4–5, используйте хеши на 384/512 бит. |

_Действие: взламывает — алгоритм нужно заменить; ослабляет — более длинные ключи или выходы восстанавливают запас; учтено в стандартных параметрах — при стандартных наборах действий не требуется; только при суперпозиционных запросах — к обычному применению неприменимо._


### CNSA 2.0 АНБ и эта инвентаризация

**Пока не CNSA 2.0. Строки инвентаризации: вне набора — 24; нужно проверить набор параметров — 16.**

| Алгоритм (набор параметров) | Строк | Что требует CNSA 2.0 |
|---|---|---|
| **Не входит в CNSA 2.0** | | |
| ECDSA (secp256k1) | 20 | ML-DSA-87 (для подписи ПО и прошивок — LMS или XMSS) |
| Schnorr (BIP-340) | 3 | ML-DSA-87 (для подписи ПО и прошивок — LMS или XMSS) |
| SHA-2 (SHA-256) | 1 | SHA-384 или SHA-512 |
| **Зависит от набора параметров** | | |
| ECDSA | 12 | P-384: только CNSA 1.0; CNSA 2.0: ML-DSA-87 (для подписи ПО и прошивок — LMS или XMSS) |
| ECDH | 4 | P-384: только CNSA 1.0; CNSA 2.0: ML-KEM-1024 |

**Названо в рекомендации АНБ от 2 декабря 2026.** Рекомендация просит отметить в инвентаризации, в частности, DSA, эллиптические кривые, кроме P-384 и P-521, для ECDH и ECDSA, EdDSA, устаревшие группы Диффи — Хеллмана и криптографию на спариваниях. Строк инвентаризации этих видов: 20.

| Алгоритм (набор параметров) | Строк |
|---|---|
| ECDSA (secp256k1) — ECDH или ECDSA на кривой, кроме P-384 и P-521 | 20 |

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
- bn254: the map of what rests on the BN254 curve is not part of a public report, whether or not the project uses the curve; it is made for the project itself and given to it on request

## 10. План устранения проблем / Приоритеты на 30, 60 и 90 дней

### 30 дн.

| Приоритет | ID | Действие | Тип | Условие закрытия |
|---|---|---|---|---|
### 60 дн.

| Приоритет | ID | Действие | Тип | Условие закрытия |
|---|---|---|---|---|
### 90 дн.

| Приоритет | ID | Действие | Тип | Условие закрытия |
|---|---|---|---|---|
| P3 | QSI-2026-71941 | Внесите ECDSA (исходный код) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-71943 | Внесите Schnorr (BIP-340) (исходный код) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-71942 | Внесите ECDH (исходный код) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-71940 | Внесите ECDSA (исходный код) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P4 | QSI-2026-71941 | Запланируйте переход с ECDSA на ML-DSA (FIPS 204) или SLH-DSA (FIPS 205), в гибридной/композитной форме, где это поддерживает экосистема; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь ECDSA только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-71943 | Запланируйте переход с Schnorr (BIP-340) на постквантовую схему подписи, которую примет сеть или протокол; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь Schnorr (BIP-340) только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-71942 | Запланируйте переход с ECDH на гибридное установление ключей с ML-KEM (FIPS 203), например X25519MLKEM768 в TLS 1.3 или mlkem768x25519-sha256 в SSH; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь ECDH только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-71940 | Запланируйте переход с ECDSA на ML-DSA (FIPS 204) или SLH-DSA (FIPS 205), в гибридной/композитной форме, где это поддерживает экосистема; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь ECDSA только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-71944 | В контрактах принимайте подпись одним значением bytes и оставляйте проверку счёту или зарегистрированному проверяющему контракту (ERC-1271, ERC-7913). В базах и интерфейсах храните рядом с каждой подписью и каждым ключом название алгоритма, а предел длины задайте под самую большую схему, которую готовы принять. В коде берите длину по идентификатору алгоритма. Того же просят цели Circle от декабря 2026 года: проверка, которая принимает любой одобренный алгоритм, ключи и подписи с указанием схемы. | устранение первопричины | Повторно просканируйте код и проверьте места вызова из доказательства. |

## 11. Использованные инструменты

- blockchain 1.0.1
- bn254 1.0.2
- certificates 1.4.0
- chain_map 1.2.5
- configs 1.3.0
- crediting 1.5.2
- dependencies 1.7.0
- ebics 1.1.0
- hndl 1.1.1
- inventory_document 1.2.1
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
- validator_keys 1.5.0
- wallet_login 1.0.0
- withdrawal_contracts 1.0.0
- zk_params 1.0.0
- qsi-engine 1.57.0
- OSV.dev API v1

## 12. Источники и нормативные документы

1. A. Becker et al. — Commercial National Security Algorithm (CNSA) Suite 2.0 Profile for SSH (draft-becker-cnsa2-ssh-profile-08) — IETF Internet-Draft by NSA's Center for Cybersecurity Standards. <https://datatracker.ietf.org/doc/draft-becker-cnsa2-ssh-profile/> (Informational draft, revision 08 of 2026-12-03; read 2026-12-04. Key exchange mlkem1024-sha384 (exchange hash SHA-384 or SHA-512), host and user keys ssh-mldsa-87, AEAD_AES_256_GCM or aes256-gcm@openssh.com, and no other algorithm negotiated; no trust on first use; no host-based, keyboard-interactive or 'none' authentication.)
2. A. Becker, M. Jenkins — Commercial National Security Algorithm (CNSA) Suite 2.0 Profile for TLS 1.3 (draft-becker-cnsa2-tls-profile-06) — IETF Internet-Draft by NSA's Center for Cybersecurity Standards. <https://datatracker.ietf.org/doc/draft-becker-cnsa2-tls-profile/> (Informational draft, revision 06 of 2026-10-30, not an IETF standard; read 2026-12-04. TLS 1.3 or DTLS 1.3 only; TLS_AES_256_GCM_SHA384 first; ML-KEM-1024 (0x0202) the only key exchange a CNSA-compliant server accepts; ML-DSA-87 (0x0906) the only signature, HashML-DSA not permitted; HKDF with SHA-384; no early data; external PSKs only alongside certificates. A connection at TLS 1.2 or lower cannot be CNSA 2.0 compliant.)
3. A. Chailloux, M. Naya-Plasencia, A. Schrottenloher — An Efficient Quantum Collision Search Algorithm and Implications on Symmetric Cryptography (ASIACRYPT 2017; IACR ePrint 2017/847) — IACR ePrint. <https://eprint.iacr.org/2017/847> (peer-reviewed article: Õ(2^{2n/5}) time, O(n) qubits, Õ(2^{n/5}) classical memory)
4. C. Chevignard, P.-A. Fouque, A. Schrottenloher — Reducing the Number of Qubits in Quantum Discrete Logarithms on Elliptic Curves (IACR ePrint 2026/280) — IACR ePrint. <https://eprint.iacr.org/2026/280> (revision of a EUROCRYPT 2026 paper: 3.12n + o(n) qubits; for n = 256, 1193 qubits and 22 runs of 2^38.98 Toffoli gates)
5. C. Zalka — Grover's quantum searching algorithm is optimal (Phys. Rev. A 60, 2746, 1999; arXiv:quant-ph/9711070) — APS. <https://doi.org/10.1103/PhysRevA.60.2746> (peer-reviewed article: optimal for any success probability; parallel search gains no more than splitting the space)
6. CNSS Policy 15: Use of Public Standards for Secure Information Sharing (March 2025) — Committee on National Security Systems. <https://www.cnss.gov/CNSS/issuances/Policies.cfm> (national policy that makes CNSA binding on National Security Systems, released 2025-03-04 (date from nsa.gov's Post-Quantum Cybersecurity Resources page). As NSA's FAQ v2.2 and its advisory of 2026-12-02 restate it: CNSA 2.0 in new NSS acquisitions from 2027-01-01 unless otherwise noted, equipment that cannot support CNSA 2.0 phased out by 2030-12-31, CNSA 2.0 mandated by 2031-12-31; earlier waivers revoked. The policy text itself was not read by QSI.)
7. Circle — Post-Quantum Readiness Targets: 31 March 2027 for its most sensitive keys; verification that accepts any approved algorithm instead of a single hard-coded one, keys and signatures tagged with the scheme they use, a controlled way to add verifiers — Circle. <https://www.circle.com/blog/circles-post-quantum-readiness-targets> (published 2026-12-14; asks the ecosystem to aim for the same date)
8. Common Vulnerability Scoring System v3.1: Specification Document — FIRST. <https://www.first.org/cvss/v3.1/specification-document> (final)
9. D. J. Bernstein — Cost analysis of hash collisions: Will quantum computers make SHARCS obsolete? (2009) — cr.yp.to. <https://cr.yp.to/hash/collisioncost-20090823.pdf> (paper dated 2009-08-23)
10. D. Litinski — How to compute a 256-bit elliptic curve private key with only 50 million Toffoli gates (arXiv:2306.08585) — arXiv. <https://arxiv.org/abs/2306.08585> (preprint (2023-06-14): 6000 modules × 1152 physical qubits, one key per 10 minutes under its architecture assumptions)
11. ERC-1271 — Standard Signature Validation Method for Contracts — Ethereum Improvement Proposals. <https://eips.ethereum.org/EIPS/eip-1271> (Final)
12. ERC-7913 — Signature Verifiers (keys of any length without an address, verifier || key) — Ethereum Improvement Proposals. <https://eips.ethereum.org/EIPS/eip-7913> (Final)
13. F. Valsorda — What to Make of the NSA Advisory — words.filippo.io. <https://words.filippo.io/nsa-advisory/> (expert reading of 2026-12-02 (re-affirmed 2026-12-04) that quotes the advisory: 256-bit elliptic curves (P-256, Curve25519/X25519/Ed25519) are likely broken or much weaker than thought; RSA and P-384 an interim; ML-KEM and ML-DSA fine. An interpretation: NSA has not named the affected algorithms)
14. FIPS 203 — Module-Lattice-Based Key-Encapsulation Mechanism Standard (ML-KEM) — NIST. <https://csrc.nist.gov/pubs/fips/203/final> (final (August 2024))
15. FIPS 204 — Module-Lattice-Based Digital Signature Standard (ML-DSA) — NIST. <https://csrc.nist.gov/pubs/fips/204/final> (final (August 2024))
16. FIPS 205 — Stateless Hash-Based Digital Signature Standard (SLH-DSA) — NIST. <https://csrc.nist.gov/pubs/fips/205/final> (final (August 2024))
17. G. Brassard, P. Høyer, A. Tapp — Quantum Algorithm for the Collision Problem (LATIN '98; arXiv:quant-ph/9705002) — Springer / arXiv. <https://arxiv.org/abs/quant-ph/9705002> (peer-reviewed article: collisions of r-to-one functions in O((N/r)^{1/3}) expected evaluations)
18. J. Proos, C. Zalka — Shor's discrete logarithm quantum algorithm for elliptic curves (Quantum Inf. Comput. 3(4), 2003; arXiv:quant-ph/0301141) — Quantum Information & Computation. <https://doi.org/10.26421/QIC3.4-3> (peer-reviewed article)
19. L. K. Grover — A fast quantum mechanical algorithm for database search (STOC 1996) — ACM. <https://doi.org/10.1145/237814.237866> (peer-reviewed article)
20. M. Amy et al. — Estimating the cost of generic quantum pre-image attacks on SHA-2 and SHA-3 (SAC 2016; arXiv:1603.09383) — Springer / arXiv. <https://arxiv.org/abs/1603.09383> (peer-reviewed article: SHA-256 about 2^153.8 surface-code cycles on 2^12.6 logical qubits; SHA3-256 about 2^146.5 cycles on 2^20)
21. M. Cain et al. — Shor's algorithm is possible with as few as 10,000 reconfigurable atomic qubits (arXiv:2603.28627) — arXiv. <https://arxiv.org/abs/2603.28627> (preprint (2026-03-30): P-256 in a few days with 26,000 physical neutral-atom qubits; RSA-2048 one to two orders of magnitude longer)
22. M. Jenkins, A. Becker — CNSA Suite 2.0 Profile for Certificates and Certificate Revocation Lists (draft-jenkins-cnsa2-pkix-profile-08) — IETF Internet-Draft by NSA's Center for Cybersecurity Standards. <https://datatracker.ietf.org/doc/draft-jenkins-cnsa2-pkix-profile/> (Informational draft, revision 08 of 2026-12-02; read 2026-12-04. NSA selected ML-DSA-87 and ML-KEM-1024 from NIST's post-quantum standards; with SHA-384 (preferred) or SHA-512, AES-256 and LMS/XMSS they make up CNSA 2.0. Certificates are signed with ML-DSA-87; HashML-DSA is not permitted.)
23. M. Mosca — Cybersecurity in an Era with Quantum Computers: Will We Be Ready? (IEEE Security & Privacy, 2018) — IEEE. <https://doi.org/10.1109/MSP.2018.3761723> (peer-reviewed article; source of the x + y > z migration inequality)
24. M. Roetteler, M. Naehrig, K. Svore, K. Lauter — Quantum resource estimates for computing elliptic curve discrete logarithms (ASIACRYPT 2017) — IACR / arXiv. <https://arxiv.org/abs/1706.06752> (peer-reviewed article: at most 9n + 2⌈log2 n⌉ + 10 qubits and 448 n^3 log2 n + 4090 n^3 Toffoli gates)
25. NIAP Policy Letter #33 — CNSA transition for Common Criteria evaluations — National Information Assurance Partnership (NIAP). <https://www.niap-ccevs.org/Policy/policy-ltr-33.pdf> (as summarised by atsec on 2026-09-04 (QSI could not fetch the letter): from 2027-01-01 NIAP accepts into evaluation only products at least CNSA 1.0 compliant (non-compliant ones not posted after 2027-07-01); from 2028-01-01 only products CNSA 2.0 compliant for every cryptographic function (non-compliant ones not posted after 2029-01-01))
26. NIST IR 8547 — Transition to Post-Quantum Cryptography Standards — NIST. <https://csrc.nist.gov/pubs/ir/8547/final> (final (2026-10-27; the initial public draft of November 2024 is obsoleted). Tables 2 and 4: ECDSA, EdDSA and RSA signatures, finite-field and elliptic-curve DH and MQV, and RSA key establishment are deprecated after 2030 and disallowed after 2035 at every key size — the draft deprecated only the 112-bit level. A composite (hybrid) key establishment stays FIPS 140-validatable while one input comes from an approved scheme. Repeats the federal deadlines of OMB M-26-15: post-quantum key establishment by 2030-12-31 and signatures by 2031-12-31 for high value assets and high impact systems)
27. NIST — Post-Quantum Cryptography Standardization: Evaluation Criteria, Security (Call for Proposals, Section 4.A.5) — NIST. <https://csrc.nist.gov/Projects/Post-Quantum-Cryptography/Post-Quantum-Cryptography-Standardization/Evaluation-Criteria/Security-(Evaluation-Criteria)> (security categories: AES-128 key search 2^170/MAXDEPTH quantum gates, AES-192 2^233/MAXDEPTH, AES-256 2^298/MAXDEPTH; MAXDEPTH 2^40–2^96)
28. NSA — Announcing the Commercial National Security Algorithm Suite 2.0 (U/OO/194427-22, PP-22-1338, Ver. 1.0) — NSA. <https://media.defense.gov/2025/May/30/2003728741/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS.PDF> (cybersecurity advisory for U.S. National Security Systems; the file at this 2025 address carries the September 2022 Ver. 1.0 text (PP-22-1338). Read in full on 2026-12-07 from a copy the owner saved (automated download is refused). Table IV: AES-256, CRYSTALS-Kyber and -Dilithium at Level V (now ML-KEM-1024 and ML-DSA-87), SHA-384 or SHA-512, and LMS and XMSS for signing firmware and software ('All parameters approved for all classification levels', LMS 'SHA256/192 recommended'; 'all NIST SP 800-208 algorithms are approved for this use case', with SP 800-208's state management and signing in hardware; the FAQ v2.2 of October 2026 narrows this: 'The multi-tree algorithms HSS and XMSSMT are not allowed'). Table V, CNSA 1.0: AES-256, ECDH and ECDSA over P-384, SHA-384, DH and RSA with a 3072-bit minimum modulus. Per-category transition dates (signing 2025/2030; browsers, servers and cloud 2025/2033; networking 2026/2030; operating systems 2027/2033; niche equipment 2030/2033; custom and legacy replaced by 2033; complete by 2035), which CNSS Policy 15 of 2025 overtakes: CNSA 2.0 mandated by 31 December 2031 (FAQ v2.2). Footnote 1: hybrid solutions 'may be allowed or required due to protocol standards, product availability, or interoperability requirements', but CNSA 2.0 algorithms become mandatory to select. 'Using any cryptographic algorithms the National Manager did not approve is generally not allowed, and requires a waiver.')
29. NSA — Immediate Actions to Push Toward Post-Quantum (Cybersecurity Advisory PP-26-4956) — NSA. <https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF> (cybersecurity advisory of 2026-12-02 for National Security Systems, the Department of War and the Defense Industrial Base, cleared for broad release. Six actions: inventory; TLS 1.3 with post-quantum settings ('If needing a hybrid key exchange, configure according to IETF RFC 10024'); CAs and roots for the new algorithms ('RSA 3K or P-384 as the base size for roots', 2K only for legacy support); re-issued certificates, PKI and code signing; vendor updates; isolation and traffic monitoring, with CNSA 1.0 as the interim where CNSA 2.0 cannot run yet. The inventory is to flag 'algorithms not approved in CNSA 2.0 or CNSA 1.0 (e.g., DSA, elliptic curves other than P-384 or P-521 for ECDH or ECDSA, EdDSA, deprecated Diffie-Hellman groups, pairing-based cryptography)', and weaker curves and 'deprecated DH options (e.g., IKE groups 22-24)' are to be removed from preferences. Names no affected algorithm. Its appendix repeats CNSS Policy 15's tables: CNSA 2.0 (ML-DSA-87 'in any use case, including signing firmware and software'; LMS and XMSS; SHA3-384 or SHA3-512 'for internal hardware functionality only') and CNSA 1.0 (ECDH and ECDSA over P-384 only). Read in full on 2026-12-07 from a copy the owner saved (automated download is refused).)
30. NSA — NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems — NSA. <https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/> (press release of 2026-12-02, read 2026-12-07: 'Frontier SI companies have engaged with the U.S. government to responsibly disclose recent discoveries that impact the security of some cryptographic systems currently in use'; firmware signatures and hardware roots of trust first; CNSA 2.0 in acquisitions; inventory, assess risk, triage and implement)
31. NSA — The Commercial National Security Algorithm Suite 2.0 and Quantum Computing FAQ (Ver. 2.2, U/OO/6072712-26, PP-26-3194) — NSA. <https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0__FAQ_v2.2.PDF> (October 2026 (PDF dated 2026-10-13), the version NSA's advisory of 2026-12-02 cites; read in full on 2026-12-07 from a copy the owner saved (automated download is refused). Only single-tree LMS and XMSS ('The multi-tree algorithms HSS and XMSSMT are not allowed'), LMS SHA-256/192 preferred, signers CMVP-validated, verifiers CAVP; SLH-DSA 'not approved for any use in NSS'; validated ML-DSA for all signing uses, HashML-DSA not allowed, external mu fine; SHA3-384/512 only for integrity checks inside hardware, SHA-3 and SHAKE not general-purpose; no FN-DSA, no Ascon; hybrids not required, and NSS PKI without composite certificates. CNSS Policy 15's dates: new acquisitions CNSA 2.0 from 1 January 2027, no new product with a non-quantum-resistant burned-in root of trust from 2027, NIAP archiving from late 2027, equipment that cannot support CNSA 2.0 phased out by 31 December 2030, CNSA 2.0 mandated by 31 December 2031. Cryptocurrencies are 'typically not considered NSS' and 'may choose whether to follow NSA public guidance'.)
32. P. W. Shor — Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer (SIAM J. Comput., 1997) — SIAM. <https://doi.org/10.1137/S0097539795293172> (peer-reviewed article)
33. R. Babbush et al. — Securing Elliptic Curve Cryptocurrencies against Quantum Vulnerabilities: Resource Estimates and Mitigations (arXiv:2603.28846) — arXiv. <https://arxiv.org/abs/2603.28846> (preprint (2026-03-30, v2 2026-04-15): 256-bit ECDLP with < 1200 logical qubits and < 90 M Toffoli gates (or < 1450 and < 70 M); < 500,000 physical qubits at 10^-3 error, minutes)
34. S. Jaques, M. Naehrig, M. Roetteler, F. Virdia — Implementing Grover oracles for quantum key search on AES and LowMC (EUROCRYPT 2020; arXiv:1910.01700) — Springer / arXiv. <https://arxiv.org/abs/1910.01700> (peer-reviewed article: lower cost estimates for the AES key searches that define the NIST categories)

## Приложения: Криптографическая инвентаризация

По происхождению: собственный код 35 (34 уязвимы для алгоритма Шора) · сторонний код в дереве 5 (5 уязвимы для алгоритма Шора).

| Алгоритм | Параметр | Библиотека | Квантовый статус | Классический статус | Количество | Мест | Примеры |
|---|---|---|---|---|---|---|---|
| SHA-2 | SHA-256 |  | Гровер: допустимо по NIST, ниже рекомендаций ECCG/ANSSI | допустимо | 1 | 1 | src/hash_impl.h:55 |
| ECDH |  |  | уязвим (Шор) | допустимо | 4 | 4 | include/secp256k1_ecdh.h:50; include/secp256k1_ellswift.h:185; src/modules/ecdh/main_impl.h:10 |
| ECDSA |  |  | уязвим (Шор) | допустимо | 12 | 12 | contrib/lax_der_parsing.c:11; contrib/lax_der_parsing.h:88; contrib/lax_der_privatekey_parsing.c:69 |
| ECDSA | secp256k1 |  | уязвим (Шор) | допустимо | 20 | 20 | contrib/lax_der_parsing.h:57; contrib/lax_der_privatekey_parsing.h:34; include/secp256k1_ecdh.h:4 |
| Schnorr (BIP-340) |  |  | уязвим (Шор) | допустимо | 3 | 3 | include/secp256k1_schnorrsig.h:82; src/modules/musig/session_impl.h:583; src/modules/schnorrsig/main_impl.h:98 |

_Длинные списки здесь сгруппированы; полный список по файлам — в JSON-версии отчёта, подписанной тем же ключом._

## Приложения: Входные файлы

| Файл | Размер | SHA-256 | Маскирования |
|---|---|---|---|
| cmake/CheckArm32Assembly.cmake | 180 | `54e0fe566784cdc81303bb946d6adf670c0c7e64fb3abb46888c11382b9d5b49` | 0 |
| cmake/CheckMemorySanitizer.cmake | 502 | `3bc84f6a89f4eaf5c8f3a9f53860f3c8011722354764ec8773e8f5d840293816` | 0 |
| cmake/CheckStringOptionValue.cmake | 441 | `be1cf5216a1e2295eb59dd451f67929579fe8dcecf24ea075779788515901444` | 0 |
| cmake/CheckX86_64Assembly.cmake | 395 | `14932027547282b6c1d4fd179155783695e8f1c967b6fc14558c5822544768ae` | 0 |
| cmake/DiscoverTests.cmake | 2931 | `3d2a6bb791765eda5ab665c4e22961d26c0edf60a0fd8273be956b309c767083` | 0 |
| cmake/FindValgrind.cmake | 913 | `1903c71941b5c2542cb3bd05289daede00d95a37baa28c636f4813bdc0cdd605` | 0 |
| cmake/GeneratePkgConfigFile.cmake | 332 | `b94ae8deffc543863e4be000944b581fc83a28b382b9cf4b23c7d3a6c5042994` | 0 |
| cmake/SetLibtoolAbiVersion.cmake | 2112 | `44aa94ab874b6c63e5bec0f97f9067508f973acd067cfde91ae7e5b3b240ae3a` | 0 |
| cmake/TryAppendCFlags.cmake | 685 | `896470e31b7f4662fd865132644ad67300318ad854fbe4f5ecdaf009c7bba11e` | 0 |
| cmake/arm-linux-gnueabihf.toolchain.cmake | 107 | `f676673885cc05509b1ca2d564f8b2ef378dae26bf3696f0bc1d2297f97db0d9` | 0 |
| cmake/x86_64-w64-mingw32.toolchain.cmake | 111 | `fe3095d7f8daa7f0c63e0bf510b8a701289612f183e03477c42a4d9f7dc90ffc` | 0 |
| contrib/lax_der_parsing.c | 3595 | `4da2ecdc0a3b9dbb9029d188bb0243764a3c2f2324613a688f1ac4d3fc878851` | 0 |
| contrib/lax_der_parsing.h | 4230 | `7f3e8ba009f19a5f2759c9065af02cc8e62351100d69f8ae7e762fa4b65ea675` | 0 |
| contrib/lax_der_privatekey_parsing.c | 5112 | `48352c75520eecd141936c0011601925510cdf60afd3e46e79f0a0547cbc78da` | 0 |
| contrib/lax_der_privatekey_parsing.h | 4016 | `3420812d623c0f2f86debe0535f98eab9b929036bb2fee2de8e3b1adc3e1a0b9` | 0 |
| include/secp256k1.h | 44715 | `f9af5be29b0fbe1a2b65d4131e77832791d70d995472603c124b90fb5b427538` | 0 |
| include/secp256k1_ecdh.h | 2560 | `ad314d14cb79a79d4113862f21e0deccf37962db7811c801dab2899f91dd8222` | 0 |
| include/secp256k1_ellswift.h | 9148 | `620db468b1c13968946e9f404ceb59a3f11c895603bf1dcd3399567d7bf10e99` | 0 |
| include/secp256k1_extrakeys.h | 10870 | `7c3468c9fd192ad152c5cf042cb44938961d752fcf19966123ce6a5e3fd31637` | 0 |
| include/secp256k1_musig.h | 28115 | `b7e7772dfc78585dac1d7c2921a44dc62b3aec92df50818fdf985eaeb88139ae` | 0 |
| include/secp256k1_preallocated.h | 5966 | `b7283d4cc9c13bb2572dc92e69cea76f3270403baf5748ea4d91a1064b951b85` | 0 |
| include/secp256k1_recovery.h | 5225 | `3b2efb3ccf53e9f1bce93a4afae31946585958d5cba3b38fdfb1eea4c6ce2622` | 0 |
| include/secp256k1_schnorrsig.h | 7698 | `9b72c2199046d815df533d61a0287c1f4ca73cdef2195666c0c57d284e0c84cc` | 0 |
| include/secp256k1_silentpayments.h | 20601 | `70b073de4d41c4ce33b723bd10ed46453d23ea5c41b0a4a034c0d0988a56da8c` | 0 |
| src/assumptions.h | 4156 | `e2530719f50131f21c7d5fa455b71c108050b914a0537942a470ca1f925256e8` | 0 |
| src/checkmem.h | 5355 | `f367089bffa53b8998047de2f718f75d627dad549a1e5dc2a9ce9ab9f581ffe8` | 0 |
| src/ecdsa.h | 1175 | `3795a37c5ee8c53aea0dc69adabf8ac29ec2b1ab10e613ebfd2816cdc8285d41` | 0 |
| src/ecdsa_impl.h | 10926 | `390402c9b04f0807df27e0f82afe235c47fdb5ccd2d6a6483c29767cbc882bb3` | 0 |
| src/eckey.h | 945 | `3ca0eac1cadf9ef6ab1d5c2d0bdb27538577bda3fe8edde68f0e8d94351e9146` | 0 |
| src/eckey_impl.h | 1652 | `44cc9d08f952ea973cc7c23834f2c36b2198e74008dc21d9d6734bcc00193b52` | 0 |
| src/ecmult.h | 3177 | `4b6b14f62fc88e83cb6cf1d8f59f9ee0ae62218f91d579a76614553ac46cedc5` | 0 |
| src/ecmult_compute_table.h | 1073 | `5a8ce69b18d777c3ad608ef173fd6a47c75b9c37bc6801f19ca4c44eb4b9f8f6` | 0 |
| src/ecmult_compute_table_impl.h | 1916 | `6082339f616cd5a628300df24e66353c1374a117e24ddd474fe6151dbc620d60` | 0 |
| src/ecmult_const.h | 1468 | `d0ef8a4997ac4079f0c0bcf824948d111a0b04e58fd2f95975e346df2592b01b` | 0 |
| src/ecmult_const_impl.h | 20165 | `b72a245f660375c6eb55f54e77ef6c8e11781429793039caf5090bd4a806127a` | 0 |
| src/ecmult_gen.h | 5639 | `b59f002fe1f686db7c852d637040f573d8b36dc76905ad7d293c1a2f8f43e645` | 0 |
| src/ecmult_gen_compute_table.h | 672 | `51eb54b0cb7b49b25cf751efb2799322d73c97bc9bdd2a263feff2d2d6eeff9f` | 0 |
| src/ecmult_gen_compute_table_impl.h | 4705 | `9ae524743bb5871bff7e41e48b61218336b1919769132aafa944283ef1bb88f2` | 0 |
| src/ecmult_gen_impl.h | 17232 | `c03ba593db67e430f000d7d7b0305be9c020cdb91a407b9dc4dfbe40ce674332` | 0 |
| src/ecmult_impl.h | 33871 | `4fba54d427015fe9e552732c281e4b33083b8340a5383875e1f03af2b2bf234e` | 0 |
| src/field.h | 15462 | `327585fdf056f1c87fd3ae68181b8eb06a36a5f1f6ce839082ded5fce861437f` | 0 |
| src/field_10x26.h | 2338 | `ba9a43b62e7e70e6e18af2787bd01dfc3a57fea527cf8ad0333194211ac7d7de` | 0 |
| src/field_10x26_impl.h | 51376 | `eee15d91fa24be60104c2e24e9744340a1b55db40986fcc8e5ea8eaa27e9ea7a` | 0 |
| src/field_5x52.h | 2380 | `cbaa91c253ba84d99efcd334c7a39906c164d5edf3cde81200a44a606205cdce` | 0 |
| src/field_5x52_impl.h | 18483 | `87acd72100f54b8087a8ecc77ac726689ceef0bf20d0f5c62b0b2797881572e4` | 0 |
| src/field_5x52_int128_impl.h | 11353 | `9f3071c7da547b94e0e6eabe0dbedc42535ea7c470f1dc891d0a24aa5d19dcf7` | 0 |
| src/field_impl.h | 14082 | `8ffb63295d21910c3db8d8c1f3154620b25bb8df963d0f2234442e7bf96c19d5` | 0 |
| src/group.h | 13556 | `aa3a2b432b218f0ae87b727847fa1c1a5801fbb9e7504ff06bea86f59f5cd707` | 0 |
| src/group_impl.h | 44387 | `8ec8e7eb698346114cdeef81a769c55ba8e54764d7f183a56e887c0125e1eb71` | 0 |
| src/hash.h | 2660 | `4a30c765a9bd49b57bba6a0879fdea66f915f606e6f9f4c92abf580668d50999` | 0 |
| src/hash_impl.h | 18679 | `e7d20d64807cda921dbb816fdc80085287272a718cc5f97c15720449317196d2` | 0 |
| src/hsort.h | 1685 | `220cb669835d34c252598ecff860c93edda337a9f8c2fc07b2b6cead7d48b284` | 0 |
| src/hsort_impl.h | 4798 | `2861489c01b927b27d99efe173799a812434748b4addd30d102187ce4f3b66a9` | 0 |
| src/int128.h | 3622 | `89ac5d91d64f857038d063dd70eec4b29b4f32aa218c790fe049137c347186cb` | 0 |
| src/int128_impl.h | 376 | `5683c02dfc495639da259d80624711c1c449bbaee6186729e399e713a28b4719` | 0 |
| src/int128_native.h | 581 | `b4c52c7ff091083f5eca9879b98641c7a38356a3c5321cbcc22ae1573e7711e1` | 0 |
| src/int128_native_impl.h | 2881 | `ecaafefadbde3db034d4f44678096833d2d113fd21b4ff7044095b6153ec03a8` | 0 |
| src/int128_struct.h | 229 | `0733b3a65719a1e9a8fb3564c71a38f2f31ca3522f40087d536dba90361b66e7` | 0 |
| src/int128_struct_impl.h | 7884 | `0b4e2200327f5357078ba43b0e0514c58c2b1eb217b87ebc14d95efb913b5be2` | 0 |
| src/modinv32.h | 1865 | `774887ccd462b145434d1d6b9ae9455aa3618e791544a2b61267e18931d5010d` | 0 |
| src/modinv32_impl.h | 33492 | `befe02af7099a871677c7b05a81302dff5a4dc1d59f19b20bcb58cc28e096112` | 0 |
| src/modinv64.h | 1969 | `b71cf177d768beac28fcb4f0ef545aafaad16ad0f275c70ee4c60b5f7549ac41` | 0 |
| src/modinv64_impl.h | 37653 | `1254dc7ea941fc4d4ef0a85eed80db58d9e2647a8b8d19238d6afc048d63764d` | 0 |
| src/modules/ecdh/main_impl.h | 2829 | `f28e34d72a3eeb1c726a8a8b390984eeef17089a5316153b71e234d9cf6c286f` | 0 |
| src/modules/ellswift/main_impl.h | 27492 | `5cafe952c236510ba2352ed59f6cca808037bed210bd76cbf3610aa7e2d3aaa3` | 0 |
| src/modules/extrakeys/main_impl.h | 10195 | `6c002046bda20ffb8767cac1c6800dd3b8e9be9e648772a1498539159a4b4937` | 0 |
| src/modules/musig/keyagg.h | 1324 | `5349443b84525a85434ff8f92a1e7542c0982b1b783a682613026203de4148dd` | 0 |
| src/modules/musig/keyagg_impl.h | 11110 | `8a00bc5296e360cce8a94ffe889e61fbfb87448fdc4c25220218c35aeab11cf9` | 0 |
| src/modules/musig/main_impl.h | 426 | `9ec7e6082aa496353466769bb9f7705c32caf8d060b0c92815cb37f6c4265654` | 0 |
| src/modules/musig/session.h | 861 | `c256c3742a68849520569845640f152a22a4a8c21a96040cf0c1054516983980` | 0 |
| src/modules/musig/session_impl.h | 30011 | `8ddcdf7e501a487213289db68f45e4183bd9cba6901c10c329b82efaecc24cf3` | 0 |
| src/modules/recovery/main_impl.h | 6135 | `fbec2358a560b669d85720108b0b1a8f653c91531a88ded0a1da339445266cc9` | 0 |
| src/modules/schnorrsig/main_impl.h | 10555 | `06b4bce1f64657f9a21b78de77e8215e2d0b5f9da128fe4fa5f8dfe27f5dfe8e` | 0 |
| src/modules/silentpayments/main_impl.h | 37953 | `5a6a8a55d141bd76689653d530cc4aa25e297d6d309985aab0b02e67d3a26cd7` | 0 |
| src/precompute_ecmult.c | 4017 | `8085ea86390eab2afeeec8b4f952036492fb81606dcd7bb038f940924b1b8400` | 0 |
| src/precompute_ecmult_gen.c | 3864 | `23d1dadb40296d2752d024678e405b18d5c904fbd61d74598df3c8005ba64d2c` | 0 |
| src/precomputed_ecmult.c | 2409168 | `1fba19c482de09f566ed9e7bf6a526e4edb59a1cf38218e3ab413000a0e0deda` | 0 |
| src/precomputed_ecmult.h | 1585 | `d792b8a49759deff5f1e4092558fa9ae11d24e02695e44bee63a8f0ba8e18503` | 0 |
| src/precomputed_ecmult_gen.c | 259715 | `c0a7af0884b7b07962be67e9da674e0d75a8d412d116153b8eae2a9e5527d401` | 0 |
| src/precomputed_ecmult_gen.h | 973 | `8f514bed441bccf7e34ff05ff49d3a44e9395519a8fdcf176e6aeab7b5dbd5fc` | 0 |
| src/scalar.h | 5463 | `4e9622fb9b90e971ee40f1f5b7598fc5067870512db1ace4241333d1329e856b` | 0 |
| src/scalar_4x64.h | 801 | `42aed583b28bda7982c54a6f63e50c0ae5f9c27d5f66d92ec6bf6c90e765735a` | 0 |
| src/scalar_4x64_impl.h | 33058 | `92bc1023ee0e53cbd955a779b2f70d8b29bdc51ca02b61f23dda7054455264de` | 0 |
| src/scalar_8x32.h | 725 | `0614cea113aea88a47ef3b2ba8167722e850d7b2a696a4f16b03ec9a320ef1d6` | 0 |
| src/scalar_8x32_impl.h | 29203 | `19ad58cb2a3699c979ee2baf072586302ff2b3a7cfe59c7bd91c5c01120e8727` | 0 |
| src/scalar_impl.h | 12113 | `6ba654bd4edc0349d1d7f1dfc25ba2d73dd9f2ecdca8078e384bf7b7837d663f` | 0 |
| src/scalar_low.h | 1135 | `3cab20db10224ff85ee7c6d975d2968c1370ed8e96ea26b94650f6e2bac31ac4` | 0 |
| src/scalar_low_impl.h | 6212 | `188ea86c20ada218798c558fed63f0ed6267e3cf5ee7e79be2db07cc8584c064` | 0 |
| src/scratch.h | 2224 | `4af5e1ff665c0418bcc5b1c2de954e7b377f9bdfdd4309e0296938918fac11ef` | 0 |
| src/scratch_impl.h | 3837 | `6a9e8b22fc4b17a0d90e71db7e32584c3aafefc1a4a18ec037a859c6c0ee19b0` | 0 |
| src/secp256k1.c | 30428 | `07513565cdd1af4d528228626350dbd1eecfc6e786c242f63f9c91f4c28b39c5` | 0 |
| src/selftest.h | 1659 | `2eda8afb246812b36e9761977c93ed75a95e1ccfbdab1c31ffba4986b937335e` | 0 |
| src/util.h | 16431 | `93ebecb8e8c43aab9bc6f0a2b3ed32027a14f7eb81e46194a3b8a3ea92049c9f` | 0 |
| src/util_local_visibility.h | 402 | `d47d4a58f40157ab2a298151f366c5ebec8f7a1e7aaba88e36b530b1c01584ca` | 0 |
| tools/symbol-check.py | 2416 | `1706069df728c1a2ac1d2578897076713c16eed73315be6c83ad9690007bca70` | 0 |
| tools/wycheproof_utils.py | 427 | `9f2c2368953eeb3c9b7c3b31a807cde76b3106df93fbb975993638d5eb1a1e8a` | 0 |
