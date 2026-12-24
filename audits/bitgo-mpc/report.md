# Отчёт об аудите безопасности и постквантовой готовности

**Проект:** bitgo-mpc @ 3c892fd6a388 · BitGo — публичный репозиторий (пассивная проверка)
| | |
|---|---|
| Организация | QSI |
| Дата отчёта | 2026-12-24 20:09 UTC |
| Версия отчёта | 1 |
| Запуск аудита | 4a5717f7-1d4b-49e0-b548-73630c3143d1 (Документальный аудит) |
| Версия анализатора | qsi-engine 1.57.0 |
| Профиль риска | Криптобиржа, кастодиан или кошелёк |
| SHA-256 содержимого | `c2fee1139bafdd41091b4059cf16e00df9c7fa077006bad3d75e74246e230015` |
| Ключ подписи (отпечаток SHA-256 ключа Ed25519, затем ML-DSA-65, если он подписывает вместе с ним; подпись — отдельный файл report.sig.json) | `5b3cf9c9bd0fa54447e2b5dfa7a6bab569bd0c666fa46949599e5c348d17083e · ML-DSA-65 dbd4e297b3213d1d7577a565e76de14cc5ad0e409f1dc68291c67266fc95066a · SLH-DSA-SHA2-256s 6d1e94f1a2f2c7ceed060a843da4796a70d77a620ca38ecb63595b344dbfdbe5` |
> Отчёт содержит результаты автоматизированного и документального анализа в указанных границах. Он не является юридическим заключением, сертификацией или подтверждением соответствия какому-либо стандарту.

## 1. Резюме для руководства

- Критическая: **0**
- Высокая: **1**
- Средняя: **16**
- Низкая: **0**
- Информационная: **1**

- Подтверждённая техническая уязвимость: 0
- Известная уязвимая версия компонента: 2
- Подтверждённая ошибка конфигурации: 0
- Потенциальный криптографический риск: 0
- Долгосрочный постквантовый риск: 15
- Рекомендация по улучшению: 0
- Недостаточность данных: 1

Неравенство Моски (x + y > z): x = 10, y = 5, z = 8 → при этом сценарии миграция завершится слишком поздно. _z — плановое допущение профиля риска, а не прогноз. Публично известного криптографически значимого квантового компьютера сегодня не существует._

Проверка аналитика: подтверждено — 11, не применимо — 0, отклонено как ложные срабатывания — 0.

**Постквантовая зрелость: Уровень 0 из 4 — постквантовой криптографии нет.** Следующий шаг: Проведите инвентаризацию: где классическая криптография с открытым ключом защищает долгоживущие данные и ключи, и выберите первую миграцию — обычно гибридный обмен ключами TLS и обёрнутые ключи.

## 2. Область и границы проверки

Режим: Документальный аудит

Репозиторий: <https://github.com/BitGo/BitGoJS> @ `3c892fd6a388da22a046a8470f0e1f35999e4ed4` — ссылки в доказательствах открывают строки на этом коммите.

271 файлов, всего 2022968 байт, редактирований: 0; список SHA-256 по файлам — в приложении C.

## 3. Методология

| Область | Статус | Количество | Примеры |
|---|---|---|---|
| dependencies | проверено | 3 | modules/sdk-core/package.json: 36 dependencies parsed (13 pinned); modules/sdk-lib-mpc/package.json: 30 dependencies parsed (22 pinned); package.json: 59 dependencies parsed (7 pinned) |
| source_code | проверено | 268 | modules/sdk-core/src/account-lib/baseCoin/baseKeyPair.ts: 30 lines scanned with 34 rule patterns and 547 registry patterns; modules/sdk-core/src/account-lib/baseCoin/baseTransaction.ts: 101 lines scanned with 34 rule patterns and 547 registry patterns; modules/sdk-core/src/account-lib/baseCoin/baseTransactionBuilder.ts: 222 lines scanned with 34 rule patterns and 547 registry patterns |
| keys | проверено | 2 | modules/sdk-core/src/bitgo/trading/network/encrypt.ts line 19: BEGIN and END PUBLIC KEY markers with no key data between them (code that reads or writes PEM); modules/sdk-core/src/bitgo/trading/network/encrypt.ts line 45: BEGIN and END PUBLIC KEY markers with no key data between them (code that reads or writes PEM) |
| certificates_and_keys | проверено | 2 | modules/sdk-core/src/bitgo/trading/network/encrypt.ts: certificates/keys parsed; modules/sdk-core/src/bitgo/tss/bitgoPubKeys.ts: certificates/keys parsed |
| keys | ошибка (не проверено) | 14 | modules/sdk-core/src/bitgo/tss/bitgoPubKeys.ts line 8: OpenPGP key block could not be parsed; modules/sdk-core/src/bitgo/tss/bitgoPubKeys.ts line 12: OpenPGP key block could not be parsed; modules/sdk-core/src/bitgo/tss/bitgoPubKeys.ts line 17: OpenPGP key block could not be parsed |
| entropy | проверено | 1 | random-number generation: 268 code files read with 0 macro definitions from the tree and 0 build file(s); 0 ineffective guard(s), 0 weak random-bytes provider(s), 0 weak key-generation site(s) |
| hndl | проверено | 2 | public-key encryption next to a persistence sink: 0 file(s); public-key envelopes (CMS, PKCS #7, OpenPGP): 4 file(s) |
| mpc | проверено | 1 | Paillier in 18 file(s), 11 in a multi-party context; modulus proofs present |
| crediting | проверено | 1 | payment crediting: 7 file(s) read incoming transfers on TON, the XRP Ledger (Xaman sign requests included), Tron or an EVM chain, 1 credit from a Tron or EVM node, 0 from fetched Solana transactions; 0 lead(s). A wait for confirmations or finality is recognised by its words, not traced; reorganisations and duplicate crediting are not checked |
| key_storage | проверено | 1 | key settings with a fallback in the code: 0; decryption fallbacks: 0; derived nonces: 0; key columns: 0 (no KMS, HSM or vault service found); author warnings: 0 |
| osv_advisories | проверено | 1 | 32 pinned packages queried at OSV.dev; 1 affected |
| bn254 | не проверено | 1 | the map of what rests on the BN254 curve is not part of a public report, whether or not the project uses the curve; it is made for the project itself and given to it on request |

_Длинные списки здесь сгруппированы; полный список по файлам — в JSON-версии отчёта, подписанной тем же ключом._

## 4. Проверенные и непроверенные активы

- keys — ошибка (не проверено): modules/sdk-core/src/bitgo/tss/bitgoPubKeys.ts line 8: OpenPGP key block could not be parsed
- keys — ошибка (не проверено): modules/sdk-core/src/bitgo/tss/bitgoPubKeys.ts line 12: OpenPGP key block could not be parsed
- keys — ошибка (не проверено): modules/sdk-core/src/bitgo/tss/bitgoPubKeys.ts line 17: OpenPGP key block could not be parsed
- keys — ошибка (не проверено): modules/sdk-core/src/bitgo/tss/bitgoPubKeys.ts line 18: OpenPGP key block could not be parsed
- keys — ошибка (не проверено): modules/sdk-core/src/bitgo/tss/bitgoPubKeys.ts line 21: OpenPGP key block could not be parsed
- keys — ошибка (не проверено): modules/sdk-core/src/bitgo/tss/bitgoPubKeys.ts line 22: OpenPGP key block could not be parsed
- keys — ошибка (не проверено): modules/sdk-core/src/bitgo/tss/bitgoPubKeys.ts line 27: OpenPGP key block could not be parsed
- keys — ошибка (не проверено): modules/sdk-core/src/bitgo/tss/bitgoPubKeys.ts line 28: OpenPGP key block could not be parsed
- keys — ошибка (не проверено): modules/sdk-core/src/bitgo/tss/bitgoPubKeys.ts line 31: OpenPGP key block could not be parsed
- keys — ошибка (не проверено): modules/sdk-core/src/bitgo/tss/bitgoPubKeys.ts line 32: OpenPGP key block could not be parsed
- keys — ошибка (не проверено): modules/sdk-core/src/bitgo/tss/bitgoPubKeys.ts line 43: OpenPGP key block could not be parsed
- keys — ошибка (не проверено): modules/sdk-core/src/bitgo/tss/bitgoPubKeys.ts line 44: OpenPGP key block could not be parsed
- keys — ошибка (не проверено): modules/sdk-core/src/bitgo/tss/bitgoPubKeys.ts line 47: OpenPGP key block could not be parsed
- keys — ошибка (не проверено): modules/sdk-core/src/bitgo/tss/bitgoPubKeys.ts line 48: OpenPGP key block could not be parsed
- bn254 — не проверено: the map of what rests on the BN254 curve is not part of a public report, whether or not the project uses the curve; it is made for the project itself and given to it on request

## 5. Краткое описание архитектуры

Static review of the source tree bitgo-mpc at 3c892fd6a388da22a046a8470f0e1f35999e4ed4. 271 files analysed; of 272 files, 0 are test, fuzzing, benchmark or example code and were left out, 1 are not read by any analyzer, 0 exceed the per-file limit and 0 did not fit the total limit. The review was restricted to 5 path(s) of the repository: modules/sdk-core/package.json, modules/sdk-core/src, modules/sdk-lib-mpc/package.json, modules/sdk-lib-mpc/src, package.json; 5940 files outside them were not read. Files no analyzer reads include: modules/sdk-lib-mpc/src/openssl/README.md. No requests were sent to the owner's systems.

## 6. Общая оценка состояния безопасности

- Ориентировочный индекс состояния: **83** / 100 — _Рассчитан по находкам в области проверки (подтверждённые и потенциальные проблемы, взвешенные по серьёзности). Ориентировочный; не сравним между аудитами с разной областью._
- Доля квантово-уязвимых элементов инвентаризации: 73.7%

## 7. Подробное описание находок

### QSI-2026-71840 — axios 1.20.0 затронут GHSA-6746-99mh-37fc (CVE-2026-139876)

- Серьёзность: **Высокая** · Классификация: Известная уязвимая версия компонента · Уверенность: Средняя
- Затронутый актив: `dependency:npm/axios@1.20.0`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:09 UTC
- Балл приоритета: 50.2 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает GHSA-6746-99mh-37fc (CVE-2026-139876) для пакета npm axios версии 1.20.0: axios: Prototype-polluted unsubscribe causes an uncaught exception in fetch signal cleanup. Бюллетень не называет затронутых функций, поэтому достижимость не определена.

**Возможные последствия.** Зависит от достижимости уязвимого кода в вашем приложении.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/GHSA-6746-99mh-37fc
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev GHSA-6746-99mh-37fc](https://osv.dev/vulnerability/GHSA-6746-99mh-37fc) · manifest · SHA-256 215c379c3dfbe49a687f7540186eab0405948ac6af58bcc96a09dabb6f3b44b3_

```
{"id": "GHSA-6746-99mh-37fc", "aliases": ["CVE-2026-139876"], "modified": "2026-12-22T18:45:07.587313313Z", "summary": "axios: Prototype-polluted unsubscribe causes an uncaught exception in fetch signal cleanup", "severity": [{"type": "CVSS_V4", "score": "CVSS:4.0/AV:N/AC:L/AT:P/PR:N/UI:N/VC:N/VI:N/VA:H/SC:N/SI:N/SA:N"}], "declared_in_manifest": true}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Обновите до исправленной версии (1.21.0).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-71839 — axios 1.20.0 затронут GHSA-26pv-57r2-4g6r (CVE-2026-144616)

- Серьёзность: **Средняя** · Классификация: Известная уязвимая версия компонента · Уверенность: Средняя
- Затронутый актив: `dependency:npm/axios@1.20.0`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:09 UTC
- Балл приоритета: 44.2 / 100
- CVSS v3.1: 5.9 (`CVSS:3.1/AV:N/AC:H/PR:N/UI:R/S:U/C:H/I:L/A:N`)

OSV.dev сообщает GHSA-26pv-57r2-4g6r (CVE-2026-144616) для пакета npm axios версии 1.20.0: Axios: allowAbsoluteUrls bypass can redirect requests from a slash-only baseURL. Бюллетень не называет затронутых функций, поэтому достижимость не определена.

**Возможные последствия.** Зависит от достижимости уязвимого кода в вашем приложении.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/GHSA-26pv-57r2-4g6r
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev GHSA-26pv-57r2-4g6r](https://osv.dev/vulnerability/GHSA-26pv-57r2-4g6r) · manifest · SHA-256 76fb72059adafcfa4e4a6405836f85ad288e539669a90b9526116398a48fbf1c_

```
{"id": "GHSA-26pv-57r2-4g6r", "aliases": ["CVE-2026-144616"], "modified": "2026-12-23T19:31:39.264297685Z", "summary": "Axios: allowAbsoluteUrls bypass can redirect requests from a slash-only baseURL", "severity": [{"type": "CVSS_V3", "score": "CVSS:3.1/AV:N/AC:H/PR:N/UI:R/S:U/C:H/I:L/A:N"}, {"type": "CVSS_V4", "score": "CVSS:4.0/AV:N/AC:H/AT:P/PR:N/UI:P/VC:H/VI:L/VA:N/SC:N/SI:N/SA:N"}], "declared_in_manifest": true}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Обновите до исправленной версии (0.36.0, 1.22.0).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-71830 — Квантово-уязвимый RSA: обёртка ключей и шифрование данных (3 файл(ов))

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя
> **Проверка аналитика (QSI review, 2026-10-28): подтверждено аналитиком.** Correct and specific enough to act on: modules/sdk-core/src/bitgo/trading/network/encrypt-rsa-browser.ts imports an SPKI PEM public key through WebCrypto with { name: 'RSA-OAEP', hash: 'SHA-256' } and usage ['encrypt'], deliberately reading window.crypto in the browser because crypto-browserify does not implement it. So this is RSA-OAEP key wrapping toward a server key in the trading network, and the ciphertext is transmitted and may be retained — harvest-now-decrypt-later, and the first candidate for a hybrid KEM because it is a client-to-server channel the vendor controls at both ends.
- Затронутый актив: `source-code:RSA:key_wrapping`
- Источник данных: modules/sdk-core/src/bitgo/trading/network/decrypt-rsa.ts
- Метод обнаружения: Сопоставление регулярных выражений с криптографическими API; роль определяется по словам в путях, именам охватывающих функций и строкам рядом с совпадениями.
- Анализатор: source_code 1.57.0 · 2026-12-24 20:09 UTC
- Балл приоритета: 43.4 / 100
- CVSS v3.1: неприменимо

6 упоминаний RSA в 3 файл(ах), например modules/sdk-core/src/bitgo/trading/network/decrypt-rsa.ts:11. Роль по путям, именам функций и соседнему коду: обёртка ключей и шифрование данных. Кто скопирует сейчас ключи или данные, зашифрованные на эти открытые ключи, — из хранилища или по пути, — расшифрует их, когда появится CRQC («собери сейчас — расшифруй потом»).

**Возможные последствия.** Долгосрочный риск зависит от назначения: подписи (подлинность до миграции) или обмен ключами/шифрование (ретроспективная расшифровка записанных данных).

**Шаги воспроизведения.**

```
Откройте modules/sdk-core/src/bitgo/trading/network/decrypt-rsa.ts:11 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [modules/sdk-core/src/bitgo/trading/network/decrypt-rsa.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/trading/network/decrypt-rsa.ts#L11) · line 11 · SHA-256 05c629e429997dbcc0200284dfd6c83994dc68aad0ca9e4ffd735a75656d4b40_

```
   10 |   const key = crypto.createPrivateKey(privateKey);
   11 |   const decryptedData = crypto.privateDecrypt(
   12 |     {
```

_file_excerpt · [modules/sdk-core/src/bitgo/trading/network/decrypt-rsa.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/trading/network/decrypt-rsa.ts#L14) · line 14 · SHA-256 e366a113ad4e62f914e14937cef14ec218c2000910c92615509c6b7454dfdce9_

```
   13 |       key,
   14 |       padding: crypto.constants.RSA_PKCS1_OAEP_PADDING,
   15 |       oaepHash: 'sha256',
```

_file_excerpt · [modules/sdk-core/src/bitgo/trading/network/encrypt-rsa-browser.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/trading/network/encrypt-rsa-browser.ts#L33) · line 33 · SHA-256 af9a7b3e6c70a3aedb3d7e3540657d072b9c668f9beea155d30c96888247d10a_

```
   32 |     {
   33 |       name: 'RSA-OAEP',
   34 |       hash: 'SHA-256',
```

_file_excerpt · [modules/sdk-core/src/bitgo/trading/network/encrypt-rsa-browser.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/trading/network/encrypt-rsa-browser.ts#L57) · line 57 · SHA-256 bdce29586696e5a9765ad932c44cd0061fafd031a66d7044ad3b02c2684e5e70_

```
   56 |     {
   57 |       name: 'RSA-OAEP',
   58 |     },
```

_file_excerpt · [modules/sdk-core/src/bitgo/trading/network/encrypt-rsa.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/trading/network/encrypt-rsa.ts#L11) · line 11 · SHA-256 6c9e48fde7c8b9996be1c3e8257a8c48a56c3d68790529eabddb1dfb10f6ea8f_

```
   10 |   const key = crypto.createPublicKey(publicKey);
   11 |   const encryptedData = crypto.publicEncrypt(
   12 |     {
```

_file_excerpt · [modules/sdk-core/src/bitgo/trading/network/encrypt-rsa.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/trading/network/encrypt-rsa.ts#L14) · line 14 · SHA-256 e366a113ad4e62f914e14937cef14ec218c2000910c92615509c6b7454dfdce9_

```
   13 |       key,
   14 |       padding: crypto.constants.RSA_PKCS1_OAEP_PADDING,
   15 |       oaepHash: 'sha256',
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня. Эвристическое сопоставление шаблонов в исходном тексте без анализа потоков данных. Контекст использования (влияет ли на безопасность) требует ручного подтверждения; находка предварительная.

**Рекомендация.** Шифруйте на ML-KEM или гибридный KEM (X25519 + ML-KEM-768) и переоберните хранимые ключи, если они есть; для данных, которые уже могли скопировать, нужна отдельная оценка.

**Повторная проверка.** Повторите инвентаризацию после рефакторинга.

### QSI-2026-71823 — Квантово-уязвимый Ed25519: подпись транзакций и сообщений (2 файл(ов))

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя
> **Проверка аналитика (QSI review, 2026-10-28): подтверждено аналитиком.** account-lib/baseCoin/ed25519KeyPair.ts and baseCoin/index.ts — transaction signing on the Ed25519 chains. Small row count, same migration class as the secp256k1 signing rows.
- Затронутый актив: `source-code:Ed25519:transaction_signing`
- Источник данных: modules/sdk-core/src/account-lib/baseCoin/ed25519KeyPair.ts
- Метод обнаружения: Сопоставление регулярных выражений с криптографическими API; роль определяется по словам в путях, именам охватывающих функций и строкам рядом с совпадениями.
- Анализатор: source_code 1.57.0 · 2026-12-24 20:09 UTC
- Балл приоритета: 41.8 / 100
- CVSS v3.1: неприменимо

9 упоминаний Ed25519 в 2 файл(ах), например modules/sdk-core/src/account-lib/baseCoin/ed25519KeyPair.ts:16. Роль по путям, именам функций и соседнему коду: подпись транзакций и сообщений. CRQC восстанавливает закрытый ключ по уже известному открытому (в блокчейне после первой траты, при повторном использовании адреса): средствам и подтверждениям под этими ключами нужен путь миграции.

**Возможные последствия.** Долгосрочный риск зависит от назначения: подписи (подлинность до миграции) или обмен ключами/шифрование (ретроспективная расшифровка записанных данных).

**Шаги воспроизведения.**

```
Откройте modules/sdk-core/src/account-lib/baseCoin/ed25519KeyPair.ts:16 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [modules/sdk-core/src/account-lib/baseCoin/ed25519KeyPair.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/account-lib/baseCoin/ed25519KeyPair.ts#L16) · line 16 · SHA-256 e8482eb972e2150ffaee797f8bcbb601d3cee29c49194d08b2e0ee5c68a4cf57_

```
   15 | 
   16 | export abstract class Ed25519KeyPair implements BaseKeyPair {
   17 |   protected keyPair: DefaultKeys;
```

_file_excerpt · [modules/sdk-core/src/account-lib/baseCoin/ed25519KeyPair.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/account-lib/baseCoin/ed25519KeyPair.ts#L29) · line 29 · SHA-256 45f8eb327a972f7b6fcb8e1135fb9c02146724ab3e24cbd41a3125fa01ac4b4c_

```
   28 |       const seed = nacl.randomBytes(DEFAULT_SEED_SIZE_BYTES);
   29 |       naclKeyPair = nacl.sign.keyPair.fromSeed(seed);
   30 |       this.setKeyPair(naclKeyPair);
```

_file_excerpt · [modules/sdk-core/src/account-lib/baseCoin/ed25519KeyPair.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/account-lib/baseCoin/ed25519KeyPair.ts#L32) · line 32 · SHA-256 c2c789f6b32a50828a138cc6eb143e318b60f8c6320eaee4f82f6a75114e680f_

```
   31 |     } else if (isSeed(source)) {
   32 |       naclKeyPair = nacl.sign.keyPair.fromSeed(source.seed);
   33 |       this.setKeyPair(naclKeyPair);
```

_file_excerpt · [modules/sdk-core/src/account-lib/baseCoin/index.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/account-lib/baseCoin/index.ts#L6) · line 6 · SHA-256 af80a0b2e1e69e6516ad5f68f3db29a1e4fb950130eb0841ff6b597820cab605_

```
    5 | export { BaseKeyPair } from './baseKeyPair';
    6 | export { Ed25519KeyPair } from './ed25519KeyPair';
    7 | export { TransactionType, StakingOperationTypes, AddressFormat, DotAddressFormat, DotAssetTypes } from './enum';
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня. Эвристическое сопоставление шаблонов в исходном тексте без анализа потоков данных. Контекст использования (влияет ли на безопасность) требует ручного подтверждения; находка предварительная.

**Рекомендация.** Следите за постквантовыми планами каждой сети, не используйте открытые ключи повторно и держите подписание готовым к постквантовым схемам по мере их принятия сетями.

**Повторная проверка.** Повторите инвентаризацию после рефакторинга.

### QSI-2026-71824 — Квантово-уязвимый ECDSA: подпись транзакций и сообщений (10 файл(ов))

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя
> **Проверка аналитика (QSI review, 2026-10-28): подтверждено аналитиком.** Two roles, both correct. Transaction and message signing: account-lib/baseCoin/secp256k1ExtendedKeyPair.ts, account-lib/util/crypto.ts, bitgo/ecdh.ts and bitgo/utils/tss/addressVerification.ts. Threshold signing and MPC: account-lib/mpc/curves/index.ts, account-lib/mpc/tss/ecdsa/ecdsa.ts and bitgo/utils/tss/ecdsa/{base,ecdsa}.ts. A CRQC derives the private key from a public key that is already on chain after the first spend, so for a custodian the exposure is proportional to how much of its address set has ever been spent from.
- Затронутый актив: `source-code:ECDSA:transaction_signing`
- Источник данных: modules/sdk-core/src/account-lib/baseCoin/secp256k1ExtendedKeyPair.ts
- Метод обнаружения: Сопоставление регулярных выражений с криптографическими API; роль определяется по словам в путях, именам охватывающих функций и строкам рядом с совпадениями.
- Анализатор: source_code 1.57.0 · 2026-12-24 20:09 UTC
- Балл приоритета: 41.8 / 100
- CVSS v3.1: неприменимо

15 упоминаний ECDSA в 10 файл(ах), например modules/sdk-core/src/account-lib/baseCoin/secp256k1ExtendedKeyPair.ts:1. Роль по путям, именам функций и соседнему коду: подпись транзакций и сообщений. CRQC восстанавливает закрытый ключ по уже известному открытому (в блокчейне после первой траты, при повторном использовании адреса): средствам и подтверждениям под этими ключами нужен путь миграции.

**Возможные последствия.** Долгосрочный риск зависит от назначения: подписи (подлинность до миграции) или обмен ключами/шифрование (ретроспективная расшифровка записанных данных).

**Шаги воспроизведения.**

```
Откройте modules/sdk-core/src/account-lib/baseCoin/secp256k1ExtendedKeyPair.ts:1 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [modules/sdk-core/src/account-lib/baseCoin/secp256k1ExtendedKeyPair.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/account-lib/baseCoin/secp256k1ExtendedKeyPair.ts#L1) · line 1 · SHA-256 6ddb812639dd12560936fdf7514b9ed108dea92bfcaa3192747fb7e26499890f_

```
    1 | import { bip32, BIP32Interface, ECPair, ECPairInterface } from '@bitgo/secp256k1';
    2 | import * as Crypto from '../util/crypto';
```

_file_excerpt · [modules/sdk-core/src/account-lib/util/crypto.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/account-lib/util/crypto.ts#L2) · line 2 · SHA-256 1b12201a01dddcd4c00bab3fe26bfa1f3844b33926ff56e3aa627f1c370201a6_

```
    1 | import { networks } from '@bitgo/utxo-lib';
    2 | import { bip32, ECPair } from '@bitgo/secp256k1';
    3 | import * as hex from '@stablelib/hex';
```

_file_excerpt · [modules/sdk-core/src/bitgo/ecdh.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/ecdh.ts#L16) · line 16 · SHA-256 a1915605806bdb5915f32a17b9818b0f6f68d349788fbefb793eea286412e16e_

```
   15 | import * as assert from 'assert';
   16 | import * as secp256k1 from 'secp256k1';
   17 | import { ECPairInterface, BIP32Interface, bip32, ECPair } from '@bitgo/utxo-lib';
```

_file_excerpt · [modules/sdk-core/src/bitgo/ecdh.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/ecdh.ts#L60) · line 60 · SHA-256 7e080a30d6ce1730ece549b089d1f3a0639267ffd9ee85264566e1cfb25d2cad_

```
   59 |   //                  see discussion here https://github.com/bitcoin-core/secp256k1/issues/352
   60 |   const buffer = Buffer.from(secp256k1.publicKeyTweakMul(publicKey, privateKey))
   61 |     // remove leading parity bit
```

_file_excerpt · [modules/sdk-core/src/bitgo/utils/tss/addressVerification.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/utils/tss/addressVerification.ts#L60) · line 60 · SHA-256 796a023c4b3818bdff833f76ff14cf3951ca115eb7e08a833ba44f9244729b13_

```
   59 | > & {
   60 |   keyCurve: 'secp256k1' | 'ed25519';
   61 | };
```

_file_excerpt · [modules/sdk-core/src/bitgo/utils/tss/addressVerification.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/utils/tss/addressVerification.ts#L90) · line 90 · SHA-256 eaa6e881ef2e6ee89be000415903efa0191f3475f6cb8ade6d822dc932c79cf7_

```
   89 | 
   90 |   const MPC = params.keyCurve === 'secp256k1' ? new Ecdsa() : await EDDSAMethods.getInitializedMpcInstance();
   91 |   const derivedPublicKey = MPC.deriveUnhardened(commonKeychain, derivationPath);
```

_file_excerpt · [modules/sdk-core/src/bitgo/utils/tss/addressVerification.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/utils/tss/addressVerification.ts#L94) · line 94 · SHA-256 5fe68310e693027a1bdd79437677dcdba6e5656778789584e5d57b9d2d29cb80_

```
   93 |   // secp256k1 expects 33 bytes; ed25519 expects 32 bytes
   94 |   const publicKeySize = params.keyCurve === 'secp256k1' ? 33 : 32;
   95 |   const publicKeyOnly = Buffer.from(derivedPublicKey, 'hex').subarray(0, publicKeySize).toString('hex');
```

_file_excerpt · [modules/sdk-core/src/bitgo/utils/util.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/utils/util.ts#L146) · line 146 · SHA-256 163cb25ed5c53bb128692598957c350546442f8a7afec527f3e5e84fc32a07fe_

```
  145 |     }
  146 |     const signatureInParts = ethUtil.ecsign(
  147 |       Buffer.from(ethUtil.stripHexPrefix(msgHash), 'hex'),
```

_file_excerpt · [modules/sdk-core/src/bitgo/utils/util.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/utils/util.ts#L196) · line 196 · SHA-256 088bf5b0ec4051f2c76c55aa427efde7da6af74d629ecaf28cb27b13ccc4cd86_

```
  195 | 
  196 |     const pubKey = ethUtil.ecrecover(Buffer.from(msgHash, 'hex'), v, r, s);
  197 |     return ethUtil.bufferToHex(ethUtil.pubToAddress(pubKey));
```

_file_excerpt · [modules/sdk-core/src/bitgo/wallet/iWallet.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/wallet/iWallet.ts#L1403) · line 1403 · SHA-256 fea5f8cfea54429321c5f69fa72fc980f5260ba90048159889879b32d416bc9b_

```
 1402 |   buildSignMessageRequest(params: WalletSignMessageOptions): Promise<TxRequest>;
 1403 |   signTypedData(params: WalletSignTypedDataOptions): Promise<SignedMessage>;
 1404 |   signAndSendMessageTxRequest(params: SignAndSendMessageTxRequestOptions): Promise<SignedMessage>;
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня. Эвристическое сопоставление шаблонов в исходном тексте без анализа потоков данных. Контекст использования (влияет ли на безопасность) требует ручного подтверждения; находка предварительная.

**Рекомендация.** Следите за постквантовыми планами каждой сети, не используйте открытые ключи повторно и держите подписание готовым к постквантовым схемам по мере их принятия сетями.

**Повторная проверка.** Повторите инвентаризацию после рефакторинга.

### QSI-2026-71825 — Квантово-уязвимый ECDSA: пороговая подпись и протоколы MPC (10 файл(ов))

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя
> **Проверка аналитика (QSI review, 2026-10-28): подтверждено аналитиком.** Two roles, both correct. Transaction and message signing: account-lib/baseCoin/secp256k1ExtendedKeyPair.ts, account-lib/util/crypto.ts, bitgo/ecdh.ts and bitgo/utils/tss/addressVerification.ts. Threshold signing and MPC: account-lib/mpc/curves/index.ts, account-lib/mpc/tss/ecdsa/ecdsa.ts and bitgo/utils/tss/ecdsa/{base,ecdsa}.ts. A CRQC derives the private key from a public key that is already on chain after the first spend, so for a custodian the exposure is proportional to how much of its address set has ever been spent from.
- Затронутый актив: `source-code:ECDSA:threshold_mpc`
- Источник данных: modules/sdk-core/src/account-lib/mpc/curves/index.ts
- Метод обнаружения: Сопоставление регулярных выражений с криптографическими API; роль определяется по словам в путях, именам охватывающих функций и строкам рядом с совпадениями.
- Анализатор: source_code 1.57.0 · 2026-12-24 20:09 UTC
- Балл приоритета: 41.8 / 100
- CVSS v3.1: неприменимо

23 упоминаний ECDSA в 10 файл(ах), например modules/sdk-core/src/account-lib/mpc/curves/index.ts:3. Роль по путям, именам функций и соседнему коду: пороговая подпись и протоколы MPC. Paillier, обязательства Педерсена и доказательства на дискретном логарифме внутри пороговых ECDSA и EdDSA ломаются алгоритмом Шора; постквантовая пороговая схема — это смена протокола, а не параметра.

**Возможные последствия.** Долгосрочный риск зависит от назначения: подписи (подлинность до миграции) или обмен ключами/шифрование (ретроспективная расшифровка записанных данных).

**Шаги воспроизведения.**

```
Откройте modules/sdk-core/src/account-lib/mpc/curves/index.ts:3 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [modules/sdk-core/src/account-lib/mpc/curves/index.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/account-lib/mpc/curves/index.ts#L3) · line 3 · SHA-256 38491911e06bbd81f86534e478f3f967811ac49f6ff724add23df7cfab1802d2_

```
    2 | import { Ed25519Curve } from './ed25519';
    3 | import { Secp256k1Curve } from './secp256k1';
    4 | 
```

_file_excerpt · [modules/sdk-core/src/account-lib/mpc/tss/ecdsa/ecdsa.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/account-lib/mpc/tss/ecdsa/ecdsa.ts#L3) · line 3 · SHA-256 33ce4a250553379449e6d8cd89cb89a0823ab8bf05b9505a637866b8d01b174e_

```
    2 | import * as bigintCryptoUtils from 'bigint-crypto-utils';
    3 | import { secp256k1 as secp } from '@noble/curves/secp256k1';
    4 | import { createHash, Hash, randomBytes } from 'crypto';
```

_file_excerpt · [modules/sdk-core/src/bitgo/utils/tss/ecdsa/base.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/utils/tss/ecdsa/base.ts#L1) · line 1 · SHA-256 7ccffd442cfe660a7ceb11e8b2f709191a5fb41bf0b4612318dc718a212ae3d8_

```
    1 | import { secp256k1 } from '@noble/curves/secp256k1';
    2 | 
```

_file_excerpt · [modules/sdk-core/src/bitgo/utils/tss/ecdsa/base.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/utils/tss/ecdsa/base.ts#L24) · line 24 · SHA-256 71559810e4c22fbb9359e84ec23b3fc6047de6e6374ba97286efa0d723bd905c_

```
   23 |   async getBackupGpgPubKey(): Promise<BackupGpgKey> {
   24 |     return generateGPGKeyPair('secp256k1');
   25 |   }
```

_file_excerpt · [modules/sdk-core/src/bitgo/utils/tss/ecdsa/base.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/utils/tss/ecdsa/base.ts#L36) · line 36 · SHA-256 420459093dd8b38c05054e2099e19afa8634737cb9a6f4c0f821269ebca8469d_

```
   35 |     try {
   36 |       const point = secp256k1.ProjectivePoint.fromHex(pub);
   37 |       return point.toHex(false).slice(2);
```

_file_excerpt · [modules/sdk-core/src/bitgo/utils/tss/ecdsa/ecdsa.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/utils/tss/ecdsa/ecdsa.ts#L125) · line 125 · SHA-256 4864758d7ef8f2d39fc521d27d15d069f5af1c320a2eba9ae7d938d9ea8a78bd_

```
  124 |     const userKeyShare = await MPC.keyShare(1, m, n);
  125 |     const userGpgKey = await generateGPGKeyPair('secp256k1');
  126 |     const backupKeyShare = await this.createBackupKeyShares();
```

_file_excerpt · [modules/sdk-core/src/bitgo/utils/tss/ecdsa/ecdsa.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/utils/tss/ecdsa/ecdsa.ts#L512) · line 512 · SHA-256 3f6c3fc157a60476ac0c2ce7bfbbdfda2ad2859c08d464cc3171bad8b52323aa_

```
  511 |     })) as string;
  512 |     const userGpgKey = await generateGPGKeyPair('secp256k1');
  513 |     const privateShareProof = await createShareProof(userGpgKey.privateKey, signingKey.nShares[bitgoIndex].u, 'ecdsa');
```

_file_excerpt · [modules/sdk-core/src/bitgo/utils/tss/ecdsa/ecdsaMPCv2.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/utils/tss/ecdsa/ecdsaMPCv2.ts#L83) · line 83 · SHA-256 fc8b2023bf795af665da49334f471fe3e5f4077942eaa8b8d673bd1795c66e1a_

```
   82 |     const { userSession, backupSession } = this.getUserAndBackupSession(2, 3, params.retrofit);
   83 |     const userGpgKey = await generateGPGKeyPair('secp256k1');
   84 |     const backupGpgKey = await generateGPGKeyPair('secp256k1');
```

_file_excerpt · [modules/sdk-core/src/bitgo/utils/tss/ecdsa/ecdsaMPCv2.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/utils/tss/ecdsa/ecdsaMPCv2.ts#L84) · line 84 · SHA-256 8a0d0af5f75f20e0c85edd068fd65251c02029154afcb7000c4ef50e95caf5a7_

```
   83 |     const userGpgKey = await generateGPGKeyPair('secp256k1');
   84 |     const backupGpgKey = await generateGPGKeyPair('secp256k1');
   85 | 
```

_file_excerpt · [modules/sdk-core/src/bitgo/utils/tss/ecdsa/ecdsaMPCv2.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/utils/tss/ecdsa/ecdsaMPCv2.ts#L957) · line 957 · SHA-256 cd9aa3730eb195a061809e54ca482bb224d15a657e485b640ec0f829283861ef_

```
  956 |     let serializedTxHex: string | undefined;
  957 |     const userGpgKey = await generateGPGKeyPair('secp256k1');
  958 |     const bitgoGpgPubKey = await this.pickBitgoPubGpgKeyForSigning(true, params.reqId, txRequest.enterpriseId);
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня. Эвристическое сопоставление шаблонов в исходном тексте без анализа потоков данных. Контекст использования (влияет ли на безопасность) требует ручного подтверждения; находка предварительная.

**Рекомендация.** Отслеживайте постквантовые пороговые подписи (NIST IR 8214C) и держите слой протоколов готовым к замене схемы подписи; зафиксируйте, сколько должны жить ключи и доли.

**Повторная проверка.** Повторите инвентаризацию после рефакторинга.

### QSI-2026-71826 — Квантово-уязвимый Paillier: пороговая подпись и протоколы MPC (14 файл(ов))

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя
> **Проверка аналитика (QSI review, 2026-10-28): подтверждено аналитиком.** 42 references across 14 files, and the file list is the point: besides the protocol (account-lib/mpc/tss/ecdsa/{ecdsa,types}.ts) it reaches bitgo/keychain/{iKeychains,keychains}.ts, i.e. the keychain representation. Paillier material that is persisted is a harvest-now-decrypt-later item, not only a future-signing one. As with the other two custodian libraries, this is the row a post-quantum signature standard does not fix: Paillier underpins the threshold protocol, NIST's 2024 standards are single-signer, and the multi-party threshold effort has not produced one.
- Затронутый актив: `source-code:Paillier:threshold_mpc`
- Источник данных: modules/sdk-core/src/account-lib/mpc/tss/ecdsa/ecdsa.ts
- Метод обнаружения: Сопоставление регулярных выражений с криптографическими API; роль определяется по словам в путях, именам охватывающих функций и строкам рядом с совпадениями.
- Анализатор: source_code 1.57.0 · 2026-12-24 20:09 UTC
- Балл приоритета: 41.8 / 100
- CVSS v3.1: неприменимо

42 упоминаний Paillier в 14 файл(ах), например modules/sdk-core/src/account-lib/mpc/tss/ecdsa/ecdsa.ts:1. Роль по путям, именам функций и соседнему коду: пороговая подпись и протоколы MPC. Paillier, обязательства Педерсена и доказательства на дискретном логарифме внутри пороговых ECDSA и EdDSA ломаются алгоритмом Шора; постквантовая пороговая схема — это смена протокола, а не параметра.

**Возможные последствия.** Долгосрочный риск зависит от назначения: подписи (подлинность до миграции) или обмен ключами/шифрование (ретроспективная расшифровка записанных данных).

**Шаги воспроизведения.**

```
Откройте modules/sdk-core/src/account-lib/mpc/tss/ecdsa/ecdsa.ts:1 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [modules/sdk-core/src/account-lib/mpc/tss/ecdsa/ecdsa.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/account-lib/mpc/tss/ecdsa/ecdsa.ts#L1) · line 1 · SHA-256 f36315a0a75eeaa4119d9c7d953185879c7ce6f8cdf7a90f2e66b5e9d51b112d_

```
    1 | import * as paillierBigint from 'paillier-bigint';
    2 | import * as bigintCryptoUtils from 'bigint-crypto-utils';
```

_file_excerpt · [modules/sdk-core/src/account-lib/mpc/tss/ecdsa/ecdsa.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/account-lib/mpc/tss/ecdsa/ecdsa.ts#L99) · line 99 · SHA-256 21295d6efabe896a93732ccba672aa3b47cea5b44a118074ed20fc5273af148c_

```
   98 |     // Generate additively homomorphic encryption key.
   99 |     let paillierKeyPair: paillierBigint.KeyPair;
  100 |     if (!sync) {
```

_file_excerpt · [modules/sdk-core/src/account-lib/mpc/tss/ecdsa/ecdsa.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/account-lib/mpc/tss/ecdsa/ecdsa.ts#L101) · line 101 · SHA-256 b830135795327cff07d5406c6dfb2830fe83071d265f2f63d116f7fba867ff98_

```
  100 |     if (!sync) {
  101 |       paillierKeyPair = await paillierBigint.generateRandomKeys(minModulusBitLength, true);
  102 |     } else {
```

_file_excerpt · [modules/sdk-core/src/account-lib/mpc/tss/ecdsa/types.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/account-lib/mpc/tss/ecdsa/types.ts#L45) · line 45 · SHA-256 45f7cf14781619238472d456e85ef6011bcd9d01442e6bc260646fec3f79fee2_

```
   44 |   c?: number; // number of shares
   45 |   l: string; // lambda value for paillier secret key
   46 |   m: string; // mu value for paillier secret key
```

_file_excerpt · [modules/sdk-core/src/account-lib/mpc/tss/ecdsa/types.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/account-lib/mpc/tss/ecdsa/types.ts#L46) · line 46 · SHA-256 0b79553c282b3756c51e93004b13b29d064b5bfbe21cef1b8776e36e8db0be25_

```
   45 |   l: string; // lambda value for paillier secret key
   46 |   m: string; // mu value for paillier secret key
   47 |   u: string; // shamir share of secret
```

_file_excerpt · [modules/sdk-core/src/account-lib/mpc/tss/ecdsa/types.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/account-lib/mpc/tss/ecdsa/types.ts#L49) · line 49 · SHA-256 d4eb6bbadd8e0ad86375caec102086c5117c5495ad7143ad2471f0fc607fe6eb_

```
   48 |   uu: string; // unsplit shamir share of secret
   49 |   n: string; // n => (p . q) where p and q are the two random prime numbers chosen for paillier encryption
   50 |   y: string;
```

_file_excerpt · [modules/sdk-core/src/bitgo/keychain/iKeychains.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/keychain/iKeychains.ts#L237) · line 237 · SHA-256 20ebcb726e72f496aaa3f34ba30c5820c5e540d211dc71aa42d476a65cb652d6_

```
  236 |   privateShareProof?: string;
  237 |   paillierPublicKey?: string;
  238 |   n?: string;
```

_file_excerpt · [modules/sdk-core/src/bitgo/keychain/keychains.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/keychain/keychains.ts#L707) · line 707 · SHA-256 4fd4e1b55f1725db5a1b5972027c87d987d42279cd4d093b05542cd0768ad41c_

```
  706 |     assert(bitgoToUserShare.vssProof);
  707 |     assert(bitgoToUserShare.paillierPublicKey);
  708 |     const bitgoToBackupShare = key.keyShares.find(
```

_file_excerpt · [modules/sdk-core/src/bitgo/keychain/keychains.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/keychain/keychains.ts#L713) · line 713 · SHA-256 0a12f2aa4c92d767798132cfef166a90bcf5c43663d2a823a3b1e48674d78513_

```
  712 |     assert(bitgoToBackupShare.vssProof);
  713 |     assert(bitgoToBackupShare.paillierPublicKey);
  714 | 
```

_file_excerpt · [modules/sdk-core/src/bitgo/keychain/keychains.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/keychain/keychains.ts#L730) · line 730 · SHA-256 feb54b0e71dcaf531493771d7e84516d2a8f4340c264cef95b194f58b276ac30_

```
  729 |                 privateShare: bitgoToUserShare.privateShare,
  730 |                 paillierPublicKey: bitgoToUserShare.paillierPublicKey,
  731 |                 vssProof: bitgoToUserShare.vssProof,
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня. Эвристическое сопоставление шаблонов в исходном тексте без анализа потоков данных. Контекст использования (влияет ли на безопасность) требует ручного подтверждения; находка предварительная.

**Рекомендация.** Отслеживайте постквантовые пороговые подписи (NIST IR 8214C) и держите слой протоколов готовым к замене схемы подписи; зафиксируйте, сколько должны жить ключи и доли.

**Повторная проверка.** Повторите инвентаризацию после рефакторинга.

### QSI-2026-71827 — Квантово-уязвимый Threshold ECDSA: пороговая подпись и протоколы MPC (16 файл(ов))

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя
> **Проверка аналитика (QSI review, 2026-10-28): подтверждено аналитиком.** The largest row here — 215 references across 16 files — spanning account-lib/mpc/util.ts, bitgo/baseCoin/iBaseCoin.ts, bitgo/keychain/keychains.ts, bitgo/pendingApproval/pendingApproval.ts and the tss modules. It is correct by the product's purpose, and the spread through pending approvals and base coin interfaces shows why a migration is not confined to a crypto module: the threshold scheme's identity is baked into the SDK's public types, so changing it is an API-compatibility exercise across every integrating customer.
- Затронутый актив: `source-code:Threshold ECDSA:threshold_mpc`
- Источник данных: modules/sdk-core/src/account-lib/mpc/util.ts
- Метод обнаружения: Сопоставление регулярных выражений с криптографическими API; роль определяется по словам в путях, именам охватывающих функций и строкам рядом с совпадениями.
- Анализатор: source_code 1.57.0 · 2026-12-24 20:09 UTC
- Балл приоритета: 41.8 / 100
- CVSS v3.1: неприменимо

215 упоминаний Threshold ECDSA в 16 файл(ах), например modules/sdk-core/src/account-lib/mpc/util.ts:9. Роль по путям, именам функций и соседнему коду: пороговая подпись и протоколы MPC. Paillier, обязательства Педерсена и доказательства на дискретном логарифме внутри пороговых ECDSA и EdDSA ломаются алгоритмом Шора; постквантовая пороговая схема — это смена протокола, а не параметра.

**Возможные последствия.** Долгосрочный риск зависит от назначения: подписи (подлинность до миграции) или обмен ключами/шифрование (ретроспективная расшифровка записанных данных).

**Шаги воспроизведения.**

```
Откройте modules/sdk-core/src/account-lib/mpc/util.ts:9 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [modules/sdk-core/src/account-lib/mpc/util.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/account-lib/mpc/util.ts#L9) · line 9 · SHA-256 9ecc65ea442d3f9cc949c4c27780792b63d9b227160bd3a50390e1d3f2007fd8_

```
    8 |   getPaillierPublicKey,
    9 |   DklsUtils,
   10 |   DklsTypes,
```

_file_excerpt · [modules/sdk-core/src/account-lib/mpc/util.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/account-lib/mpc/util.ts#L10) · line 10 · SHA-256 75a62dec55df8a8405500582c098c0c26a013d7eac00fc1fe7523a47fc603d25_

```
    9 |   DklsUtils,
   10 |   DklsTypes,
   11 | } from '@bitgo/sdk-lib-mpc';
```

_file_excerpt · [modules/sdk-core/src/account-lib/mpc/util.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/account-lib/mpc/util.ts#L19) · line 19 · SHA-256 4b60f0e06656eabd89eddb6dc9be363b0c94a07c2fd35e6ead7667aa130923eb_

```
   18 | export function combineRound4DklsDsgMessages(
   19 |   round4DsgMessages: DklsTypes.SerializedBroadcastMessage[]
   20 | ): DklsTypes.SerializedDklsSignature {
```

_file_excerpt · [modules/sdk-core/src/bitgo/baseCoin/iBaseCoin.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/baseCoin/iBaseCoin.ts#L9) · line 9 · SHA-256 8317b0ca4f13e823102fb6ae49badcc4828be8a0347ba4f5b8862e47fc254b55_

```
    8 | import { InitiateRecoveryOptions } from '../recovery';
    9 | import { EcdsaMPCv2Utils, EcdsaUtils } from '../utils/tss/ecdsa';
   10 | import EddsaUtils, { EddsaMPCv2Utils, PrebuildTransactionWithIntentOptions, TxRequest } from '../utils/tss/eddsa';
```

_file_excerpt · [modules/sdk-core/src/bitgo/baseCoin/iBaseCoin.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/baseCoin/iBaseCoin.ts#L377) · line 377 · SHA-256 eb4bca49663f7f640cd282919f1a445e0755a1536fd149c07186c5fbfa6ff7a1_

```
  376 |   walletData: WalletData;
  377 |   tssUtils: EcdsaUtils | EcdsaMPCv2Utils | EddsaUtils | EddsaMPCv2Utils | RedpallasMPCv2Utils | undefined;
  378 |   [index: string]: unknown;
```

_file_excerpt · [modules/sdk-core/src/bitgo/keychain/keychains.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/keychain/keychains.ts#L585) · line 585 · SHA-256 3ee0fa76d6389e290e46a2b971e37dd1cb2fa97f384e764f70f048a61d46fabd_

```
  584 |           ? ECDSAUtils.EcdsaVrfMPCv2Utils
  585 |           : ECDSAUtils.EcdsaMPCv2Utils
  586 |         : ECDSAUtils.EcdsaUtils;
```

_file_excerpt · [modules/sdk-core/src/bitgo/pendingApproval/pendingApproval.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/pendingApproval/pendingApproval.ts#L25) · line 25 · SHA-256 9595750d1a4a75c8f42ba1ccc11c036ae9f871ab1845010cd0c5b9ce2ead2153_

```
   24 | import EddsaUtils, { EddsaMPCv2Utils } from '../utils/tss/eddsa';
   25 | import { EcdsaMPCv2Utils, EcdsaUtils } from '../utils/tss/ecdsa';
   26 | import { KeyShare as EcdsaKeyShare } from '../utils/tss/ecdsa/types';
```

_file_excerpt · [modules/sdk-core/src/bitgo/pendingApproval/pendingApproval.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/pendingApproval/pendingApproval.ts#L58) · line 58 · SHA-256 850c61ef35b95c66f0dd241a81abec40e7b37501b38d23e7d09c89432f80360f_

```
   57 |         if (this.wallet?.multisigTypeVersion() === 'MPCv2') {
   58 |           this.tssUtils = new EcdsaMPCv2Utils(this.bitgo, this.baseCoin, wallet);
   59 |         } else {
```

_file_excerpt · [modules/sdk-core/src/bitgo/tss/ecdsa/ecdsaMPCv2.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/tss/ecdsa/ecdsaMPCv2.ts#L3) · line 3 · SHA-256 93c900d8725293b4393bfde2e6d44596c6a7126f79a1602c028feebd462eb228_

```
    2 | import openpgp from 'openpgp';
    3 | import { DklsComms, DklsTypes } from '@bitgo/sdk-lib-mpc';
    4 | import {
```

_file_excerpt · [modules/sdk-core/src/bitgo/tss/ecdsa/ecdsaMPCv2.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/tss/ecdsa/ecdsaMPCv2.ts#L31) · line 31 · SHA-256 23c08f39f71f63f536b9982f90413e648fa2dd434f1a732d7291b93da02a190f_

```
   30 | export async function getSignatureShareRoundOne(
   31 |   round1Message: DklsTypes.DeserializedBroadcastMessage,
   32 |   userGpgKey: openpgp.SerializedKeyPair<string>,
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня. Эвристическое сопоставление шаблонов в исходном тексте без анализа потоков данных. Контекст использования (влияет ли на безопасность) требует ручного подтверждения; находка предварительная.

**Рекомендация.** Отслеживайте постквантовые пороговые подписи (NIST IR 8214C) и держите слой протоколов готовым к замене схемы подписи; зафиксируйте, сколько должны жить ключи и доли.

**Повторная проверка.** Повторите инвентаризацию после рефакторинга.

### QSI-2026-71832 — Квантово-уязвимый Ed25519: пороговая подпись и протоколы MPC (3 файл(ов))

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя
> **Проверка аналитика (QSI review, 2026-10-28): подтверждено аналитиком.** account-lib/baseCoin/ed25519KeyPair.ts and baseCoin/index.ts — transaction signing on the Ed25519 chains. Small row count, same migration class as the secp256k1 signing rows.
- Затронутый актив: `source-code:Ed25519:threshold_mpc`
- Источник данных: modules/sdk-core/src/bitgo/utils/tss/eddsa/eddsaMPCv2.ts
- Метод обнаружения: Сопоставление регулярных выражений с криптографическими API; роль определяется по словам в путях, именам охватывающих функций и строкам рядом с совпадениями.
- Анализатор: source_code 1.57.0 · 2026-12-24 20:09 UTC
- Балл приоритета: 41.8 / 100
- CVSS v3.1: неприменимо

4 упоминаний Ed25519 в 3 файл(ах), например modules/sdk-core/src/bitgo/utils/tss/eddsa/eddsaMPCv2.ts:16. Роль по путям, именам функций и соседнему коду: пороговая подпись и протоколы MPC. Paillier, обязательства Педерсена и доказательства на дискретном логарифме внутри пороговых ECDSA и EdDSA ломаются алгоритмом Шора; постквантовая пороговая схема — это смена протокола, а не параметра.

**Возможные последствия.** Долгосрочный риск зависит от назначения: подписи (подлинность до миграции) или обмен ключами/шифрование (ретроспективная расшифровка записанных данных).

**Шаги воспроизведения.**

```
Откройте modules/sdk-core/src/bitgo/utils/tss/eddsa/eddsaMPCv2.ts:16 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [modules/sdk-core/src/bitgo/utils/tss/eddsa/eddsaMPCv2.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/utils/tss/eddsa/eddsaMPCv2.ts#L16) · line 16 · SHA-256 49fd02f8be31975d12cadb904fe54d8fff40d0b41030d7dd065d2d92a9f1002b_

```
   15 | import { EddsaMPCv2KeyGenCallbacks } from '../../../wallet/iWallets';
   16 | import { ed25519 } from '@noble/curves/ed25519';
   17 | import { EddsaMPSDkg, EddsaMPSDsg, MPSComms, MPSTypes, MPSUtil } from '@bitgo/sdk-lib-mpc';
```

_file_excerpt · [modules/sdk-core/src/bitgo/utils/tss/eddsa/eddsaMPCv2.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/utils/tss/eddsa/eddsaMPCv2.ts#L1538) · line 1538 · SHA-256 3c897a4146e78ac76346e6cb584b7db26316e5773df3c5ec75a87d524a65e121_

```
 1537 | 
 1538 |   const verified = ed25519.verify(new Uint8Array(signature), new Uint8Array(message), new Uint8Array(publicKeyBytes));
 1539 |   if (!verified) {
```

_file_excerpt · [modules/sdk-lib-mpc/src/tss/eddsa-mps/util.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-lib-mpc/src/tss/eddsa-mps/util.ts#L3) · line 3 · SHA-256 3ea9cc6dfb31dbd50b0077646438f05084cd46e56039edb8d217cf41ef6fdec3_

```
    2 | import assert from 'assert';
    3 | import { x25519 } from '@noble/curves/ed25519';
    4 | import { DKG } from './dkg';
```

_file_excerpt · [modules/sdk-lib-mpc/src/tss/redpallas-mps/util.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-lib-mpc/src/tss/redpallas-mps/util.ts#L3) · line 3 · SHA-256 a8787f3fa5393c76bf6722126e120557397e05469cb4f7027926e383f780dccd_

```
    2 | import assert from 'assert';
    3 | import { x25519 } from '@noble/curves/ed25519';
    4 | import { RedPallasDKG } from './dkg';
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня. Эвристическое сопоставление шаблонов в исходном тексте без анализа потоков данных. Контекст использования (влияет ли на безопасность) требует ручного подтверждения; находка предварительная.

**Рекомендация.** Отслеживайте постквантовые пороговые подписи (NIST IR 8214C) и держите слой протоколов готовым к замене схемы подписи; зафиксируйте, сколько должны жить ключи и доли.

**Повторная проверка.** Повторите инвентаризацию после рефакторинга.

### QSI-2026-71833 — Квантово-уязвимый X25519: пороговая подпись и протоколы MPC (2 файл(ов))

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя
> **Проверка аналитика (QSI review, 2026-10-28): подтверждено аналитиком.** modules/sdk-lib-mpc/src/tss/eddsa-mps/util.ts and redpallas-mps/util.ts — the multi-party signing helpers for EdDSA and for RedPallas, the Zcash Orchard signature scheme. Worth noting for its own sake: a custodian supporting Zcash shielded signing carries the same discrete-log exposure there as everywhere else, and Orchard's own post-quantum future is the subject of Shielded Labs' Epoch rather than of this SDK.
- Затронутый актив: `source-code:X25519:threshold_mpc`
- Источник данных: modules/sdk-lib-mpc/src/tss/eddsa-mps/util.ts
- Метод обнаружения: Сопоставление регулярных выражений с криптографическими API; роль определяется по словам в путях, именам охватывающих функций и строкам рядом с совпадениями.
- Анализатор: source_code 1.57.0 · 2026-12-24 20:09 UTC
- Балл приоритета: 41.8 / 100
- CVSS v3.1: неприменимо

4 упоминаний X25519 в 2 файл(ах), например modules/sdk-lib-mpc/src/tss/eddsa-mps/util.ts:3. Роль по путям, именам функций и соседнему коду: пороговая подпись и протоколы MPC. Paillier, обязательства Педерсена и доказательства на дискретном логарифме внутри пороговых ECDSA и EdDSA ломаются алгоритмом Шора; постквантовая пороговая схема — это смена протокола, а не параметра.

**Возможные последствия.** Долгосрочный риск зависит от назначения: подписи (подлинность до миграции) или обмен ключами/шифрование (ретроспективная расшифровка записанных данных).

**Шаги воспроизведения.**

```
Откройте modules/sdk-lib-mpc/src/tss/eddsa-mps/util.ts:3 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [modules/sdk-lib-mpc/src/tss/eddsa-mps/util.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-lib-mpc/src/tss/eddsa-mps/util.ts#L3) · line 3 · SHA-256 3ea9cc6dfb31dbd50b0077646438f05084cd46e56039edb8d217cf41ef6fdec3_

```
    2 | import assert from 'assert';
    3 | import { x25519 } from '@noble/curves/ed25519';
    4 | import { DKG } from './dkg';
```

_file_excerpt · [modules/sdk-lib-mpc/src/tss/eddsa-mps/util.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-lib-mpc/src/tss/eddsa-mps/util.ts#L20) · line 20 · SHA-256 97dfa62e104f0cf320a19007e1fb9ed7b948bb5636e765511fdd4983524bf5ea_

```
   19 |   const privKey = seed ? seed.subarray(0, 32) : crypto.randomBytes(32);
   20 |   const pubKey = Buffer.from(x25519.getPublicKey(privKey));
   21 |   return { privKey: Buffer.from(privKey), pubKey };
```

_file_excerpt · [modules/sdk-lib-mpc/src/tss/redpallas-mps/util.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-lib-mpc/src/tss/redpallas-mps/util.ts#L3) · line 3 · SHA-256 a8787f3fa5393c76bf6722126e120557397e05469cb4f7027926e383f780dccd_

```
    2 | import assert from 'assert';
    3 | import { x25519 } from '@noble/curves/ed25519';
    4 | import { RedPallasDKG } from './dkg';
```

_file_excerpt · [modules/sdk-lib-mpc/src/tss/redpallas-mps/util.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-lib-mpc/src/tss/redpallas-mps/util.ts#L11) · line 11 · SHA-256 186c6b01e10accbdc3539c7dfcf7765f1c7dca0d349bb3216bb181521f7eb83d_

```
   10 |   const privKey = seed ? seed.subarray(0, 32) : crypto.randomBytes(32);
   11 |   const pubKey = Buffer.from(x25519.getPublicKey(privKey));
   12 |   return { privKey: Buffer.from(privKey), pubKey };
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня. Эвристическое сопоставление шаблонов в исходном тексте без анализа потоков данных. Контекст использования (влияет ли на безопасность) требует ручного подтверждения; находка предварительная.

**Рекомендация.** Отслеживайте постквантовые пороговые подписи (NIST IR 8214C) и держите слой протоколов готовым к замене схемы подписи; зафиксируйте, сколько должны жить ключи и доли.

**Повторная проверка.** Повторите инвентаризацию после рефакторинга.

### QSI-2026-71828 — Квантово-уязвимый Ed25519: роль не определена (1 файл(ов))

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя
> **Проверка аналитика (QSI review, 2026-10-28): подтверждено аналитиком.** account-lib/baseCoin/ed25519KeyPair.ts and baseCoin/index.ts — transaction signing on the Ed25519 chains. Small row count, same migration class as the secp256k1 signing rows.
- Затронутый актив: `source-code:Ed25519:general`
- Источник данных: modules/sdk-core/src/account-lib/util/crypto.ts
- Метод обнаружения: Сопоставление регулярных выражений с криптографическими API; роль определяется по словам в путях, именам охватывающих функций и строкам рядом с совпадениями.
- Анализатор: source_code 1.57.0 · 2026-12-24 20:09 UTC
- Балл приоритета: 40.2 / 100
- CVSS v3.1: неприменимо

3 упоминаний Ed25519 в 1 файл(ах), например modules/sdk-core/src/account-lib/util/crypto.ts:148. Роль по путям, именам функций и соседнему коду: роль не определена. По коду не видно, что защищают ключи; приоритет определит проверка.

**Возможные последствия.** Долгосрочный риск зависит от назначения: подписи (подлинность до миграции) или обмен ключами/шифрование (ретроспективная расшифровка записанных данных).

**Шаги воспроизведения.**

```
Откройте modules/sdk-core/src/account-lib/util/crypto.ts:148 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [modules/sdk-core/src/account-lib/util/crypto.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/account-lib/util/crypto.ts#L148) · line 148 · SHA-256 34e5c2db00f762c32285f2759e0263341accc4400ffef5a704e0ad0f6521c991_

```
  147 |     const decodedPrv = toUint8Array(prv);
  148 |     return decodedPrv.length === nacl.sign.seedLength;
  149 |   } catch (e) {
```

_file_excerpt · [modules/sdk-core/src/account-lib/util/crypto.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/account-lib/util/crypto.ts#L163) · line 163 · SHA-256 8f3beb29327879181d32e74cc1faf6ce80ec0600710f22897a1b3296bb9c4cd6_

```
  162 |     const decodedPrv = toUint8Array(prv);
  163 |     return decodedPrv.length === nacl.sign.secretKeyLength;
  164 |   } catch (e) {
```

_file_excerpt · [modules/sdk-core/src/account-lib/util/crypto.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/account-lib/util/crypto.ts#L178) · line 178 · SHA-256 b84cc177eb01ff99a256967653f7096312684ce1df23aa91bf67955fd1d4499b_

```
  177 |     const decodedPub = new Uint8Array(Buffer.from(pub, 'hex'));
  178 |     return decodedPub.length === nacl.sign.publicKeyLength;
  179 |   } catch (e) {
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня. Эвристическое сопоставление шаблонов в исходном тексте без анализа потоков данных. Контекст использования (влияет ли на безопасность) требует ручного подтверждения; находка предварительная.

**Рекомендация.** Классифицируйте каждое использование, зафиксируйте сроки жизни данных и запланируйте миграцию на ML-DSA (FIPS 204) или SLH-DSA (FIPS 205), в гибридной/композитной форме, где это поддерживает экосистема; введите уровень абстракции для криптогибкости.

**Повторная проверка.** Повторите инвентаризацию после рефакторинга.

### QSI-2026-71829 — Квантово-уязвимый ECDSA: роль не определена (2 файл(ов))

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя
> **Проверка аналитика (QSI review, 2026-10-28): подтверждено аналитиком.** Role resolved, and it is a storage role rather than a signing one, which changes its priority. modules/sdk-core/src/bitgo/utils/opengpgUtils.ts wraps OpenPGP: it fetches BitGo's GPG public key (getBitgoGpgPubKey), encrypts and signs messages, and verifies share proofs over 'eddsa' | 'ecdsa' (verifyShareProof, verifySharedDataProof). That is how TSS key shares and their proofs are protected in transit and at rest, so harvest-now-decrypt-later applies: anything captured today is readable once a CRQC exists. The second anchor, bitgo/bip32util.ts, is BIP-32 key handling over @bitgo/secp256k1. Fixable today with a hybrid KEM around the share wrapping, independently of any signature migration.
- Затронутый актив: `source-code:ECDSA:general`
- Источник данных: modules/sdk-core/src/bitgo/bip32util.ts
- Метод обнаружения: Сопоставление регулярных выражений с криптографическими API; роль определяется по словам в путях, именам охватывающих функций и строкам рядом с совпадениями.
- Анализатор: source_code 1.57.0 · 2026-12-24 20:09 UTC
- Балл приоритета: 40.2 / 100
- CVSS v3.1: неприменимо

4 упоминаний ECDSA в 2 файл(ах), например modules/sdk-core/src/bitgo/bip32util.ts:1. Роль по путям, именам функций и соседнему коду: роль не определена. По коду не видно, что защищают ключи; приоритет определит проверка.

**Возможные последствия.** Долгосрочный риск зависит от назначения: подписи (подлинность до миграции) или обмен ключами/шифрование (ретроспективная расшифровка записанных данных).

**Шаги воспроизведения.**

```
Откройте modules/sdk-core/src/bitgo/bip32util.ts:1 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [modules/sdk-core/src/bitgo/bip32util.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/bip32util.ts#L1) · line 1 · SHA-256 24d2a5062b7afe21ee900b0935378d339afe6e4c184d07bc46ba9c8c6eb4343f_

```
    1 | import { bip32utils } from '@bitgo/secp256k1';
    2 | 
```

_file_excerpt · [modules/sdk-core/src/bitgo/utils/opengpgUtils.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/utils/opengpgUtils.ts#L17) · line 17 · SHA-256 d15aa1888a51c6a930577236bcd602bf7b7fcef313a80831424c0bd1ba183fa0_

```
   16 | import * as _ from 'lodash';
   17 | import { ecc as secp256k1 } from '@bitgo/secp256k1';
   18 | import { BitGoBase } from '../bitgoBase';
```

_file_excerpt · [modules/sdk-core/src/bitgo/utils/opengpgUtils.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/utils/opengpgUtils.ts#L116) · line 116 · SHA-256 6d2a1b4250c65aea50ed876f3685b5f89ca132e51a5d84822d5a72adaefb4203_

```
  115 |     const decodedUValueProof = Buffer.from(proofSubkeys.keyPacket.publicParams['Q']).toString('hex');
  116 |     const rawUValueProof = secp256k1.pointFromScalar(Buffer.from(uValue, 'hex'), false);
  117 |     return rawUValueProof !== null && decodedUValueProof === Buffer.from(rawUValueProof).toString('hex');
```

_file_excerpt · [modules/sdk-core/src/bitgo/utils/opengpgUtils.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/utils/opengpgUtils.ts#L254) · line 254 · SHA-256 b065ed5bbec58a128bd36fb1574f9df5ec42c1b87887566389ba1548d97c5a5d_

```
  253 |     oid.write = () => new Uint8Array(Buffer.from('052b8104000a', 'hex'));
  254 |     Q = secp256k1.pointFromScalar(new Uint8Array(Buffer.from(uValue, 'hex')), false);
  255 |   }
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня. Эвристическое сопоставление шаблонов в исходном тексте без анализа потоков данных. Контекст использования (влияет ли на безопасность) требует ручного подтверждения; находка предварительная.

**Рекомендация.** Классифицируйте каждое использование, зафиксируйте сроки жизни данных и запланируйте миграцию на ML-DSA (FIPS 204) или SLH-DSA (FIPS 205), в гибридной/композитной форме, где это поддерживает экосистема; введите уровень абстракции для криптогибкости.

**Повторная проверка.** Повторите инвентаризацию после рефакторинга.

### QSI-2026-71831 — Квантово-уязвимый RedDSA: пороговая подпись и протоколы MPC (2 файл(ов))

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя · _предварительно — требует дополнительной проверки_
- Затронутый актив: `source-code:RedDSA:threshold_mpc`
- Источник данных: modules/sdk-core/src/bitgo/utils/tss/baseTSSUtils.ts
- Метод обнаружения: Сопоставление регулярных выражений с криптографическими API; роль определяется по словам в путях, именам охватывающих функций и строкам рядом с совпадениями.
- Анализатор: source_code 1.57.0 · 2026-12-24 20:09 UTC
- Балл приоритета: 35.6 / 100
- CVSS v3.1: неприменимо

2 упоминаний RedDSA в 2 файл(ах), например modules/sdk-core/src/bitgo/utils/tss/baseTSSUtils.ts:192. Роль по путям, именам функций и соседнему коду: пороговая подпись и протоколы MPC. Paillier, обязательства Педерсена и доказательства на дискретном логарифме внутри пороговых ECDSA и EdDSA ломаются алгоритмом Шора; постквантовая пороговая схема — это смена протокола, а не параметра.

**Возможные последствия.** Долгосрочный риск зависит от назначения: подписи (подлинность до миграции) или обмен ключами/шифрование (ретроспективная расшифровка записанных данных).

**Шаги воспроизведения.**

```
Откройте modules/sdk-core/src/bitgo/utils/tss/baseTSSUtils.ts:192 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [modules/sdk-core/src/bitgo/utils/tss/baseTSSUtils.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/utils/tss/baseTSSUtils.ts#L192) · line 192 · SHA-256 8a0cce9e39ef211f2145a16a77b56f4b06f6d2ec95d3a00235a64895ab5fff27_

```
  191 |       if (!this.bitgoRedpallasMpcv2PublicGpgKey) {
  192 |         throw new Error("Failed to get Bitgo's RedPallas MPCv2 gpg key");
  193 |       }
```

_file_excerpt · [modules/sdk-core/src/bitgo/utils/tss/redpallas/redpallasMPCv2KeyGenSender.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/utils/tss/redpallas/redpallasMPCv2KeyGenSender.ts#L38) · line 38 · SHA-256 effe122996112a7e09eda11f83f8fe0f6c3f8841bb838fdfc315a013417335ff_

```
   37 |       .post(bitgo.url('/mpc/generatekey', 2))
   38 |       .send({ enterprise, safeId, type: KeyGenTypeEnum.MPCv2, curveType: KeyCurveEnum.RedPallas, round, payload })
   39 |       .result();
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня. Эвристическое сопоставление шаблонов в исходном тексте без анализа потоков данных. Контекст использования (влияет ли на безопасность) требует ручного подтверждения; находка предварительная.

**Рекомендация.** Отслеживайте постквантовые пороговые подписи (NIST IR 8214C) и держите слой протоколов готовым к замене схемы подписи; зафиксируйте, сколько должны жить ключи и доли.

**Повторная проверка.** Повторите инвентаризацию после рефакторинга.

### QSI-2026-71834 — Конверт OpenPGP на классический открытый ключ (pgp.encrypt) в modules/sdk-core/src/bitgo/tss/ecdsa/ecdsa.ts

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя · _предварительно — требует дополнительной проверки_
- Затронутый актив: `modules/sdk-core/src/bitgo/tss/ecdsa/ecdsa.ts:397`
- Источник данных: modules/sdk-core/src/bitgo/tss/ecdsa/ecdsa.ts
- Метод обнаружения: Вызовы, создающие конверты CMS, PKCS #7 или OpenPGP на открытые ключи (Bouncy Castle, OpenSSL, .NET, Go, Python cryptography, node-forge, PKI.js, openpgp.js, Sequoia, rPGP); тесты, комментарии и вендорный код пропускаются.
- Анализатор: hndl 1.57.0 · 2026-12-24 20:09 UTC
- Балл приоритета: 34.2 / 100
- CVSS v3.1: неприменимо

pgp.encrypt в строка 397 создаёт конверт OpenPGP: ключ, которым зашифровано содержимое, передаётся каждому получателю через RSA (key transport) или согласование ключей (EC)DH — оба ломаются алгоритмом Шора.

**Возможные последствия.** Конверт создают, чтобы хранить или пересылать: зашифрованный документ, сообщение S/MIME или OpenPGP, общий файл. Любой, кто сохранит его копию, — почтовый сервис или хранилище, резервная копия, перехват, — восстановит ключ содержимого и прочтёт его, когда появится криптографически значимый квантовый компьютер. Смена ключей получателей не защищает уже созданные конверты.

**Шаги воспроизведения.**

```
Откройте строка 397 в предоставленном файле modules/sdk-core/src/bitgo/tss/ecdsa/ecdsa.ts и изучите приведённые строки (см. доказательство).
```

**Подтверждающие доказательства.**

_file_excerpt · [modules/sdk-core/src/bitgo/tss/ecdsa/ecdsa.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/tss/ecdsa/ecdsa.ts#L397) · line 397 · SHA-256 21e3a6ce13376c830b8bf6cfd7018e8a84212860c20f86c3358fcc3df8a17f88_

```
  397 |   const encryptedPrivateShare = (await pgp.encrypt({
```

**Ограничения проверки.** Вызов показывает формат конверта, но не его содержимое и не срок хранения. Типы ключей получателей не проверяются: конверт на сертификаты ML-KEM (RFC 9629, RFC 9936) не под угрозой. Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня.

**Рекомендация.** Добавьте конвертам постквантового получателя: в CMS — KEMRecipientInfo (RFC 9629) с ML-KEM (RFC 9936), рядом с классическим получателем на время перехода читателей; в OpenPGP — составные ключи ML-KEM + ECC по RFC 9980. Перешифруйте хранимые конверты, содержимое которых должно оставаться тайным дольше квантового горизонта, и зафиксируйте, какие из них созданы до изменения.

**Повторная проверка.** Повторный аудит после выпуска постквантового типа получателя.

### QSI-2026-71835 — Конверт OpenPGP на классический открытый ключ (encrypt) в modules/sdk-core/src/bitgo/utils/opengpgUtils.ts

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя · _предварительно — требует дополнительной проверки_
- Затронутый актив: `modules/sdk-core/src/bitgo/utils/opengpgUtils.ts:307`
- Источник данных: modules/sdk-core/src/bitgo/utils/opengpgUtils.ts
- Метод обнаружения: Вызовы, создающие конверты CMS, PKCS #7 или OpenPGP на открытые ключи (Bouncy Castle, OpenSSL, .NET, Go, Python cryptography, node-forge, PKI.js, openpgp.js, Sequoia, rPGP); тесты, комментарии и вендорный код пропускаются.
- Анализатор: hndl 1.57.0 · 2026-12-24 20:09 UTC
- Балл приоритета: 34.2 / 100
- CVSS v3.1: неприменимо

encrypt в строка 307 создаёт конверт OpenPGP: ключ, которым зашифровано содержимое, передаётся каждому получателю через RSA (key transport) или согласование ключей (EC)DH — оба ломаются алгоритмом Шора.

**Возможные последствия.** Конверт создают, чтобы хранить или пересылать: зашифрованный документ, сообщение S/MIME или OpenPGP, общий файл. Любой, кто сохранит его копию, — почтовый сервис или хранилище, резервная копия, перехват, — восстановит ключ содержимого и прочтёт его, когда появится криптографически значимый квантовый компьютер. Смена ключей получателей не защищает уже созданные конверты.

**Шаги воспроизведения.**

```
Откройте строка 307 в предоставленном файле modules/sdk-core/src/bitgo/utils/opengpgUtils.ts и изучите приведённые строки (см. доказательство).
```

**Подтверждающие доказательства.**

_file_excerpt · [modules/sdk-core/src/bitgo/utils/opengpgUtils.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/utils/opengpgUtils.ts#L307) · line 307 · SHA-256 abaebf6d149d24f128a9cf10fcc624015aa9da0df86cd8599ccee82740d7c009_

```
  307 |   return await encrypt({
```

**Ограничения проверки.** Вызов показывает формат конверта, но не его содержимое и не срок хранения. Типы ключей получателей не проверяются: конверт на сертификаты ML-KEM (RFC 9629, RFC 9936) не под угрозой. Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня.

**Рекомендация.** Добавьте конвертам постквантового получателя: в CMS — KEMRecipientInfo (RFC 9629) с ML-KEM (RFC 9936), рядом с классическим получателем на время перехода читателей; в OpenPGP — составные ключи ML-KEM + ECC по RFC 9980. Перешифруйте хранимые конверты, содержимое которых должно оставаться тайным дольше квантового горизонта, и зафиксируйте, какие из них созданы до изменения.

**Повторная проверка.** Повторный аудит после выпуска постквантового типа получателя.

### QSI-2026-71836 — Конверт OpenPGP на классический открытый ключ (openpgp.encrypt) в modules/sdk-core/src/bitgo/utils/tss/ecdsa/ecdsa.ts

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя · _предварительно — требует дополнительной проверки_
- Затронутый актив: `modules/sdk-core/src/bitgo/utils/tss/ecdsa/ecdsa.ts:503`
- Источник данных: modules/sdk-core/src/bitgo/utils/tss/ecdsa/ecdsa.ts
- Метод обнаружения: Вызовы, создающие конверты CMS, PKCS #7 или OpenPGP на открытые ключи (Bouncy Castle, OpenSSL, .NET, Go, Python cryptography, node-forge, PKI.js, openpgp.js, Sequoia, rPGP); тесты, комментарии и вендорный код пропускаются.
- Анализатор: hndl 1.57.0 · 2026-12-24 20:09 UTC
- Балл приоритета: 34.2 / 100
- CVSS v3.1: неприменимо

openpgp.encrypt в строка 503 создаёт конверт OpenPGP: ключ, которым зашифровано содержимое, передаётся каждому получателю через RSA (key transport) или согласование ключей (EC)DH — оба ломаются алгоритмом Шора.

**Возможные последствия.** Конверт создают, чтобы хранить или пересылать: зашифрованный документ, сообщение S/MIME или OpenPGP, общий файл. Любой, кто сохранит его копию, — почтовый сервис или хранилище, резервная копия, перехват, — восстановит ключ содержимого и прочтёт его, когда появится криптографически значимый квантовый компьютер. Смена ключей получателей не защищает уже созданные конверты.

**Шаги воспроизведения.**

```
Откройте строка 503 в предоставленном файле modules/sdk-core/src/bitgo/utils/tss/ecdsa/ecdsa.ts и изучите приведённые строки (см. доказательство).
```

**Подтверждающие доказательства.**

_file_excerpt · [modules/sdk-core/src/bitgo/utils/tss/ecdsa/ecdsa.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-core/src/bitgo/utils/tss/ecdsa/ecdsa.ts#L503) · line 503 · SHA-256 e43e5673adb13f897ecd9c0b7e2269cf3c92c652b92b0e8e68740ba8a3831186_

```
  503 |     const encryptedSignerShare = (await openpgp.encrypt({
```

**Ограничения проверки.** Вызов показывает формат конверта, но не его содержимое и не срок хранения. Типы ключей получателей не проверяются: конверт на сертификаты ML-KEM (RFC 9629, RFC 9936) не под угрозой. Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня.

**Рекомендация.** Добавьте конвертам постквантового получателя: в CMS — KEMRecipientInfo (RFC 9629) с ML-KEM (RFC 9936), рядом с классическим получателем на время перехода читателей; в OpenPGP — составные ключи ML-KEM + ECC по RFC 9980. Перешифруйте хранимые конверты, содержимое которых должно оставаться тайным дольше квантового горизонта, и зафиксируйте, какие из них созданы до изменения.

**Повторная проверка.** Повторный аудит после выпуска постквантового типа получателя.

### QSI-2026-71837 — Конверт OpenPGP на классический открытый ключ (pgp.encrypt) в modules/sdk-lib-mpc/src/tss/ecdsa-dkls/commsLayer.ts

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя · _предварительно — требует дополнительной проверки_
- Затронутый актив: `modules/sdk-lib-mpc/src/tss/ecdsa-dkls/commsLayer.ts:71`
- Источник данных: modules/sdk-lib-mpc/src/tss/ecdsa-dkls/commsLayer.ts
- Метод обнаружения: Вызовы, создающие конверты CMS, PKCS #7 или OpenPGP на открытые ключи (Bouncy Castle, OpenSSL, .NET, Go, Python cryptography, node-forge, PKI.js, openpgp.js, Sequoia, rPGP); тесты, комментарии и вендорный код пропускаются.
- Анализатор: hndl 1.57.0 · 2026-12-24 20:09 UTC
- Балл приоритета: 34.2 / 100
- CVSS v3.1: неприменимо

pgp.encrypt в строка 71 создаёт конверт OpenPGP: ключ, которым зашифровано содержимое, передаётся каждому получателю через RSA (key transport) или согласование ключей (EC)DH — оба ломаются алгоритмом Шора.

**Возможные последствия.** Конверт создают, чтобы хранить или пересылать: зашифрованный документ, сообщение S/MIME или OpenPGP, общий файл. Любой, кто сохранит его копию, — почтовый сервис или хранилище, резервная копия, перехват, — восстановит ключ содержимого и прочтёт его, когда появится криптографически значимый квантовый компьютер. Смена ключей получателей не защищает уже созданные конверты.

**Шаги воспроизведения.**

```
Откройте строка 71 в предоставленном файле modules/sdk-lib-mpc/src/tss/ecdsa-dkls/commsLayer.ts и изучите приведённые строки (см. доказательство).
```

**Подтверждающие доказательства.**

_file_excerpt · [modules/sdk-lib-mpc/src/tss/ecdsa-dkls/commsLayer.ts](https://github.com/BitGo/BitGoJS/blob/3c892fd6a388da22a046a8470f0e1f35999e4ed4/modules/sdk-lib-mpc/src/tss/ecdsa-dkls/commsLayer.ts#L71) · line 71 · SHA-256 067c2d8c2ca24e8976999f5b378601c4e31505b2053052160a4d201d318c0f2d_

```
   71 |   const encryptedMessage = await pgp.encrypt({
```

**Ограничения проверки.** Вызов показывает формат конверта, но не его содержимое и не срок хранения. Типы ключей получателей не проверяются: конверт на сертификаты ML-KEM (RFC 9629, RFC 9936) не под угрозой. Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня.

**Рекомендация.** Добавьте конвертам постквантового получателя: в CMS — KEMRecipientInfo (RFC 9629) с ML-KEM (RFC 9936), рядом с классическим получателем на время перехода читателей; в OpenPGP — составные ключи ML-KEM + ECC по RFC 9980. Перешифруйте хранимые конверты, содержимое которых должно оставаться тайным дольше квантового горизонта, и зафиксируйте, какие из них созданы до изменения.

**Повторная проверка.** Повторный аудит после выпуска постквантового типа получателя.

### QSI-2026-71838 — Не обнаружено криптобиблиотек с поддержкой PQC

- Серьёзность: **Информационная** · Классификация: Недостаточность данных · Уверенность: Средняя
> **Проверка аналитика (QSI review, 2026-10-28): подтверждено аналитиком.** Accurate: across the three audited manifests (sdk-core, sdk-lib-mpc and the root package.json) the declared cryptography is @noble/curves, secp256k1 and tweetnacl, with nothing PQC-capable. In the JavaScript ecosystem, unlike on the Cortex-M targets in this portfolio, ML-KEM implementations are available (@noble/post-quantum among them), so for the key-wrapping rows above — OpenPGP share protection and the RSA-OAEP trading channel — a hybrid is a dependency choice today rather than a research problem. That makes this gap cheaper to close here than anywhere else in the custody slice, and it should be sequenced first.
- Затронутый актив: `dependencies`
- Источник данных: dependency manifests
- Метод обнаружения: Сопоставление названий зависимостей.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:09 UTC
- Балл приоритета: 15.0 / 100
- CVSS v3.1: неприменимо

В 3 манифестах зависимостей QSI нашёл криптобиблиотеки (@noble/curves, secp256k1, tweetnacl), но ни одной из списка поддерживающих PQC.

**Возможные последствия.** Только индикатор готовности: поддержка PQC может обеспечиваться платформой (OpenSSL, ОС, облачный KMS), а не зависимостями приложения.

**Шаги воспроизведения.**

```
Изучите перечисленные в доказательстве манифесты.
```

**Подтверждающие доказательства.**

_dependency · modules/sdk-core/package.json, modules/sdk-lib-mpc/package.json, package.json · SHA-256 5944c1b32f86f8360d871035e5113a02613db7978e2f95438e677253c5ee7085_

```
Crypto libraries: @noble/curves, secp256k1, tweetnacl
```

**Ограничения проверки.** Отсутствие доказательств не является доказательством отсутствия: системные библиотеки и транзитивные зависимости могут не указываться.

**Рекомендация.** Определите источник поддержки PQC (TLS-терминатор, KMS/HSM, обновление библиотек).

**Повторная проверка.** Повторите сканирование после обновлений.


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

- Только классика — обёртка ключей и шифрование данных: RSA (3 файл(ов))
- Только классика — пороговая подпись и протоколы MPC: ECDSA, Ed25519, Paillier, RedDSA, Threshold ECDSA, X25519 (39 файл(ов))

**Следующий шаг:** Проведите инвентаризацию: где классическая криптография с открытым ключом защищает долгоживущие данные и ключи, и выберите первую миграцию — обычно гибридный обмен ключами TLS и обёрнутые ключи.

_Уровни: 0 — нет; 1 — есть, но не подключено; 2 — используется вне критичных путей; 3 — гибрид в критичном пути; 4 — постквантовое по умолчанию в критичных путях (корень доверия, обёртка ключей, обмен ключами в канале). Оценка по коду и манифестам._

### Что делают квантово-уязвимые алгоритмы

| Роль | Алгоритмы (файлы) | ID | Первый шаг |
|---|---|---|---|
| **обёртка ключей и шифрование данных** | RSA (3) | QSI-2026-71830 | Шифруйте на ML-KEM или гибридный KEM (X25519 + ML-KEM-768) и переоберните хранимые ключи, если они есть; для данных, которые уже могли скопировать, нужна отдельная оценка |
| **пороговая подпись и протоколы MPC** | Threshold ECDSA (16), Paillier (14), ECDSA (10), Ed25519 (3), RedDSA (2), X25519 (2) | QSI-2026-71825, QSI-2026-71826, QSI-2026-71827, QSI-2026-71831, QSI-2026-71832, QSI-2026-71833 | Отслеживайте постквантовые пороговые подписи (NIST IR 8214C) и держите слой протоколов готовым к замене схемы подписи; зафиксируйте, сколько должны жить ключи и доли |
| **подпись транзакций и сообщений** | ECDSA (10), Ed25519 (2) | QSI-2026-71823, QSI-2026-71824 | Следите за постквантовыми планами каждой сети, не используйте открытые ключи повторно и держите подписание готовым к постквантовым схемам по мере их принятия сетями |
| **роль не определена** | ECDSA (2), Ed25519 (1) | QSI-2026-71828, QSI-2026-71829 | Классифицируйте каждое использование, зафиксируйте сроки жизни данных и запланируйте миграцию на ML-DSA (FIPS 204) или SLH-DSA (FIPS 205), в гибридной/композитной форме, где это поддерживает экосистема; введите уровень абстракции для криптогибкости |

_Роль определяется по путям файлов, именам функций и коду вокруг совпадений; проверка её подтверждает. Сначала — ключи корня доверия и обёрнутые ключи: их трудно заменить или можно записать уже сегодня._
Анкета готовности для проекта не заполнялась.

### Квантовые алгоритмы, значимые для этой инвентаризации

| Квантовый алгоритм | Действие | Модель атаки | Алгоритмы из инвентаризации (строк) | Что это значит для аудита |
|---|---|---|---|---|
| Алгоритм Шора — факторизация | взламывает | Q1 | Paillier (14), RSA (3) | Взламывает RSA при любой длине ключа: более длинный модуль лишь полиномиально повышает стоимость. Планируйте переход на ML-KEM (или гибрид) для установления ключей и ML-DSA / SLH-DSA для подписей; начинайте с ключей, защищающих данные, которые должны оставаться конфиденциальными годами («собери сейчас — расшифруй потом»), и с долгоживущих подписей. |
| Алгоритм Шора — дискретный логарифм на эллиптических кривых | взламывает | Q1 | ECDH (1), ECDSA (24), Ed25519 (11), RedDSA (2), Threshold ECDSA (16), X25519 (2) | Ключи на эллиптических кривых, по оценкам, падут раньше ключей RSA сопоставимой классической стойкости. В блокчейнах первыми под угрозой монеты, чей открытый ключ уже опубликован (повторно используемые адреса, выходы pay-to-public-key и Taproot); планируйте переход на постквантовые подписи и до этого избегайте повторного использования ключей. |
| Алгоритм Гровера — поиск ключа и прообразов | ослабляет (более длинные ключи восстанавливают запас) | Q1 | AES-256 (2), HMAC (4), PBKDF2 (1), SHA-2 (12) | Не взлом. Ключи 256 бит (AES-256, ChaCha20) сохраняют хороший запас; AES-128 соответствует категории 1 NIST, но некоторые регуляторы требуют 256-битных ключей в квантово-устойчивых системах (см. запись AES-128). Для долгоживущих данных предпочитайте 256-битные ключи; 256-битные хеши для стойкости к прообразам менять не нужно. |
| Брассар–Хойер–Тапп — поиск коллизий | ослабляет (более длинные ключи восстанавливают запас) | Q1 | SHA-2 (12) | 256-битные хеши (SHA-256, SHA3-256) остаются достаточными по стойкости к коллизиям; 160-битные хеши слабы уже классически (коллизии SHA-1 практичны). Где нужны категории NIST 4–5, используйте хеши на 384/512 бит. |
| Алгоритм Саймона — суперпозиционные атаки на симметричные конструкции | только при суперпозиционных запросах | Q2 | GCM mode (2) | Для обычного применения AES-GCM или CBC-MAC действий не требуется — модель атаки неприменима. Зафиксируйте это как допущение модели; для конструкций типа Even–Mansour см. офлайн-вариант. |

_Действие: взламывает — алгоритм нужно заменить; ослабляет — более длинные ключи или выходы восстанавливают запас; учтено в стандартных параметрах — при стандартных наборах действий не требуется; только при суперпозиционных запросах — к обычному применению неприменимо._


### CNSA 2.0 АНБ и эта инвентаризация

**Пока не CNSA 2.0. Строки инвентаризации: вне набора — 74; нужно проверить набор параметров — 12.**

| Алгоритм (набор параметров) | Строк | Что требует CNSA 2.0 |
|---|---|---|
| **Входит в CNSA 2.0** | | |
| SHA-2 (SHA-512) | 3 | входит в набор |
| AES-256 | 2 | входит в набор |
| **Не входит в CNSA 2.0** | | |
| ECDSA (secp256k1) | 20 | ML-DSA-87 (для подписи ПО и прошивок — LMS или XMSS) |
| Threshold ECDSA | 16 | ML-DSA-87 (для подписи ПО и прошивок — LMS или XMSS) |
| Paillier | 14 | ML-KEM-1024 |
| Ed25519 | 11 | ML-DSA-87 (для подписи ПО и прошивок — LMS или XMSS) |
| SHA-2 (SHA-256) | 9 | SHA-384 или SHA-512 |
| RedDSA (RedPallas) | 2 | ML-DSA-87 (для подписи ПО и прошивок — LMS или XMSS) |
| X25519 | 2 | ML-KEM-1024 |
| **Зависит от набора параметров** | | |
| ECDSA | 4 | P-384: только CNSA 1.0; CNSA 2.0: ML-DSA-87 (для подписи ПО и прошивок — LMS или XMSS) |
| HMAC | 4 | HMAC на SHA-384 или SHA-512 |
| RSA | 3 | RSA-3072, RSA-4096, RSA-7680, RSA-15360: только CNSA 1.0; CNSA 2.0: ML-KEM-1024 |
| ECDH | 1 | P-384: только CNSA 1.0; CNSA 2.0: ML-KEM-1024 |

_Не оценивались: строк видов, для которых в наборе нет алгоритма (режимы, хеширование паролей, протоколы, форматы, системы доказательств), — 3; строк библиотек — 5: CNSA 2.0 оценивает алгоритмы, а не пакеты; строк, не сопоставленных с реестром, — 0._

**Названо в рекомендации АНБ от 2 декабря 2026.** Рекомендация просит отметить в инвентаризации, в частности, DSA, эллиптические кривые, кроме P-384 и P-521, для ECDH и ECDSA, EdDSA, устаревшие группы Диффи — Хеллмана и криптографию на спариваниях. Строк инвентаризации этих видов: 33.

| Алгоритм (набор параметров) | Строк |
|---|---|
| ECDSA (secp256k1) — ECDH или ECDSA на кривой, кроме P-384 и P-521 | 20 |
| X25519 — ECDH или ECDSA на кривой, кроме P-384 и P-521 | 2 |
| Ed25519 — EdDSA | 11 |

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
- keys: modules/sdk-core/src/bitgo/tss/bitgoPubKeys.ts line 8: OpenPGP key block could not be parsed
- keys: modules/sdk-core/src/bitgo/tss/bitgoPubKeys.ts line 12: OpenPGP key block could not be parsed
- keys: modules/sdk-core/src/bitgo/tss/bitgoPubKeys.ts line 17: OpenPGP key block could not be parsed
- keys: modules/sdk-core/src/bitgo/tss/bitgoPubKeys.ts line 18: OpenPGP key block could not be parsed
- keys: modules/sdk-core/src/bitgo/tss/bitgoPubKeys.ts line 21: OpenPGP key block could not be parsed
- keys: modules/sdk-core/src/bitgo/tss/bitgoPubKeys.ts line 22: OpenPGP key block could not be parsed
- keys: modules/sdk-core/src/bitgo/tss/bitgoPubKeys.ts line 27: OpenPGP key block could not be parsed
- keys: modules/sdk-core/src/bitgo/tss/bitgoPubKeys.ts line 28: OpenPGP key block could not be parsed
- keys: modules/sdk-core/src/bitgo/tss/bitgoPubKeys.ts line 31: OpenPGP key block could not be parsed
- keys: modules/sdk-core/src/bitgo/tss/bitgoPubKeys.ts line 32: OpenPGP key block could not be parsed
- keys: modules/sdk-core/src/bitgo/tss/bitgoPubKeys.ts line 43: OpenPGP key block could not be parsed
- keys: modules/sdk-core/src/bitgo/tss/bitgoPubKeys.ts line 44: OpenPGP key block could not be parsed
- keys: modules/sdk-core/src/bitgo/tss/bitgoPubKeys.ts line 47: OpenPGP key block could not be parsed
- keys: modules/sdk-core/src/bitgo/tss/bitgoPubKeys.ts line 48: OpenPGP key block could not be parsed
- bn254: the map of what rests on the BN254 curve is not part of a public report, whether or not the project uses the curve; it is made for the project itself and given to it on request

## 10. План устранения проблем / Приоритеты на 30, 60 и 90 дней

### 30 дн.

| Приоритет | ID | Действие | Тип | Условие закрытия |
|---|---|---|---|---|
| P2 | QSI-2026-71840 | Обновите axios до исправленной версии (1.21.0). | устранение первопричины | Сканирование зависимостей больше не сообщает GHSA-6746-99mh-37fc (CVE-2026-139876). |
| P2 | QSI-2026-71839 | Обновите axios до исправленной версии (0.36.0, 1.22.0). | устранение первопричины | Сканирование зависимостей больше не сообщает GHSA-26pv-57r2-4g6r (CVE-2026-144616). |
### 60 дн.

| Приоритет | ID | Действие | Тип | Условие закрытия |
|---|---|---|---|---|
### 90 дн.

| Приоритет | ID | Действие | Тип | Условие закрытия |
|---|---|---|---|---|
| P3 | QSI-2026-71830 | Внесите RSA (исходный код) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-71823 | Внесите Ed25519 (исходный код) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-71824 | Внесите ECDSA (исходный код) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-71825 | Внесите ECDSA (исходный код) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-71826 | Внесите Paillier (исходный код) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-71827 | Внесите Threshold ECDSA (исходный код) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-71832 | Внесите Ed25519 (исходный код) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-71833 | Внесите X25519 (исходный код) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-71828 | Внесите Ed25519 (исходный код) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-71829 | Внесите ECDSA (исходный код) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-71831 | Внесите RedDSA (исходный код) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P4 | QSI-2026-71830 | Запланируйте переход с RSA на ML-KEM (FIPS 203), обычно в гибриде с X25519; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь RSA только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-71823 | Запланируйте переход с Ed25519 на ML-DSA (FIPS 204) или SLH-DSA (FIPS 205), в гибридной/композитной форме, где это поддерживает экосистема; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь Ed25519 только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-71824 | Запланируйте переход с ECDSA на ML-DSA (FIPS 204) или SLH-DSA (FIPS 205), в гибридной/композитной форме, где это поддерживает экосистема; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь ECDSA только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-71825 | Запланируйте переход с ECDSA на ML-DSA (FIPS 204) или SLH-DSA (FIPS 205), в гибридной/композитной форме, где это поддерживает экосистема; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь ECDSA только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-71826 | Запланируйте переход с Paillier на пороговый протокол без Paillier (например, на забывчивой передаче) сейчас и постквантовую пороговую подпись, когда появится стандарт; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь Paillier только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-71827 | Запланируйте переход с Threshold ECDSA на пороговую версию постквантовой подписи, которую примет блокчейн или проверяющая сторона; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь Threshold ECDSA только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-71832 | Запланируйте переход с Ed25519 на ML-DSA (FIPS 204) или SLH-DSA (FIPS 205), в гибридной/композитной форме, где это поддерживает экосистема; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь Ed25519 только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-71833 | Запланируйте переход с X25519 на гибридное установление ключей с ML-KEM (FIPS 203), например X25519MLKEM768 в TLS 1.3 или mlkem768x25519-sha256 в SSH; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь X25519 только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-71828 | Запланируйте переход с Ed25519 на ML-DSA (FIPS 204) или SLH-DSA (FIPS 205), в гибридной/композитной форме, где это поддерживает экосистема; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь Ed25519 только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-71829 | Запланируйте переход с ECDSA на ML-DSA (FIPS 204) или SLH-DSA (FIPS 205), в гибридной/композитной форме, где это поддерживает экосистема; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь ECDSA только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-71831 | Запланируйте переход с RedDSA на постквантовую схему подписи, которую примет сеть или протокол; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь RedDSA только вместе с постквантовым алгоритмом или не находит вовсе. |
### 180 дн.

| Приоритет | ID | Действие | Тип | Условие закрытия |
|---|---|---|---|---|
| P3 | QSI-2026-71834 | Добавьте постквантового получателя (ML-KEM через KEMRecipientInfo в CMS или составные ключи RFC 9980 в OpenPGP) в конверты OpenPGP, создаваемые в строка 397 файла modules/sdk-core/src/bitgo/tss/ecdsa/ecdsa.ts, и перешифруйте хранимые конверты, которые должны оставаться тайными. | устранение первопричины | Повторный аудит показывает постквантового получателя в каждом конверте, создаваемом в строка 397. |
| P3 | QSI-2026-71835 | Добавьте постквантового получателя (ML-KEM через KEMRecipientInfo в CMS или составные ключи RFC 9980 в OpenPGP) в конверты OpenPGP, создаваемые в строка 307 файла modules/sdk-core/src/bitgo/utils/opengpgUtils.ts, и перешифруйте хранимые конверты, которые должны оставаться тайными. | устранение первопричины | Повторный аудит показывает постквантового получателя в каждом конверте, создаваемом в строка 307. |
| P3 | QSI-2026-71836 | Добавьте постквантового получателя (ML-KEM через KEMRecipientInfo в CMS или составные ключи RFC 9980 в OpenPGP) в конверты OpenPGP, создаваемые в строка 503 файла modules/sdk-core/src/bitgo/utils/tss/ecdsa/ecdsa.ts, и перешифруйте хранимые конверты, которые должны оставаться тайными. | устранение первопричины | Повторный аудит показывает постквантового получателя в каждом конверте, создаваемом в строка 503. |
| P3 | QSI-2026-71837 | Добавьте постквантового получателя (ML-KEM через KEMRecipientInfo в CMS или составные ключи RFC 9980 в OpenPGP) в конверты OpenPGP, создаваемые в строка 71 файла modules/sdk-lib-mpc/src/tss/ecdsa-dkls/commsLayer.ts, и перешифруйте хранимые конверты, которые должны оставаться тайными. | устранение первопричины | Повторный аудит показывает постквантового получателя в каждом конверте, создаваемом в строка 71. |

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
5. C. Gidney — How to factor 2048 bit RSA integers with less than a million noisy qubits (arXiv:2505.15917) — arXiv. <https://arxiv.org/abs/2505.15917> (preprint (2025-05-21): < 1 million noisy qubits, < 1 week, 0.1% gate error, 1 µs surface-code cycle)
6. C. Gidney, M. Ekerå — How to factor 2048 bit RSA integers in 8 hours using 20 million noisy qubits (Quantum 5, 433) — Quantum. <https://doi.org/10.22331/q-2021-04-15-433> (peer-reviewed article (2021): 10^-3 gate error, 1 µs cycle, 10 µs reaction time)
7. C. Zalka — Grover's quantum searching algorithm is optimal (Phys. Rev. A 60, 2746, 1999; arXiv:quant-ph/9711070) — APS. <https://doi.org/10.1103/PhysRevA.60.2746> (peer-reviewed article: optimal for any success probability; parallel search gains no more than splitting the space)
8. CNSS Policy 15: Use of Public Standards for Secure Information Sharing (March 2025) — Committee on National Security Systems. <https://www.cnss.gov/CNSS/issuances/Policies.cfm> (national policy that makes CNSA binding on National Security Systems, released 2025-03-04 (date from nsa.gov's Post-Quantum Cybersecurity Resources page). As NSA's FAQ v2.2 and its advisory of 2026-12-02 restate it: CNSA 2.0 in new NSS acquisitions from 2027-01-01 unless otherwise noted, equipment that cannot support CNSA 2.0 phased out by 2030-12-31, CNSA 2.0 mandated by 2031-12-31; earlier waivers revoked. The policy text itself was not read by QSI.)
9. Common Vulnerability Scoring System v3.1: Specification Document — FIRST. <https://www.first.org/cvss/v3.1/specification-document> (final)
10. D. J. Bernstein — Cost analysis of hash collisions: Will quantum computers make SHARCS obsolete? (2009) — cr.yp.to. <https://cr.yp.to/hash/collisioncost-20090823.pdf> (paper dated 2009-08-23)
11. D. Litinski — How to compute a 256-bit elliptic curve private key with only 50 million Toffoli gates (arXiv:2306.08585) — arXiv. <https://arxiv.org/abs/2306.08585> (preprint (2023-06-14): 6000 modules × 1152 physical qubits, one key per 10 minutes under its architecture assumptions)
12. D. R. Simon — On the Power of Quantum Computation (SIAM J. Comput. 26, 1997) — SIAM. <https://doi.org/10.1137/S0097539796298637> (peer-reviewed article)
13. F. Valsorda — What to Make of the NSA Advisory — words.filippo.io. <https://words.filippo.io/nsa-advisory/> (expert reading of 2026-12-02 (re-affirmed 2026-12-04) that quotes the advisory: 256-bit elliptic curves (P-256, Curve25519/X25519/Ed25519) are likely broken or much weaker than thought; RSA and P-384 an interim; ML-KEM and ML-DSA fine. An interpretation: NSA has not named the affected algorithms)
14. FIPS 203 — Module-Lattice-Based Key-Encapsulation Mechanism Standard (ML-KEM) — NIST. <https://csrc.nist.gov/pubs/fips/203/final> (final (August 2024))
15. FIPS 204 — Module-Lattice-Based Digital Signature Standard (ML-DSA) — NIST. <https://csrc.nist.gov/pubs/fips/204/final> (final (August 2024))
16. FIPS 205 — Stateless Hash-Based Digital Signature Standard (SLH-DSA) — NIST. <https://csrc.nist.gov/pubs/fips/205/final> (final (August 2024))
17. G. Brassard, P. Høyer, A. Tapp — Quantum Algorithm for the Collision Problem (LATIN '98; arXiv:quant-ph/9705002) — Springer / arXiv. <https://arxiv.org/abs/quant-ph/9705002> (peer-reviewed article: collisions of r-to-one functions in O((N/r)^{1/3}) expected evaluations)
18. H. Kuwakado, M. Morii — Quantum distinguisher between the 3-round Feistel cipher and the random permutation (IEEE ISIT 2010) — IEEE. <https://ieeexplore.ieee.org/document/5513654> (peer-reviewed conference paper)
19. J. Proos, C. Zalka — Shor's discrete logarithm quantum algorithm for elliptic curves (Quantum Inf. Comput. 3(4), 2003; arXiv:quant-ph/0301141) — Quantum Information & Computation. <https://doi.org/10.26421/QIC3.4-3> (peer-reviewed article)
20. L. K. Grover — A fast quantum mechanical algorithm for database search (STOC 1996) — ACM. <https://doi.org/10.1145/237814.237866> (peer-reviewed article)
21. M. Amy et al. — Estimating the cost of generic quantum pre-image attacks on SHA-2 and SHA-3 (SAC 2016; arXiv:1603.09383) — Springer / arXiv. <https://arxiv.org/abs/1603.09383> (peer-reviewed article: SHA-256 about 2^153.8 surface-code cycles on 2^12.6 logical qubits; SHA3-256 about 2^146.5 cycles on 2^20)
22. M. Cain et al. — Shor's algorithm is possible with as few as 10,000 reconfigurable atomic qubits (arXiv:2603.28627) — arXiv. <https://arxiv.org/abs/2603.28627> (preprint (2026-03-30): P-256 in a few days with 26,000 physical neutral-atom qubits; RSA-2048 one to two orders of magnitude longer)
23. M. Jenkins, A. Becker — CNSA Suite 2.0 Profile for Certificates and Certificate Revocation Lists (draft-jenkins-cnsa2-pkix-profile-08) — IETF Internet-Draft by NSA's Center for Cybersecurity Standards. <https://datatracker.ietf.org/doc/draft-jenkins-cnsa2-pkix-profile/> (Informational draft, revision 08 of 2026-12-02; read 2026-12-04. NSA selected ML-DSA-87 and ML-KEM-1024 from NIST's post-quantum standards; with SHA-384 (preferred) or SHA-512, AES-256 and LMS/XMSS they make up CNSA 2.0. Certificates are signed with ML-DSA-87; HashML-DSA is not permitted.)
24. M. Kaplan, G. Leurent, A. Leverrier, M. Naya-Plasencia — Breaking Symmetric Cryptosystems using Quantum Period Finding (CRYPTO 2016; arXiv:1602.05973) — Springer / arXiv. <https://arxiv.org/abs/1602.05973> (peer-reviewed article: superposition-query forgeries on CBC-MAC, PMAC, GMAC, GCM, OCB)
25. M. Mosca — Cybersecurity in an Era with Quantum Computers: Will We Be Ready? (IEEE Security & Privacy, 2018) — IEEE. <https://doi.org/10.1109/MSP.2018.3761723> (peer-reviewed article; source of the x + y > z migration inequality)
26. M. Roetteler, M. Naehrig, K. Svore, K. Lauter — Quantum resource estimates for computing elliptic curve discrete logarithms (ASIACRYPT 2017) — IACR / arXiv. <https://arxiv.org/abs/1706.06752> (peer-reviewed article: at most 9n + 2⌈log2 n⌉ + 10 qubits and 448 n^3 log2 n + 4090 n^3 Toffoli gates)
27. NIAP Policy Letter #33 — CNSA transition for Common Criteria evaluations — National Information Assurance Partnership (NIAP). <https://www.niap-ccevs.org/Policy/policy-ltr-33.pdf> (as summarised by atsec on 2026-09-04 (QSI could not fetch the letter): from 2027-01-01 NIAP accepts into evaluation only products at least CNSA 1.0 compliant (non-compliant ones not posted after 2027-07-01); from 2028-01-01 only products CNSA 2.0 compliant for every cryptographic function (non-compliant ones not posted after 2029-01-01))
28. NIST IR 8547 — Transition to Post-Quantum Cryptography Standards — NIST. <https://csrc.nist.gov/pubs/ir/8547/final> (final (2026-10-27; the initial public draft of November 2024 is obsoleted). Tables 2 and 4: ECDSA, EdDSA and RSA signatures, finite-field and elliptic-curve DH and MQV, and RSA key establishment are deprecated after 2030 and disallowed after 2035 at every key size — the draft deprecated only the 112-bit level. A composite (hybrid) key establishment stays FIPS 140-validatable while one input comes from an approved scheme. Repeats the federal deadlines of OMB M-26-15: post-quantum key establishment by 2030-12-31 and signatures by 2031-12-31 for high value assets and high impact systems)
29. NIST — Post-Quantum Cryptography Standardization: Evaluation Criteria, Security (Call for Proposals, Section 4.A.5) — NIST. <https://csrc.nist.gov/Projects/Post-Quantum-Cryptography/Post-Quantum-Cryptography-Standardization/Evaluation-Criteria/Security-(Evaluation-Criteria)> (security categories: AES-128 key search 2^170/MAXDEPTH quantum gates, AES-192 2^233/MAXDEPTH, AES-256 2^298/MAXDEPTH; MAXDEPTH 2^40–2^96)
30. NSA — Announcing the Commercial National Security Algorithm Suite 2.0 (U/OO/194427-22, PP-22-1338, Ver. 1.0) — NSA. <https://media.defense.gov/2025/May/30/2003728741/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS.PDF> (cybersecurity advisory for U.S. National Security Systems; the file at this 2025 address carries the September 2022 Ver. 1.0 text (PP-22-1338). Read in full on 2026-12-07 from a copy the owner saved (automated download is refused). Table IV: AES-256, CRYSTALS-Kyber and -Dilithium at Level V (now ML-KEM-1024 and ML-DSA-87), SHA-384 or SHA-512, and LMS and XMSS for signing firmware and software ('All parameters approved for all classification levels', LMS 'SHA256/192 recommended'; 'all NIST SP 800-208 algorithms are approved for this use case', with SP 800-208's state management and signing in hardware; the FAQ v2.2 of October 2026 narrows this: 'The multi-tree algorithms HSS and XMSSMT are not allowed'). Table V, CNSA 1.0: AES-256, ECDH and ECDSA over P-384, SHA-384, DH and RSA with a 3072-bit minimum modulus. Per-category transition dates (signing 2025/2030; browsers, servers and cloud 2025/2033; networking 2026/2030; operating systems 2027/2033; niche equipment 2030/2033; custom and legacy replaced by 2033; complete by 2035), which CNSS Policy 15 of 2025 overtakes: CNSA 2.0 mandated by 31 December 2031 (FAQ v2.2). Footnote 1: hybrid solutions 'may be allowed or required due to protocol standards, product availability, or interoperability requirements', but CNSA 2.0 algorithms become mandatory to select. 'Using any cryptographic algorithms the National Manager did not approve is generally not allowed, and requires a waiver.')
31. NSA — Immediate Actions to Push Toward Post-Quantum (Cybersecurity Advisory PP-26-4956) — NSA. <https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF> (cybersecurity advisory of 2026-12-02 for National Security Systems, the Department of War and the Defense Industrial Base, cleared for broad release. Six actions: inventory; TLS 1.3 with post-quantum settings ('If needing a hybrid key exchange, configure according to IETF RFC 10024'); CAs and roots for the new algorithms ('RSA 3K or P-384 as the base size for roots', 2K only for legacy support); re-issued certificates, PKI and code signing; vendor updates; isolation and traffic monitoring, with CNSA 1.0 as the interim where CNSA 2.0 cannot run yet. The inventory is to flag 'algorithms not approved in CNSA 2.0 or CNSA 1.0 (e.g., DSA, elliptic curves other than P-384 or P-521 for ECDH or ECDSA, EdDSA, deprecated Diffie-Hellman groups, pairing-based cryptography)', and weaker curves and 'deprecated DH options (e.g., IKE groups 22-24)' are to be removed from preferences. Names no affected algorithm. Its appendix repeats CNSS Policy 15's tables: CNSA 2.0 (ML-DSA-87 'in any use case, including signing firmware and software'; LMS and XMSS; SHA3-384 or SHA3-512 'for internal hardware functionality only') and CNSA 1.0 (ECDH and ECDSA over P-384 only). Read in full on 2026-12-07 from a copy the owner saved (automated download is refused).)
32. NSA — NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems — NSA. <https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/> (press release of 2026-12-02, read 2026-12-07: 'Frontier SI companies have engaged with the U.S. government to responsibly disclose recent discoveries that impact the security of some cryptographic systems currently in use'; firmware signatures and hardware roots of trust first; CNSA 2.0 in acquisitions; inventory, assess risk, triage and implement)
33. NSA — The Commercial National Security Algorithm Suite 2.0 and Quantum Computing FAQ (Ver. 2.2, U/OO/6072712-26, PP-26-3194) — NSA. <https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0__FAQ_v2.2.PDF> (October 2026 (PDF dated 2026-10-13), the version NSA's advisory of 2026-12-02 cites; read in full on 2026-12-07 from a copy the owner saved (automated download is refused). Only single-tree LMS and XMSS ('The multi-tree algorithms HSS and XMSSMT are not allowed'), LMS SHA-256/192 preferred, signers CMVP-validated, verifiers CAVP; SLH-DSA 'not approved for any use in NSS'; validated ML-DSA for all signing uses, HashML-DSA not allowed, external mu fine; SHA3-384/512 only for integrity checks inside hardware, SHA-3 and SHAKE not general-purpose; no FN-DSA, no Ascon; hybrids not required, and NSS PKI without composite certificates. CNSS Policy 15's dates: new acquisitions CNSA 2.0 from 1 January 2027, no new product with a non-quantum-resistant burned-in root of trust from 2027, NIAP archiving from late 2027, equipment that cannot support CNSA 2.0 phased out by 31 December 2030, CNSA 2.0 mandated by 31 December 2031. Cryptocurrencies are 'typically not considered NSS' and 'may choose whether to follow NSA public guidance'.)
34. OSV advisory GHSA-26pv-57r2-4g6r — OSV.dev. <https://osv.dev/vulnerability/GHSA-26pv-57r2-4g6r> (modified 2026-12-23T19:31:39.264297685Z)
35. OSV advisory GHSA-6746-99mh-37fc — OSV.dev. <https://osv.dev/vulnerability/GHSA-6746-99mh-37fc> (modified 2026-12-22T18:45:07.587313313Z)
36. P. W. Shor — Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer (SIAM J. Comput., 1997) — SIAM. <https://doi.org/10.1137/S0097539795293172> (peer-reviewed article)
37. R. Babbush et al. — Securing Elliptic Curve Cryptocurrencies against Quantum Vulnerabilities: Resource Estimates and Mitigations (arXiv:2603.28846) — arXiv. <https://arxiv.org/abs/2603.28846> (preprint (2026-03-30, v2 2026-04-15): 256-bit ECDLP with < 1200 logical qubits and < 90 M Toffoli gates (or < 1450 and < 70 M); < 500,000 physical qubits at 10^-3 error, minutes)
38. RFC 5652 — Cryptographic Message Syntax (CMS) — IETF. <https://www.rfc-editor.org/rfc/rfc5652> (Internet Standard (2009): EnvelopedData with key transport, key agreement and KEK recipients)
39. RFC 9629 — Using Key Encapsulation Mechanism (KEM) Algorithms in the Cryptographic Message Syntax (CMS) — IETF. <https://www.rfc-editor.org/rfc/rfc9629> (proposed standard (August 2024): the KEMRecipientInfo structure)
40. RFC 9936 — Use of ML-KEM in the Cryptographic Message Syntax (CMS) — IETF. <https://www.rfc-editor.org/rfc/rfc9936> (proposed standard (March 2026; read 2026-12-15): ML-KEM-512/768/1024 recipients through KEMRecipientInfo (RFC 9629))
41. RFC 9980 — Post-Quantum Cryptography in OpenPGP — IETF. <https://www.rfc-editor.org/rfc/rfc9980> (proposed standard (June 2026; read 2026-12-15): composite ML-KEM + ECC encryption, composite ML-DSA + ECC signatures, and SLH-DSA for OpenPGP)
42. S. Jaques, M. Naehrig, M. Roetteler, F. Virdia — Implementing Grover oracles for quantum key search on AES and LowMC (EUROCRYPT 2020; arXiv:1910.01700) — Springer / arXiv. <https://arxiv.org/abs/1910.01700> (peer-reviewed article: lower cost estimates for the AES key searches that define the NIST categories)

## Приложения: Криптографическая инвентаризация

По происхождению: манифесты зависимостей 5 (0 уязвимы для алгоритма Шора) · собственный код 94 (73 уязвимы для алгоритма Шора).

| Алгоритм | Параметр | Библиотека | Квантовый статус | Классический статус | Количество | Мест | Примеры |
|---|---|---|---|---|---|---|---|
| AES-256 | AES-256 |  | сниженный запас (Гровер), одобрен | допустимо | 2 | 2 | modules/sdk-core/src/bitgo/trading/network/decrypt-aes-gcm.ts:25; modules/sdk-core/src/bitgo/trading/network/encrypt-aes-gcm.ts:18 |
| HMAC |  |  | сниженный запас (Гровер), одобрен | допустимо | 4 | 4 | modules/sdk-core/src/bitgo/webauthn/deriveEnterpriseSalt.ts:22; modules/sdk-lib-mpc/src/curves/ed25519Bip32HdTree.ts:60; modules/sdk-lib-mpc/src/curves/secp256k1Bip32HdTree.ts:59 |
| PBKDF2 | 200000 iterations |  | сниженный запас (Гровер), одобрен | допустимо | 1 | 1 | modules/sdk-core/src/bitgo/trading/network/utils.ts:41 |
| SHA-2 | SHA-512 |  | сниженный запас (Гровер), одобрен | допустимо | 3 | 3 | modules/sdk-core/src/account-lib/mpc/tss/ecdsa/ecdsa.ts:95; modules/sdk-core/src/account-lib/mpc/tss/eddsa/eddsa.ts:86; modules/sdk-core/src/bitgo/safe/derivableEd25519Pub.ts:78 |
| SHA-2 | SHA-256 |  | Гровер: допустимо по NIST, ниже рекомендаций ECCG/ANSSI | допустимо | 9 | 9 | modules/sdk-core/src/account-lib/mpc/tss/ecdsa/ecdsa.ts:178; modules/sdk-core/src/bitgo/baseCoin/baseCoin.ts:533; modules/sdk-lib-mpc/src/hashCommitment.ts:29 |
| Crypto library | 1.8.1 | @noble/curves (noble-curves) | н/п | допустимо | 2 | 2 | modules/sdk-core/package.json; modules/sdk-lib-mpc/package.json |
| Crypto library | 5.0.1 | secp256k1 (secp256k1 bindings) | н/п | допустимо | 2 | 2 | modules/sdk-core/package.json; modules/sdk-lib-mpc/package.json |
| Crypto library | ^1.0.3 | tweetnacl (TweetNaCl) | н/п | допустимо | 1 | 1 | modules/sdk-core/package.json |
| GCM mode |  |  | н/п | допустимо | 2 | 2 | modules/sdk-core/src/bitgo/trading/network/decrypt-aes-gcm.ts; modules/sdk-core/src/bitgo/trading/network/encrypt-aes-gcm.ts |
| ECDH |  |  | уязвим (Шор) | допустимо | 1 | 1 | modules/sdk-core/src/bitgo/ecdh.ts |
| ECDSA | secp256k1 |  | уязвим (Шор) | допустимо | 20 | 20 | modules/sdk-core/src/account-lib/baseCoin/secp256k1ExtendedKeyPair.ts:1; modules/sdk-core/src/account-lib/mpc/curves/index.ts:3; modules/sdk-core/src/account-lib/mpc/tss/ecdsa/ecdsa.ts:3 |
| ECDSA |  |  | уязвим (Шор) | допустимо | 4 | 4 | modules/sdk-core/src/bitgo/tss/ecdsa/ecdsa.ts; modules/sdk-core/src/bitgo/utils/util.ts:196; modules/sdk-core/src/bitgo/wallet/iWallet.ts:1403 |
| Ed25519 | Ed25519 |  | уязвим (Шор) | допустимо | 8 | 8 | modules/sdk-core/src/account-lib/baseCoin/ed25519KeyPair.ts:16; modules/sdk-core/src/account-lib/baseCoin/index.ts:6; modules/sdk-core/src/account-lib/mpc/curves/ed25519.ts |
| Ed25519 |  |  | уязвим (Шор) | допустимо | 3 | 3 | modules/sdk-core/src/account-lib/mpc/tss/eddsa/eddsa.ts; modules/sdk-core/src/bitgo/tss/eddsa/eddsa.ts; modules/sdk-core/src/bitgo/utils/tss/eddsa/eddsa.ts |
| Paillier |  |  | уязвим (Шор) | допустимо | 14 | 14 | modules/sdk-core/src/account-lib/mpc/tss/ecdsa/ecdsa.ts:1; modules/sdk-core/src/account-lib/mpc/tss/ecdsa/types.ts:45; modules/sdk-core/src/bitgo/keychain/iKeychains.ts:237 |
| RSA |  |  | уязвим (Шор) | допустимо | 3 | 3 | modules/sdk-core/src/bitgo/trading/network/decrypt-rsa.ts:11; modules/sdk-core/src/bitgo/trading/network/encrypt-rsa-browser.ts:33; modules/sdk-core/src/bitgo/trading/network/encrypt-rsa.ts:11 |
| RedDSA | RedPallas |  | уязвим (Шор) | допустимо | 2 | 2 | modules/sdk-core/src/bitgo/utils/tss/baseTSSUtils.ts:192; modules/sdk-core/src/bitgo/utils/tss/redpallas/redpallasMPCv2KeyGenSender.ts:38 |
| Threshold ECDSA |  |  | уязвим (Шор) | допустимо | 16 | 16 | modules/sdk-core/src/account-lib/mpc/util.ts:9; modules/sdk-core/src/bitgo/baseCoin/iBaseCoin.ts:9; modules/sdk-core/src/bitgo/keychain/keychains.ts:585 |
| X25519 | X25519 |  | уязвим (Шор) | допустимо | 2 | 2 | modules/sdk-lib-mpc/src/tss/eddsa-mps/util.ts:3; modules/sdk-lib-mpc/src/tss/redpallas-mps/util.ts:3 |

_Длинные списки здесь сгруппированы; полный список по файлам — в JSON-версии отчёта, подписанной тем же ключом._

## Приложения: Входные файлы

| Файл | Размер | SHA-256 | Маскирования |
|---|---|---|---|
| modules/sdk-core/package.json | 2251 | `0e81526b78ab89713bfa71986890080c68d9665984db27d5d79a801cd2b1788c` | 0 |
| modules/sdk-core/src/account-lib/baseCoin/baseKeyPair.ts | 604 | `29c889672a037cd997f86e8987cb1cf0a1f990da0ee2c3ef419e9eb9a898d5bd` | 0 |
| modules/sdk-core/src/account-lib/baseCoin/baseTransaction.ts | 2939 | `ae5e15c4ee2a43cde794e05dcba0a62769a44c8b49a13220ccbd3f78a6064409` | 0 |
| modules/sdk-core/src/account-lib/baseCoin/baseTransactionBuilder.ts | 7771 | `138975f7856c995e8f66e79d00dc78c581acc3abf838054d234d64d29e036bae` | 0 |
| modules/sdk-core/src/account-lib/baseCoin/baseTransactionBuilderFactory.ts | 1025 | `89092049114ebc6899b4ec026eb2ae4d0e7c1b16038ee023d2784d0f9530b081` | 0 |
| modules/sdk-core/src/account-lib/baseCoin/baseUtils.ts | 1471 | `60f1976fa671c2bedd4bab63c6b5d6441153fa7cde081e711875683365ed9d86` | 0 |
| modules/sdk-core/src/account-lib/baseCoin/ed25519KeyPair.ts | 4639 | `7ea2c42fb769971f98e82d81eba11e44699712db8da3f789624d8e00682d8e3e` | 0 |
| modules/sdk-core/src/account-lib/baseCoin/enum.ts | 5940 | `1e3debb6cbbc6cbfcf8f28dc01306a53cd08a2da231ab71ecc8fa5b11e75810e` | 0 |
| modules/sdk-core/src/account-lib/baseCoin/errors.ts | 2323 | `5511b3ee7754255d456d05521af080a837e61aa24f4f01aa8adcb6c56c7c66f9` | 0 |
| modules/sdk-core/src/account-lib/baseCoin/iface.ts | 4656 | `1816708b7cad47d4a1aa40f153e5afd2157c86305c871dc3a5758559ca2a4313` | 0 |
| modules/sdk-core/src/account-lib/baseCoin/index.ts | 574 | `ba3540f3b0cc2c17e53275356f6f3799bd54e19cbd476af8e043934495418b5e` | 0 |
| modules/sdk-core/src/account-lib/baseCoin/messages/baseMessage.ts | 5340 | `681ab3df2ff41442d04b256624c1e47e2fe5331917e8af61030d5850e372bc25` | 0 |
| modules/sdk-core/src/account-lib/baseCoin/messages/baseMessageBuilder.ts | 4667 | `f1ee4d5151a354b3cdd59584c9369a323fc90c3cc239bfbc9856f245b520160a` | 0 |
| modules/sdk-core/src/account-lib/baseCoin/messages/baseMessageBuilderFactory.ts | 2105 | `149e325c4114384499eece1dd6b51e71fdc8f51c703886237ac1847d3de44dc0` | 0 |
| modules/sdk-core/src/account-lib/baseCoin/messages/iface.ts | 5715 | `8e2c03b7ac40eb5e02a780240484de4ffd9e051b1660db90be6d6d7ed26920a4` | 0 |
| modules/sdk-core/src/account-lib/baseCoin/messages/index.ts | 165 | `d78a0140316223aee32c9d0b15727e3a7fd3bf008082d12758f5c6c1bba5328f` | 0 |
| modules/sdk-core/src/account-lib/baseCoin/messages/simple/index.ts | 73 | `fd5cdabd9263a8a77db8e777cdfeff21089a96b2d639faff37e2d1df17be2185` | 0 |
| modules/sdk-core/src/account-lib/baseCoin/messages/simple/simpleMessage.ts | 633 | `019a899aa14894d3008acc3dcf5a02c07391d753c387798c1b5d0eb5f04ed966` | 0 |
| modules/sdk-core/src/account-lib/baseCoin/messages/simple/simpleMessageBuilder.ts | 893 | `bb5b463f599a42637af511f6077b7c8ad6b0c6c982f3b68ebbbf19a64bf1eb29` | 0 |
| modules/sdk-core/src/account-lib/baseCoin/secp256k1ExtendedKeyPair.ts | 3641 | `411521d568ce8dee7adcfb0f2dfc5ae9355e875bf414e0e3b3930642b427e907` | 0 |
| modules/sdk-core/src/account-lib/index.ts | 237 | `6e3caebca4d9afb7d0a301a557473cbc891ec28aa60a01eb4df8754cff7e55dd` | 0 |
| modules/sdk-core/src/account-lib/mpc/curves/baseCurve.ts | 218 | `f79121fef63d4dcfc9216d1c93d4f7a51a4db7548dc1be29ed593dae06f02028` | 0 |
| modules/sdk-core/src/account-lib/mpc/curves/ed25519.ts | 116 | `7923f40a701c308b20f7c385974ac459a5c94b8ab0de661f600bd566da6785f7` | 0 |
| modules/sdk-core/src/account-lib/mpc/curves/index.ts | 185 | `18ad0d545ab08eb42d73fb1613270c80e33e075ae3a656cfe9f713a79b71ca8f` | 0 |
| modules/sdk-core/src/account-lib/mpc/curves/secp256k1.ts | 120 | `33d33573ce9965491ec5f43ef35db0e22313742f18704e08b1d3fc9a5a2eb402` | 0 |
| modules/sdk-core/src/account-lib/mpc/index.ts | 413 | `ccaee9747186cc95a6a67526f9580409689ab8a7986af8ab6db7c421cd57f1d1` | 0 |
| modules/sdk-core/src/account-lib/mpc/shamir.ts | 127 | `77ce77238f2ac7783a0017bd0802f24661266a0bcb6efd17826ad5f6ab835535` | 0 |
| modules/sdk-core/src/account-lib/mpc/tss/ecdsa/ecdsa.ts | 59234 | `0ff8c8b3a5edf4a2283cb4ddecc7b9add5c4a0798f3f5a93fc5ef421662f2447` | 0 |
| modules/sdk-core/src/account-lib/mpc/tss/ecdsa/index.ts | 131 | `446d0ed1a5467113b904aaee1d4177816e0b1769de26af992ce079843d9a5a76` | 0 |
| modules/sdk-core/src/account-lib/mpc/tss/ecdsa/rangeproof.ts | 637 | `5d40fd184e77b4cf826e830872e24565392e07de7962127ee6fd48c1ed85c4ca` | 0 |
| modules/sdk-core/src/account-lib/mpc/tss/ecdsa/types.ts | 7573 | `abbd0202db16b8bf05a4ae2c48c3a7ae276502ff69017126738fffb843ddfd7b` | 0 |
| modules/sdk-core/src/account-lib/mpc/tss/eddsa/eddsa.ts | 13204 | `2bc585fc8935a9796b919761ae4ec08290b9004b17ac86f9539b24ed40c843b9` | 0 |
| modules/sdk-core/src/account-lib/mpc/tss/eddsa/index.ts | 111 | `b07a12211b6e4d928d34c875aa336743ebaf95f8cba35a075abcc73628f858cb` | 0 |
| modules/sdk-core/src/account-lib/mpc/tss/eddsa/types.ts | 1147 | `9e673bc0c94020104ec503d907781696aa5f09813b217cd791ab182247760b7e` | 0 |
| modules/sdk-core/src/account-lib/mpc/tss/index.ts | 282 | `cf12abf5ff49c9d1b8cbce54f6d8b830389049a913cf0b30f3308f93a9dac4cd` | 0 |
| modules/sdk-core/src/account-lib/mpc/util.ts | 1739 | `d19b84bce55532d269ce2919e4321ac2ad9883f08f7cc2057d8b1e4b994f2c3f` | 0 |
| modules/sdk-core/src/account-lib/staking/index.ts | 25 | `7bb6dfa42f1353cfcd5a8dd77a509471436b3068e1a947deb309b39cc3c011ab` | 0 |
| modules/sdk-core/src/account-lib/staking/utils.ts | 3165 | `212000ef6efddc9723ac4c5a5b3f7a62e9710c09686943a237c32f645a901818` | 0 |
| modules/sdk-core/src/account-lib/util/crypto.ts | 6790 | `d619311bd82ddd745a68372d39045458c17cdcb8c2e20fee968589eac34b8fb5` | 0 |
| modules/sdk-core/src/api/bip32path.ts | 1495 | `35926cf456631166daab38a23a430fc3616b64052f68cceeb46c237c181eab2d` | 0 |
| modules/sdk-core/src/api/index.ts | 54 | `2acb6b79354aebbbfa708c281ba8f19e0d3029db9c6d679ddd493801e2b36090` | 0 |
| modules/sdk-core/src/api/types.ts | 1774 | `92100b5007d237788d9497d9cbd70b37f56533eb664370eab75fff0e7c1aca1d` | 0 |
| modules/sdk-core/src/bitgo/address-book/address-book.ts | 7382 | `124fbd430a8e8a324107505774b84f055a1684a535e144fbb9185b27467f7ec5` | 0 |
| modules/sdk-core/src/bitgo/address-book/index.ts | 57 | `f4246d43ae715a11e63bc14cbe41852dc75b54802ed50d3f4e88b4d912b3ea0e` | 0 |
| modules/sdk-core/src/bitgo/address-book/types.ts | 6451 | `b91796b852907434c9506c19e075d8d6c84c83015316cacd47e2ddaaa28d6806` | 0 |
| modules/sdk-core/src/bitgo/baseCoin/baseCoin.ts | 22961 | `29c5a6560db0b0bea3767c2a4dbe23134f3b73e1f2829ed27d97cff8085e642f` | 0 |
| modules/sdk-core/src/bitgo/baseCoin/iBaseCoin.ts | 27979 | `e61ed7c35599547af0546d7c8ef961a62a6da724fcc4a194b96836e5e6d86d7f` | 0 |
| modules/sdk-core/src/bitgo/baseCoin/index.ts | 57 | `fa7828312d84b7d311e6e4f2fbbb131bf80d41a51fb741c668cde40204471d03` | 0 |
| modules/sdk-core/src/bitgo/bip32util.ts | 154 | `96addf7021fa3ae1ac80f6f9d8983d9026ee8287e339500064e13c6a0dcd45b7` | 0 |
| modules/sdk-core/src/bitgo/bitcoin.ts | 1018 | `738f22f37cbdb67a23263f084cd74fd9839c772710c0f9d27cfb1199984eebad` | 0 |
| modules/sdk-core/src/bitgo/bitgoBase.ts | 2370 | `ed3e380ed8650c4118e800c7b05f8d172829f4ee60b66705531b6ea2824af26e` | 0 |
| modules/sdk-core/src/bitgo/coinFactory.ts | 3079 | `88f2c8c2f17eb58d28685cecb6a543c235568bcea992c734b4b497db93d9aa13` | 0 |
| modules/sdk-core/src/bitgo/config.ts | 1692 | `ccda17269f9a069b0666ce71a3e7eb88a3b87baa5c4b502ffc070dd23f793274` | 0 |
| modules/sdk-core/src/bitgo/defi/defiVault.ts | 18449 | `c9b128c48908dca82532842838bf491b53aa53985696caa02431b4af2399c831` | 0 |
| modules/sdk-core/src/bitgo/defi/iDefiVault.ts | 3178 | `eac49305699959419e54eaccf6e5c374d1d2f227f3c7d8f6d8a654c3ae44f807` | 0 |
| modules/sdk-core/src/bitgo/defi/index.ts | 99 | `09f486e8618c7e0600b00d94a3349cac864d6d5d8877703704640595215dc3ba` | 0 |
| modules/sdk-core/src/bitgo/ecdh.ts | 3201 | `817c83e398ed1f0ca1c7d3aa2e33652a26af92206ff36a88262921d6d5a3f847` | 0 |
| modules/sdk-core/src/bitgo/enterprise/enterprise.ts | 8838 | `1df4a133e5880a41a31e776f96e7ba0e1282054b620a99fade1a6cda500a964a` | 0 |
| modules/sdk-core/src/bitgo/enterprise/enterprises.ts | 3336 | `8be08737b49e3a9a337d976966905037243fda09bc5327a02fb877705431d1a5` | 0 |
| modules/sdk-core/src/bitgo/enterprise/iEnterprise.ts | 1777 | `507b5739a569fb134123b9a1af27c094a3e838a40b3047ef8b5e80c4b1baa94c` | 0 |
| modules/sdk-core/src/bitgo/enterprise/iEnterprises.ts | 479 | `a95dfd988cbdf7ca7552d1d3c78923666bccb1b0ee0fbb41ddb14e85357fa6a4` | 0 |
| modules/sdk-core/src/bitgo/enterprise/index.ts | 124 | `b3edd21907680a84bc7bbc6c72c37b77e93ca0fd4f82f4080b7b6a2254d0872c` | 0 |
| modules/sdk-core/src/bitgo/environments.ts | 25728 | `9005bbdee6d5528f204f8e8f5423e488a862be6c31091fba2f8aea1f2a57cb71` | 0 |
| modules/sdk-core/src/bitgo/errors.ts | 16558 | `d71100f60665a6cc1915f03584697fb95c74291ddb72b59f15d75191b7f5bb7e` | 0 |
| modules/sdk-core/src/bitgo/evm/evmUtils.ts | 2402 | `a17cdfef1f43a5796e9e06aaddd68ef2e22062b0190bbe30a378a1deeae0fb31` | 0 |
| modules/sdk-core/src/bitgo/index.ts | 1007 | `37ed83a4463e2eba3e8d72832443b7b0b6533e22352e6411753b036d9b0f3492` | 0 |
| modules/sdk-core/src/bitgo/inscriptionBuilder/iInscriptionBuilder.ts | 2116 | `4e5318a54e68c5eeef913bbc72f5dd69452126bc4db83e52045015367939a6c2` | 0 |
| modules/sdk-core/src/bitgo/inscriptionBuilder/index.ts | 39 | `2362353e2d9faf8016a5b46a3da76823cf48156b3018dd371e4f80f1e6239616` | 0 |
| modules/sdk-core/src/bitgo/internal/index.ts | 55 | `d4da9754445ea9eefe81c37e29c40fc5541fc5716c01676896575f1ad7dfeaf1` | 0 |
| modules/sdk-core/src/bitgo/internal/internal.ts | 1125 | `a3411f08ae3502388a551af3f54c27c316cc02b53884144e61581e5687546b48` | 0 |
| modules/sdk-core/src/bitgo/internal/keycard.ts | 13067 | `7adfed79dada8c588ac49a280ddd26d918c5caf2b54e64a65eb9259b81c33a69` | 0 |
| modules/sdk-core/src/bitgo/keychain/decryptKeychain.ts | 1139 | `901cb0d413b7c9ed869e47e278e6e992458b2b904e5f7067ed70f1e844ec7cbc` | 0 |
| modules/sdk-core/src/bitgo/keychain/iKeychains.ts | 12634 | `4139bff667e57bd1d17d25bac93a02eca94fda1937956d0b583335a9717e4bdb` | 0 |
| modules/sdk-core/src/bitgo/keychain/index.ts | 126 | `cc3a975cf343854328fb7549a99ff97876cbd5dbdc836d373db0be4aca49762e` | 0 |
| modules/sdk-core/src/bitgo/keychain/keychains.ts | 34301 | `f71f4d7e57a5a2487de3c789c293c16938585ea38fbb21f5618ddd94816f4ce4` | 0 |
| modules/sdk-core/src/bitgo/keychain/ovcJsonCodec.ts | 1803 | `8e8fa46b85b847a411622f0719416076c92255c5de9ae8c0cc9509e625b66356` | 0 |
| modules/sdk-core/src/bitgo/legacyBitcoin.ts | 2361 | `e081d3330add02aa246b2a30c6c6f27f68718f2ecc199d05457e7cf9c62ee2f6` | 0 |
| modules/sdk-core/src/bitgo/lightning/lightningWalletUtil.ts | 1173 | `8add3010e35ccc0c2197be9bf48bd702e26795f9926a1ebbd0bd298c188ffa8f` | 0 |
| modules/sdk-core/src/bitgo/market/iMarkets.ts | 510 | `8339e981a787f62feff9a471c82f8b696cc80b26580eca0c81a18b4a488c02a1` | 0 |
| modules/sdk-core/src/bitgo/market/index.ts | 55 | `59a22f4bfc55490c51d999c805802f25f015ec21d83c11aa5db20a48a7d6fd7c` | 0 |
| modules/sdk-core/src/bitgo/market/markets.ts | 1907 | `d77d86686983a7413ec0d242dd08e1001bf8ea4525a9f98145e46e85fcd1f962` | 0 |
| modules/sdk-core/src/bitgo/pendingApproval/iPendingApproval.ts | 2388 | `2192b952d74833e7f9b3838d508853547280024a2ebe42b59c8a64eb76f67b8d` | 0 |
| modules/sdk-core/src/bitgo/pendingApproval/iPendingApprovals.ts | 496 | `683335d31f39b462175ed7d9a089700360614e857d01c1ae358ef50447ace90d` | 0 |
| modules/sdk-core/src/bitgo/pendingApproval/index.ts | 144 | `af43e2fbefcb987495af3885475bc20fec590234df2ca53afd1891d38f10527c` | 0 |
| modules/sdk-core/src/bitgo/pendingApproval/pendingApproval.ts | 19278 | `3aa72e8fb06c0537296bcdafdd871834450acc7df15e8c9647fa71365dc37df4` | 0 |
| modules/sdk-core/src/bitgo/pendingApproval/pendingApprovals.ts | 2405 | `82bbb4ab4eca6571e203fa7bc111d52fe781f4531127b264e7312d30775a8c97` | 0 |
| modules/sdk-core/src/bitgo/proofs/WalletProofs.ts | 1440 | `19e634ff8287b2de9be2ee73311f9142d06c3282e6c3086cda6ee96ddbd5eed0` | 0 |
| modules/sdk-core/src/bitgo/proofs/index.ts | 47 | `7f64b2ef50d68c6484e5c900839065c85ebcaf6ce7e3ea9c49767bdc7925b372` | 0 |
| modules/sdk-core/src/bitgo/proofs/types.ts | 1534 | `386335d6a47d7acc672d632cbb63c360212a3b9537e456f2fd42b572eb4ace2d` | 0 |
| modules/sdk-core/src/bitgo/recovery/index.ts | 28 | `8bf9eb184fe55d122cbda02300633f9ccf8f740c8d519959052bdfc958355fdb` | 0 |
| modules/sdk-core/src/bitgo/recovery/initiate.ts | 4704 | `adb1956fcf999c2dbd18a7334ddc23162c8e0e1a20d3b0ff12331b49b926d1a2` | 0 |
| modules/sdk-core/src/bitgo/safe/derivableEd25519Pub.ts | 5962 | `a6377e50c494f961754db31d1e52e5e1b2921f845ab458fafc27be03d52d794a` | 0 |
| modules/sdk-core/src/bitgo/safe/iSafe.ts | 4561 | `9afc11bb89c6f44092dcd1ceede7aca2eb9c65840af091d3b408425a49b83d44` | 0 |
| modules/sdk-core/src/bitgo/safe/iSafes.ts | 3211 | `8964b909438fc3fca4df1008d4c8a24358bc3fd70eced69fd94c4e7ab6177fb8` | 0 |
| modules/sdk-core/src/bitgo/safe/index.ts | 205 | `602a24dad185602a86c8c4edb0b3f235ab3d1aadc9353e973edcf64cf0255988` | 0 |
| modules/sdk-core/src/bitgo/safe/recovery.ts | 10250 | `0f844eba89b7071e4633cb0ab7b591da870a51bea77f3708b2bdd42b011e836f` | 0 |
| modules/sdk-core/src/bitgo/safe/rootCoin.ts | 1788 | `fc3e2f52403c8db03089fd97557bef112d58118fc268ff3f854e79ddf4c36a8c` | 0 |
| modules/sdk-core/src/bitgo/safe/safe.ts | 16328 | `b3817db1f61cca040a775781ce942bef92dbdaee3dc97fa7b8d7e2e4d2226886` | 0 |
| modules/sdk-core/src/bitgo/safe/safes.ts | 12285 | `d1ab02bf5ae75215d5e3b6c5ee879d8c9575e868aab66bcb3cffab2d7b4d43a0` | 0 |
| modules/sdk-core/src/bitgo/staking/goStakingInterfaces.ts | 3437 | `8924ceccb762d4aa32fac978219c9e646e110d652765dee94126ae41c12e7d54` | 0 |
| modules/sdk-core/src/bitgo/staking/goStakingWallet.ts | 5352 | `edeae7a4ee3702bca2bfed33b4177ea50db6522c245c96f1a43e16320f7a4a23` | 0 |
| modules/sdk-core/src/bitgo/staking/iGoStakingWallet.ts | 967 | `2225918a88ada40950ae6110e12fe0e734ac76ad0838c9f46bc1467c3ae29ba0` | 0 |
| modules/sdk-core/src/bitgo/staking/iStakingWallet.ts | 8800 | `7560669d366c5c00a147cce896a8798390e7a1f76565e152e81f3f5545e606e8` | 0 |
| modules/sdk-core/src/bitgo/staking/index.ts | 177 | `b6e7ae0f6ef90ccf4d41a35b26c35a98d368237167abdac6576c138b5542f61e` | 0 |
| modules/sdk-core/src/bitgo/staking/stakingWallet.ts | 18432 | `7999b82e532dda8499270793b270ab12ea3c725b0812143bc2122c70999e693f` | 0 |
| modules/sdk-core/src/bitgo/trading/iTradingAccount.ts | 881 | `b6ef7374061bbcdf4ec74c226d62c38bd685545153e1af17263b4f43545e4ae0` | 0 |
| modules/sdk-core/src/bitgo/trading/index.ts | 96 | `c65d776d945dc1ca6561626381e2aaa82e69c6039213cd1ec922d7f453c37e0b` | 0 |
| modules/sdk-core/src/bitgo/trading/network/decrypt-aes-gcm.ts | 971 | `060407b619c7815776529d55632f95ef3a33bc6e1609a053f8337807aa41fdb8` | 0 |
| modules/sdk-core/src/bitgo/trading/network/decrypt-rsa.ts | 599 | `b121c99f8d152e5708dde23d743e55b0d5453797bf4fd54632a8aae1fe179404` | 0 |
| modules/sdk-core/src/bitgo/trading/network/decrypt.ts | 964 | `7fc07fd1c8e8047cf8031c412b3b07a017f078cf8f34600fc6d6891bae6a67ed` | 0 |
| modules/sdk-core/src/bitgo/trading/network/encrypt-aes-gcm.ts | 794 | `4ed2935bca9dd7ccb44cba68818f3a4c65978758976df5f8f0402db52a388af2` | 0 |
| modules/sdk-core/src/bitgo/trading/network/encrypt-rsa-browser.ts | 2202 | `77177724e5cbd0642d89f37da00c7ffa240bbdc893ace55b90de0269db6ab56e` | 0 |
| modules/sdk-core/src/bitgo/trading/network/encrypt-rsa.ts | 564 | `8f11ea1f91d45d8f2cdc5d0396908103adc3d7516975b81d4689810faf8ecc1a` | 0 |
| modules/sdk-core/src/bitgo/trading/network/encrypt.ts | 2391 | `b0fe3509c49b28cf616ce924e9aa067a772f8f49f8c55f3595801b56b6926ee2` | 0 |
| modules/sdk-core/src/bitgo/trading/network/index.ts | 106 | `2543a7554fa447db36e54ea66aa375f04cf6110da3c7a363d43cb11f28c6b365` | 0 |
| modules/sdk-core/src/bitgo/trading/network/network.ts | 7538 | `9d40389854964cec5cc585bc935ff0c99b464bce7b803301c3dbe631ea773974` | 0 |
| modules/sdk-core/src/bitgo/trading/network/types.ts | 9109 | `159287a1956e5f7fc04217c3504e01b3d906bd3c0a11745a75f5cc47c5e65b0b` | 0 |
| modules/sdk-core/src/bitgo/trading/network/utils.ts | 1407 | `e53db00695b8c31c8c9a86c61d8431e79ec2f9c7dbe2b2cb3353be20bc6936a2` | 0 |
| modules/sdk-core/src/bitgo/trading/tradingAccount.ts | 4400 | `57091835510abbd38679bfd93d7d778dc5ffe056277654a9caaf43e9c7d0756c` | 0 |
| modules/sdk-core/src/bitgo/tss/bitgoPubKeys.ts | 21832 | `43b47c9bf7d6382ae9f554d3428190951249bd29281840173008ed0fa418fee6` | 0 |
| modules/sdk-core/src/bitgo/tss/common.ts | 12204 | `4483ab6f6957f1aa609f64b14527e8282cc1f0a31b0b475699a3c9587c1539a3` | 0 |
| modules/sdk-core/src/bitgo/tss/ecdsa/ecdsa.ts | 30723 | `277aa9d7cbcc3ed596eb14c3a548089d5e36a6f09e2fc5dd64915687fad3ad6f` | 0 |
| modules/sdk-core/src/bitgo/tss/ecdsa/ecdsaMPCv2.ts | 8031 | `41179ffae02587f5add47e01203f15820fe7271dd578b57d60911fedc685ce48` | 0 |
| modules/sdk-core/src/bitgo/tss/ecdsa/index.ts | 160 | `7df43aa2c865d02b407a3fe4dfbd8a14b597f1c25f3ae08cf54665f3eb30b1cb` | 0 |
| modules/sdk-core/src/bitgo/tss/ecdsa/types.ts | 2233 | `21bfd54f395a989da0b06787c244ac33df9551ece6275568838201460c6d4da8` | 0 |
| modules/sdk-core/src/bitgo/tss/eddsa/eddsa.ts | 15727 | `4fa8944c5d7820be021bf8f3fcabbe97b17256e097590f37f6f15eb5c00dbc73` | 0 |
| modules/sdk-core/src/bitgo/tss/eddsa/eddsaMPCv2.ts | 5097 | `44a5e37bcc7763fc165531e67f567976342c2a16be343d7e6bc6d12ccab422f1` | 0 |
| modules/sdk-core/src/bitgo/tss/eddsa/index.ts | 490 | `f15f3c57d9633b1cc96f60f41f03bfff8bfc7ace73f1a2fe1eb984c0f9412657` | 0 |
| modules/sdk-core/src/bitgo/tss/eddsa/types.ts | 1164 | `1842f092d2761e1202a4ff112cabf20d0c0d833d55227f497cd9c4357074ee55` | 0 |
| modules/sdk-core/src/bitgo/tss/index.ts | 754 | `a48b3920f373c5f3691fdf591e6477934a34eb8b862d37bea3c6a60a4c7eb4e4` | 0 |
| modules/sdk-core/src/bitgo/tss/redpallas/redpallasMPCv2.ts | 14488 | `bd04074eb5a00cf44330faa1c0ff8ca04d00eb518273328e018213a7f73c4977` | 0 |
| modules/sdk-core/src/bitgo/tss/types.ts | 855 | `2d2b44ae4fffab7937e5fce77aa3b97b7e601a6c5371d9e3e7e5687977dfa3dd` | 0 |
| modules/sdk-core/src/bitgo/types.ts | 198 | `651a757b4950d14f779350e604641b5b25567f22bbc372408de10591b1fc6dd1` | 0 |
| modules/sdk-core/src/bitgo/utils/abstractUtxoCoinUtil.ts | 3177 | `9c387f630a4950fde2c000fcde592512908bd7e95419b031486bf86139dcfc7e` | 0 |
| modules/sdk-core/src/bitgo/utils/codecProps.ts | 529 | `d7458269556ed44bd534f00781e591cbd803b8e4651d611ec421f15ed8e7488b` | 0 |
| modules/sdk-core/src/bitgo/utils/codecs.ts | 1502 | `3f3877bd219d5350af1a8c3537edf774441856789d6b9b5b81522ebd92e94794` | 0 |
| modules/sdk-core/src/bitgo/utils/decode.ts | 1835 | `3349a9c1033483cfab1b99e20bed946d21285d5a0816fcf40e9c2d457f660530` | 0 |
| modules/sdk-core/src/bitgo/utils/index.ts | 443 | `72ca3ef5bb32ad15e06176183ec701441ed54be649c62859a5ac865fd1ca8d2d` | 0 |
| modules/sdk-core/src/bitgo/utils/messageTypes.ts | 1421 | `46c69ef47ac6fbb28a8c99ffe0f7b72b86856924c82301be59565edff2cb1a72` | 0 |
| modules/sdk-core/src/bitgo/utils/mpcUtils.ts | 16547 | `26238d1c0106a74428a32c2b6853e9b4354b1e6ae13856b7cdfb117578c19254` | 0 |
| modules/sdk-core/src/bitgo/utils/notEmpty.ts | 139 | `417a0a52e2abde7a8e9ed80c233cbe4eb2b3d386c69e07db9a474042ffcc22a1` | 0 |
| modules/sdk-core/src/bitgo/utils/opengpgUtils.ts | 15701 | `e7caf153a36965e6dbe00b2b3479cd7a145b9d33ec7df2bb61de8d1d4d75edc2` | 0 |
| modules/sdk-core/src/bitgo/utils/postWithCodec.ts | 1303 | `dc64d9de774f56db5634dbdfbe4044e5a99f31a900ee203dd169ef642fcb7aaf` | 0 |
| modules/sdk-core/src/bitgo/utils/promise-utils.ts | 374 | `c951312973c57f624791e838042cf2712d6f695c38d879c1d75a3070cc0f7530` | 0 |
| modules/sdk-core/src/bitgo/utils/siws.ts | 5053 | `8398d9910f6a4c3a7e9659d25e902a30418156d4d483ccfad275c8d5050f02a0` | 0 |
| modules/sdk-core/src/bitgo/utils/transactionUtils.ts | 883 | `643a3ca25fcfe330d55a7560fb873b571436ebb1ec79a957a0de8f5aee9a3f49` | 0 |
| modules/sdk-core/src/bitgo/utils/triple.ts | 123 | `eafc8908dca504220220de30b0664776803d2a7732cffbde3a2553c8e7e747f4` | 0 |
| modules/sdk-core/src/bitgo/utils/tss/addressVerification.ts | 5627 | `84e20697851f775c288e660881f6ec37ab4264c2007f8689ebf578ff9aaba277` | 0 |
| modules/sdk-core/src/bitgo/utils/tss/baseTSSUtils.ts | 30712 | `c468bb1d3aadc97c5530a4860d88a4bd436ee8e6feed938e260d6d095261cf17` | 0 |
| modules/sdk-core/src/bitgo/utils/tss/baseTypes.ts | 29966 | `5432317a9a26809f727ad8aa9124a1c416b975204b9605719c22b2bd941974fd` | 0 |
| modules/sdk-core/src/bitgo/utils/tss/ecdsa/SMC/utils.ts | 8509 | `cc3dcb12401501d966acdb28169e1e37c4cff0ee5a561711f35e6432e163b8fc` | 0 |
| modules/sdk-core/src/bitgo/utils/tss/ecdsa/base.ts | 2046 | `c45c0d5c88b98b193ba362f7f406b3e41bb58989fd61e6f4b45604fb35074c6d` | 0 |
| modules/sdk-core/src/bitgo/utils/tss/ecdsa/ecdsa.ts | 48828 | `9f97a990c329ce39426a3dbcea0fb9f5df2ef57fc77ed37e5fe44c211cb83686` | 0 |
| modules/sdk-core/src/bitgo/utils/tss/ecdsa/ecdsaMPCv2.ts | 70208 | `d9e80c98d4c22d6316f95f86e343c2273293a26fc5c8e553f90aa255c581d910` | 0 |
| modules/sdk-core/src/bitgo/utils/tss/ecdsa/ecdsaMPCv2KeyGenSender.ts | 2027 | `982fe3af61138ac34b330ba60d186c6d8b402c1a67cfab38a3aadd9864b816c4` | 0 |
| modules/sdk-core/src/bitgo/utils/tss/ecdsa/ecdsaVrfMPCv2.ts | 33983 | `80e6a71c0a822f360577fc5a4d068ea092e09e9e248854fe0d8b65261b9a94f1` | 0 |
| modules/sdk-core/src/bitgo/utils/tss/ecdsa/index.ts | 214 | `67980833f7f19a9ce647dec1caf5891bb658241a6ac7500ee84436a5d3f42335` | 0 |
| modules/sdk-core/src/bitgo/utils/tss/ecdsa/types.ts | 1237 | `608ea833bbabef4d4afda2b87f49587e30ef1e4868988c080cfe7fee5b669db3` | 0 |
| modules/sdk-core/src/bitgo/utils/tss/ecdsa/typesMPCv2.ts | 1236 | `c18066e3aa36916475077b8951803dc95da8e2bb534f7a3351aea29e1886cfba` | 0 |
| modules/sdk-core/src/bitgo/utils/tss/eddsa/SMC/utils.ts | 6272 | `e3a2603f02e7e3025c5a390fb58498b3497fb85a0ad428660b6c24ec96ae64f3` | 0 |
| modules/sdk-core/src/bitgo/utils/tss/eddsa/base.ts | 1026 | `2f50147cc6ecce1360e38d37f0512bdf98e28b6b4abf38862e0cf50af52535a8` | 0 |
| modules/sdk-core/src/bitgo/utils/tss/eddsa/eddsa.ts | 32651 | `4ce44fd08fd895f80e2f5d1c339782935e9c293a875d9c8036269e6a4f0e4f8b` | 0 |
| modules/sdk-core/src/bitgo/utils/tss/eddsa/eddsaMPCv2.ts | 64088 | `dd74221115ad6491edb942d58d7a2a5bdcef09b75d1b242ccf879ce3ee77de5a` | 0 |
| modules/sdk-core/src/bitgo/utils/tss/eddsa/eddsaMPCv2KeyGenSender.ts | 1951 | `8b53400494421d62dcb8192cea4f431df3a324f335c3e2affab31549a0e801c2` | 0 |
| modules/sdk-core/src/bitgo/utils/tss/eddsa/eddsaVrfMPCv2.ts | 18822 | `67b3a9fc41936d8e611bb1c5f9d80b5cd0c90ba7efdcafa4b087f75d20c53bd6` | 0 |
| modules/sdk-core/src/bitgo/utils/tss/eddsa/index.ts | 621 | `6d3274234af6441563bbd2b6e681c9e61a98043925807e110790e2fb10866f54` | 0 |
| modules/sdk-core/src/bitgo/utils/tss/eddsa/types.ts | 1291 | `c216252106b103bc04b4eb6490ec0f7fc85327330496bc8d2ec15aedbb3ecd10` | 0 |
| modules/sdk-core/src/bitgo/utils/tss/eddsa/typesEddsaMPCv2.ts | 1059 | `5faf163d3018cf9260834fdc556d98523aea3e9de34697821d00396d2b8cc274` | 0 |
| modules/sdk-core/src/bitgo/utils/tss/index.ts | 828 | `8d517619ef1970a521fa2be511e36fe49a51424934cf9b478088d54b60bfdaa2` | 0 |
| modules/sdk-core/src/bitgo/utils/tss/keyShareEnvelope.ts | 4820 | `e5d82a00691ff419e7c8619eeb9ca6f5f6c42ecf51e499fa30d04a0105e58a11` | 0 |
| modules/sdk-core/src/bitgo/utils/tss/keyVerification.ts | 7318 | `b2dcc9564d71ee54d04860fb18536b6a616b604503c1dcfb626fbcd568926c34` | 0 |
| modules/sdk-core/src/bitgo/utils/tss/preHashedSignable.ts | 1380 | `e7505190899d7f6d3c2abcceb92db7d5d73289011d6e88e4b950044a518f92c8` | 0 |
| modules/sdk-core/src/bitgo/utils/tss/recipientUtils.ts | 8680 | `cf2eca3543991e8ba7ecf944f439056ff4afa0db177a9db169cbc9d5f058d4b8` | 0 |
| modules/sdk-core/src/bitgo/utils/tss/redpallas/SMC/utils.ts | 6886 | `c229d3cb8214f9f6220ef2e1db352d757703de0c5406fe05b555016c6e9de871` | 0 |
| modules/sdk-core/src/bitgo/utils/tss/redpallas/index.ts | 109 | `5dda862dd4e7daec9cf4f539af50b625b63eb2afd4bc3e0aa5ce97c2bfb7e850` | 0 |
| modules/sdk-core/src/bitgo/utils/tss/redpallas/redpallasMPCv2.ts | 3083 | `13795b43eeb7a5a9516a5052f51faadd3e810ff061be5e56ef984a4423fd55df` | 0 |
| modules/sdk-core/src/bitgo/utils/tss/redpallas/redpallasMPCv2KeyGenSender.ts | 1434 | `b283f6323c6833b1af527f24c15fb05b1fa426d2c8c9e190085cda5733568e77` | 0 |
| modules/sdk-core/src/bitgo/utils/tss/serializedTxHexVerify.ts | 529 | `ee9f95c480d9eb02cbe3670fb4de60d8eda3bd6cd9b658ff9aa88a0ff9d81132` | 0 |
| modules/sdk-core/src/bitgo/utils/tss/signableConsistency.ts | 807 | `bd49415b9e8342f7a0f1627fafca64b9c5299784c1e5877b4f00c3efbc471e7c` | 0 |
| modules/sdk-core/src/bitgo/utils/txRequest.ts | 1602 | `43152cfc9fdc4307ebdbfd3a10dc2c92d18d8f795ac6e77dbd49d274d5ea02de` | 0 |
| modules/sdk-core/src/bitgo/utils/util.ts | 5234 | `ad33cca15d17c2905548311ffd094aa2a310d15b1914454241f5a184334f1a9b` | 0 |
| modules/sdk-core/src/bitgo/utils/wallet.ts | 356 | `8390bbef247b2f592d8e0033229f3a386ae6418c43e10ee236958537cc94272d` | 0 |
| modules/sdk-core/src/bitgo/v1Wallets.ts | 6651 | `a280393b8275025484f1b8211e52395048675ffe613438bee0c8f7cde6b79170` | 0 |
| modules/sdk-core/src/bitgo/wallet/BuildParams.ts | 6018 | `322eb0c814cfaef665fb51baf0c3c4494c950f05cc0cd3258be6230012491cb6` | 0 |
| modules/sdk-core/src/bitgo/wallet/iWallet.ts | 42977 | `d66cfa8b23933fbfdc036a49a5ec6cd88491480ceb8c9778ea5864775328bcf3` | 0 |
| modules/sdk-core/src/bitgo/wallet/iWallets.ts | 16166 | `3333a22818589f4be341c237ee607ca87b8d7085f892595979a292b9e5385c13` | 0 |
| modules/sdk-core/src/bitgo/wallet/index.ts | 140 | `d3fc9da92d0ae3f03f13b1ba9b4f587eab7d98075d58d815ab9b82b95e892b0d` | 0 |
| modules/sdk-core/src/bitgo/wallet/safeKeychain.ts | 8933 | `2aba3d9f2debca43af5ca9cc6ceb4717e6300dd330f0f35b56904f179cf953f9` | 0 |
| modules/sdk-core/src/bitgo/wallet/wallet.ts | 219409 | `2cee1dfbd5165bde1c0df80f855b60d914dea73a5211a4e968eeace71cb4f94b` | 0 |
| modules/sdk-core/src/bitgo/wallet/wallets.ts | 82521 | `20b0b3c91a3de429ead0b94def7d74cfdf2eef9101beb4e44325bb4200732c1a` | 0 |
| modules/sdk-core/src/bitgo/walletUtil/iMessageProvider.ts | 424 | `d0b2ae6fd43c5efb88c1ba3accc2485b2ea9b6620e2acea9e3ba5e65364ea824` | 0 |
| modules/sdk-core/src/bitgo/walletUtil/index.ts | 93 | `37cbee3ee2d52fd48f6414175dad7fe6dffcb1babe5c3bad0cef4b5cced91b10` | 0 |
| modules/sdk-core/src/bitgo/walletUtil/midnightMessageProvider.ts | 2775 | `f33404ffb879151fe5496d9f0e4aeafe8ae76b500c2d1e03314aec2c84f4bc71` | 0 |
| modules/sdk-core/src/bitgo/walletUtil/signAccountBasedMidnightClaimMessages.ts | 3416 | `94969e893285210b2ff0ee5c8a027ecc40f86b68e4bb01df22819e6ea024941a` | 0 |
| modules/sdk-core/src/bitgo/walletUtil/utxoMessageProof.ts | 2058 | `1f7e5a922237cb14c1455e039bb4504977b3b052d87bd384394b39fb8229f91b` | 0 |
| modules/sdk-core/src/bitgo/webauthn/base64url.ts | 990 | `75cd056f0f94e22af514678bb289514d29ba83cd885f39735f33c807cabf7b30` | 0 |
| modules/sdk-core/src/bitgo/webauthn/deriveEnterpriseSalt.ts | 1112 | `52d6df5ce374d5451de868ade0dbd6f4226f435385c805901fb0fa65314e61ca` | 0 |
| modules/sdk-core/src/bitgo/webauthn/derivePassword.ts | 456 | `9c79403c2584664de5ae2714601e9ad3b876e9c45b2ee44a52bbf385c60f51e7` | 0 |
| modules/sdk-core/src/bitgo/webauthn/index.ts | 128 | `44d3e23988cc554090c865e043a078bfebd546cfcb48e4a92275d0164857e85b` | 0 |
| modules/sdk-core/src/bitgo/webauthn/types.ts | 661 | `741ae75ae88b07145539a8f6e0d0147cbf80ed75b54d703e0747bf1f7dbc6651` | 0 |
| modules/sdk-core/src/bitgo/webhook/iWebhooks.ts | 653 | `d4ec0046d622b5849e2980cd2c58247d53c07badbe350a0b2384e5f190d0f229` | 0 |
| modules/sdk-core/src/bitgo/webhook/index.ts | 57 | `b38b31cd0d2a33394106638287abcfa9a92a3211126c22cd1c072479dc397985` | 0 |
| modules/sdk-core/src/bitgo/webhook/webhooks.ts | 2583 | `886b0e6956266b1d68074f5045143552cee82bc6f57db0e8ffcb51aa84e8948d` | 0 |
| modules/sdk-core/src/bitgojsError.ts | 148 | `c52a0da37f3e3da6039848cc58ccd652a3b7624c6caf8f0629ec1726e4a4cf9b` | 0 |
| modules/sdk-core/src/coins/fiat.ts | 3725 | `89206e7b9d3f6e78817b3b2350ab6a951e17eca334f6a3b0a51839f856c80db6` | 0 |
| modules/sdk-core/src/coins/index.ts | 124 | `73eeead977e3a5c07b064d3de45bd705922ce78104c8f981743f2e8bd5395f8e` | 0 |
| modules/sdk-core/src/coins/ofc.ts | 4047 | `c4c0e8ae90a93ad6593afe69a213ce9c4b30edaedbe46794f3e37ec4b556a75d` | 0 |
| modules/sdk-core/src/coins/ofcToken.ts | 4863 | `e3d0cb5ae40c32eea80f5372322fa25d1c4b4bb70a4deea13ecf8b728da718dc` | 0 |
| modules/sdk-core/src/coins/susd.ts | 1788 | `8118fcc5829221021d2aeace91ec52d658f4ffef5bccdf0c81d774a1dd3417ea` | 0 |
| modules/sdk-core/src/coins/tsusd.ts | 316 | `1624831c405e833248137ae723cd36fdf1a709026b4949360cb8309c1bc5c424` | 0 |
| modules/sdk-core/src/common.ts | 2204 | `02f021d19076b9bdc57c2925993b8f1ab5cc21603d37f12d630ba24ba5931980` | 0 |
| modules/sdk-core/src/index.ts | 1932 | `ceebb0b24dbed570f6e3e0604824ddc6a254fd37688f4b3cf331ea284d0f0077` | 0 |
| modules/sdk-core/src/lightning.ts | 625 | `02ef9839f3f16c282e4f3e4af8b1d5a366e9037bcdd249e37fb805f277f4090d` | 0 |
| modules/sdk-core/src/units.ts | 2181 | `414b27df289a9e7614b23d2c83a4200d85f85ac6fb07338796031ca10aac2596` | 0 |
| modules/sdk-lib-mpc/package.json | 2650 | `1c0994b03a6001629185656b76921028ab958f6a013c160aa1333d32b9e78f16` | 0 |
| modules/sdk-lib-mpc/src/curves/constant.ts | 118 | `2ed0c884d409eb0da69b6d6240044647ace41f2b8083e428756bed2e936158e8` | 0 |
| modules/sdk-lib-mpc/src/curves/ed25519.ts | 3223 | `7b9024da9dc5d7881c775f62cc352232d1a9c6eed8420d77e633be9db1a94ea9` | 0 |
| modules/sdk-lib-mpc/src/curves/ed25519Bip32HdTree.ts | 3799 | `9ade9764263cc0b1bf04fbac82daea86f40b118716b8d94714c64cfd5142d4dc` | 0 |
| modules/sdk-lib-mpc/src/curves/index.ts | 211 | `f08909ab42e7d1b52466ede578622402845b7d41f45619546915dc6429a0d12b` | 0 |
| modules/sdk-lib-mpc/src/curves/secp256k1.ts | 2059 | `2e8f795dfdc94c8589b8f58dda54a52923bae0a39a0e9f15eb0253e9f3d3bbc7` | 0 |
| modules/sdk-lib-mpc/src/curves/secp256k1Bip32HdTree.ts | 2422 | `974e47a6fb6f415b90dcc1aca01125e31101df6c911d5e90b00ea547fccafd23` | 0 |
| modules/sdk-lib-mpc/src/curves/types.ts | 1953 | `308e44dddce383c689e3fc72ffd058eb7122e4a136b434f63ef9716b6c69aa56` | 0 |
| modules/sdk-lib-mpc/src/curves/util.ts | 1447 | `cc96d8a63535fc99e3766d4cdc875211ee615912fefbc4774505fbfa85550149` | 0 |
| modules/sdk-lib-mpc/src/hashCommitment.ts | 1475 | `d59a3bc33ad801a9b7ecafba6c62f09191d79a060403e50c5d4af9934446a04b` | 0 |
| modules/sdk-lib-mpc/src/index.ts | 249 | `28640cdd64a277b0822d2b0c6a4fcd6f8301fe34ac0735af6a17de235741913c` | 0 |
| modules/sdk-lib-mpc/src/openssl/index.ts | 27 | `36b406442e4dacaa64c3e4ae32859f5b4f8e853ef81d607dbe67c9c9c302ce5a` | 0 |
| modules/sdk-lib-mpc/src/openssl/openssl.ts | 1219 | `9d426081a8762c0bfcc62d5e4dc10df480f2d2a54070991ca8478d935e9169ed` | 0 |
| modules/sdk-lib-mpc/src/safePrime.ts | 613 | `1173367ae142d18e53fa7013e00393d769a759c62f315a2bd5a859432b6aa6fc` | 0 |
| modules/sdk-lib-mpc/src/schnorrProof.ts | 2507 | `a2b0dfa9874fbc8ca182fe7c2060b86764f0483843e614a6380a6c19580ed9e9` | 0 |
| modules/sdk-lib-mpc/src/shamir/index.ts | 51 | `263c93c7e6746d71967f7a5a433ebac963c24368d2381631faef6ad6d82674c5` | 0 |
| modules/sdk-lib-mpc/src/shamir/shamir.ts | 4643 | `de438bb75333fe68a63ff1686dfd40366f2e0190614e06dd87abd73be556ddc2` | 0 |
| modules/sdk-lib-mpc/src/shamir/types.ts | 80 | `52260b8eae9826f161fbfccec9b5fcd41c80344737a0b5f8c0838f90de6e82ac` | 0 |
| modules/sdk-lib-mpc/src/tss/dkls-vrf/dkg.ts | 11419 | `f36cea29eb1581d45a117d673161df55100e33bfe767bd9c125f9d5b91b31338` | 0 |
| modules/sdk-lib-mpc/src/tss/dkls-vrf/index.ts | 115 | `40f2c968e9768de6036f2deb7328cfe874bd6624007d17cbb77f465d84e23192` | 0 |
| modules/sdk-lib-mpc/src/tss/dkls-vrf/types.ts | 951 | `41dfefaa59378e293c833eb857a466765872edeb2971b1ed31203d19fdce7853` | 0 |
| modules/sdk-lib-mpc/src/tss/dkls-vrf/util.ts | 9639 | `84267a8b39f33252189ea8631c47ae1cd8caaf5beee68c7c7cc910107c14db29` | 0 |
| modules/sdk-lib-mpc/src/tss/ecdsa-dkls/commsLayer.ts | 9450 | `f3120211ab7f76a1724d1ede712b6b8437116a3cf352c8ed73a131b66e67e910` | 0 |
| modules/sdk-lib-mpc/src/tss/ecdsa-dkls/derive.ts | 14567 | `e38b4db24aa5e768c83b55b8079b0595dc943a466d3c4936e8d6eb324d62700f` | 0 |
| modules/sdk-lib-mpc/src/tss/ecdsa-dkls/dkg.ts | 11631 | `2a7a8ee891944ab7412b7acc5d173668dd1cbd87b207a5772f6b8192719b5eb1` | 0 |
| modules/sdk-lib-mpc/src/tss/ecdsa-dkls/dsg.ts | 9105 | `58da2d5bf5408ba380ce563067d6734bb72ebb28cc3323e28f700c51d97390c2` | 0 |
| modules/sdk-lib-mpc/src/tss/ecdsa-dkls/index.ts | 223 | `98b18c4cf62904c596c914e9fa018cef74684a3f78206572f991583b996dd247` | 0 |
| modules/sdk-lib-mpc/src/tss/ecdsa-dkls/types.ts | 8625 | `3a4cd2dccf083f0d3bd2a730010d912d3a9041d51807a8c540b2b04fb9fe8e9a` | 0 |
| modules/sdk-lib-mpc/src/tss/ecdsa-dkls/util.ts | 10718 | `8f8f4d31813aaaa2b13ab34c183c26dc835dd47eb96289d241c0b423210add6e` | 0 |
| modules/sdk-lib-mpc/src/tss/ecdsa/index.ts | 230 | `e8299f41f710f5264e86c4c9c9cecc40e6a15adf56227738313f1cc9e3121b0e` | 0 |
| modules/sdk-lib-mpc/src/tss/ecdsa/paillierproof.ts | 2997 | `eaced94643ae69cb88d3d7c43b312d9d101ed3fdadb7fa8106c0332df0639c59` | 0 |
| modules/sdk-lib-mpc/src/tss/ecdsa/primes.ts | 213282 | `d5b762b692d14b48d000077e07ff3dcb05d09a472cfaddfb32d80f87adcc212b` | 0 |
| modules/sdk-lib-mpc/src/tss/ecdsa/rangeproof.ts | 16931 | `74bdd421eee91cf93385b3cf15bb56a1446a9565f8bd59f01c34ade578f6f455` | 0 |
| modules/sdk-lib-mpc/src/tss/ecdsa/types.ts | 6772 | `29c2c6ea40eb8912276fe022aa7c917b4fab66138cd17ea8872263465f9bfaad` | 0 |
| modules/sdk-lib-mpc/src/tss/ecdsa/zkVProof.ts | 3284 | `306429197e0f2fb4010bdea45ef675f2713ea063d8ad5ddd07e2f114364b38d1` | 0 |
| modules/sdk-lib-mpc/src/tss/eddsa-mps-vrf/dkg.ts | 8730 | `6001c683b0db6c4f7176100331f0914192014136c219d4e96166b05492d4905c` | 0 |
| modules/sdk-lib-mpc/src/tss/eddsa-mps-vrf/index.ts | 112 | `099d5d99d96c537a948167668fa125cb8e7164a6bd1e0cc90f5b0ce55e691d38` | 0 |
| modules/sdk-lib-mpc/src/tss/eddsa-mps-vrf/types.ts | 2676 | `6a9350f7bb5cad691e77c47c5c2ff21b0799dafd87a0a5087005842d4999d083` | 0 |
| modules/sdk-lib-mpc/src/tss/eddsa-mps-vrf/util.ts | 4215 | `9340006dee36f12d4d52d33a66ca64cdabaf63b7b57f45da1b4c2114a3a2a527` | 0 |
| modules/sdk-lib-mpc/src/tss/eddsa-mps/commsLayer.ts | 2568 | `9c59876a51ea5ee9e846406fde30fa5650fd0ba7158352f5f1f4fb11b7224afb` | 0 |
| modules/sdk-lib-mpc/src/tss/eddsa-mps/derive.ts | 6105 | `00499722b20c0666f2f19d5606127cdfe93703e82f55110aa9acbdd3e259a743` | 0 |
| modules/sdk-lib-mpc/src/tss/eddsa-mps/dkg.ts | 11988 | `e9449d170d22a278e54de1944bd5e7bf132c960decc3118f37409025e42fada7` | 0 |
| modules/sdk-lib-mpc/src/tss/eddsa-mps/dsg.ts | 13383 | `01a17b37d72926427fa566b39a13ae78e5720579b01b1add79d9335665304777` | 0 |
| modules/sdk-lib-mpc/src/tss/eddsa-mps/index.ts | 279 | `2f295aa4383cfe86ab2566e820c16287029b7aa52ab0087b8865bc07991ff167` | 0 |
| modules/sdk-lib-mpc/src/tss/eddsa-mps/types.ts | 3589 | `4cd5035fd2dfd525c9b94883cc34638aec317496d6f7d704c05c2ecc7d050b87` | 0 |
| modules/sdk-lib-mpc/src/tss/eddsa-mps/util.ts | 5200 | `b1f4fb0519c4b37924a268e3b3424329ec0f8d3e6839edcc540719923f12cc96` | 0 |
| modules/sdk-lib-mpc/src/tss/index.ts | 178 | `1f58188875d8c9a5eec2d23d773be0587bd318b818430cd99c6be930348d1b80` | 0 |
| modules/sdk-lib-mpc/src/tss/redpallas-mps/commsLayer.ts | 2774 | `aacb878883ed3d6b2213239bb2c0e412a5f66a2ea0641c31dd5010d6ac223096` | 0 |
| modules/sdk-lib-mpc/src/tss/redpallas-mps/dkg.ts | 10988 | `57df5a72e9b714ec8340baa27fcca79381a1b600d1cce1c29edbe1740124219e` | 0 |
| modules/sdk-lib-mpc/src/tss/redpallas-mps/dsg.ts | 15730 | `be2a9d287b8334d5e48446f68c80b9e20ee9ce3b7f33f32a0299493e5884bd9e` | 0 |
| modules/sdk-lib-mpc/src/tss/redpallas-mps/index.ts | 353 | `55817911f7e79b77c1f101729195bc7e5471145746a2b4aa72ed29d68ebfac4e` | 0 |
| modules/sdk-lib-mpc/src/tss/redpallas-mps/rerand.ts | 13534 | `66acb4324fcf192aa4f27f267ae4f1417fe39bfb10b65a00bcf5ab8b6a4ad8c6` | 0 |
| modules/sdk-lib-mpc/src/tss/redpallas-mps/types.ts | 6017 | `c80fc19953e57be021d2e3c0625b9f346481b09ae3c67c2b4c0ff7cdd7ca361b` | 0 |
| modules/sdk-lib-mpc/src/tss/redpallas-mps/util.ts | 8032 | `6ad2437c5cc6203360e670b414bb0c206f3481bdda95c35b4c20bc846a228e9c` | 0 |
| modules/sdk-lib-mpc/src/types.ts | 245 | `c327c6f7b63601ecce38c87946a9930f3688f4096de2f899877a6b6df5b26f15` | 0 |
| modules/sdk-lib-mpc/src/util.ts | 4696 | `fa73dabdae9fb6cceb87caad783a84f1aa6538eef5c5818145d51817f4488658` | 0 |
| package.json | 11061 | `ca643c7512a4c8a5a8448a29f556b95cd7016421b937f6cde0361486fed85ff4` | 0 |
