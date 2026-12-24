# Отчёт об аудите безопасности и постквантовой готовности

**Проект:** zcash-android-wallet-sdk @ a95780ac00e0 · Electric Coin Company (Zcash) — публичный репозиторий (пассивная проверка)
| | |
|---|---|
| Организация | QSI |
| Дата отчёта | 2026-12-24 20:05 UTC |
| Версия отчёта | 1 |
| Запуск аудита | d3e716d5-b79f-4bca-b5e4-5e48cfe84b59 (Документальный аудит) |
| Версия анализатора | qsi-engine 1.57.0 |
| Профиль риска | Криптобиржа, кастодиан или кошелёк |
| SHA-256 содержимого | `e25bd882e5aa48062fba19b09c6d89c5629f4704543cf68336a84ac7e078d89a` |
| Ключ подписи (отпечаток SHA-256 ключа Ed25519, затем ML-DSA-65, если он подписывает вместе с ним; подпись — отдельный файл report.sig.json) | `5b3cf9c9bd0fa54447e2b5dfa7a6bab569bd0c666fa46949599e5c348d17083e · ML-DSA-65 dbd4e297b3213d1d7577a565e76de14cc5ad0e409f1dc68291c67266fc95066a · SLH-DSA-SHA2-256s 6d1e94f1a2f2c7ceed060a843da4796a70d77a620ca38ecb63595b344dbfdbe5` |
> Отчёт содержит результаты автоматизированного и документального анализа в указанных границах. Он не является юридическим заключением, сертификацией или подтверждением соответствия какому-либо стандарту.

## 1. Резюме для руководства

- Критическая: **0**
- Высокая: **0**
- Средняя: **6**
- Низкая: **35**
- Информационная: **8**

- Подтверждённая техническая уязвимость: 0
- Известная уязвимая версия компонента: 39
- Подтверждённая ошибка конфигурации: 0
- Потенциальный криптографический риск: 1
- Долгосрочный постквантовый риск: 2
- Рекомендация по улучшению: 7
- Недостаточность данных: 0

Неравенство Моски (x + y > z): x = 10, y = 5, z = 8 → при этом сценарии миграция завершится слишком поздно. _z — плановое допущение профиля риска, а не прогноз. Публично известного криптографически значимого квантового компьютера сегодня не существует._

Проверка аналитика: подтверждено — 1, не применимо — 0, отклонено как ложные срабатывания — 0.

**Постквантовая зрелость: Уровень 0 из 4 — постквантовой криптографии нет.** Следующий шаг: Проведите инвентаризацию: где классическая криптография с открытым ключом защищает долгоживущие данные и ключи, и выберите первую миграцию — обычно гибридный обмен ключами TLS и обёрнутые ключи.

## 2. Область и границы проверки

Режим: Документальный аудит

Репозиторий: <https://github.com/zcash/zcash-android-wallet-sdk> @ `a95780ac00e0198c111c6e701126e6688f64a12a` — ссылки в доказательствах открывают строки на этом коммите.

317 файлов, всего 2570026 байт, редактирований: 0; список SHA-256 по файлам — в приложении C.

## 3. Методология

| Область | Статус | Количество | Примеры |
|---|---|---|---|
| dependencies | проверено | 5 | backend-lib/Cargo.lock: 712 dependencies parsed (712 pinned); backend-lib/Cargo.toml: 51 dependencies parsed (1 pinned); build-conventions/buildscript-gradle.lockfile: 27 dependencies parsed (27 pinned) |
| source_code | проверено | 304 | backend-lib/build.gradle.kts: 268 lines scanned with 34 rule patterns and 547 registry patterns; backend-lib/build.rs: 101 lines scanned with 34 rule patterns and 547 registry patterns; backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/Backend.kt: 409 lines scanned with 34 rule patterns and 547 registry patterns |
| certificates_and_keys | проверено | 1 | responsible_disclosure.md: certificates/keys parsed |
| entropy | проверено | 1 | random-number generation: 288 code files read with 1 macro definitions from the tree and 1 build file(s); 0 ineffective guard(s), 0 weak random-bytes provider(s), 0 weak key-generation site(s) |
| key_storage | проверено | 1 | key settings with a fallback in the code: 0; decryption fallbacks: 0; derived nonces: 0; key columns: 0 (no KMS, HSM or vault service found); author warnings: 0 |
| Java and Kotlin cryptographic calls | проверено | 1 | 279 Java/Kotlin file(s), 3 with calls to Java's cryptography API: algorithms, IVs, salts, keys, passwords and seeds followed through variables, fields, constants and parameters |
| size_limits | проверено | 1 | 2 place(s) in 2 of 288 file(s) fix the size of a signature or public key without naming its algorithm |
| osv_advisories | не проверено | 1 | 2 package(s) are built from git repositories (forks or unreleased code), so registry advisories were not looked up for them: ur, ur-registry |
| osv_advisories | проверено | 1 | 916 pinned packages queried at OSV.dev; 34 affected (14 of them only in development or build dependencies) |
| bn254 | не проверено | 1 | the map of what rests on the BN254 curve is not part of a public report, whether or not the project uses the curve; it is made for the project itself and given to it on request |

_Длинные списки здесь сгруппированы; полный список по файлам — в JSON-версии отчёта, подписанной тем же ключом._

## 4. Проверенные и непроверенные активы

- osv_advisories — не проверено: 2 package(s) are built from git repositories (forks or unreleased code), so registry advisories were not looked up for them: ur, ur-registry
- bn254 — не проверено: the map of what rests on the BN254 curve is not part of a public report, whether or not the project uses the curve; it is made for the project itself and given to it on request

## 5. Краткое описание архитектуры

Static review of the source tree zcash-android-wallet-sdk at a95780ac00e0198c111c6e701126e6688f64a12a. 317 files analysed; of 2062 files, 297 are test, fuzzing, benchmark or example code and were left out, 1448 are not read by any analyzer, 0 exceed the per-file limit and 0 did not fit the total limit. Files no analyzer reads include: sdk-incubator-lib/proguard-consumer.txt, build-conventions/gradle.properties, backend-lib/lint.xml, lightwallet-client-lib/lint.xml, sdk-incubator-lib/lint.xml. 30 files in build-output or dependency-cache directories (.git, .hg, .venv, __pycache__, build, dist, node_modules, target, vendor, venv) were not read. No requests were sent to the owner's systems.

## 6. Общая оценка состояния безопасности

- Ориентировочный индекс состояния: **48** / 100 — _Рассчитан по находкам в области проверки (подтверждённые и потенциальные проблемы, взвешенные по серьёзности). Ориентировочный; не сравним между аудитами с разной областью._
- Доля квантово-уязвимых элементов инвентаризации: 14.6%

## 7. Подробное описание находок

### QSI-2026-71652 — Квантово-уязвимый ключ RSA (2048-bit) в responsible_disclosure.md

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Высокая
- Затронутый актив: `file:responsible_disclosure.md#line 11`
- Источник данных: responsible_disclosure.md
- Метод обнаружения: Разбор открытого ключа.
- Анализатор: certificates 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 50.3 / 100
- CVSS v3.1: неприменимо

Найден открытый ключ RSA 2048-bit (строка 11).

**Возможные последствия.** Долгосрочный риск при появлении CRQC; для обмена ключами записанный трафик может быть расшифрован задним числом.

**Шаги воспроизведения.**

```
Откройте строка 11 в предоставленном файле responsible_disclosure.md и изучите приведённые строки (см. доказательство).
```

**Подтверждающие доказательства.**

_key · responsible_disclosure.md · line 11 · SHA-256 99f8a76d7955bc1cad612c6fe14ee442ba2c3ba5655096eda02d83c54d97d810_

```
OpenPGP primary key: algorithm ID 1 (RSA) 2048-bit
```

_key · responsible_disclosure.md · line 11 · SHA-256 a744425426415d58dbeef862a6f1d8bcf6b00820639c8784270363d0b6330969_

```
OpenPGP subkey: algorithm ID 1 (RSA) 2048-bit
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня.

**Рекомендация.** Внесите в инвентаризацию и запланируйте миграцию на ML-DSA (FIPS 204) там, где это подпись, или ML-KEM (FIPS 203) там, где это шифрование, — в гибридной форме, где это поддерживает экосистема.

**Повторная проверка.** Повторный аудит после миграции.

### QSI-2026-71650 — Использование SHA-1 в backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/ext/FileExt.kt

- Серьёзность: **Средняя** · Классификация: Потенциальный криптографический риск · Уверенность: Средняя
> **Проверка аналитика (QSI review, 2026-10-23): подтверждено аналитиком.** The finding anchors at the helper, File.getSha1Hash() in backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/ext/FileExt.kt; the use that matters is SaplingParamTool, which downloads the Sapling spend and output parameters from download.z.cash and verifies them against two hard-coded SHA-1 digests (SPEND_PARAM_FILE_SHA1_HASH, OUTPUT_PARAM_FILE_SHA1_HASH). Stated precisely: the property relied on here is second-preimage resistance, which SHA-1 still has — only its collision resistance is broken, and that is not what this check uses. So this is not exploitable as it stands and must not be described as such. It is still the wrong primitive for an integrity check on security-critical cryptographic material, and it is directly relevant to post-quantum readiness: Grover halves preimage security, taking SHA-1 from 160 bits to about 80, below any acceptable margin for parameters with this lifetime. SHA-256 is the correct replacement.
- Затронутый актив: `file:backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/ext/FileExt.kt`
- Источник данных: backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/ext/FileExt.kt
- Метод обнаружения: Сопоставление регулярных выражений с API конкретного языка.
- Анализатор: source_code 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 39.6 / 100
- CVSS v3.1: неприменимо

1 мест(а) использования SHA-1 (первое — строка 50).

**Возможные последствия.** При использовании для подписей, хранения паролей, защиты целостности или генерации токенов возможна эксплуатация коллизий. Для несекретных контрольных сумм допустимо.

**Шаги воспроизведения.**

```
Откройте строка 50 в предоставленном файле backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/ext/FileExt.kt и изучите приведённые строки (см. доказательство).
```

**Подтверждающие доказательства.**

_file_excerpt · [backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/ext/FileExt.kt](https://github.com/zcash/zcash-android-wallet-sdk/blob/a95780ac00e0198c111c6e701126e6688f64a12a/backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/ext/FileExt.kt#L50) · line 50 · SHA-256 a736d03fcbd7dd715bdb2f63c218c283d7c40b13eb7322a475012f339243a37e_

```
   48 | suspend fun File.getSha1Hash(): String {
   49 |     return withContext(Dispatchers.IO) {
   50 |         val messageDigest = MessageDigest.getInstance("SHA-1")
   51 |         inputStreamSuspend().use { fis ->
   52 |             DigestInputStream(fis, messageDigest).use { dis ->
```

**Ограничения проверки.** Эвристическое сопоставление шаблонов в исходном тексте без анализа потоков данных. Контекст использования (влияет ли на безопасность) требует ручного подтверждения; находка предварительная.

**Рекомендация.** Замените на SHA-256/SHA-3 (Argon2/bcrypt для паролей) там, где это влияет на безопасность.

**Повторная проверка.** Повторно просканируйте код и проверьте места вызова из доказательства.

### QSI-2026-71651 — Квантово-уязвимый RedDSA: подпись транзакций и сообщений (5 файл(ов))

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя · _предварительно — требует дополнительной проверки_
- Затронутый актив: `source-code:RedDSA:transaction_signing`
- Источник данных: backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/jni/VotingRustBackend.kt
- Метод обнаружения: Сопоставление регулярных выражений с криптографическими API; роль определяется по словам в путях, именам охватывающих функций и строкам рядом с совпадениями.
- Анализатор: source_code 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 35.6 / 100
- CVSS v3.1: неприменимо

11 упоминаний RedDSA в 5 файл(ах), например backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/jni/VotingRustBackend.kt:242. Роль по путям, именам функций и соседнему коду: подпись транзакций и сообщений. CRQC восстанавливает закрытый ключ по уже известному открытому (в блокчейне после первой траты, при повторном использовании адреса): средствам и подтверждениям под этими ключами нужен путь миграции.

**Возможные последствия.** Долгосрочный риск зависит от назначения: подписи (подлинность до миграции) или обмен ключами/шифрование (ретроспективная расшифровка записанных данных).

**Шаги воспроизведения.**

```
Откройте backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/jni/VotingRustBackend.kt:242 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/jni/VotingRustBackend.kt](https://github.com/zcash/zcash-android-wallet-sdk/blob/a95780ac00e0198c111c6e701126e6688f64a12a/backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/jni/VotingRustBackend.kt#L242) · line 242 · SHA-256 292ae0e02c8f0dcfca75c475a8bf9a3da60e2b6e39e1a5241f4ddfbdc3427774_

```
  241 |     @Throws(RuntimeException::class)
  242 |     suspend fun extractSpendAuthSig(
  243 |         signedPcztBytes: ByteArray,
```

_file_excerpt · [backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/jni/VotingRustBackend.kt](https://github.com/zcash/zcash-android-wallet-sdk/blob/a95780ac00e0198c111c6e701126e6688f64a12a/backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/jni/VotingRustBackend.kt#L248) · line 248 · SHA-256 682fada60926f0e85e03d71c7729ebd2ba7f6753cbebdbad5b63c3118e180fb3_

```
  247 |             extractSpendAuthSigNative(signedPcztBytes, actionIndex)
  248 |                 ?: error("extractSpendAuthSig returned null")
  249 |         }
```

_file_excerpt · [sdk-lib/src/main/java/cash/z/ecc/android/sdk/VotingSdk.kt](https://github.com/zcash/zcash-android-wallet-sdk/blob/a95780ac00e0198c111c6e701126e6688f64a12a/sdk-lib/src/main/java/cash/z/ecc/android/sdk/VotingSdk.kt#L98) · line 98 · SHA-256 cf4fdfbe72ed959168f001437bf29d8cfc1379fcb7d2d2e464b152c9003f87b2_

```
   97 | 
   98 |     suspend fun extractSpendAuthSig(signedPcztBytes: ByteArray, actionIndex: Int): ByteArray
   99 | 
```

_file_excerpt · [sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/TypesafeVotingBackend.kt](https://github.com/zcash/zcash-android-wallet-sdk/blob/a95780ac00e0198c111c6e701126e6688f64a12a/sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/TypesafeVotingBackend.kt#L80) · line 80 · SHA-256 b13d8e89e47aeece3a23f44789f1ac1792dfa3e813d1d00c9b3fccc176497cbe_

```
   79 | 
   80 |     suspend fun extractSpendAuthSig(
   81 |         signedPcztBytes: ByteArray,
```

_file_excerpt · [sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/TypesafeVotingBackendImpl.kt](https://github.com/zcash/zcash-android-wallet-sdk/blob/a95780ac00e0198c111c6e701126e6688f64a12a/sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/TypesafeVotingBackendImpl.kt#L142) · line 142 · SHA-256 f9bf0f907c0529391016d8d41af9e21c9ffd2391956447faf2e30e7137c9789d_

```
  141 | 
  142 |     override suspend fun extractSpendAuthSig(
  143 |         signedPcztBytes: ByteArray,
```

_file_excerpt · [sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/TypesafeVotingBackendImpl.kt](https://github.com/zcash/zcash-android-wallet-sdk/blob/a95780ac00e0198c111c6e701126e6688f64a12a/sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/TypesafeVotingBackendImpl.kt#L146) · line 146 · SHA-256 bc0f7024614bad5f13629a3130088bb6017636b42891e2c8933afc197097b764_

```
  145 |     ): ByteArray =
  146 |         rustBackend().extractSpendAuthSig(signedPcztBytes, actionIndex)
  147 | 
```

_file_excerpt · [sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/TypesafeVotingBackendImpl.kt](https://github.com/zcash/zcash-android-wallet-sdk/blob/a95780ac00e0198c111c6e701126e6688f64a12a/sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/TypesafeVotingBackendImpl.kt#L200) · line 200 · SHA-256 ed364c2f8d73eb89b286ce346f8899b44386ec1fa65e30611cd0ac7731a1e09d_

```
  199 | 
  200 |     suspend fun extractSpendAuthSig(
  201 |         signedPcztBytes: ByteArray,
```

_file_excerpt · [sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/VotingSdkImpl.kt](https://github.com/zcash/zcash-android-wallet-sdk/blob/a95780ac00e0198c111c6e701126e6688f64a12a/sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/VotingSdkImpl.kt#L106) · line 106 · SHA-256 986f694c378f1708fe66154b93f0cf986d6ab5a5cfd06c7928231b7833128e35_

```
  105 | 
  106 |     override suspend fun extractSpendAuthSig(signedPcztBytes: ByteArray, actionIndex: Int): ByteArray =
  107 |         backend.extractSpendAuthSig(signedPcztBytes, actionIndex)
```

_file_excerpt · [sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/VotingSdkImpl.kt](https://github.com/zcash/zcash-android-wallet-sdk/blob/a95780ac00e0198c111c6e701126e6688f64a12a/sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/VotingSdkImpl.kt#L107) · line 107 · SHA-256 e6998a6be1181389d0a03459b279fff36e441bbe9386f0d8569687325c436ebe_

```
  106 |     override suspend fun extractSpendAuthSig(signedPcztBytes: ByteArray, actionIndex: Int): ByteArray =
  107 |         backend.extractSpendAuthSig(signedPcztBytes, actionIndex)
  108 | }
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня. Эвристическое сопоставление шаблонов в исходном тексте без анализа потоков данных. Контекст использования (влияет ли на безопасность) требует ручного подтверждения; находка предварительная.

**Рекомендация.** Следите за постквантовыми планами каждой сети, не используйте открытые ключи повторно и держите подписание готовым к постквантовым схемам по мере их принятия сетями.

**Повторная проверка.** Повторите инвентаризацию после рефакторинга.

### QSI-2026-71672 — rsa 0.9.10 затронут GHSA-c38w-74pg-36hr (CVE-2023-49092, RUSTSEC-2023-0071)

- Серьёзность: **Средняя** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая
- Затронутый актив: `dependency:crates.io/rsa@0.9.10`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 33.1 / 100
- CVSS v3.1: 5.9 (`CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:N/A:N`)

OSV.dev сообщает GHSA-c38w-74pg-36hr (CVE-2023-49092, RUSTSEC-2023-0071) для пакета crates.io rsa версии 0.9.10: Marvin Attack: potential key recovery through timing sidechannels. Ни один исходный файл продукта не импортирует rsa: он приходит через другие зависимости, и как они его используют, не прослеживалось. Бюллетень не называет затронутых функций, поэтому достижимость не определена.

**Возможные последствия.** Зависит от достижимости уязвимого кода в вашем приложении.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/GHSA-c38w-74pg-36hr
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev GHSA-c38w-74pg-36hr](https://osv.dev/vulnerability/GHSA-c38w-74pg-36hr) · manifest · SHA-256 e7fd8a8b4ba9fe1e2c6667349679a4b32e899afc413b2fb69172f034e5d7f8bb_

```
{"id": "GHSA-c38w-74pg-36hr", "aliases": ["CVE-2023-49092", "GHSA-4grx-2x9w-596c", "RUSTSEC-2023-0071"], "modified": "2026-12-04T17:15:06.821816299Z", "summary": "Marvin Attack: potential key recovery through timing sidechannels", "severity": [{"type": "CVSS_V3", "score": "CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:N/A:N"}], "declared_in_manifest": false}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Обновите до исправленной версии (0.10.0).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-71674 — rustls 0.23.43 затронут GHSA-2mjx-qc3c-rqvc (CVE-2026-123613, RUSTSEC-2026-0285)

- Серьёзность: **Средняя** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая
- Затронутый актив: `dependency:crates.io/rustls@0.23.43`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 33.1 / 100
- CVSS v3.1: 5.3 (`CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N`)

OSV.dev сообщает GHSA-2mjx-qc3c-rqvc (CVE-2026-123613, RUSTSEC-2026-0285) для пакета crates.io rustls версии 0.23.43: Rustls: TLS 1.3 handshake messages incorrectly accepted across encryption level boundaries. Ни один исходный файл продукта не импортирует rustls: он приходит через другие зависимости, и как они его используют, не прослеживалось. Бюллетень не называет затронутых функций, поэтому достижимость не определена.

**Возможные последствия.** Зависит от достижимости уязвимого кода в вашем приложении.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/GHSA-2mjx-qc3c-rqvc
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev GHSA-2mjx-qc3c-rqvc](https://osv.dev/vulnerability/GHSA-2mjx-qc3c-rqvc) · manifest · SHA-256 27d1fd62c5110767bb200358c8938aa31e7a2c8002b938045a39437cc6ad385d_

```
{"id": "GHSA-2mjx-qc3c-rqvc", "aliases": ["CVE-2026-123613", "RUSTSEC-2026-0285"], "modified": "2026-11-08T10:55:54.395419388Z", "summary": "Rustls: TLS 1.3 handshake messages incorrectly accepted across encryption level boundaries", "severity": [{"type": "CVSS_V3", "score": "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N"}], "declared_in_manifest": false}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Обновите до исправленной версии (0.23.45).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-71675 — rustls 0.23.43 затронут GHSA-c8m5-c952-6cm4 (CVE-2026-123609, RUSTSEC-2026-0346)

- Серьёзность: **Средняя** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая
- Затронутый актив: `dependency:crates.io/rustls@0.23.43`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 33.1 / 100
- CVSS v3.1: 4.0 (`CVSS:3.1/AV:L/AC:H/PR:H/UI:R/S:U/C:H/I:N/A:N`)

OSV.dev сообщает GHSA-c8m5-c952-6cm4 (CVE-2026-123609, RUSTSEC-2026-0346) для пакета crates.io rustls версии 0.23.43: Rustls: Session Debug formatting exposes TLS master secrets and resumption PSKs. Ни один исходный файл продукта не импортирует rustls: он приходит через другие зависимости, и как они его используют, не прослеживалось. Бюллетень не называет затронутых функций, поэтому достижимость не определена.

**Возможные последствия.** Зависит от достижимости уязвимого кода в вашем приложении.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/GHSA-c8m5-c952-6cm4
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev GHSA-c8m5-c952-6cm4](https://osv.dev/vulnerability/GHSA-c8m5-c952-6cm4) · manifest · SHA-256 db21533e93ce33709016b3df1ccf6fa4b9c394d59f597caf8a06cf90ca35b744_

```
{"id": "GHSA-c8m5-c952-6cm4", "aliases": ["CVE-2026-123609", "RUSTSEC-2026-0346"], "modified": "2026-11-08T10:55:36.514447652Z", "summary": "Rustls: Session Debug formatting exposes TLS master secrets and resumption PSKs", "severity": [{"type": "CVSS_V3", "score": "CVSS:3.1/AV:L/AC:H/PR:H/UI:R/S:U/C:H/I:N/A:N"}], "declared_in_manifest": false}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Обновите до исправленной версии (0.23.46, 0.24.0-dev.2).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-71677 — rustls 0.23.43 затронут GHSA-w44r-93j7-qv28 (CVE-2026-123611, RUSTSEC-2026-0349)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая
- Затронутый актив: `dependency:crates.io/rustls@0.23.43`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 29.4 / 100
- CVSS v3.1: 3.7 (`CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:L/I:N/A:N`)

OSV.dev сообщает GHSA-w44r-93j7-qv28 (CVE-2026-123611, RUSTSEC-2026-0349) для пакета crates.io rustls версии 0.23.43: rustls: An unauthenticated ServerHello poisons the per-name key-exchange record, so later ClientHellos carry only a classical X25519 share. Ни один исходный файл продукта не импортирует rustls: он приходит через другие зависимости, и как они его используют, не прослеживалось. Бюллетень не называет затронутых функций, поэтому достижимость не определена.

**Возможные последствия.** Зависит от достижимости уязвимого кода в вашем приложении.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/GHSA-w44r-93j7-qv28
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev GHSA-w44r-93j7-qv28](https://osv.dev/vulnerability/GHSA-w44r-93j7-qv28) · manifest · SHA-256 8ccd9599884b4730640347a2a7b992b8b80c3163286e3af1b4c5340b999f2f18_

```
{"id": "GHSA-w44r-93j7-qv28", "aliases": ["CVE-2026-123611", "RUSTSEC-2026-0349"], "modified": "2026-11-08T10:55:46.312019109Z", "summary": "rustls: An unauthenticated ServerHello poisons the per-name key-exchange record, so later ClientHellos carry only a classical X25519 share", "severity": [{"type": "CVSS_V3", "score": "CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:L/I:N/A:N"}], "declared_in_manifest": false}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Обновите до исправленной версии (0.23.46, 0.24.0-dev.2).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-71676 — rustls 0.23.43 затронут GHSA-h2v8-394m-p7vv (CVE-2026-123610, RUSTSEC-2026-0348)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/rustls@0.23.43`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 25.0 / 100
- CVSS v3.1: 3.7 (`CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:N/I:N/A:L`)

OSV.dev сообщает GHSA-h2v8-394m-p7vv (CVE-2026-123610, RUSTSEC-2026-0348) для пакета crates.io rustls версии 0.23.43: Rustls: Brotli certificate decompression can allocate an attacker-controlled amount of memory up to 1 GiB before authentication. Затронутый код находится за флагом Cargo `brotli`, выключенным по умолчанию; ни один проверенный манифест его не включает — бюллетень не применим, если флаг не включает другая зависимость.

**Возможные последствия.** Зависит от достижимости уязвимого кода в вашем приложении.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/GHSA-h2v8-394m-p7vv
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev GHSA-h2v8-394m-p7vv](https://osv.dev/vulnerability/GHSA-h2v8-394m-p7vv) · manifest · SHA-256 c263367634d669fe7d4a5d388304c4f40b83d9837549f87b19d1fc0a9e26d648_

```
{"id": "GHSA-h2v8-394m-p7vv", "aliases": ["CVE-2026-123610", "RUSTSEC-2026-0348"], "modified": "2026-11-08T10:55:59.261359726Z", "summary": "Rustls: Brotli certificate decompression can allocate an attacker-controlled amount of memory up to 1 GiB before authentication.", "severity": [{"type": "CVSS_V3", "score": "CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:N/I:N/A:L"}], "declared_in_manifest": false}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Обновите до исправленной версии (0.23.46, 0.24.0-dev.2).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-71657 — crypto-bigint 0.5.5 затронут RUSTSEC-2026-0387 (без оценки серьёзности)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/crypto-bigint@0.5.5`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 20.3 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает RUSTSEC-2026-0387 для пакета crates.io crypto-bigint версии 0.5.5: Multiple timing variability issues in operations intended to be constant-time. У бюллетеня нет ни вектора CVSS, ни оценки базы данных, поэтому QSI ставит низкую серьёзность и пометку «предварительно» до разбора. Ни один исходный файл продукта не импортирует crypto-bigint: он приходит через другие зависимости, и как они его используют, не прослеживалось. Бюллетень не называет затронутых функций, поэтому достижимость не определена.

**Возможные последствия.** Неизвестно без разбора: прочитайте бюллетень и проверьте, достижим ли затронутый код в вашей сборке.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0387
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0387](https://osv.dev/vulnerability/RUSTSEC-2026-0387) · manifest · SHA-256 c04c0d427ec918d4430f1ca2ddab9e6d23797b68ac5b7e21f02f108f57e9bede_

```
{"id": "RUSTSEC-2026-0387", "aliases": [], "modified": "2026-12-04T13:45:02.302441111Z", "summary": "Multiple timing variability issues in operations intended to be constant-time", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. У бюллетеня нет оценки серьёзности. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Разберите бюллетень; если он применим, обновите до исправленной версии (0.7.6).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-71658 — curve25519-dalek 4.1.3 затронут RUSTSEC-2026-0620 (без оценки серьёзности)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/curve25519-dalek@4.1.3`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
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

### QSI-2026-71659 — h2 0.4.15 затронут RUSTSEC-2026-0258 (без оценки серьёзности)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/h2@0.4.15`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 20.3 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает RUSTSEC-2026-0258 для пакета crates.io h2 версии 0.4.15: h2 unbounded empty DATA frames. У бюллетеня нет ни вектора CVSS, ни оценки базы данных, поэтому QSI ставит низкую серьёзность и пометку «предварительно» до разбора. Ни один исходный файл продукта не импортирует h2: он приходит через другие зависимости, и как они его используют, не прослеживалось. Бюллетень не называет затронутых функций, поэтому достижимость не определена.

**Возможные последствия.** Неизвестно без разбора: прочитайте бюллетень и проверьте, достижим ли затронутый код в вашей сборке.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0258
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0258](https://osv.dev/vulnerability/RUSTSEC-2026-0258) · manifest · SHA-256 d8694780e4da4b8ee995c62dbd89ea4aef9579bf2c51b2a4b677a2231b8d4edc_

```
{"id": "RUSTSEC-2026-0258", "aliases": ["GHSA-q83h-524g-xf6h"], "modified": "2026-10-12T18:00:10.934581734Z", "summary": "h2 unbounded empty DATA frames", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. У бюллетеня нет оценки серьёзности. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Разберите бюллетень; если он применим, обновите до исправленной версии (0.4.16).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-71660 — heapless 0.7.17 затронут RUSTSEC-2026-0574 (без оценки серьёзности)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/heapless@0.7.17`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 20.3 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает RUSTSEC-2026-0574 для пакета crates.io heapless версии 0.7.17: `FindMutView::pop` after mutating the value would lead to a use after free. У бюллетеня нет ни вектора CVSS, ни оценки базы данных, поэтому QSI ставит низкую серьёзность и пометку «предварительно» до разбора. Проверенный код не упоминает затронутые функции (heapless::sorted_linked_list::FindMutView::pop); heapless приходит через другие зависимости, которые могут их вызывать.

**Возможные последствия.** Неизвестно без разбора: прочитайте бюллетень и проверьте, достижим ли затронутый код в вашей сборке.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0574
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0574](https://osv.dev/vulnerability/RUSTSEC-2026-0574) · manifest · SHA-256 8036d7decb205a3a78a01ce5b0c508dd8b0522d0e0ac6e4be98d7cc2a3a88814_

```
{"id": "RUSTSEC-2026-0574", "aliases": [], "modified": "2026-11-19T09:00:03.915405109Z", "summary": "`FindMutView::pop` after mutating the value would lead to a use after free", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. У бюллетеня нет оценки серьёзности. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Разберите бюллетень; если он применим, обновите до исправленной версии (0.9.4).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-71661 — heapless 0.7.17 затронут RUSTSEC-2026-0575 (без оценки серьёзности)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/heapless@0.7.17`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 20.3 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает RUSTSEC-2026-0575 для пакета crates.io heapless версии 0.7.17: `Spsc::peek` used `Relaxed` ordering where it should have use `Acquire`. У бюллетеня нет ни вектора CVSS, ни оценки базы данных, поэтому QSI ставит низкую серьёзность и пометку «предварительно» до разбора. Проверенный код не упоминает затронутые функции (heapless::spsc::Spsc::peek); heapless приходит через другие зависимости, которые могут их вызывать.

**Возможные последствия.** Неизвестно без разбора: прочитайте бюллетень и проверьте, достижим ли затронутый код в вашей сборке.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0575
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0575](https://osv.dev/vulnerability/RUSTSEC-2026-0575) · manifest · SHA-256 9f03365d2d31b79a56c6ea51189c7bce15fb54454c2d6742f955918015ec6112_

```
{"id": "RUSTSEC-2026-0575", "aliases": [], "modified": "2026-11-19T09:00:04.331392862Z", "summary": "`Spsc::peek` used `Relaxed` ordering where it should have use `Acquire`", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. У бюллетеня нет оценки серьёзности. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Разберите бюллетень; если он применим, обновите до исправленной версии (0.9.4).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-71662 — heapless 0.7.17 затронут RUSTSEC-2026-0576 (без оценки серьёзности)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/heapless@0.7.17`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 20.3 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает RUSTSEC-2026-0576 для пакета crates.io heapless версии 0.7.17: `IndexMap::truncate` could lead to an inconsistent state. У бюллетеня нет ни вектора CVSS, ни оценки базы данных, поэтому QSI ставит низкую серьёзность и пометку «предварительно» до разбора. Проверенный код не упоминает затронутые функции (heapless::index_map::IndexMap::truncate); heapless приходит через другие зависимости, которые могут их вызывать.

**Возможные последствия.** Неизвестно без разбора: прочитайте бюллетень и проверьте, достижим ли затронутый код в вашей сборке.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0576
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0576](https://osv.dev/vulnerability/RUSTSEC-2026-0576) · manifest · SHA-256 cac89759a1ba626d6fdebb9eb010c068a97a8d8680f22993b22c42ee2997fa94_

```
{"id": "RUSTSEC-2026-0576", "aliases": [], "modified": "2026-11-19T09:00:03.918246184Z", "summary": "`IndexMap::truncate` could lead to an inconsistent state", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. У бюллетеня нет оценки серьёзности. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Разберите бюллетень; если он применим, обновите до исправленной версии (0.9.4).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-71663 — heapless 0.7.17 затронут RUSTSEC-2026-0577 (без оценки серьёзности)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/heapless@0.7.17`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 20.3 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает RUSTSEC-2026-0577 для пакета crates.io heapless версии 0.7.17: Panicking `Drop` implementation could lead to UB. У бюллетеня нет ни вектора CVSS, ни оценки базы данных, поэтому QSI ставит низкую серьёзность и пометку «предварительно» до разбора. Проверенный код не упоминает затронутые функции (heapless::deque::Deque::clear, heapless::history_buf::HistoryBuf::clear, heapless::history_buf::HistoryBuf::write, heapless::index_map::IndexMap::clear, heapless::index_map::IndexMap::retain, heapless::index_map::IndexMap::truncate …); heapless приходит через другие зависимости, которые могут их вызывать.

**Возможные последствия.** Неизвестно без разбора: прочитайте бюллетень и проверьте, достижим ли затронутый код в вашей сборке.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0577
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0577](https://osv.dev/vulnerability/RUSTSEC-2026-0577) · manifest · SHA-256 5b57e830ce2d429efd9cb1e499aa9b3c6aaf89deaa7402e9c7e0faac2758e903_

```
{"id": "RUSTSEC-2026-0577", "aliases": [], "modified": "2026-11-19T09:00:04.328496490Z", "summary": "Panicking `Drop` implementation could lead to UB", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. У бюллетеня нет оценки серьёзности. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Разберите бюллетень; если он применим, обновите до исправленной версии (0.9.4).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-71664 — heapless 0.7.17 затронут RUSTSEC-2026-0578 (без оценки серьёзности)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/heapless@0.7.17`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 20.3 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает RUSTSEC-2026-0578 для пакета crates.io heapless версии 0.7.17: `SortedLinkedList::zeroize` lead to an inconsistent state. У бюллетеня нет ни вектора CVSS, ни оценки базы данных, поэтому QSI ставит низкую серьёзность и пометку «предварительно» до разбора. Проверенный код не упоминает затронутые функции (heapless::sorted_linked_list::SortedLinkedList::zeroize); heapless приходит через другие зависимости, которые могут их вызывать.

**Возможные последствия.** Неизвестно без разбора: прочитайте бюллетень и проверьте, достижим ли затронутый код в вашей сборке.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0578
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0578](https://osv.dev/vulnerability/RUSTSEC-2026-0578) · manifest · SHA-256 e8d0c30a9cc7cab83146a688628a34d55adcbfab254506dc2b0192d326846460_

```
{"id": "RUSTSEC-2026-0578", "aliases": [], "modified": "2026-11-19T09:00:04.321872625Z", "summary": "`SortedLinkedList::zeroize` lead to an inconsistent state", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. У бюллетеня нет оценки серьёзности. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Разберите бюллетень; если он применим, обновите до исправленной версии (0.9.4).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-71665 — heapless 0.7.17 затронут RUSTSEC-2026-0579 (без оценки серьёзности)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/heapless@0.7.17`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 20.3 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает RUSTSEC-2026-0579 для пакета crates.io heapless версии 0.7.17: The `Deque` implementation from `TryFrom` was wrong when the `Deque` ended up full. У бюллетеня нет ни вектора CVSS, ни оценки базы данных, поэтому QSI ставит низкую серьёзность и пометку «предварительно» до разбора. Проверенный код не упоминает затронутые функции (heapless::Deque::try_from); heapless приходит через другие зависимости, которые могут их вызывать.

**Возможные последствия.** Неизвестно без разбора: прочитайте бюллетень и проверьте, достижим ли затронутый код в вашей сборке.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0579
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0579](https://osv.dev/vulnerability/RUSTSEC-2026-0579) · manifest · SHA-256 bea200d5cec036d98e0f13e7fc6b2e9ce592314cb1918a6a21d2d1c2eea51dd8_

```
{"id": "RUSTSEC-2026-0579", "aliases": [], "modified": "2026-11-19T09:00:03.915731439Z", "summary": "The `Deque` implementation from `TryFrom` was wrong when the `Deque` ended up full", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. У бюллетеня нет оценки серьёзности. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Разберите бюллетень; если он применим, обновите до исправленной версии (0.9.4).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-71666 — heapless 0.7.17 затронут RUSTSEC-2026-0580 (без оценки серьёзности)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/heapless@0.7.17`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 20.3 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает RUSTSEC-2026-0580 для пакета crates.io heapless версии 0.7.17: The treiber stack implementation in heapless had a race condition. У бюллетеня нет ни вектора CVSS, ни оценки базы данных, поэтому QSI ставит низкую серьёзность и пометку «предварительно» до разбора. Проверенный код называет heapless::pool: затронутый код может быть достижим.

**Возможные последствия.** Неизвестно без разбора: прочитайте бюллетень и проверьте, достижим ли затронутый код в вашей сборке.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0580
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0580](https://osv.dev/vulnerability/RUSTSEC-2026-0580) · manifest · SHA-256 d7fc272ae71e632e608f39a00a878d7c148b3534146d7d3f3c1ab40d7a839470_

```
{"id": "RUSTSEC-2026-0580", "aliases": [], "modified": "2026-11-19T09:00:04.526645559Z", "summary": "The treiber stack implementation in heapless had a race condition", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. У бюллетеня нет оценки серьёзности. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Разберите бюллетень; если он применим, обновите до исправленной версии (0.9.4).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-71667 — heapless 0.7.17 затронут RUSTSEC-2026-0581 (без оценки серьёзности)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/heapless@0.7.17`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 20.3 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает RUSTSEC-2026-0581 для пакета crates.io heapless версии 0.7.17: `Deque::make_contiguous` could lead to broken invariants. У бюллетеня нет ни вектора CVSS, ни оценки базы данных, поэтому QSI ставит низкую серьёзность и пометку «предварительно» до разбора. Проверенный код не упоминает затронутые функции (heapless::deque::Deque::make_contiguous); heapless приходит через другие зависимости, которые могут их вызывать.

**Возможные последствия.** Неизвестно без разбора: прочитайте бюллетень и проверьте, достижим ли затронутый код в вашей сборке.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0581
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0581](https://osv.dev/vulnerability/RUSTSEC-2026-0581) · manifest · SHA-256 e134d1cf51573225805d3457b5cc7efecd5c9cb917a4b4da1ece41317c0894f4_

```
{"id": "RUSTSEC-2026-0581", "aliases": [], "modified": "2026-11-19T09:00:03.911566789Z", "summary": "`Deque::make_contiguous` could lead to broken invariants", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. У бюллетеня нет оценки серьёзности. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Разберите бюллетень; если он применим, обновите до исправленной версии (0.9.4).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-71668 — heapless 0.7.17 затронут RUSTSEC-2026-0582 (без оценки серьёзности)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/heapless@0.7.17`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 20.3 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает RUSTSEC-2026-0582 для пакета crates.io heapless версии 0.7.17: On maps of `u16::MAX` elements, `IndexMap::insert` could lead to a broken invariant. У бюллетеня нет ни вектора CVSS, ни оценки базы данных, поэтому QSI ставит низкую серьёзность и пометку «предварительно» до разбора. Проверенный код не упоминает затронутые функции (heapless::index_map::IndexMap::insert); heapless приходит через другие зависимости, которые могут их вызывать.

**Возможные последствия.** Неизвестно без разбора: прочитайте бюллетень и проверьте, достижим ли затронутый код в вашей сборке.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0582
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0582](https://osv.dev/vulnerability/RUSTSEC-2026-0582) · manifest · SHA-256 a4a714de3b1b4b8b4b7f6f8c97a3c93cae061db7faeca3ee0605e5a9c03d4830_

```
{"id": "RUSTSEC-2026-0582", "aliases": [], "modified": "2026-11-19T09:00:04.317864790Z", "summary": "On maps of `u16::MAX` elements, `IndexMap::insert` could lead to a broken invariant", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. У бюллетеня нет оценки серьёзности. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Разберите бюллетень; если он применим, обновите до исправленной версии (0.9.4).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-71670 — libsqlite3-sys 0.35.0 затронут RUSTSEC-2026-0459 (CVE-2026-119375) (без оценки серьёзности)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/libsqlite3-sys@0.35.0`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 20.3 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает RUSTSEC-2026-0459 (CVE-2026-119375) для пакета crates.io libsqlite3-sys версии 0.35.0: `libsqlite3-sys` via C SQLite CVE-2026-119375. У бюллетеня нет ни вектора CVSS, ни оценки базы данных, поэтому QSI ставит низкую серьёзность и пометку «предварительно» до разбора. Бюллетень не называет затронутых функций, поэтому достижимость не определена.

**Возможные последствия.** Неизвестно без разбора: прочитайте бюллетень и проверьте, достижим ли затронутый код в вашей сборке.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0459
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0459](https://osv.dev/vulnerability/RUSTSEC-2026-0459) · manifest · SHA-256 c19bc38ae174a752e2423e96e6a1a759d02241eb732c346e7ee91a0ad9090544_

```
{"id": "RUSTSEC-2026-0459", "aliases": ["BIT-sqlite-2026-119375", "CVE-2026-119375", "GHSA-72w2-rjgg-q729", "RUSTSEC-2026-0502"], "modified": "2026-11-17T13:41:05.770775012Z", "summary": "`libsqlite3-sys` via C SQLite CVE-2026-119375", "severity": [{"type": "CVSS_V4", "score": "CVSS:4.0/AV:L/AC:L/AT:N/PR:N/UI:P/VC:H/VI:N/VA:N/SC:N/SI:N/SA:N"}], "declared_in_manifest": false}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. У бюллетеня нет оценки серьёзности. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Разберите бюллетень; если он применим, обновите до исправленной версии (0.39.0).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-71673 — rustix 1.1.4 затронут RUSTSEC-2026-0486 (без оценки серьёзности)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/rustix@1.1.4`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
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

### QSI-2026-71678 — rustls-webpki 0.103.13 затронут RUSTSEC-2026-0382 (CVE-2026-111943) (без оценки серьёзности)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/rustls-webpki@0.103.13`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 20.3 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает RUSTSEC-2026-0382 (CVE-2026-111943) для пакета crates.io rustls-webpki версии 0.103.13: Certificate verification may accept distrusted intermediates. У бюллетеня нет ни вектора CVSS, ни оценки базы данных, поэтому QSI ставит низкую серьёзность и пометку «предварительно» до разбора. Ни один исходный файл продукта не импортирует rustls-webpki: он приходит через другие зависимости, и как они его используют, не прослеживалось. Бюллетень не называет затронутых функций, поэтому достижимость не определена.

**Возможные последствия.** Неизвестно без разбора: прочитайте бюллетень и проверьте, достижим ли затронутый код в вашей сборке.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0382
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0382](https://osv.dev/vulnerability/RUSTSEC-2026-0382) · manifest · SHA-256 4c972eb1d77abf0d1c39f2b402c5fea32a5dacf7dbbeac638e7549ce780805d1_

```
{"id": "RUSTSEC-2026-0382", "aliases": ["BIT-golang-2026-111943", "CVE-2026-111943", "GO-2026-6809", "RUSTSEC-2026-0381", "RUSTSEC-2026-0383"], "modified": "2026-10-29T10:55:54.096394276Z", "summary": "Certificate verification may accept distrusted intermediates", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. У бюллетеня нет оценки серьёзности. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Разберите бюллетень; если он применим, обновите до исправленной версии (0.103.16, 0.104.0-alpha.8).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-71679 — serde_json 1.0.151 затронут RUSTSEC-2026-0649 (без оценки серьёзности)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/serde_json@1.0.151`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 20.3 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает RUSTSEC-2026-0649 для пакета crates.io serde_json версии 1.0.151: Deserializing RawValue from Map skips JSON validation. У бюллетеня нет ни вектора CVSS, ни оценки базы данных, поэтому QSI ставит низкую серьёзность и пометку «предварительно» до разбора. Бюллетень не называет затронутых функций, поэтому достижимость не определена.

**Возможные последствия.** Неизвестно без разбора: прочитайте бюллетень и проверьте, достижим ли затронутый код в вашей сборке.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0649
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0649](https://osv.dev/vulnerability/RUSTSEC-2026-0649) · manifest · SHA-256 4fae13a078e20ea6579c4735392560e10c20cd0518882e9433a949c111ee47e7_

```
{"id": "RUSTSEC-2026-0649", "aliases": [], "modified": "2026-12-07T09:15:02.493995356Z", "summary": "Deserializing RawValue from Map skips JSON validation", "severity": null, "declared_in_manifest": true}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. У бюллетеня нет оценки серьёзности. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Разберите бюллетень; если он применим, обновите до исправленной версии (1.0.157).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-71680 — serde_json 1.0.151 затронут RUSTSEC-2026-0650 (без оценки серьёзности)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/serde_json@1.0.151`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 20.3 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает RUSTSEC-2026-0650 для пакета crates.io serde_json версии 1.0.151: Parsing Value from untrusted input can overflow stack. У бюллетеня нет ни вектора CVSS, ни оценки базы данных, поэтому QSI ставит низкую серьёзность и пометку «предварительно» до разбора. Бюллетень не называет затронутых функций, поэтому достижимость не определена.

**Возможные последствия.** Неизвестно без разбора: прочитайте бюллетень и проверьте, достижим ли затронутый код в вашей сборке.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0650
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0650](https://osv.dev/vulnerability/RUSTSEC-2026-0650) · manifest · SHA-256 ed6c469f1a325c8a153af1c2e240468bcf95ca3e614cc7f8f78f473209c5e1f5_

```
{"id": "RUSTSEC-2026-0650", "aliases": [], "modified": "2026-12-07T09:45:02.269115236Z", "summary": "Parsing Value from untrusted input can overflow stack", "severity": null, "declared_in_manifest": true}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. У бюллетеня нет оценки серьёзности. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Разберите бюллетень; если он применим, обновите до исправленной версии (1.0.157).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-71681 — serde_json 1.0.151 затронут RUSTSEC-2026-0659 (без оценки серьёзности)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/serde_json@1.0.151`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 20.3 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает RUSTSEC-2026-0659 для пакета crates.io serde_json версии 1.0.151: Deserialization of `bool` in a map key can produce non-UTF-8 error message. У бюллетеня нет ни вектора CVSS, ни оценки базы данных, поэтому QSI ставит низкую серьёзность и пометку «предварительно» до разбора. Бюллетень не называет затронутых функций, поэтому достижимость не определена.

**Возможные последствия.** Неизвестно без разбора: прочитайте бюллетень и проверьте, достижим ли затронутый код в вашей сборке.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0659
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0659](https://osv.dev/vulnerability/RUSTSEC-2026-0659) · manifest · SHA-256 ab225c4f53a3841af27eeec2b0789906464d65e0862e86c69653beab5d67a8f8_

```
{"id": "RUSTSEC-2026-0659", "aliases": [], "modified": "2026-12-08T08:30:07.106567580Z", "summary": "Deserialization of `bool` in a map key can produce non-UTF-8 error message", "severity": null, "declared_in_manifest": true}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. У бюллетеня нет оценки серьёзности. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Разберите бюллетень; если он применим, обновите до исправленной версии (1.0.156).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-71682 — tokio 1.53.1 затронут RUSTSEC-2026-0386 (без оценки серьёзности)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/tokio@1.53.1`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 20.3 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает RUSTSEC-2026-0386 для пакета crates.io tokio версии 1.53.1: `AsyncFd::new` and related constructors violate I/O safety. У бюллетеня нет ни вектора CVSS, ни оценки базы данных, поэтому QSI ставит низкую серьёзность и пометку «предварительно» до разбора. Проверенный код не упоминает затронутые функции (tokio::io::unix::AsyncFd::new, tokio::io::unix::AsyncFd::try_new, tokio::io::unix::AsyncFd::try_with_interest, tokio::io::unix::AsyncFd::with_interest); tokio приходит через другие зависимости, которые могут их вызывать.

**Возможные последствия.** Неизвестно без разбора: прочитайте бюллетень и проверьте, достижим ли затронутый код в вашей сборке.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0386
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0386](https://osv.dev/vulnerability/RUSTSEC-2026-0386) · manifest · SHA-256 f73073a3500a8c1b126e0070756badd87c6af0a88d357d6a1e083bf4f9f96021_

```
{"id": "RUSTSEC-2026-0386", "aliases": [], "modified": "2026-10-23T14:45:03.847864944Z", "summary": "`AsyncFd::new` and related constructors violate I/O safety", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. У бюллетеня нет оценки серьёзности. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Разберите бюллетень; если он применим, обновите до исправленной версии (1.51.6, 1.53.3).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-71683 — webpki-roots 1.0.9 затронут RUSTSEC-2026-0381 (CVE-2026-111943) (без оценки серьёзности)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/webpki-roots@1.0.9`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 20.3 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает RUSTSEC-2026-0381 (CVE-2026-111943) для пакета crates.io webpki-roots версии 1.0.9: Bundled root certificates allow trust in distrusted emSign intermediates. У бюллетеня нет ни вектора CVSS, ни оценки базы данных, поэтому QSI ставит низкую серьёзность и пометку «предварительно» до разбора. Ни один исходный файл продукта не импортирует webpki-roots: он приходит через другие зависимости, и как они его используют, не прослеживалось. Бюллетень не называет затронутых функций, поэтому достижимость не определена.

**Возможные последствия.** Неизвестно без разбора: прочитайте бюллетень и проверьте, достижим ли затронутый код в вашей сборке.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0381
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0381](https://osv.dev/vulnerability/RUSTSEC-2026-0381) · manifest · SHA-256 fe0730fa87c619c62bf0bee198d2f7f275186863690454c8ae7e45848f4db031_

```
{"id": "RUSTSEC-2026-0381", "aliases": ["BIT-golang-2026-111943", "CVE-2026-111943", "GO-2026-6809", "RUSTSEC-2026-0382", "RUSTSEC-2026-0383"], "modified": "2026-10-29T10:55:54.096394276Z", "summary": "Bundled root certificates allow trust in distrusted emSign intermediates", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. У бюллетеня нет оценки серьёзности. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Разберите бюллетень; если он применим, обновите до исправленной версии (0.26.11, 1.0.10).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-71684 — zstd 0.13.3 затронут RUSTSEC-2026-0391 (без оценки серьёзности)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/zstd@0.13.3`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 20.3 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает RUSTSEC-2026-0391 для пакета crates.io zstd версии 0.13.3: Data from an abandoned stream leaks into the next stream on a reused context. У бюллетеня нет ни вектора CVSS, ни оценки базы данных, поэтому QSI ставит низкую серьёзность и пометку «предварительно» до разбора. Проверенный код не упоминает затронутые функции (zstd::stream::raw::Decoder::with_context, zstd::stream::raw::Encoder::with_context); zstd приходит через другие зависимости, которые могут их вызывать.

**Возможные последствия.** Неизвестно без разбора: прочитайте бюллетень и проверьте, достижим ли затронутый код в вашей сборке.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0391
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0391](https://osv.dev/vulnerability/RUSTSEC-2026-0391) · manifest · SHA-256 f6b1f88e9d83bcb9d217fcbdccae0800038e990f9744b0323a94b3c98f05b7b9_

```
{"id": "RUSTSEC-2026-0391", "aliases": [], "modified": "2026-11-02T09:30:03.590733846Z", "summary": "Data from an abandoned stream leaks into the next stream on a reused context", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. У бюллетеня нет оценки серьёзности. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Разберите бюллетень; если он применим, обновите до исправленной версии (0.13.4, 0.14.3).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-71685 — zstd-safe 7.2.4 затронут RUSTSEC-2026-0395 (без оценки серьёзности)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/zstd-safe@7.2.4`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 20.3 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает RUSTSEC-2026-0395 для пакета crates.io zstd-safe версии 7.2.4: Use-after-free with `CParameter::StableInBuffer`. У бюллетеня нет ни вектора CVSS, ни оценки базы данных, поэтому QSI ставит низкую серьёзность и пометку «предварительно» до разбора. Проверенный код не упоминает затронутые функции (zstd_safe::CCtx::set_parameter); zstd-safe приходит через другие зависимости, которые могут их вызывать.

**Возможные последствия.** Неизвестно без разбора: прочитайте бюллетень и проверьте, достижим ли затронутый код в вашей сборке.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0395
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0395](https://osv.dev/vulnerability/RUSTSEC-2026-0395) · manifest · SHA-256 728850176f43ecf2b9c562524c791d0da3abc31547980bb333caeadf51eb3ce4_

```
{"id": "RUSTSEC-2026-0395", "aliases": [], "modified": "2026-11-02T09:30:03.420559993Z", "summary": "Use-after-free with `CParameter::StableInBuffer`", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. У бюллетеня нет оценки серьёзности. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Разберите бюллетень; если он применим, обновите до исправленной версии (7.4.0, 8.2.0).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-71686 — zstd-safe 7.2.4 затронут RUSTSEC-2026-0396 (без оценки серьёзности)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/zstd-safe@7.2.4`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 20.3 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает RUSTSEC-2026-0396 для пакета crates.io zstd-safe версии 7.2.4: `Seekable` reads a NULL or out-of-bounds seek table. У бюллетеня нет ни вектора CVSS, ни оценки базы данных, поэтому QSI ставит низкую серьёзность и пометку «предварительно» до разбора. Проверенный код не упоминает затронутые функции (zstd_safe::seekable::SeekTable::frame_decompressed_size, zstd_safe::seekable::Seekable::decompress, zstd_safe::seekable::Seekable::decompress_frame, zstd_safe::seekable::Seekable::frame_decompressed_size, zstd_safe::seekable::Seekable::offset_to_frame_index); zstd-safe приходит через другие зависимости, которые могут их вызывать.

**Возможные последствия.** Неизвестно без разбора: прочитайте бюллетень и проверьте, достижим ли затронутый код в вашей сборке.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0396
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0396](https://osv.dev/vulnerability/RUSTSEC-2026-0396) · manifest · SHA-256 4530740c3dd2640b5c96ad098b4e771f286dd562d83e8e4aa6214c518b1f08ee_

```
{"id": "RUSTSEC-2026-0396", "aliases": [], "modified": "2026-11-02T09:30:03.400899521Z", "summary": "`Seekable` reads a NULL or out-of-bounds seek table", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. У бюллетеня нет оценки серьёзности. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Разберите бюллетень; если он применим, обновите до исправленной версии (7.4.0, 8.2.0).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-71687 — zstd-safe 7.2.4 затронут RUSTSEC-2026-0397 (без оценки серьёзности)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/zstd-safe@7.2.4`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 20.3 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает RUSTSEC-2026-0397 для пакета crates.io zstd-safe версии 7.2.4: `OutBuffer::around_pos` exposes uninitialized memory. У бюллетеня нет ни вектора CVSS, ни оценки базы данных, поэтому QSI ставит низкую серьёзность и пометку «предварительно» до разбора. Проверенный код не упоминает затронутые функции (zstd_safe::OutBuffer::around_pos); zstd-safe приходит через другие зависимости, которые могут их вызывать.

**Возможные последствия.** Неизвестно без разбора: прочитайте бюллетень и проверьте, достижим ли затронутый код в вашей сборке.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0397
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0397](https://osv.dev/vulnerability/RUSTSEC-2026-0397) · manifest · SHA-256 4ad3bc187fa64e24d070e53c5d01373b2aba040ea27757bbf26f8efea74c0967_

```
{"id": "RUSTSEC-2026-0397", "aliases": [], "modified": "2026-11-02T09:30:03.445177143Z", "summary": "`OutBuffer::around_pos` exposes uninitialized memory", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. У бюллетеня нет оценки серьёзности. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Разберите бюллетень; если он применим, обновите до исправленной версии (7.4.0, 8.2.0).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-71688 — zstd-safe 7.2.4 затронут RUSTSEC-2026-0398 (без оценки серьёзности)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/zstd-safe@7.2.4`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 20.3 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает RUSTSEC-2026-0398 для пакета crates.io zstd-safe версии 7.2.4: `Seekable::decompress` sets a `Vec` length beyond its capacity for offsets past the end. У бюллетеня нет ни вектора CVSS, ни оценки базы данных, поэтому QSI ставит низкую серьёзность и пометку «предварительно» до разбора. Проверенный код не упоминает затронутые функции (zstd_safe::seekable::AdvancedSeekable::decompress, zstd_safe::seekable::Seekable::decompress); zstd-safe приходит через другие зависимости, которые могут их вызывать.

**Возможные последствия.** Неизвестно без разбора: прочитайте бюллетень и проверьте, достижим ли затронутый код в вашей сборке.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0398
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0398](https://osv.dev/vulnerability/RUSTSEC-2026-0398) · manifest · SHA-256 7e1e8fe35e2578f061734431e3a9558d8cc0dab6043f409c833b43c905bf10d3_

```
{"id": "RUSTSEC-2026-0398", "aliases": [], "modified": "2026-11-02T09:30:03.419709171Z", "summary": "`Seekable::decompress` sets a `Vec` length beyond its capacity for offsets past the end", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. У бюллетеня нет оценки серьёзности. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Разберите бюллетень; если он применим, обновите до исправленной версии (7.4.0, 8.2.0).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-71689 — zstd-safe 7.2.4 затронут RUSTSEC-2026-0399 (без оценки серьёзности)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/zstd-safe@7.2.4`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 20.3 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает RUSTSEC-2026-0399 для пакета crates.io zstd-safe версии 7.2.4: Use-after-free through `init_using_cdict` and `init_using_ddict`. У бюллетеня нет ни вектора CVSS, ни оценки базы данных, поэтому QSI ставит низкую серьёзность и пометку «предварительно» до разбора. Проверенный код не упоминает затронутые функции (zstd_safe::CCtx::init_using_cdict, zstd_safe::DCtx::init_using_ddict); zstd-safe приходит через другие зависимости, которые могут их вызывать.

**Возможные последствия.** Неизвестно без разбора: прочитайте бюллетень и проверьте, достижим ли затронутый код в вашей сборке.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0399
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0399](https://osv.dev/vulnerability/RUSTSEC-2026-0399) · manifest · SHA-256 58cd19f1b734988f6219b3659cd613c349a5c6693e08cb4e8b9846d1f92bb38f_

```
{"id": "RUSTSEC-2026-0399", "aliases": [], "modified": "2026-11-02T09:30:03.328955732Z", "summary": "Use-after-free through `init_using_cdict` and `init_using_ddict`", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. У бюллетеня нет оценки серьёзности. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Разберите бюллетень; если он применим, обновите до исправленной версии (7.4.0, 8.2.0).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-71690 — zstd-safe 7.2.4 затронут RUSTSEC-2026-0400 (без оценки серьёзности)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/zstd-safe@7.2.4`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 20.3 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает RUSTSEC-2026-0400 для пакета crates.io zstd-safe версии 7.2.4: Use-after-free of a dictionary after a one-shot call on a context with an open stream. У бюллетеня нет ни вектора CVSS, ни оценки базы данных, поэтому QSI ставит низкую серьёзность и пометку «предварительно» до разбора. Проверенный код не упоминает затронутые функции (zstd_safe::DCtx::decompress, zstd_safe::DCtx::decompress_using_ddict, zstd_safe::DCtx::decompress_using_dict); zstd-safe приходит через другие зависимости, которые могут их вызывать.

**Возможные последствия.** Неизвестно без разбора: прочитайте бюллетень и проверьте, достижим ли затронутый код в вашей сборке.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0400
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0400](https://osv.dev/vulnerability/RUSTSEC-2026-0400) · manifest · SHA-256 00f83f7c4931137d6b18e25256c039f2c52bd627946f5f05f74c2cc7b2615d30_

```
{"id": "RUSTSEC-2026-0400", "aliases": [], "modified": "2026-11-02T09:30:03.428341570Z", "summary": "Use-after-free of a dictionary after a one-shot call on a context with an open stream", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. У бюллетеня нет оценки серьёзности. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Разберите бюллетень; если он применим, обновите до исправленной версии (7.4.0, 8.2.0).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-71691 — zstd-safe 7.2.4 затронут RUSTSEC-2026-0401 (без оценки серьёзности)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/zstd-safe@7.2.4`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 20.3 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает RUSTSEC-2026-0401 для пакета crates.io zstd-safe версии 7.2.4: Out-of-bounds read in `train_from_buffer` when sample sizes overflow. У бюллетеня нет ни вектора CVSS, ни оценки базы данных, поэтому QSI ставит низкую серьёзность и пометку «предварительно» до разбора. Проверенный код не упоминает затронутые функции (zstd_safe::train_from_buffer); zstd-safe приходит через другие зависимости, которые могут их вызывать.

**Возможные последствия.** Неизвестно без разбора: прочитайте бюллетень и проверьте, достижим ли затронутый код в вашей сборке.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0401
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0401](https://osv.dev/vulnerability/RUSTSEC-2026-0401) · manifest · SHA-256 dd6e9bd27e75cf4c8d9a5333bbc4dda81ef2f2990271b711f964d6bc829e71fd_

```
{"id": "RUSTSEC-2026-0401", "aliases": [], "modified": "2026-11-02T09:30:03.353698025Z", "summary": "Out-of-bounds read in `train_from_buffer` when sample sizes overflow", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. У бюллетеня нет оценки серьёзности. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Разберите бюллетень; если он применим, обновите до исправленной версии (7.4.0, 8.2.0).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-71692 — zstd-safe 7.2.4 затронут RUSTSEC-2026-0402 (без оценки серьёзности)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/zstd-safe@7.2.4`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 20.3 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает RUSTSEC-2026-0402 для пакета crates.io zstd-safe версии 7.2.4: Heap buffer overflow in `CCtx::try_clone` on a multithreaded context. У бюллетеня нет ни вектора CVSS, ни оценки базы данных, поэтому QSI ставит низкую серьёзность и пометку «предварительно» до разбора. Проверенный код не упоминает затронутые функции (zstd_safe::CCtx::try_clone); zstd-safe приходит через другие зависимости, которые могут их вызывать.

**Возможные последствия.** Неизвестно без разбора: прочитайте бюллетень и проверьте, достижим ли затронутый код в вашей сборке.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0402
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0402](https://osv.dev/vulnerability/RUSTSEC-2026-0402) · manifest · SHA-256 464c8c61aa6d0a29b646ba665145c6d256c18786ece14e1921252cecf4a4e54e_

```
{"id": "RUSTSEC-2026-0402", "aliases": [], "modified": "2026-11-02T09:30:04.162155944Z", "summary": "Heap buffer overflow in `CCtx::try_clone` on a multithreaded context", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. У бюллетеня нет оценки серьёзности. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Разберите бюллетень; если он применим, обновите до исправленной версии (7.4.0, 8.2.0).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-71693 — zstd-safe 7.2.4 затронут RUSTSEC-2026-0403 (без оценки серьёзности)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/zstd-safe@7.2.4`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 20.3 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает RUSTSEC-2026-0403 для пакета crates.io zstd-safe версии 7.2.4: Uninitialized memory exposed when streaming decompression of a legacy frame fails. У бюллетеня нет ни вектора CVSS, ни оценки базы данных, поэтому QSI ставит низкую серьёзность и пометку «предварительно» до разбора. Проверенный код не упоминает затронутые функции (zstd_safe::DCtx::decompress_stream); zstd-safe приходит через другие зависимости, которые могут их вызывать.

**Возможные последствия.** Неизвестно без разбора: прочитайте бюллетень и проверьте, достижим ли затронутый код в вашей сборке.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0403
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0403](https://osv.dev/vulnerability/RUSTSEC-2026-0403) · manifest · SHA-256 09699f0d23ac15a18937ce02a1b778a246ec661449852b62d6415d8d60ed2147_

```
{"id": "RUSTSEC-2026-0403", "aliases": [], "modified": "2026-11-02T09:30:04.136442771Z", "summary": "Uninitialized memory exposed when streaming decompression of a legacy frame fails", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. У бюллетеня нет оценки серьёзности. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Разберите бюллетень; если он применим, обновите до исправленной версии (7.4.0, 8.2.0).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-71694 — zstd-safe 7.2.4 затронут RUSTSEC-2026-0404 (без оценки серьёзности)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/zstd-safe@7.2.4`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 20.3 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает RUSTSEC-2026-0404 для пакета crates.io zstd-safe версии 7.2.4: Double free in `DCtx::try_clone`. У бюллетеня нет ни вектора CVSS, ни оценки базы данных, поэтому QSI ставит низкую серьёзность и пометку «предварительно» до разбора. Проверенный код не упоминает затронутые функции (zstd_safe::DCtx::try_clone); zstd-safe приходит через другие зависимости, которые могут их вызывать.

**Возможные последствия.** Неизвестно без разбора: прочитайте бюллетень и проверьте, достижим ли затронутый код в вашей сборке.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0404
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0404](https://osv.dev/vulnerability/RUSTSEC-2026-0404) · manifest · SHA-256 e265647b9f2c582eebfcac7889bee04fada79ea833147205829d693f4c6f8131_

```
{"id": "RUSTSEC-2026-0404", "aliases": [], "modified": "2026-11-02T09:30:04.168804805Z", "summary": "Double free in `DCtx::try_clone`", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. У бюллетеня нет оценки серьёзности. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Разберите бюллетень; если он применим, обновите до исправленной версии (7.4.0, 8.2.0).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-71695 — zstd-safe 7.2.4 затронут RUSTSEC-2026-0405 (без оценки серьёзности)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/zstd-safe@7.2.4`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 20.3 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает RUSTSEC-2026-0405 для пакета crates.io zstd-safe версии 7.2.4: Out-of-bounds read with an out-of-range `InBuffer::pos`. У бюллетеня нет ни вектора CVSS, ни оценки базы данных, поэтому QSI ставит низкую серьёзность и пометку «предварительно» до разбора. Проверенный код не упоминает затронутые функции (zstd_safe::seekable::SeekableCStream::compress_stream); zstd-safe приходит через другие зависимости, которые могут их вызывать.

**Возможные последствия.** Неизвестно без разбора: прочитайте бюллетень и проверьте, достижим ли затронутый код в вашей сборке.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0405
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0405](https://osv.dev/vulnerability/RUSTSEC-2026-0405) · manifest · SHA-256 e784735107b5a74149056e3244a7f30afbcf59892ceaa6d018ec1739be5661d5_

```
{"id": "RUSTSEC-2026-0405", "aliases": [], "modified": "2026-11-02T09:30:03.399517581Z", "summary": "Out-of-bounds read with an out-of-range `InBuffer::pos`", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. У бюллетеня нет оценки серьёзности. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Разберите бюллетень; если он применим, обновите до исправленной версии (7.4.0, 8.2.0).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-71696 — zstd-safe 7.2.4 затронут RUSTSEC-2026-0406 (без оценки серьёзности)

- Серьёзность: **Низкая** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/zstd-safe@7.2.4`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 20.3 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает RUSTSEC-2026-0406 для пакета crates.io zstd-safe версии 7.2.4: Use-after-free when changing a multithreaded context with an unfinished frame. У бюллетеня нет ни вектора CVSS, ни оценки базы данных, поэтому QSI ставит низкую серьёзность и пометку «предварительно» до разбора. Проверенный код не упоминает затронутые функции (zstd_safe::CCtx::disable_dictionary, zstd_safe::CCtx::init, zstd_safe::CCtx::load_dictionary, zstd_safe::CCtx::ref_cdict, zstd_safe::CCtx::ref_prefix, zstd_safe::CCtx::reset …); zstd-safe приходит через другие зависимости, которые могут их вызывать.

**Возможные последствия.** Неизвестно без разбора: прочитайте бюллетень и проверьте, достижим ли затронутый код в вашей сборке.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0406
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0406](https://osv.dev/vulnerability/RUSTSEC-2026-0406) · manifest · SHA-256 f08bb0f8849019aa21c995ae08e9c10ff924c83b0464e87d3143ab07935008f5_

```
{"id": "RUSTSEC-2026-0406", "aliases": [], "modified": "2026-11-02T09:30:03.591194710Z", "summary": "Use-after-free when changing a multithreaded context with an unfinished frame", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. У бюллетеня нет оценки серьёзности. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Разберите бюллетень; если он применим, обновите до исправленной версии (7.4.0, 8.2.0).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-71653 — Размеры подписей и ключей заданы без названия алгоритма: мест — 2

- Серьёзность: **Информационная** · Классификация: Рекомендация по улучшению · Уверенность: Средняя
- Затронутый актив: `source code`
- Источник данных: backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/jni/JniConstants.kt
- Метод обнаружения: Классический размер рядом с именем подписи или открытого ключа: в сравнении, массиве, константе, столбце, схеме или списке параметров (v, r, s); размеры, при которых назван алгоритм, хеши, подписи HMAC и вебхуков, тесты, сгенерированный и сторонний код не учтены.
- Анализатор: size_limits 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 30.4 / 100
- CVSS v3.1: неприменимо

Мест, где подпись или открытый ключ имеют постоянный классический размер (подпись — 64 или 65 байт, ключ — от 32 до 65), а алгоритм не назван: 2, файлов: 2. Уровни: код. Первое место — backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/jni/JniConstants.kt:70.

**Возможные последствия.** Подпись ML-DSA-65 занимает 3 309 байт, её открытый ключ — 1 952 (FIPS 204), подпись SLH-DSA-128s — 7 856 байт (FIPS 205). Каждое из этих мест их отклонит, поэтому библиотека под ними может быть готова, а продукт — нет. Дольше всего меняются контракты, базы данных и интерфейсы: развёрнутый контракт новой длине не научить, а от остального зависят другие системы. Это работа для плана перехода, а не слабость сегодня.

**Шаги воспроизведения.**

```
Откройте backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/jni/JniConstants.kt:70 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/jni/JniConstants.kt](https://github.com/zcash/zcash-android-wallet-sdk/blob/a95780ac00e0198c111c6e701126e6688f64a12a/backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/jni/JniConstants.kt#L70) · line 70 · SHA-256 6a7c4265b8350b08566749b3c2780cc02c7248dc09b5213b2bda836cd0830c10_

```
   70 | const val JNI_SPEND_AUTH_SIG_BYTES_SIZE = 64
```

**Ограничения проверки.** Размер, который вычисляется во время работы или хранится в настройках, не виден. Размеры, заданные протоколом самой сети, меняются вместе с протоколом, а не по решению проекта.

**Рекомендация.** В контрактах принимайте подпись одним значением bytes и оставляйте проверку счёту или зарегистрированному проверяющему контракту (ERC-1271, ERC-7913). В базах и интерфейсах храните рядом с каждой подписью и каждым ключом название алгоритма, а предел длины задайте под самую большую схему, которую готовы принять. В коде берите длину по идентификатору алгоритма. Того же просят цели Circle от декабря 2026 года: проверка, которая принимает любой одобренный алгоритм, ключи и подписи с указанием схемы.

**Повторная проверка.** Повторно просканируйте код и проверьте места вызова из доказательства.

### QSI-2026-71697 — zstd-sys 2.0.16+zstd.1.5.7 затронут RUSTSEC-2026-0410 (без оценки серьёзности)

- Серьёзность: **Информационная** · Классификация: Известная уязвимая версия компонента · Уверенность: Низкая · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependency:crates.io/zstd-sys@2.0.16+zstd.1.5.7`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 17.8 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает RUSTSEC-2026-0410 для пакета crates.io zstd-sys версии 2.0.16+zstd.1.5.7: WebAssembly allocator shim corrupts memory on allocation failure. У бюллетеня нет ни вектора CVSS, ни оценки базы данных, поэтому QSI ставит низкую серьёзность и пометку «предварительно» до разбора. Бюллетень касается только целевых платформ wasm32; репозиторий объявляет цели сборки Rust armv7-linux-androideabi, aarch64-linux-android, i686-linux-android, x86_64-linux-android.

**Возможные последствия.** Неизвестно без разбора: прочитайте бюллетень и проверьте, достижим ли затронутый код в вашей сборке.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0410
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0410](https://osv.dev/vulnerability/RUSTSEC-2026-0410) · manifest · SHA-256 1e892df4ce7c9911f01547e4a80d1fb3ea5a27b8c1c89c0514917e08bbf3bdc5_

```
{"id": "RUSTSEC-2026-0410", "aliases": [], "modified": "2026-10-26T14:00:05.788985783Z", "summary": "WebAssembly allocator shim corrupts memory on allocation failure", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. У бюллетеня нет оценки серьёзности. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Разберите бюллетень; если он применим, обновите до исправленной версии (2.1.2).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-71698 — 52 бюллетеней в 14 пакет(ах) Maven, нужных только для разработки или сборки

- Серьёзность: **Информационная** · Классификация: Рекомендация по улучшению · Уверенность: Средняя · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependencies:Maven:non-runtime`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch по точным версиям; область применения — из devDependencies, флагов dev в package-lock.json, разделов importers в pnpm, графа Cargo.lock от таблиц Cargo.toml и — для yarn.lock, который область не записывает вовсе — графа файла блокировки, пройденного от package.json. Если рабочее требование в файле блокировки разрешить не удалось, файл остаётся без классификации, чтобы пакет не был отложен в сторону по ошибке.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 15.5 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает 52 бюллетеней (24 с оценкой high или critical) для 14 пакет(ов) Maven, которые подтягивают только инструменты разработки или сборки (build-conventions/buildscript-gradle.lockfile, build-conventions/gradle.lockfile): например, com.google.guava:guava@33.3.1-jre [build]: GHSA-xxph-c9ww-hj94; io.netty:netty-codec@4.1.110.Final [build]: GHSA-3p8m-j85q-pgmj, GHSA-558v-64gr-wgg4, GHSA-mj4r-2hfc-f8p6; io.netty:netty-codec-http@4.1.110.Final [build]: GHSA-38f8-5428-x5cv, GHSA-4mp9-239f-g9hg, GHSA-57rv-r2g8-2cj3, GHSA-6cqp-g7gg-8hr5, GHSA-6jqx-86gh-f27w, GHSA-84h7-rjj3-6jx4, GHSA-8c42-7qj2-3j46, GHSA-f6hv-jmp6-3vwv, GHSA-fghv-69vj-qj49, GHSA-gcjf-9mgh-3p7g, GHSA-hvcg-qmg6-jm4c, GHSA-jppx-w49h-x2qq, GHSA-m4cv-j2px-7723, GHSA-mvh2-crg5-v77c, GHSA-pwqr-wmgm-9rr8, GHSA-q4f6-jm68-57ww, GHSA-v8h7-rr48-vmmv, GHSA-xxqh-mfjm-7mv9; io.netty:netty-codec-http2@4.1.110.Final [build]: GHSA-563q-j3cm-6jxm, GHSA-5x3r-wrvg-rp6q, GHSA-93wv-jw9v-4972, GHSA-c2gf-v879-257j, GHSA-c69g-56f8-xwqj, GHSA-f6hv-jmp6-3vwv, GHSA-prj3-ccx8-p6x4, GHSA-w9fj-cfpg-grvv; io.netty:netty-common@4.1.110.Final [build]: GHSA-389x-839f-4rhx, GHSA-xq3w-v528-46rv. Манифесты помечают их так (devDependencies, "dev": true в package-lock.json, [dev-dependencies]/[build-dependencies] через граф Cargo.lock), поэтому в поставляемый продукт они не входят.

**Возможные последствия.** Пользователей продукта они не затрагивают. Они могут влиять на машины разработчиков и CI (цепочка поставки): скомпрометированный или уязвимый инструмент способен изменить сборку.

**Шаги воспроизведения.**

```
Найдите пакеты из доказательства на https://osv.dev и проверьте их область применения в build-conventions/buildscript-gradle.lockfile, build-conventions/gradle.lockfile.
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev (Maven)](https://osv.dev/) · build-conventions/buildscript-gradle.lockfile · SHA-256 2101d7e9bccc431324606d6c393369d39aa00ccb39258cc41ae64e176e5742de_

```
com.google.guava:guava@33.3.1-jre [build]: GHSA-xxph-c9ww-hj94
io.netty:netty-codec@4.1.110.Final [build]: GHSA-3p8m-j85q-pgmj, GHSA-558v-64gr-wgg4, GHSA-mj4r-2hfc-f8p6
io.netty:netty-codec-http@4.1.110.Final [build]: GHSA-38f8-5428-x5cv, GHSA-4mp9-239f-g9hg, GHSA-57rv-r2g8-2cj3, GHSA-6cqp-g7gg-8hr5, GHSA-6jqx-86gh-f27w, GHSA-84h7-rjj3-6jx4, GHSA-8c42-7qj2-3j46, GHSA-f6hv-jmp6-3vwv, GHSA-fghv-69vj-qj49, GHSA-gcjf-9mgh-3p7g, GHSA-hvcg-qmg6-jm4c, GHSA-jppx-w49h-x2qq, GHSA-m4cv-j2px-7723, GHSA-mvh2-crg5-v77c, GHSA-pwqr-wmgm-9rr8, GHSA-q4f6-jm68-57ww, GHSA-v8h7-rr48-vmmv, GHSA-xxqh-mfjm-7mv9
io.netty:netty-codec-http2@4.1.110.Final [build]: GHSA-563q-j3cm-6jxm, GHSA-5x3r-wrvg-rp6q, GHSA-93wv-jw9v-4972, GHSA-c2gf-v879-257j, GHSA-c69g-56f8-xwqj, GHSA-f6hv-jmp6-3vwv, GHSA-prj3-ccx8-p6x4, GHSA-w9fj-cfpg-grvv
io.netty:netty-common@4.1.110.Final [build]: GHSA-389x-839f-4rhx, GHSA-xq3w-v528-46rv
io.netty:netty-handler@4.1.110.Final [build]: GHSA-3qp7-7mw8-wx86, GHSA-4g8c-wm8x-jfhw, GHSA-c4c3-7fpv-j4q5, GHSA-c653-97m9-rcg9, GHSA-fccg-mwvh-qqg4, GHSA-x4gw-5cx5-pgmh
io.netty:netty-handler-proxy@4.1.110.Final [build]: GHSA-45q3-82m4-75jr
org.apache.commons:commons-compress@1.21 [build]: GHSA-4265-ccf5-phj5, GHSA-4g9r-vxhx-9pgx
org.bitbucket.b_c:jose4j@0.9.5 [build]: GHSA-3677-xxcr-wjqv
org.bouncycastle:bcpkix-jdk18on@1.79 [build]: GHSA-wg6q-6289-32hp
org.bouncycastle:bcprov-jdk18on@1.79 [build]: GHSA-574f-3g2m-x479, GHSA-9pwp-9qqc-pr26, GHSA-c3fc-8qff-9hwx, GHSA-cggx-vw4r-j93f, GHSA-p93r-85wp-75v3, GHSA-qp49-qgx5-5m26
org.jdom:jdom2@2.0.6 [build]: GHSA-2363-cqg2-863c
org.jetbrains.kotlin:kotlin-gradle-plugin@2.0.21 [build]: GHSA-r937-wjx7-w2jp
org.jetbrains.kotlin:kotlin-gradle-plugin@2.3.20 [build]: GHSA-r937-wjx7-w2jp
```

**Ограничения проверки.** Данные получены от OSV.dev в зафиксированное время. Области применения взяты из манифестов; собственные build-зависимости крейтов реестра в Cargo.lock не различимы, поэтому множество runtime может оказаться больше реального, но не меньше.

**Рекомендация.** Обновите инструменты в рамках планового обслуживания; в первую очередь пакеты, которые выполняются в CI с секретами или создают релизные артефакты.

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-71654 — atomic-polyfill 1.0.3: информационный бюллетень RUSTSEC-2023-0089 (unmaintained)

- Серьёзность: **Информационная** · Классификация: Рекомендация по улучшению · Уверенность: Низкая
- Затронутый актив: `dependency:crates.io/atomic-polyfill@1.0.3`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 11.8 / 100
- CVSS v3.1: неприменимо

OSV.dev отмечает RUSTSEC-2023-0089 для пакета crates.io atomic-polyfill версии 1.0.3 как информационный (unmaintained): atomic-polyfill is unmaintained. Уязвимости в нём нет; неподдерживаемый пакет не получит исправлений будущих уязвимостей.

**Возможные последствия.** Известной уязвимости нет. Исправления безопасности в будущем могут не выйти.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2023-0089
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2023-0089](https://osv.dev/vulnerability/RUSTSEC-2023-0089) · manifest · SHA-256 0fcfb6f26f61ecb982bc38b6d6f12db7c77d0fc40bf9353a089129368e765f0f_

```
{"id": "RUSTSEC-2023-0089", "aliases": [], "modified": "2025-04-29T08:31:10Z", "summary": "atomic-polyfill is unmaintained", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные получены от OSV.dev в зафиксированное время.

**Рекомендация.** Запланируйте переход на поддерживаемую альтернативу или зафиксируйте решение оставить пакет.

**Повторная проверка.** Повторите сканирование зависимостей после изменения.

### QSI-2026-71655 — bincode 2.0.1: информационный бюллетень RUSTSEC-2025-0141 (unmaintained)

- Серьёзность: **Информационная** · Классификация: Рекомендация по улучшению · Уверенность: Низкая
- Затронутый актив: `dependency:crates.io/bincode@2.0.1`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 11.8 / 100
- CVSS v3.1: неприменимо

OSV.dev отмечает RUSTSEC-2025-0141 для пакета crates.io bincode версии 2.0.1 как информационный (unmaintained): Bincode is unmaintained. Уязвимости в нём нет; неподдерживаемый пакет не получит исправлений будущих уязвимостей.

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

### QSI-2026-71656 — chrono 0.4.45: информационный бюллетень RUSTSEC-2026-0543 (unmaintained)

- Серьёзность: **Информационная** · Классификация: Рекомендация по улучшению · Уверенность: Низкая
- Затронутый актив: `dependency:crates.io/chrono@0.4.45`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 11.8 / 100
- CVSS v3.1: неприменимо

OSV.dev отмечает RUSTSEC-2026-0543 для пакета crates.io chrono версии 0.4.45 как информационный (unmaintained): chrono is unmaintained. Уязвимости в нём нет; неподдерживаемый пакет не получит исправлений будущих уязвимостей.

**Возможные последствия.** Известной уязвимости нет. Исправления безопасности в будущем могут не выйти.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0543
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0543](https://osv.dev/vulnerability/RUSTSEC-2026-0543) · manifest · SHA-256 37d2d647609cf3ea819b650afa04f4f974a83c89d3c0613ec3b45f6d0e14c207_

```
{"id": "RUSTSEC-2026-0543", "aliases": [], "modified": "2026-11-17T10:15:02.344223779Z", "summary": "chrono is unmaintained", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные получены от OSV.dev в зафиксированное время.

**Рекомендация.** Запланируйте переход на поддерживаемую альтернативу или зафиксируйте решение оставить пакет.

**Повторная проверка.** Повторите сканирование зависимостей после изменения.

### QSI-2026-71669 — humantime 2.4.0: информационный бюллетень RUSTSEC-2026-0542 (unmaintained)

- Серьёзность: **Информационная** · Классификация: Рекомендация по улучшению · Уверенность: Низкая
- Затронутый актив: `dependency:crates.io/humantime@2.4.0`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
- Балл приоритета: 11.8 / 100
- CVSS v3.1: неприменимо

OSV.dev отмечает RUSTSEC-2026-0542 для пакета crates.io humantime версии 2.4.0 как информационный (unmaintained): humantime is unmaintained. Уязвимости в нём нет; неподдерживаемый пакет не получит исправлений будущих уязвимостей.

**Возможные последствия.** Известной уязвимости нет. Исправления безопасности в будущем могут не выйти.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/RUSTSEC-2026-0542
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev RUSTSEC-2026-0542](https://osv.dev/vulnerability/RUSTSEC-2026-0542) · manifest · SHA-256 ee8b8d4a57dd7eb8c929b68753d3fabaa36d6a628553ce427448fc30ef9528b2_

```
{"id": "RUSTSEC-2026-0542", "aliases": [], "modified": "2026-12-23T10:15:02.839837533Z", "summary": "humantime is unmaintained", "severity": null, "declared_in_manifest": false}
```

**Ограничения проверки.** Данные получены от OSV.dev в зафиксированное время.

**Рекомендация.** Запланируйте переход на поддерживаемую альтернативу или зафиксируйте решение оставить пакет.

**Повторная проверка.** Повторите сканирование зависимостей после изменения.

### QSI-2026-71671 — paste 1.0.15: информационный бюллетень RUSTSEC-2024-0436 (unmaintained)

- Серьёзность: **Информационная** · Классификация: Рекомендация по улучшению · Уверенность: Низкая
- Затронутый актив: `dependency:crates.io/paste@1.0.15`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.57.0 · 2026-12-24 20:05 UTC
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
| **подпись транзакций и сообщений** | RedDSA (5) | QSI-2026-71651 | Следите за постквантовыми планами каждой сети, не используйте открытые ключи повторно и держите подписание готовым к постквантовым схемам по мере их принятия сетями |

_Роль определяется по путям файлов, именам функций и коду вокруг совпадений; проверка её подтверждает. Сначала — ключи корня доверия и обёрнутые ключи: их трудно заменить или можно записать уже сегодня._
Анкета готовности для проекта не заполнялась.

### Квантовые алгоритмы, значимые для этой инвентаризации

| Квантовый алгоритм | Действие | Модель атаки | Алгоритмы из инвентаризации (строк) | Что это значит для аудита |
|---|---|---|---|---|
| Алгоритм Шора — факторизация | взламывает | Q1 | RSA (2) | Взламывает RSA при любой длине ключа: более длинный модуль лишь полиномиально повышает стоимость. Планируйте переход на ML-KEM (или гибрид) для установления ключей и ML-DSA / SLH-DSA для подписей; начинайте с ключей, защищающих данные, которые должны оставаться конфиденциальными годами («собери сейчас — расшифруй потом»), и с долгоживущих подписей. |
| Алгоритм Шора — дискретный логарифм на эллиптических кривых | взламывает | Q1 | RedDSA (5) | Ключи на эллиптических кривых, по оценкам, падут раньше ключей RSA сопоставимой классической стойкости. В блокчейнах первыми под угрозой монеты, чей открытый ключ уже опубликован (повторно используемые адреса, выходы pay-to-public-key и Taproot); планируйте переход на постквантовые подписи и до этого избегайте повторного использования ключей. |
| Алгоритм Гровера — поиск ключа и прообразов | ослабляет (более длинные ключи восстанавливают запас) | Q1 | SHA-1 (1) | Не взлом. Ключи 256 бит (AES-256, ChaCha20) сохраняют хороший запас; AES-128 соответствует категории 1 NIST, но некоторые регуляторы требуют 256-битных ключей в квантово-устойчивых системах (см. запись AES-128). Для долгоживущих данных предпочитайте 256-битные ключи; 256-битные хеши для стойкости к прообразам менять не нужно. |
| Брассар–Хойер–Тапп — поиск коллизий | ослабляет (более длинные ключи восстанавливают запас) | Q1 | SHA-1 (1) | 256-битные хеши (SHA-256, SHA3-256) остаются достаточными по стойкости к коллизиям; 160-битные хеши слабы уже классически (коллизии SHA-1 практичны). Где нужны категории NIST 4–5, используйте хеши на 384/512 бит. |

_Действие: взламывает — алгоритм нужно заменить; ослабляет — более длинные ключи или выходы восстанавливают запас; учтено в стандартных параметрах — при стандартных наборах действий не требуется; только при суперпозиционных запросах — к обычному применению неприменимо._


### CNSA 2.0 АНБ и эта инвентаризация

**Пока не CNSA 2.0. Строки инвентаризации: вне набора — 8.**

| Алгоритм (набор параметров) | Строк | Что требует CNSA 2.0 |
|---|---|---|
| **Не входит в CNSA 2.0** | | |
| RedDSA | 5 | ML-DSA-87 (для подписи ПО и прошивок — LMS или XMSS) |
| RSA (RSA-2048) | 2 | ML-DSA-87 там, где это подпись (для ПО и прошивок — LMS или XMSS), ML-KEM-1024 там, где это шифрование |
| SHA-1 | 1 | SHA-384 или SHA-512 |

_Не оценивались: строк видов, для которых в наборе нет алгоритма (режимы, хеширование паролей, протоколы, форматы, системы доказательств), — 0; строк библиотек — 40: CNSA 2.0 оценивает алгоритмы, а не пакеты; строк, не сопоставленных с реестром, — 0._

**Названо в рекомендации АНБ от 2 декабря 2026.** В инвентаризации нет строк тех видов, что названы в рекомендации.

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
- osv_advisories: 2 package(s) are built from git repositories (forks or unreleased code), so registry advisories were not looked up for them: ur, ur-registry
- bn254: the map of what rests on the BN254 curve is not part of a public report, whether or not the project uses the curve; it is made for the project itself and given to it on request

## 10. План устранения проблем / Приоритеты на 30, 60 и 90 дней

### 30 дн.

| Приоритет | ID | Действие | Тип | Условие закрытия |
|---|---|---|---|---|
| P2 | QSI-2026-71672 | Обновите rsa до исправленной версии (0.10.0). | устранение первопричины | Сканирование зависимостей больше не сообщает GHSA-c38w-74pg-36hr (CVE-2023-49092, RUSTSEC-2023-0071). |
| P2 | QSI-2026-71674 | Обновите rustls до исправленной версии (0.23.45). | устранение первопричины | Сканирование зависимостей больше не сообщает GHSA-2mjx-qc3c-rqvc (CVE-2026-123613, RUSTSEC-2026-0285). |
| P2 | QSI-2026-71675 | Обновите rustls до исправленной версии (0.23.46, 0.24.0-dev.2). | устранение первопричины | Сканирование зависимостей больше не сообщает GHSA-c8m5-c952-6cm4 (CVE-2026-123609, RUSTSEC-2026-0346). |
| P2 | QSI-2026-71677 | Обновите rustls до исправленной версии (0.23.46, 0.24.0-dev.2). | устранение первопричины | Сканирование зависимостей больше не сообщает GHSA-w44r-93j7-qv28 (CVE-2026-123611, RUSTSEC-2026-0349). |
| P2 | QSI-2026-71676 | Обновите rustls до исправленной версии (0.23.46, 0.24.0-dev.2). | устранение первопричины | Сканирование зависимостей больше не сообщает GHSA-h2v8-394m-p7vv (CVE-2026-123610, RUSTSEC-2026-0348). |
### 60 дн.

| Приоритет | ID | Действие | Тип | Условие закрытия |
|---|---|---|---|---|
| P3 | QSI-2026-71650 | Проверьте каждое использование SHA-1 в backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/ext/FileExt.kt; замените влияющие на безопасность на SHA-256 или функцию хеширования паролей. | устранение первопричины | Не осталось использований SHA-1, влияющих на безопасность. |
| P3 | QSI-2026-71657 | Разберите RUSTSEC-2026-0387; при необходимости обновите crypto-bigint до исправленной версии (0.7.6). | устранение первопричины | Сканирование больше не сообщает RUSTSEC-2026-0387 или результат разбора записан. |
| P3 | QSI-2026-71658 | Разберите RUSTSEC-2026-0620; при необходимости обновите curve25519-dalek до исправленной версии (5.1.0). | устранение первопричины | Сканирование больше не сообщает RUSTSEC-2026-0620 или результат разбора записан. |
| P3 | QSI-2026-71659 | Разберите RUSTSEC-2026-0258; при необходимости обновите h2 до исправленной версии (0.4.16). | устранение первопричины | Сканирование больше не сообщает RUSTSEC-2026-0258 или результат разбора записан. |
| P3 | QSI-2026-71660 | Разберите RUSTSEC-2026-0574; при необходимости обновите heapless до исправленной версии (0.9.4). | устранение первопричины | Сканирование больше не сообщает RUSTSEC-2026-0574 или результат разбора записан. |
| P3 | QSI-2026-71661 | Разберите RUSTSEC-2026-0575; при необходимости обновите heapless до исправленной версии (0.9.4). | устранение первопричины | Сканирование больше не сообщает RUSTSEC-2026-0575 или результат разбора записан. |
| P3 | QSI-2026-71662 | Разберите RUSTSEC-2026-0576; при необходимости обновите heapless до исправленной версии (0.9.4). | устранение первопричины | Сканирование больше не сообщает RUSTSEC-2026-0576 или результат разбора записан. |
| P3 | QSI-2026-71663 | Разберите RUSTSEC-2026-0577; при необходимости обновите heapless до исправленной версии (0.9.4). | устранение первопричины | Сканирование больше не сообщает RUSTSEC-2026-0577 или результат разбора записан. |
| P3 | QSI-2026-71664 | Разберите RUSTSEC-2026-0578; при необходимости обновите heapless до исправленной версии (0.9.4). | устранение первопричины | Сканирование больше не сообщает RUSTSEC-2026-0578 или результат разбора записан. |
| P3 | QSI-2026-71665 | Разберите RUSTSEC-2026-0579; при необходимости обновите heapless до исправленной версии (0.9.4). | устранение первопричины | Сканирование больше не сообщает RUSTSEC-2026-0579 или результат разбора записан. |
| P3 | QSI-2026-71666 | Разберите RUSTSEC-2026-0580; при необходимости обновите heapless до исправленной версии (0.9.4). | устранение первопричины | Сканирование больше не сообщает RUSTSEC-2026-0580 или результат разбора записан. |
| P3 | QSI-2026-71667 | Разберите RUSTSEC-2026-0581; при необходимости обновите heapless до исправленной версии (0.9.4). | устранение первопричины | Сканирование больше не сообщает RUSTSEC-2026-0581 или результат разбора записан. |
| P3 | QSI-2026-71668 | Разберите RUSTSEC-2026-0582; при необходимости обновите heapless до исправленной версии (0.9.4). | устранение первопричины | Сканирование больше не сообщает RUSTSEC-2026-0582 или результат разбора записан. |
| P3 | QSI-2026-71670 | Разберите RUSTSEC-2026-0459 (CVE-2026-119375); при необходимости обновите libsqlite3-sys до исправленной версии (0.39.0). | устранение первопричины | Сканирование больше не сообщает RUSTSEC-2026-0459 (CVE-2026-119375) или результат разбора записан. |
| P3 | QSI-2026-71673 | Разберите RUSTSEC-2026-0486; при необходимости обновите rustix до исправленной версии (1.1.6). | устранение первопричины | Сканирование больше не сообщает RUSTSEC-2026-0486 или результат разбора записан. |
| P3 | QSI-2026-71678 | Разберите RUSTSEC-2026-0382 (CVE-2026-111943); при необходимости обновите rustls-webpki до исправленной версии (0.103.16, 0.104.0-alpha.8). | устранение первопричины | Сканирование больше не сообщает RUSTSEC-2026-0382 (CVE-2026-111943) или результат разбора записан. |
| P3 | QSI-2026-71679 | Разберите RUSTSEC-2026-0649; при необходимости обновите serde_json до исправленной версии (1.0.157). | устранение первопричины | Сканирование больше не сообщает RUSTSEC-2026-0649 или результат разбора записан. |
| P3 | QSI-2026-71680 | Разберите RUSTSEC-2026-0650; при необходимости обновите serde_json до исправленной версии (1.0.157). | устранение первопричины | Сканирование больше не сообщает RUSTSEC-2026-0650 или результат разбора записан. |
| P3 | QSI-2026-71681 | Разберите RUSTSEC-2026-0659; при необходимости обновите serde_json до исправленной версии (1.0.156). | устранение первопричины | Сканирование больше не сообщает RUSTSEC-2026-0659 или результат разбора записан. |
| P3 | QSI-2026-71682 | Разберите RUSTSEC-2026-0386; при необходимости обновите tokio до исправленной версии (1.51.6, 1.53.3). | устранение первопричины | Сканирование больше не сообщает RUSTSEC-2026-0386 или результат разбора записан. |
| P3 | QSI-2026-71683 | Разберите RUSTSEC-2026-0381 (CVE-2026-111943); при необходимости обновите webpki-roots до исправленной версии (0.26.11, 1.0.10). | устранение первопричины | Сканирование больше не сообщает RUSTSEC-2026-0381 (CVE-2026-111943) или результат разбора записан. |
| P3 | QSI-2026-71684 | Разберите RUSTSEC-2026-0391; при необходимости обновите zstd до исправленной версии (0.13.4, 0.14.3). | устранение первопричины | Сканирование больше не сообщает RUSTSEC-2026-0391 или результат разбора записан. |
| P3 | QSI-2026-71685 | Разберите RUSTSEC-2026-0395; при необходимости обновите zstd-safe до исправленной версии (7.4.0, 8.2.0). | устранение первопричины | Сканирование больше не сообщает RUSTSEC-2026-0395 или результат разбора записан. |
| P3 | QSI-2026-71686 | Разберите RUSTSEC-2026-0396; при необходимости обновите zstd-safe до исправленной версии (7.4.0, 8.2.0). | устранение первопричины | Сканирование больше не сообщает RUSTSEC-2026-0396 или результат разбора записан. |
| P3 | QSI-2026-71687 | Разберите RUSTSEC-2026-0397; при необходимости обновите zstd-safe до исправленной версии (7.4.0, 8.2.0). | устранение первопричины | Сканирование больше не сообщает RUSTSEC-2026-0397 или результат разбора записан. |
| P3 | QSI-2026-71688 | Разберите RUSTSEC-2026-0398; при необходимости обновите zstd-safe до исправленной версии (7.4.0, 8.2.0). | устранение первопричины | Сканирование больше не сообщает RUSTSEC-2026-0398 или результат разбора записан. |
| P3 | QSI-2026-71689 | Разберите RUSTSEC-2026-0399; при необходимости обновите zstd-safe до исправленной версии (7.4.0, 8.2.0). | устранение первопричины | Сканирование больше не сообщает RUSTSEC-2026-0399 или результат разбора записан. |
| P3 | QSI-2026-71690 | Разберите RUSTSEC-2026-0400; при необходимости обновите zstd-safe до исправленной версии (7.4.0, 8.2.0). | устранение первопричины | Сканирование больше не сообщает RUSTSEC-2026-0400 или результат разбора записан. |
| P3 | QSI-2026-71691 | Разберите RUSTSEC-2026-0401; при необходимости обновите zstd-safe до исправленной версии (7.4.0, 8.2.0). | устранение первопричины | Сканирование больше не сообщает RUSTSEC-2026-0401 или результат разбора записан. |
| P3 | QSI-2026-71692 | Разберите RUSTSEC-2026-0402; при необходимости обновите zstd-safe до исправленной версии (7.4.0, 8.2.0). | устранение первопричины | Сканирование больше не сообщает RUSTSEC-2026-0402 или результат разбора записан. |
| P3 | QSI-2026-71693 | Разберите RUSTSEC-2026-0403; при необходимости обновите zstd-safe до исправленной версии (7.4.0, 8.2.0). | устранение первопричины | Сканирование больше не сообщает RUSTSEC-2026-0403 или результат разбора записан. |
| P3 | QSI-2026-71694 | Разберите RUSTSEC-2026-0404; при необходимости обновите zstd-safe до исправленной версии (7.4.0, 8.2.0). | устранение первопричины | Сканирование больше не сообщает RUSTSEC-2026-0404 или результат разбора записан. |
| P3 | QSI-2026-71695 | Разберите RUSTSEC-2026-0405; при необходимости обновите zstd-safe до исправленной версии (7.4.0, 8.2.0). | устранение первопричины | Сканирование больше не сообщает RUSTSEC-2026-0405 или результат разбора записан. |
| P3 | QSI-2026-71696 | Разберите RUSTSEC-2026-0406; при необходимости обновите zstd-safe до исправленной версии (7.4.0, 8.2.0). | устранение первопричины | Сканирование больше не сообщает RUSTSEC-2026-0406 или результат разбора записан. |
| P3 | QSI-2026-71697 | Разберите RUSTSEC-2026-0410; при необходимости обновите zstd-sys до исправленной версии (2.1.2). | устранение первопричины | Сканирование больше не сообщает RUSTSEC-2026-0410 или результат разбора записан. |
### 90 дн.

| Приоритет | ID | Действие | Тип | Условие закрытия |
|---|---|---|---|---|
| P3 | QSI-2026-71652 | Внесите RSA (file:responsible_disclosure.md) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-71651 | Внесите RedDSA (исходный код) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P4 | QSI-2026-71652 | Запланируйте переход с RSA на ML-DSA (FIPS 204) там, где это подпись, или ML-KEM (FIPS 203) там, где это шифрование, — в гибридной форме, где это поддерживает экосистема; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь RSA только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-71651 | Запланируйте переход с RedDSA на постквантовую схему подписи, которую примет сеть или протокол; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь RedDSA только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-71653 | В контрактах принимайте подпись одним значением bytes и оставляйте проверку счёту или зарегистрированному проверяющему контракту (ERC-1271, ERC-7913). В базах и интерфейсах храните рядом с каждой подписью и каждым ключом название алгоритма, а предел длины задайте под самую большую схему, которую готовы принять. В коде берите длину по идентификатору алгоритма. Того же просят цели Circle от декабря 2026 года: проверка, которая принимает любой одобренный алгоритм, ключи и подписи с указанием схемы. | устранение первопричины | Повторно просканируйте код и проверьте места вызова из доказательства. |
| P4 | QSI-2026-71698 | Обновите зависимости разработки и сборки из доказательства. | устранение первопричины | Сканирование не сообщает бюллетеней для пакетов инструментов, либо оставшиеся зафиксированы. |
| P4 | QSI-2026-71654 | Замените atomic-polyfill поддерживаемой альтернативой или зафиксируйте, почему он остаётся. | устранение первопричины | atomic-polyfill заменён или решение зафиксировано. |
| P4 | QSI-2026-71655 | Замените bincode поддерживаемой альтернативой или зафиксируйте, почему он остаётся. | устранение первопричины | bincode заменён или решение зафиксировано. |
| P4 | QSI-2026-71656 | Замените chrono поддерживаемой альтернативой или зафиксируйте, почему он остаётся. | устранение первопричины | chrono заменён или решение зафиксировано. |
| P4 | QSI-2026-71669 | Замените humantime поддерживаемой альтернативой или зафиксируйте, почему он остаётся. | устранение первопричины | humantime заменён или решение зафиксировано. |
| P4 | QSI-2026-71671 | Замените paste поддерживаемой альтернативой или зафиксируйте, почему он остаётся. | устранение первопричины | paste заменён или решение зафиксировано. |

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
9. Circle — Post-Quantum Readiness Targets: 31 March 2027 for its most sensitive keys; verification that accepts any approved algorithm instead of a single hard-coded one, keys and signatures tagged with the scheme they use, a controlled way to add verifiers — Circle. <https://www.circle.com/blog/circles-post-quantum-readiness-targets> (published 2026-12-14; asks the ecosystem to aim for the same date)
10. Common Vulnerability Scoring System v3.1: Specification Document — FIRST. <https://www.first.org/cvss/v3.1/specification-document> (final)
11. D. J. Bernstein — Cost analysis of hash collisions: Will quantum computers make SHARCS obsolete? (2009) — cr.yp.to. <https://cr.yp.to/hash/collisioncost-20090823.pdf> (paper dated 2009-08-23)
12. D. Litinski — How to compute a 256-bit elliptic curve private key with only 50 million Toffoli gates (arXiv:2306.08585) — arXiv. <https://arxiv.org/abs/2306.08585> (preprint (2023-06-14): 6000 modules × 1152 physical qubits, one key per 10 minutes under its architecture assumptions)
13. ERC-1271 — Standard Signature Validation Method for Contracts — Ethereum Improvement Proposals. <https://eips.ethereum.org/EIPS/eip-1271> (Final)
14. ERC-7913 — Signature Verifiers (keys of any length without an address, verifier || key) — Ethereum Improvement Proposals. <https://eips.ethereum.org/EIPS/eip-7913> (Final)
15. F. Valsorda — What to Make of the NSA Advisory — words.filippo.io. <https://words.filippo.io/nsa-advisory/> (expert reading of 2026-12-02 (re-affirmed 2026-12-04) that quotes the advisory: 256-bit elliptic curves (P-256, Curve25519/X25519/Ed25519) are likely broken or much weaker than thought; RSA and P-384 an interim; ML-KEM and ML-DSA fine. An interpretation: NSA has not named the affected algorithms)
16. FIPS 203 — Module-Lattice-Based Key-Encapsulation Mechanism Standard (ML-KEM) — NIST. <https://csrc.nist.gov/pubs/fips/203/final> (final (August 2024))
17. FIPS 204 — Module-Lattice-Based Digital Signature Standard (ML-DSA) — NIST. <https://csrc.nist.gov/pubs/fips/204/final> (final (August 2024))
18. FIPS 205 — Stateless Hash-Based Digital Signature Standard (SLH-DSA) — NIST. <https://csrc.nist.gov/pubs/fips/205/final> (final (August 2024))
19. G. Brassard, P. Høyer, A. Tapp — Quantum Algorithm for the Collision Problem (LATIN '98; arXiv:quant-ph/9705002) — Springer / arXiv. <https://arxiv.org/abs/quant-ph/9705002> (peer-reviewed article: collisions of r-to-one functions in O((N/r)^{1/3}) expected evaluations)
20. J. Proos, C. Zalka — Shor's discrete logarithm quantum algorithm for elliptic curves (Quantum Inf. Comput. 3(4), 2003; arXiv:quant-ph/0301141) — Quantum Information & Computation. <https://doi.org/10.26421/QIC3.4-3> (peer-reviewed article)
21. L. K. Grover — A fast quantum mechanical algorithm for database search (STOC 1996) — ACM. <https://doi.org/10.1145/237814.237866> (peer-reviewed article)
22. M. Amy et al. — Estimating the cost of generic quantum pre-image attacks on SHA-2 and SHA-3 (SAC 2016; arXiv:1603.09383) — Springer / arXiv. <https://arxiv.org/abs/1603.09383> (peer-reviewed article: SHA-256 about 2^153.8 surface-code cycles on 2^12.6 logical qubits; SHA3-256 about 2^146.5 cycles on 2^20)
23. M. Cain et al. — Shor's algorithm is possible with as few as 10,000 reconfigurable atomic qubits (arXiv:2603.28627) — arXiv. <https://arxiv.org/abs/2603.28627> (preprint (2026-03-30): P-256 in a few days with 26,000 physical neutral-atom qubits; RSA-2048 one to two orders of magnitude longer)
24. M. Jenkins, A. Becker — CNSA Suite 2.0 Profile for Certificates and Certificate Revocation Lists (draft-jenkins-cnsa2-pkix-profile-08) — IETF Internet-Draft by NSA's Center for Cybersecurity Standards. <https://datatracker.ietf.org/doc/draft-jenkins-cnsa2-pkix-profile/> (Informational draft, revision 08 of 2026-12-02; read 2026-12-04. NSA selected ML-DSA-87 and ML-KEM-1024 from NIST's post-quantum standards; with SHA-384 (preferred) or SHA-512, AES-256 and LMS/XMSS they make up CNSA 2.0. Certificates are signed with ML-DSA-87; HashML-DSA is not permitted.)
25. M. Mosca — Cybersecurity in an Era with Quantum Computers: Will We Be Ready? (IEEE Security & Privacy, 2018) — IEEE. <https://doi.org/10.1109/MSP.2018.3761723> (peer-reviewed article; source of the x + y > z migration inequality)
26. M. Roetteler, M. Naehrig, K. Svore, K. Lauter — Quantum resource estimates for computing elliptic curve discrete logarithms (ASIACRYPT 2017) — IACR / arXiv. <https://arxiv.org/abs/1706.06752> (peer-reviewed article: at most 9n + 2⌈log2 n⌉ + 10 qubits and 448 n^3 log2 n + 4090 n^3 Toffoli gates)
27. NIAP Policy Letter #33 — CNSA transition for Common Criteria evaluations — National Information Assurance Partnership (NIAP). <https://www.niap-ccevs.org/Policy/policy-ltr-33.pdf> (as summarised by atsec on 2026-09-04 (QSI could not fetch the letter): from 2027-01-01 NIAP accepts into evaluation only products at least CNSA 1.0 compliant (non-compliant ones not posted after 2027-07-01); from 2028-01-01 only products CNSA 2.0 compliant for every cryptographic function (non-compliant ones not posted after 2029-01-01))
28. NIST IR 8547 — Transition to Post-Quantum Cryptography Standards — NIST. <https://csrc.nist.gov/pubs/ir/8547/final> (final (2026-10-27; the initial public draft of November 2024 is obsoleted). Tables 2 and 4: ECDSA, EdDSA and RSA signatures, finite-field and elliptic-curve DH and MQV, and RSA key establishment are deprecated after 2030 and disallowed after 2035 at every key size — the draft deprecated only the 112-bit level. A composite (hybrid) key establishment stays FIPS 140-validatable while one input comes from an approved scheme. Repeats the federal deadlines of OMB M-26-15: post-quantum key establishment by 2030-12-31 and signatures by 2031-12-31 for high value assets and high impact systems)
29. NIST SP 800-131A Rev. 2 — Transitioning the Use of Cryptographic Algorithms and Key Lengths — NIST. <https://csrc.nist.gov/pubs/sp/800/131/a/r2/final> (final (2019))
30. NIST — Post-Quantum Cryptography Standardization: Evaluation Criteria, Security (Call for Proposals, Section 4.A.5) — NIST. <https://csrc.nist.gov/Projects/Post-Quantum-Cryptography/Post-Quantum-Cryptography-Standardization/Evaluation-Criteria/Security-(Evaluation-Criteria)> (security categories: AES-128 key search 2^170/MAXDEPTH quantum gates, AES-192 2^233/MAXDEPTH, AES-256 2^298/MAXDEPTH; MAXDEPTH 2^40–2^96)
31. NSA — Announcing the Commercial National Security Algorithm Suite 2.0 (U/OO/194427-22, PP-22-1338, Ver. 1.0) — NSA. <https://media.defense.gov/2025/May/30/2003728741/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS.PDF> (cybersecurity advisory for U.S. National Security Systems; the file at this 2025 address carries the September 2022 Ver. 1.0 text (PP-22-1338). Read in full on 2026-12-07 from a copy the owner saved (automated download is refused). Table IV: AES-256, CRYSTALS-Kyber and -Dilithium at Level V (now ML-KEM-1024 and ML-DSA-87), SHA-384 or SHA-512, and LMS and XMSS for signing firmware and software ('All parameters approved for all classification levels', LMS 'SHA256/192 recommended'; 'all NIST SP 800-208 algorithms are approved for this use case', with SP 800-208's state management and signing in hardware; the FAQ v2.2 of October 2026 narrows this: 'The multi-tree algorithms HSS and XMSSMT are not allowed'). Table V, CNSA 1.0: AES-256, ECDH and ECDSA over P-384, SHA-384, DH and RSA with a 3072-bit minimum modulus. Per-category transition dates (signing 2025/2030; browsers, servers and cloud 2025/2033; networking 2026/2030; operating systems 2027/2033; niche equipment 2030/2033; custom and legacy replaced by 2033; complete by 2035), which CNSS Policy 15 of 2025 overtakes: CNSA 2.0 mandated by 31 December 2031 (FAQ v2.2). Footnote 1: hybrid solutions 'may be allowed or required due to protocol standards, product availability, or interoperability requirements', but CNSA 2.0 algorithms become mandatory to select. 'Using any cryptographic algorithms the National Manager did not approve is generally not allowed, and requires a waiver.')
32. NSA — Immediate Actions to Push Toward Post-Quantum (Cybersecurity Advisory PP-26-4956) — NSA. <https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF> (cybersecurity advisory of 2026-12-02 for National Security Systems, the Department of War and the Defense Industrial Base, cleared for broad release. Six actions: inventory; TLS 1.3 with post-quantum settings ('If needing a hybrid key exchange, configure according to IETF RFC 10024'); CAs and roots for the new algorithms ('RSA 3K or P-384 as the base size for roots', 2K only for legacy support); re-issued certificates, PKI and code signing; vendor updates; isolation and traffic monitoring, with CNSA 1.0 as the interim where CNSA 2.0 cannot run yet. The inventory is to flag 'algorithms not approved in CNSA 2.0 or CNSA 1.0 (e.g., DSA, elliptic curves other than P-384 or P-521 for ECDH or ECDSA, EdDSA, deprecated Diffie-Hellman groups, pairing-based cryptography)', and weaker curves and 'deprecated DH options (e.g., IKE groups 22-24)' are to be removed from preferences. Names no affected algorithm. Its appendix repeats CNSS Policy 15's tables: CNSA 2.0 (ML-DSA-87 'in any use case, including signing firmware and software'; LMS and XMSS; SHA3-384 or SHA3-512 'for internal hardware functionality only') and CNSA 1.0 (ECDH and ECDSA over P-384 only). Read in full on 2026-12-07 from a copy the owner saved (automated download is refused).)
33. NSA — NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems — NSA. <https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/> (press release of 2026-12-02, read 2026-12-07: 'Frontier SI companies have engaged with the U.S. government to responsibly disclose recent discoveries that impact the security of some cryptographic systems currently in use'; firmware signatures and hardware roots of trust first; CNSA 2.0 in acquisitions; inventory, assess risk, triage and implement)
34. NSA — The Commercial National Security Algorithm Suite 2.0 and Quantum Computing FAQ (Ver. 2.2, U/OO/6072712-26, PP-26-3194) — NSA. <https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0__FAQ_v2.2.PDF> (October 2026 (PDF dated 2026-10-13), the version NSA's advisory of 2026-12-02 cites; read in full on 2026-12-07 from a copy the owner saved (automated download is refused). Only single-tree LMS and XMSS ('The multi-tree algorithms HSS and XMSSMT are not allowed'), LMS SHA-256/192 preferred, signers CMVP-validated, verifiers CAVP; SLH-DSA 'not approved for any use in NSS'; validated ML-DSA for all signing uses, HashML-DSA not allowed, external mu fine; SHA3-384/512 only for integrity checks inside hardware, SHA-3 and SHAKE not general-purpose; no FN-DSA, no Ascon; hybrids not required, and NSS PKI without composite certificates. CNSS Policy 15's dates: new acquisitions CNSA 2.0 from 1 January 2027, no new product with a non-quantum-resistant burned-in root of trust from 2027, NIAP archiving from late 2027, equipment that cannot support CNSA 2.0 phased out by 31 December 2030, CNSA 2.0 mandated by 31 December 2031. Cryptocurrencies are 'typically not considered NSS' and 'may choose whether to follow NSA public guidance'.)
35. OSV advisory GHSA-2mjx-qc3c-rqvc — OSV.dev. <https://osv.dev/vulnerability/GHSA-2mjx-qc3c-rqvc> (modified 2026-11-08T10:55:54.395419388Z)
36. OSV advisory GHSA-c38w-74pg-36hr — OSV.dev. <https://osv.dev/vulnerability/GHSA-c38w-74pg-36hr> (modified 2026-12-04T17:15:06.821816299Z)
37. OSV advisory GHSA-c8m5-c952-6cm4 — OSV.dev. <https://osv.dev/vulnerability/GHSA-c8m5-c952-6cm4> (modified 2026-11-08T10:55:36.514447652Z)
38. OSV advisory GHSA-h2v8-394m-p7vv — OSV.dev. <https://osv.dev/vulnerability/GHSA-h2v8-394m-p7vv> (modified 2026-11-08T10:55:59.261359726Z)
39. OSV advisory GHSA-w44r-93j7-qv28 — OSV.dev. <https://osv.dev/vulnerability/GHSA-w44r-93j7-qv28> (modified 2026-11-08T10:55:46.312019109Z)
40. OSV advisory RUSTSEC-2023-0089 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2023-0089> (modified 2025-04-29T08:31:10Z)
41. OSV advisory RUSTSEC-2024-0436 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2024-0436> (modified 2026-01-27T22:03:15.694766Z)
42. OSV advisory RUSTSEC-2025-0141 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2025-0141> (modified 2026-01-16T11:07:28.867553Z)
43. OSV advisory RUSTSEC-2026-0258 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0258> (modified 2026-10-12T18:00:10.934581734Z)
44. OSV advisory RUSTSEC-2026-0381 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0381> (modified 2026-10-29T10:55:54.096394276Z)
45. OSV advisory RUSTSEC-2026-0382 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0382> (modified 2026-10-29T10:55:54.096394276Z)
46. OSV advisory RUSTSEC-2026-0386 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0386> (modified 2026-10-23T14:45:03.847864944Z)
47. OSV advisory RUSTSEC-2026-0387 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0387> (modified 2026-12-04T13:45:02.302441111Z)
48. OSV advisory RUSTSEC-2026-0391 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0391> (modified 2026-11-02T09:30:03.590733846Z)
49. OSV advisory RUSTSEC-2026-0395 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0395> (modified 2026-11-02T09:30:03.420559993Z)
50. OSV advisory RUSTSEC-2026-0396 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0396> (modified 2026-11-02T09:30:03.400899521Z)
51. OSV advisory RUSTSEC-2026-0397 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0397> (modified 2026-11-02T09:30:03.445177143Z)
52. OSV advisory RUSTSEC-2026-0398 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0398> (modified 2026-11-02T09:30:03.419709171Z)
53. OSV advisory RUSTSEC-2026-0399 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0399> (modified 2026-11-02T09:30:03.328955732Z)
54. OSV advisory RUSTSEC-2026-0400 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0400> (modified 2026-11-02T09:30:03.428341570Z)
55. OSV advisory RUSTSEC-2026-0401 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0401> (modified 2026-11-02T09:30:03.353698025Z)
56. OSV advisory RUSTSEC-2026-0402 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0402> (modified 2026-11-02T09:30:04.162155944Z)
57. OSV advisory RUSTSEC-2026-0403 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0403> (modified 2026-11-02T09:30:04.136442771Z)
58. OSV advisory RUSTSEC-2026-0404 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0404> (modified 2026-11-02T09:30:04.168804805Z)
59. OSV advisory RUSTSEC-2026-0405 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0405> (modified 2026-11-02T09:30:03.399517581Z)
60. OSV advisory RUSTSEC-2026-0406 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0406> (modified 2026-11-02T09:30:03.591194710Z)
61. OSV advisory RUSTSEC-2026-0410 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0410> (modified 2026-10-26T14:00:05.788985783Z)
62. OSV advisory RUSTSEC-2026-0459 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0459> (modified 2026-11-17T13:41:05.770775012Z)
63. OSV advisory RUSTSEC-2026-0486 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0486> (modified 2026-11-11T08:45:02.466292839Z)
64. OSV advisory RUSTSEC-2026-0542 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0542> (modified 2026-12-23T10:15:02.839837533Z)
65. OSV advisory RUSTSEC-2026-0543 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0543> (modified 2026-11-17T10:15:02.344223779Z)
66. OSV advisory RUSTSEC-2026-0574 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0574> (modified 2026-11-19T09:00:03.915405109Z)
67. OSV advisory RUSTSEC-2026-0575 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0575> (modified 2026-11-19T09:00:04.331392862Z)
68. OSV advisory RUSTSEC-2026-0576 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0576> (modified 2026-11-19T09:00:03.918246184Z)
69. OSV advisory RUSTSEC-2026-0577 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0577> (modified 2026-11-19T09:00:04.328496490Z)
70. OSV advisory RUSTSEC-2026-0578 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0578> (modified 2026-11-19T09:00:04.321872625Z)
71. OSV advisory RUSTSEC-2026-0579 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0579> (modified 2026-11-19T09:00:03.915731439Z)
72. OSV advisory RUSTSEC-2026-0580 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0580> (modified 2026-11-19T09:00:04.526645559Z)
73. OSV advisory RUSTSEC-2026-0581 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0581> (modified 2026-11-19T09:00:03.911566789Z)
74. OSV advisory RUSTSEC-2026-0582 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0582> (modified 2026-11-19T09:00:04.317864790Z)
75. OSV advisory RUSTSEC-2026-0620 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0620> (modified 2026-11-29T16:45:02.223195995Z)
76. OSV advisory RUSTSEC-2026-0649 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0649> (modified 2026-12-07T09:15:02.493995356Z)
77. OSV advisory RUSTSEC-2026-0650 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0650> (modified 2026-12-07T09:45:02.269115236Z)
78. OSV advisory RUSTSEC-2026-0659 — OSV.dev. <https://osv.dev/vulnerability/RUSTSEC-2026-0659> (modified 2026-12-08T08:30:07.106567580Z)
79. OSV.dev — open-source vulnerability database and API — Open Source Security Foundation. <https://osv.dev/> (the database QSI queries for each exactly pinned version; every advisory id in a finding resolves at https://osv.dev/vulnerability/<id>)
80. P. W. Shor — Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer (SIAM J. Comput., 1997) — SIAM. <https://doi.org/10.1137/S0097539795293172> (peer-reviewed article)
81. R. Babbush et al. — Securing Elliptic Curve Cryptocurrencies against Quantum Vulnerabilities: Resource Estimates and Mitigations (arXiv:2603.28846) — arXiv. <https://arxiv.org/abs/2603.28846> (preprint (2026-03-30, v2 2026-04-15): 256-bit ECDLP with < 1200 logical qubits and < 90 M Toffoli gates (or < 1450 and < 70 M); < 500,000 physical qubits at 10^-3 error, minutes)
82. S. Jaques, M. Naehrig, M. Roetteler, F. Virdia — Implementing Grover oracles for quantum key search on AES and LowMC (EUROCRYPT 2020; arXiv:1910.01700) — Springer / arXiv. <https://arxiv.org/abs/1910.01700> (peer-reviewed article: lower cost estimates for the AES key searches that define the NIST categories)

## Приложения: Криптографическая инвентаризация

По происхождению: манифесты зависимостей 39 (0 уязвимы для алгоритма Шора) · собственный код 9 (7 уязвимы для алгоритма Шора).

| Алгоритм | Параметр | Библиотека | Квантовый статус | Классический статус | Количество | Мест | Примеры |
|---|---|---|---|---|---|---|---|
| SHA-1 | SHA-1 |  | слаб классически | устаревший | 1 | 1 | backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/ext/FileExt.kt:50 |
| Crypto library | 0.1.0 | sinsemilla (sinsemilla) | н/п | допустимо | 1 | 1 | backend-lib/Cargo.lock |
| Crypto library | 0.1.0 | halo2_poseidon (halo2 (Zcash)) | н/п | допустимо | 1 | 1 | backend-lib/Cargo.lock |
| Crypto library | 0.10.0 | jubjub (jubjub) | н/п | допустимо | 1 | 1 | backend-lib/Cargo.lock |
| Crypto library | 0.10.5 | zcash_protocol (Zcash protocol crates) | н/п | допустимо | 1 | 1 | backend-lib/Cargo.lock |
| Crypto library | 0.13.1 | p384 (RustCrypto elliptic curves) | н/п | допустимо | 1 | 1 | backend-lib/Cargo.lock |
| Crypto library | 0.13.2 | p256 (RustCrypto elliptic curves) | н/п | допустимо | 1 | 1 | backend-lib/Cargo.lock |
| Crypto library | 0.14.0 | bellman (bellman) | н/п | допустимо | 1 | 1 | backend-lib/Cargo.lock |
| Crypto library | 0.15.5 | orchard (Zcash protocol crates) | н/п | допустимо | 1 | 1 | backend-lib/Cargo.lock |
| Crypto library | 0.16.1 | zcash_keys (Zcash protocol crates) | н/п | допустимо | 1 | 1 | backend-lib/Cargo.lock |
| Crypto library | 0.16.9 | ecdsa (RustCrypto ecdsa) | н/п | допустимо | 1 | 1 | backend-lib/Cargo.lock |
| Crypto library | 0.17.14 | ring (ring (Rust)) | н/п | допустимо | 1 | 1 | backend-lib/Cargo.lock |
| Crypto library | 0.2.1 | zcash_spec (Zcash protocol crates) | н/п | допустимо | 1 | 1 | backend-lib/Cargo.lock |
| Crypto library | 0.2.1 | zip32 (Zcash protocol crates) | н/п | допустимо | 1 | 1 | backend-lib/Cargo.lock |
| Crypto library | 0.23.43 | rustls (rustls) | н/п | допустимо | 1 | 1 | backend-lib/Cargo.lock |
| Crypto library | 0.24.0 | zcash_client_backend (Zcash protocol crates) | н/п | допустимо | 2 | 2 | backend-lib/Cargo.lock; backend-lib/Cargo.toml |
| Crypto library | 0.29.1 | secp256k1 (secp256k1 bindings) | н/п | допустимо | 1 | 1 | backend-lib/Cargo.lock |
| Crypto library | 0.3.5 | halo2_proofs (halo2 (Zcash)) | н/п | допустимо | 1 | 1 | backend-lib/Cargo.lock |
| Crypto library | 0.30.0 | zcash_proofs (Zcash protocol crates) | н/п | допустимо | 1 | 1 | backend-lib/Cargo.lock |
| Crypto library | 0.30.1 | zcash_primitives (Zcash protocol crates) | н/п | допустимо | 1 | 1 | backend-lib/Cargo.lock |
| Crypto library | 0.4.2 | zcash_note_encryption (Zcash protocol crates) | н/п | допустимо | 1 | 1 | backend-lib/Cargo.lock |
| Crypto library | 0.5.0 | halo2_gadgets (halo2 (Zcash)) | н/п | допустимо | 1 | 1 | backend-lib/Cargo.lock |
| Crypto library | 0.5.2 | reddsa (reddsa) | н/п | допустимо | 1 | 1 | backend-lib/Cargo.lock |
| Crypto library | 0.5.2 | pasta_curves (pasta_curves (Pallas/Vesta)) | н/п | допустимо | 1 | 1 | backend-lib/Cargo.lock |
| Crypto library | 0.7.0 | sapling-crypto (Zcash protocol crates) | н/п | допустимо | 1 | 1 | backend-lib/Cargo.lock |
| Crypto library | 0.8.0 | redjubjub (reddsa) | н/п | допустимо | 1 | 1 | backend-lib/Cargo.lock |
| Crypto library | 0.8.0 | bls12_381 (bls12_381) | н/п | допустимо | 1 | 1 | backend-lib/Cargo.lock |
| Crypto library | 0.9.10 | rsa (RustCrypto rsa) | н/п | допустимо | 1 | 1 | backend-lib/Cargo.lock |
| Crypto library | 2.0.1 | x25519-dalek (ed25519-dalek) | н/п | допустимо | 1 | 1 | backend-lib/Cargo.lock |
| Crypto library | 2.2.0 | ed25519-dalek (ed25519-dalek) | н/п | допустимо | 1 | 1 | backend-lib/Cargo.lock |
| Crypto library | 4.1.3 | curve25519-dalek (ed25519-dalek) | н/п | допустимо | 1 | 1 | backend-lib/Cargo.lock |
| Crypto library | 0.10 | zcash_protocol (Zcash protocol crates) | н/п | допустимо | 1 | 1 | backend-lib/Cargo.toml |
| Crypto library | 0.15 | orchard (Zcash protocol crates) | н/п | допустимо | 1 | 1 | backend-lib/Cargo.toml |
| Crypto library | 0.2 | zip32 (Zcash protocol crates) | н/п | допустимо | 1 | 1 | backend-lib/Cargo.toml |
| Crypto library | 0.30 | zcash_primitives (Zcash protocol crates) | н/п | допустимо | 1 | 1 | backend-lib/Cargo.toml |
| Crypto library | 0.30 | zcash_proofs (Zcash protocol crates) | н/п | допустимо | 1 | 1 | backend-lib/Cargo.toml |
| Crypto library | 0.4.1 | zcash_note_encryption (Zcash protocol crates) | н/п | допустимо | 1 | 1 | backend-lib/Cargo.toml |
| Crypto library | 0.5 | pasta_curves (pasta_curves (Pallas/Vesta)) | н/п | допустимо | 1 | 1 | backend-lib/Cargo.toml |
| Crypto library | 0.7 | sapling-crypto (Zcash protocol crates) | н/п | допустимо | 1 | 1 | backend-lib/Cargo.toml |
| Crypto library | 1.79 | org.bouncycastle:bcprov-jdk18on (Bouncy Castle) | н/п | допустимо | 1 | 1 | build-conventions/gradle.lockfile:122 |
| RSA | 2048-bit |  | уязвим (Шор) | допустимо | 2 | 2 | responsible_disclosure.md (line 11) |
| RedDSA |  |  | уязвим (Шор) | допустимо | 5 | 5 | backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/jni/VotingRustBackend.kt:242; sdk-lib/src/main/java/cash/z/ecc/android/sdk/VotingSdk.kt:98; sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/TypesafeVotingBackend.kt:80 |

_Длинные списки здесь сгруппированы; полный список по файлам — в JSON-версии отчёта, подписанной тем же ключом._

## Приложения: Входные файлы

| Файл | Размер | SHA-256 | Маскирования |
|---|---|---|---|
| Makefile | 11736 | `2ae52e41c44d41851419fb8e685cc9cd4e66f23a77a132383c49b47e087c86e1` | 0 |
| backend-lib/Cargo.lock | 191175 | `324795f089d68678845da85bb94f9ef2a1b25e15241514c945f7e75cdfee9211` | 0 |
| backend-lib/Cargo.toml | 10336 | `623c2c278bc8f09f654f6691ba4013f1b0bd744a1aca71b9c06f19f6031bda3a` | 0 |
| backend-lib/build.gradle.kts | 9491 | `d9bf273ace25507c9373292d63ead4e2a861f4606f32b0c1d71c32aaac16210d` | 0 |
| backend-lib/build.rs | 4343 | `698d6538c4b7c8007f028a7c214b31e17b01f7287075b594e64d8d7aa147c3be` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/Backend.kt | 13853 | `f377eff292b0ada797b2f5f093ac712a006fb081e946d63952184ae2fdaba436` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/Derivation.kt | 3932 | `544fbd8fb0d5979d067366c5dc3bfd193c809f647697aac8a955793847a11144` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/Eip681.kt | 1091 | `d8952dada0779117452e04a04fc2bc875cc0dd3df12a6de6d98f7b4aeffadbe4` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/SdkDispatchers.kt | 1852 | `9c9994e6ff6fe71fa8a90c46e9e99ecd8cb03b0f8873677072ac27551482f798` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/ext/FileExt.kt | 2420 | `f6d81a7cb9cd4f097025cb53b0dc3de8f21fefaedc82e0ec2f763998e3e9fee3` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/ext/NumberExt.kt | 171 | `52d76c25bcc5ba21fb3cb2c4ae7c44153584fc3c4101a61330950c5c8139110c` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/jni/FakeRustBackend.kt | 8928 | `a2179352e6be5d1073fdcf9c1467b8abc585b4803ae62063510e639a07616a5f` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/jni/JniConstants.kt | 2748 | `2809c14841ac3504cc39f336d77d8b4c2165cb9169261a74b3cd7cfcc54473ed` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/jni/MigrationRustBackend.kt | 38522 | `fb4ceefc077a428d1994a06d3c18a47e61f30742563a70e7406c84d34607a483` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/jni/NativeLibraryLoader.kt | 1782 | `858888f649b87520fc5b9ef3c1153a2bbf40d9b2399a003a45f9b4391265604f` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/jni/RustBackend.kt | 30085 | `e29835f691c61f536c870cca39ff8136e80b861e0a30c1e7dda6fc5bddb98b5b` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/jni/RustDerivationTool.kt | 4803 | `f10010c92548a4c539d3e24197f3e35e50a984fbad012d5871b2535cd9110d11` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/jni/RustEip681Tool.kt | 981 | `b893b44e155ab97404bb8aaa35eb516d9b199a279b4cda12c036f884f5f1e4c1` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/jni/VotingRustBackend.kt | 53538 | `8e39d67fd026e6adb52bd72a1c132c91686ccfda6fedad5f83c030a102bae9f4` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/CombinedWalletClientImpl.kt | 8739 | `c1388b3ce88f40f710c283ebe829054d1915fb04f334bfe3d4d7e7ed78027bdd` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/IsolatedTorWalletClient.kt | 2286 | `6c867eca268644a6b3779a75c403659c15a64b7d4c37b3c0d077120bae345d68` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/JniAccount.kt | 1449 | `3926e1be2c9d50c30cd071d48b8ffb9ca35c3a5f08ed6641f325abefa8746b6e` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/JniAccountBalance.kt | 5384 | `2c837474065ffc275b191acb0ce5312406db3ab3b41163ca4d4582e50839ce14` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/JniAccountUsk.kt | 1525 | `da76d5c1b7beaf19a89a307f888cb4c18ed569c42305ff81e2f37ff5f01a317f` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/JniAddressCheckResult.kt | 343 | `d8cc5e241c1ef8b60b899ab911fcf5188202202ff8b548ac118378734b4328dc` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/JniBlockMeta.kt | 1864 | `80327f75d6c1faa122ba59091872522afd2fb76324311f66cdddc7340df78415` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/JniEip681TransactionRequest.kt | 2675 | `bf8fa27496e10af1bcb54c902acde43b846a0ecd9df00d71f11829aaca1aceea` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/JniHttpHeader.kt | 183 | `9ee890d1ff68ac20f41021ab633bd8c029e4456a42e27755557f355b458288dd` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/JniHttpResponseBytes.kt | 451 | `3a9fe347545f4938d962a7a2569eda248511df707d17259941fe7967d8e5ea8c` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/JniMetadataKey.kt | 841 | `e83773adfe0f94df5464564f606b49d25f75b46dd07a5b4f3462163d54f143e7` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/JniRewindResult.kt | 1338 | `2a162bb7fd7269840f5c480cc274feb8d155277e425fb836db5f81d30ae1cddd` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/JniScanRange.kt | 1344 | `2d3918e3a16d3d49773a4439fd506f425ad926be0b93892dc1882a31dac241e2` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/JniScanSummary.kt | 1531 | `7091d6f437258a207138059c85ba6001d69d40398921b5ca75110671a558457e` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/JniSingleUseTransparentAddress.kt | 914 | `8bad606ba577fdfca88ea1289118f7cf4652bb1755bcbbf761cebacef14f8d0b` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/JniSubtreeRoot.kt | 1088 | `a11404298b79bc691dc5f5a74c874b4a21b505031b94162e5764101204174d11` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/JniTransaction.kt | 349 | `f581c7b599fab7664a3902eca9e3458cea21b9af1e004cd7c704c0e834fd007e` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/JniTransactionDataRequest.kt | 2292 | `9beb38a08eb2613ff2448c2d6e627b6f41e12e94c9fb6d37b06d5b551fc1915e` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/JniUnifiedSpendingKey.kt | 1161 | `faf40d78d53dfb495a5a511a52ba7c5473f1edb363d3125ba877616304af1076` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/JniWalletSummary.kt | 5027 | `36c646ef59390e9bbc23d60f3d9091a6c2f5548c8ae0c17b5a963643fe8a79ad` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/LazyTorClient.kt | 2168 | `8a4e8efe4e94f05e55d5208bf00518939388dcfb430ad6b81bf38eba2bc16b1e` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/ProposalUnsafe.kt | 2751 | `dad1059735d866c5e9b453ba5aa6841162af5b92c0a388864c3ccde3dce941f2` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/RustLogging.kt | 1075 | `a103fa1cc51d753e0ff392dd0676d4eecca771b77dacc57d811bf84d491d5af8` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/TorClient.kt | 8550 | `20cea253ac84b90d59d8d753af07d5ec184a3b2b27418123cba12bc79d8b48a6` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/TorHttp.kt | 663 | `387678a8a09314ecfb750abfb385cda42c41f26e4d3b1b9a98fd6d70cfcc1283` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/TorHttpConfig.kt | 471 | `9d1223c6d77a59dfb8cbba6dceed694126bbe5b18b8229a7393caf25c99075f8` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/TorHttpEngine.kt | 3966 | `c635491810b3f0472be23f89bed0e2c143c7c77297b22ed6edee81badd4dd0b5` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/TorWalletClient.kt | 7914 | `21db8f7a869a8d33505b1dcc6af6b2875313e188712a2d043309ec23dd91ad11` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/ZcashProtocol.kt | 1410 | `40839e81077a4773f6c93c0603a5ba839609fc0cf05bc0f5a220b3f9e60e0470` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/migration/JniMigrationModels.kt | 10525 | `08ffc3c5381ccd021395b779781cdbc2fab01468f939a9fb80f7202bc00412bd` | 0 |
| backend-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/voting/JniVotingModels.kt | 25751 | `c825df4bf9368354d04aed2876089c04205ac971025504345b23532787ac2913` | 0 |
| backend-lib/src/main/proto/proposal.proto | 7648 | `7bbc79e731eb5345124351794ca8ce7b01fdff570646af889076be1a46d46cf9` | 0 |
| backend-lib/src/main/rust/eip681.rs | 10750 | `cba69bba70c2f0cff4acd4a2019763a7dc86b7adfaa7a2b49d141190b962ae7d` | 0 |
| backend-lib/src/main/rust/lib.rs | 153798 | `ee51888c9bd93c8e645b608f4d4dbd109dba246d64fea1b1d5ad0d07204a6936` | 0 |
| backend-lib/src/main/rust/migration.rs | 369853 | `21c573ddfe9fd73af8350aabf5cf296746bdf82aa3f5e49d505e840bd84b3af3` | 0 |
| backend-lib/src/main/rust/migration_engine.rs | 19232 | `6653594423c7d3c424b0bda96d6bbdf31bc5389f42b7dd34647177605d7a78ae` | 0 |
| backend-lib/src/main/rust/migration_keystone.rs | 27694 | `689c3586f23e752474e9025bfb9e1eb199bcbe16ce985bb91d44034f12771575` | 0 |
| backend-lib/src/main/rust/migration_plan_cache.rs | 5152 | `a497abf84062def1a0955433450e963e52a1e349df2484403d13242258e3b676` | 0 |
| backend-lib/src/main/rust/migration_send_max.rs | 6898 | `47976e4ce8d4d17476d9bd8267cdac51939d4042b851b27223ca4fc4503e55d4` | 0 |
| backend-lib/src/main/rust/tor.rs | 9844 | `48b77fae67e39a0ca2f409da8bfffc148d8cae08075ba1a4682d7b64db28c9fd` | 0 |
| backend-lib/src/main/rust/utils.rs | 4501 | `69c5f7cc4466f392752950d1cd007988ee18eca6f25f176daa6aea6ae0f8fc80` | 0 |
| backend-lib/src/main/rust/utils/exception.rs | 4607 | `73307da924d7154f72fc2aec7138c53eee1041e315eb72e2cef4ae56e4b65fea` | 0 |
| backend-lib/src/main/rust/utils/target_ndk.rs | 1767 | `c0f9ace4fb5a2db9c56be76b1bfe78895dde27b87ca57bdb5cb26a18390e12fd` | 0 |
| backend-lib/src/main/rust/utils/trace.rs | 2460 | `6aea8946ba52f7cd8124ae37627a4cf2b52be4189870ba1cac660acf01000b55` | 0 |
| backend-lib/src/main/rust/voting.rs | 1300 | `9d65d28f1afcad5fdbc653ffbef511f71fa78e172f810c2b03507f0c2b2e1484` | 0 |
| backend-lib/src/main/rust/voting/db.rs | 6276 | `ba134fa18dd4527bad29747d10cf8cf5477830279619cdb6a24fb2a838e83841` | 0 |
| backend-lib/src/main/rust/voting/delegation.rs | 44417 | `778c92134dafd2bec7f5ecdc9641eb235081e09f348885bbc4c03ae1f2027c88` | 0 |
| backend-lib/src/main/rust/voting/helpers.rs | 67845 | `74a03dff530384ac024266b31c66620115a2f0496e15a113e295c1a290150cef` | 0 |
| backend-lib/src/main/rust/voting/notes.rs | 13979 | `6f5c3470bb15b364f93080ca784ad68f650d024c769553b885f43ff8cafbe5d7` | 0 |
| backend-lib/src/main/rust/voting/progress.rs | 1618 | `cf170ec349ad1db650d512a879b306d3d1410fc5fd49dfccd28151d408146ee8` | 0 |
| backend-lib/src/main/rust/voting/recovery.rs | 23825 | `7b483f68c26e11e1373aaf4bdf893a6b870636fc53690661a39518515886ea2c` | 0 |
| backend-lib/src/main/rust/voting/rounds.rs | 8276 | `59744670390906f947b1a87172a3417c25ef89f084a8983596a54aa09e15b466` | 0 |
| backend-lib/src/main/rust/voting/share_tracking.rs | 2723 | `ff435e306a99bf83e65bfee977af3887ea25bd2b6e0aabce7aff2d5715cbba00` | 0 |
| backend-lib/src/main/rust/voting/tree.rs | 3161 | `ab53503ea351032f323eeeef37559c270c1508e7bf9d16fc85c8fbfac6bd16b7` | 0 |
| backend-lib/src/main/rust/voting/util.rs | 10422 | `6fae74dc805141f6649c3a97fc1b53dbd0ed2d9d3155d33588fd4d80b2f4453e` | 0 |
| backend-lib/src/main/rust/voting/vote.rs | 6007 | `a5655e6c343a8866d052f977d7fb07ba9282dff9bbaeab8ff11aa70b27ee85a4` | 0 |
| build-conventions/build.gradle.kts | 2221 | `bfe40a64aa7ef58586d1bf142ea8165b1b7726858b0285082381dabc77621696` | 0 |
| build-conventions/buildscript-gradle.lockfile | 1818 | `5a50547c8e75c67c90d4661ddb6374d2e1b9c937c43107ac5fcfe392a85e653b` | 0 |
| build-conventions/gradle.lockfile | 20074 | `21af30ec686cf74ab65ffcc17b10f2b98c879c2aee72f99aa80451cae7ff25c4` | 0 |
| build-conventions/settings.gradle.kts | 648 | `3648741d5278b36ab973b9e739bf75ef5a21288d402d2bd2dfc980aeba27bcf6` | 0 |
| build-conventions/src/main/kotlin/AgentDirectories.kt | 1364 | `1d85d943c42ab6ad0844451f3809187832cd31b1481a37c16b1e1ab2ea6eee32` | 0 |
| build-conventions/src/main/kotlin/zcash-sdk.android-conventions.gradle.kts | 8195 | `705902814ddff1e11e396fe32bf0171fe569a0411a0823383edcc6de1670e7cd` | 0 |
| build-conventions/src/main/kotlin/zcash-sdk.dependency-conventions.gradle.kts | 882 | `897944473c2768c4e02ea259822001d32d361039fda528a1e7a55b8e01a5f2bd` | 0 |
| build-conventions/src/main/kotlin/zcash-sdk.detekt-conventions.gradle.kts | 1327 | `b7c10d8b318e918ac1f47dff50dc3dc56d5986efd71783d9cc2402bc0509d51f` | 0 |
| build-conventions/src/main/kotlin/zcash-sdk.emulator-wtf-conventions.gradle.kts | 1240 | `f08664e0efda03fd0b05c92bd1b95f49e324b09fd30d2b18564c215bf23e0c42` | 0 |
| build-conventions/src/main/kotlin/zcash-sdk.ktlint-conventions.gradle.kts | 1380 | `e9ca58586fd146ad7187ededff9e082b90c4163d27e25e06fa1f1e97d22da475` | 0 |
| build-conventions/src/main/kotlin/zcash-sdk.publishing-conventions.gradle.kts | 3506 | `aee17c375d894b2b3d00e64de6ca7a05a48c76fea3aa7bb46ef1199a7e23da74` | 0 |
| build-conventions/src/main/kotlin/zcash-sdk.rosetta-conventions.gradle.kts | 1463 | `57d28a87672a1c2abed373c9ff0992116d5e7ccf8f0b5d51fa26ebd5797d8088` | 0 |
| build.gradle.kts | 4567 | `600e91d311bd4dcd1f0e9d7e43f3caeaeea58bbe78270ae39b0091fc318052fd` | 0 |
| darkside-test-lib/build.gradle.kts | 1022 | `d227e2ca21d81e4ea33fe52cedcba24a01f2a8400919d16c0a169243a52dea96` | 0 |
| lightwallet-client-lib/build.gradle.kts | 4522 | `ebeaf8fa9c274e1dde5c07226c0e868cbfa831c713ad460cae1970817c74ce45` | 0 |
| lightwallet-client-lib/lightwallet-protocol/walletrpc/compact_formats.proto | 6490 | `d8d0c8aaa5ceec7d5dcc188ef25b04011df2ec0254901620fce982fc13aeb32d` | 0 |
| lightwallet-client-lib/lightwallet-protocol/walletrpc/service.proto | 15236 | `6fbfa974081fb02366a3118a25764af289bdbb86688978f5ff2bae661dfa346a` | 0 |
| lightwallet-client-lib/src/main/java/co/electriccoin/lightwallet/client/CombinedWalletClient.kt | 6009 | `a5f610dbb2ae803d010be25900717e72d68c89faafa5d048a32549dd06c08746` | 0 |
| lightwallet-client-lib/src/main/java/co/electriccoin/lightwallet/client/LightWalletClient.kt | 988 | `e787c6184019eb322cf755fd716e0be0c7577583123c4ad2a804a60d5d6c9990` | 0 |
| lightwallet-client-lib/src/main/java/co/electriccoin/lightwallet/client/PartialTorWalletClient.kt | 428 | `dcc06dc9559bb98aabe43ff421678ac3513bd810c589e467b7a2f4d7d3157314` | 0 |
| lightwallet-client-lib/src/main/java/co/electriccoin/lightwallet/client/PartialWalletClient.kt | 1236 | `e4cad47f9f821ba404bd6ff94d50baeddb921c3b3192399049a7b7625a59f343` | 0 |
| lightwallet-client-lib/src/main/java/co/electriccoin/lightwallet/client/WalletClient.kt | 3371 | `75e3d0abd59bc65451132830a321a8ddc9a255321c3a772ad7f3494f42b28d53` | 0 |
| lightwallet-client-lib/src/main/java/co/electriccoin/lightwallet/client/ext/BenchmarkingExt.kt | 276 | `5563b0cc6198055c8b87d888a61f7191adb05ad96c3004d8aab0e6844caf7a6a` | 0 |
| lightwallet-client-lib/src/main/java/co/electriccoin/lightwallet/client/fixture/BenchmarkingBlockRangeFixture.kt | 923 | `7c2da8dbbc8fcad826ed88059a4840e9096da8bfba003c29085022694c9692bb` | 0 |
| lightwallet-client-lib/src/main/java/co/electriccoin/lightwallet/client/fixture/FileBlockRangeFixture.kt | 673 | `89e1a977e91d43ca35c52d2a7f778b059ef701331707450fed92cdb0cfddae9d` | 0 |
| lightwallet-client-lib/src/main/java/co/electriccoin/lightwallet/client/fixture/ListOfCompactBlocksFixture.kt | 1253 | `e3a994cd26f650b6dfbcec90d89a45096e48a95c73e8824d66ae5b6de35fb6c8` | 0 |
| lightwallet-client-lib/src/main/java/co/electriccoin/lightwallet/client/fixture/SingleCompactBlockFixture.kt | 2114 | `87da4b33db7106f39419623b5f5cb68572a372062e08f0a471508fce2175c6c7` | 0 |
| lightwallet-client-lib/src/main/java/co/electriccoin/lightwallet/client/internal/ApiStatusResolver.kt | 333 | `a34b7bbbc303e3ad558243ed53dc4a979bc28d2f0f98b524d48a493cf12d4713` | 0 |
| lightwallet-client-lib/src/main/java/co/electriccoin/lightwallet/client/internal/ChannelFactory.kt | 957 | `25ec51abc167c623ff5e63399eb74aefc4b2b152daae092a685aa1b5db342380` | 0 |
| lightwallet-client-lib/src/main/java/co/electriccoin/lightwallet/client/internal/Constants.kt | 390 | `0e1a34c68f449df83cd38bee1862e51f838f2afb4cba99741a4866788f22fe45` | 0 |
| lightwallet-client-lib/src/main/java/co/electriccoin/lightwallet/client/internal/DarksideApi.kt | 6674 | `b2154b2a3708d58e54ced2278565700978d6b67c11a17aeebea538503c025ab1` | 0 |
| lightwallet-client-lib/src/main/java/co/electriccoin/lightwallet/client/internal/GrpcStatusResolver.kt | 2923 | `59af08bab087839a577f8bb3139bcb944b03c9531128a7d5f38e5ddaedc37681` | 0 |
| lightwallet-client-lib/src/main/java/co/electriccoin/lightwallet/client/internal/LightWalletClientImpl.kt | 15701 | `9e36aa7a66bac76cb2316f5632fcb3e55b4f0edf6a476c0b7e1b2a8e31f02e05` | 0 |
| lightwallet-client-lib/src/main/java/co/electriccoin/lightwallet/client/model/BlockHeightUnsafe.kt | 591 | `46864afb8e1460815188db80a78ff17fdf012f4fe3b068be49d3c900ba0457f8` | 0 |
| lightwallet-client-lib/src/main/java/co/electriccoin/lightwallet/client/model/BlockIDUnsafe.kt | 1193 | `a2952c5a892072e941f8cce649f72d00ae34e3684a0cbe4d6e7d253d3001e344` | 0 |
| lightwallet-client-lib/src/main/java/co/electriccoin/lightwallet/client/model/CompactBlockUnsafe.kt | 2476 | `92bd2df66b59e3cf70ee40be10dd9720aca0be81f4ca459b07deb523f34e4e02` | 0 |
| lightwallet-client-lib/src/main/java/co/electriccoin/lightwallet/client/model/GetAddressUtxosReplyUnsafe.kt | 809 | `9e5d567531372670d61bd452a7cfb05b13a9ceae5ae7fb19fa0191465dbbb2d3` | 0 |
| lightwallet-client-lib/src/main/java/co/electriccoin/lightwallet/client/model/LightWalletEndpoint.kt | 176 | `3056b3bbe27ac9b59d7c84f809e8bb5b8619096db7b0c9832da1a39875d9a3f9` | 0 |
| lightwallet-client-lib/src/main/java/co/electriccoin/lightwallet/client/model/LightWalletEndpointInfoUnsafe.kt | 1278 | `c4a57e857f2540cad66e72f793996446ffa29ccd84f6335ba83d8feee34a47ff` | 0 |
| lightwallet-client-lib/src/main/java/co/electriccoin/lightwallet/client/model/RawTransactionUnsafe.kt | 1855 | `c98515e41911449272ad21f515b0fc66bdf10694eb328f38fe1629892cc8414f` | 0 |
| lightwallet-client-lib/src/main/java/co/electriccoin/lightwallet/client/model/Response.kt | 4990 | `ded6c58a3940334a8971c73818449afeeb668b98f0babd292ac0de2ca9f639a9` | 0 |
| lightwallet-client-lib/src/main/java/co/electriccoin/lightwallet/client/model/ResponseException.kt | 281 | `6294b5f73ad2696397d80925cb114d456b61201b5ae39dc74a6130dc82a2faf0` | 0 |
| lightwallet-client-lib/src/main/java/co/electriccoin/lightwallet/client/model/SendResponseUnsafe.kt | 742 | `e331fdc41fafd59329e55faf17d057a750d3b01f4bfa722d1a4af1ff4b52165d` | 0 |
| lightwallet-client-lib/src/main/java/co/electriccoin/lightwallet/client/model/ShieldedProtocolEnum.kt | 392 | `78baf9340a3f070f7a878a8eadb70d44f1d30250cb0965a82527e56450dd2f67` | 0 |
| lightwallet-client-lib/src/main/java/co/electriccoin/lightwallet/client/model/SubtreeRootUnsafe.kt | 1102 | `c59d7f77c76e730edb0457ac10ece7e314f91a5701369c86f91e71ed8c168ba0` | 0 |
| lightwallet-client-lib/src/main/java/co/electriccoin/lightwallet/client/model/TreeStateUnsafe.kt | 998 | `688654d557d917c7cf0937149810ffe7d56038b77493b0bce422152bb856898d` | 0 |
| lightwallet-client-lib/src/main/java/co/electriccoin/lightwallet/client/model/UninitializedTorClientException.kt | 138 | `904c6bd7a8a99b428eb1db09648dbdc9005d14d6acc6156acf8e261701179682` | 0 |
| lightwallet-client-lib/src/main/java/co/electriccoin/lightwallet/client/util/Disposable.kt | 1314 | `cf5a4f6aab7836c735a1f20a1ebfd5d3b2d8855302e7ddd0886e32a29c0abb41` | 0 |
| lightwallet-client-lib/src/main/proto/compact_formats.proto | 7148 | `37782e3d3451b9a78be7405e52fd0b99f05c50195990929388cba80bff3dfe2e` | 0 |
| lightwallet-client-lib/src/main/proto/darkside.proto | 6361 | `e25b7b16975e91a1ece189f6bb3361c5c204054e6f9a260d3e307607db1a475c` | 0 |
| lightwallet-client-lib/src/main/proto/service.proto | 15626 | `5a63333cb338e9f5c98479166f5876b18574ca7ed5d93b7ca50c62ac40c81370` | 0 |
| responsible_disclosure.md | 4651 | `90670bffbab9deec2a1a4bada177134e528d7e797718d0f1bd3dcf8821d1e191` | 0 |
| rust-toolchain.toml | 288 | `49028d2b650057f65c4482b5c1ff79e1e941825aaeb75da3b04a773686ea6d6e` | 0 |
| sdk-incubator-lib/build.gradle.kts | 2512 | `c7a1d0f5eeb7a88b90c4e0343ba485992401c952883d57cbbc9d5b7eef22a8fa` | 0 |
| sdk-incubator-lib/src/main/java/cash/z/ecc/android/sdk/WalletCoordinator.kt | 10258 | `68e106fee3e5d91f434d9cf15d341f753a3e364bd4d7af5d877b09846ff62e72` | 0 |
| sdk-incubator-lib/src/main/java/cash/z/ecc/android/sdk/fixture/AccountBalanceFixture.kt | 976 | `05e92ad8bb0e567d38d78b20170827157f888a1ae2812548a3dfcd37a76cb00f` | 0 |
| sdk-incubator-lib/src/main/java/cash/z/ecc/android/sdk/fixture/WalletAddressFixture.kt | 914 | `aa28d836e1599e478da5530f4bf8120f970729eef549f1d8b19feff46c2d38dd` | 0 |
| sdk-incubator-lib/src/main/java/cash/z/ecc/android/sdk/fixture/WalletAddressesFixture.kt | 588 | `8336d1289e261c78cab02339d3877c7c24be5f7c88137d25c9fbcea7897f8e82` | 0 |
| sdk-incubator-lib/src/main/java/cash/z/ecc/android/sdk/fixture/WalletFixture.kt | 5261 | `530461089860a0db9972b942de1d7867b4ccbd28dfa3c5edf2d113c438504d97` | 0 |
| sdk-incubator-lib/src/main/java/cash/z/ecc/android/sdk/internal/StringExt.kt | 219 | `96ec01a54de6c193389b55bb14025adb388cd6269f6c784078491bad6da2df52` | 0 |
| sdk-incubator-lib/src/main/java/cash/z/ecc/android/sdk/model/FiatCurrencyConversionExt.kt | 461 | `68cb4ba6e357b7aebd7793f9ed158c02f460fd894ff52ad0c853cb8f654478f8` | 0 |
| sdk-incubator-lib/src/main/java/cash/z/ecc/android/sdk/model/FiatCurrencyConversionRateState.kt | 1435 | `f802f2e8501ab5233ba57f8ecf6504184a91ae37ad4f9063cdca26f1c3404afc` | 0 |
| sdk-incubator-lib/src/main/java/cash/z/ecc/android/sdk/model/Locale.kt | 983 | `50b5503ff2c0b607ebb7a22a0e683a5da5aa96eef3d8f1785007d9d5cbeb4456` | 0 |
| sdk-incubator-lib/src/main/java/cash/z/ecc/android/sdk/model/Memo.kt | 768 | `c2b226e48e7fc0734aa2d0e4ade0c8ca8f78fb029d178547d7b9d94d66459aa0` | 0 |
| sdk-incubator-lib/src/main/java/cash/z/ecc/android/sdk/model/PersistableWallet.kt | 9299 | `52120b7396ba66a10487a510603faf277df7432f7d9be8049fc767297a1f9be7` | 0 |
| sdk-incubator-lib/src/main/java/cash/z/ecc/android/sdk/model/SeedPhrase.kt | 979 | `52bfdfe001ea202202e5a8e7861d076b3709f6dba1c01b30091c72788f7f6a1c` | 0 |
| sdk-incubator-lib/src/main/java/cash/z/ecc/android/sdk/model/WalletAddress.kt | 2132 | `4c986602ae28be9c5d95325beea8da9006395be852302b3b948c0b68e7027c1b` | 0 |
| sdk-incubator-lib/src/main/java/cash/z/ecc/android/sdk/model/WalletAddresses.kt | 1151 | `8aea782603eefe5c7c88df0640f56327f730c25238813e56ea3b27205718e5d3` | 0 |
| sdk-incubator-lib/src/main/java/cash/z/ecc/android/sdk/model/ZatoshiExt.kt | 3021 | `b894c509562e466a6649503c2d370195141a654a190866be1ecc0ea492cb71e4` | 0 |
| sdk-incubator-lib/src/main/java/cash/z/ecc/android/sdk/model/ZecSend.kt | 872 | `9a8d47d42a35ba23bba98dc1236c402f9ca6f8f9dce89c9e5d221e8b9be7316b` | 0 |
| sdk-incubator-lib/src/main/java/cash/z/ecc/android/sdk/model/ZecSendExt.kt | 1644 | `4366884b3d8fb77f1618db850e6c922253e3e73600cfe95ab42473f41218e31f` | 0 |
| sdk-incubator-lib/src/main/java/cash/z/ecc/android/sdk/model/ZecString.kt | 5384 | `37f99fe5d1f030ea82e9cf663b6ce13fa83f6f69397e894ba63d2648f3d5e477` | 0 |
| sdk-incubator-lib/src/main/java/cash/z/ecc/android/sdk/model/ZecStringExt.kt | 2684 | `4d59403bc33e930367e60500b975fceeebf3f859fb562a490e01a87b56639bdd` | 0 |
| sdk-lib/build.gradle.kts | 5236 | `10e88243c22e3a11bb56b40e9fc620a2f3b7ee381b1111182afb1e6dcab32fe3` | 0 |
| sdk-lib/src/debug/java/cash/z/ecc/android/sdk/annotation/OpenForTesting.kt | 588 | `c07c7a84990483414a5973cd00b877bb62d12f7e0f1348e3e73148c4a4441289` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/Broadcaster.kt | 1721 | `c3f97a5fcaaaf17421d5339daa222a9df75950952acf8e58b21abb41bc3e8f8e` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/MigrationSdk.kt | 58806 | `22aa7fe2a677005ba296f9d363a4f495c83e222bffbd4e186ccfb5810d138dc0` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/SdkSynchronizer.kt | 59105 | `7c28ecbd3405b2dac884d8e0092ec07608bdfaedf96a6f3b8d7ec1d6ec94ae03` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/Synchronizer.kt | 61009 | `32958fd3979af8f75e08bcdf3521c590d61c67f0c0f139698575ef42a82f1933` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/VotingSdk.kt | 14094 | `7178feaa09781c21c6bbf11aa423873013f81ab666ea9f626a27586606015bbb` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/block/processor/CompactBlockProcessor.kt | 138070 | `a40f7456677c4f4c5fd36ca539f88e31d6e21a166f79660ffcc78b0cb6d3dcde` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/block/processor/model/BatchSyncProgress.kt | 503 | `813e2e02077de3d698b77b0507a3e726b829b96b8d8684e190458b95a8632302` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/block/processor/model/GetMaxScannedHeightResult.kt | 469 | `bcb67d8bd1a2fe4e2b97bd0f597812b0979ea59fc2f926de1224b3a0ec4002a1` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/block/processor/model/GetSubtreeRootsResult.kt | 770 | `cac5f3bf9bd9b267e8dd536d9fd7c9363973f1db766039399383e9c7e4e0fdc7` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/block/processor/model/GetWalletSummaryResult.kt | 776 | `e984f53da67ba93dd7b772d36f976560c43cfe6f290358cd60ea7bb7aabd5c4a` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/block/processor/model/PutSaplingSubtreeRootsResult.kt | 427 | `86b9c1bd7af4d0e284feee425dc25335ea5afbfa995e2643b4e91430436a0e1e` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/block/processor/model/SbSPreparationResult.kt | 956 | `8884ab10f010e00d0439bdd99ad778b13b4b9e67ddfb0ff2669fe2fe5fb3bb4c` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/block/processor/model/SuggestScanRangesResult.kt | 510 | `b852bb0eed50a19f30ff38379b2c8b1e4c3e736911226b7941fd7961670a6d21` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/block/processor/model/SyncStageResult.kt | 340 | `6e12936a4d29d3f5e5cfd5e1c8b6f387ed64cbb3c2ee381f6152c7fe98d77799` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/block/processor/model/SyncingResult.kt | 2746 | `6c0f6577a92549b3df465b23831593eac2cc9bc96f5845ac4113837001216d4f` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/block/processor/model/UpdateChainTipResult.kt | 437 | `6c158ebe7a32d23630423dd6ef76559427bf10b07e1893210c4a8b7df4149492` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/block/processor/model/VerifySuggestedScanRange.kt | 396 | `c7fe8e8a9b855fde88ead2914cdfce81afbd53d5c6900404842b1843ba30299c` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/exception/Exceptions.kt | 22201 | `0a9c088049ae1277680f5c87d6489bfeac4f4988aa02ca107747839350e3cca2` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/exception/TorInitializationErrorException.kt | 168 | `394d603ce4e119b810f859afef3f90a2ed4ae798d2d8d8a258b94d41192370f3` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/ext/BatchMetrics.kt | 1575 | `1b2d458cec217f82c4cf350a35dae670cd3da480110fffd64ee381cc01aab72b` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/ext/BlockExt.kt | 948 | `42cecab37632370cb082bef25c032de68e6b43641d21c83184f5d3214e02fe49` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/ext/ConsensusBranchId.kt | 1557 | `2cb2c9bdb73ce6ec56b2a3e120825de53393eb762eb81475cb5b4448726bcb8a` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/ext/CurrencyFormatter.kt | 15899 | `c9c3f58d26f34d46da8cca6104e5f332b1334dd5da7d0b223a9d744717f10c37` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/ext/Flow.kt | 1983 | `6feaf3ebb5e94db71264b55d56955d4061675235644eb6655b6980436be2cebf` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/ext/ZcashSdk.kt | 2592 | `a30062764147f9a29d49be7a036788f31293af4a4d289bfceb36a837aa1079a4` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/fixture/AccountCreateSetupFixture.kt | 831 | `ab4d7363d4d62ec01dd7403f2e265a2d375e45b0b38427f6e404f881a6ad1a20` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/fixture/AccountFixture.kt | 2458 | `f5e032a0a2a801044ed50d60ef18e227cea4e4758c4a268667e4ef8837ef1386` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/fixture/TransactionOverviewFixture.kt | 3324 | `23642553eef31a7f8acbf8e37b68fe7333d975cd1a0e026b8d72c771a50fe56b` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/fixture/WalletBalanceFixture.kt | 896 | `54a8b18cb3dd9cb5ace483d6503799f2a2af9282c9909b5d5de304b2bb151fee` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/AndroidApiVersion.kt | 1586 | `b7c3d865c28a613b1474b57cda766f5101cf4238cce1ff050992bae3b7ac21e7` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/ChainTipEstimator.kt | 6247 | `1156a4c4fce93f85bc4619044080d4838cf64d95d342d59773e5ad1f2adf3862` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/DerivationToolExt.kt | 2627 | `2e96a597a7abb721298cdd1d067f02f6e184356316a0b841d3917e10ce127fc0` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/FastestServerFetcher.kt | 11091 | `b8ccd3e3853bb744db63741043d18ffc0d727e9ccfe362f893e15ad453d58174` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/Files.kt | 1939 | `b676d313e21caed72b906707eafe55781751f7c10229ce05b5009437cd45ecd8` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/ImportAccountErrors.kt | 1067 | `ed5349d0f554ef888eb068eb044ab9b9c301f7a722d6a071005e87664c1d91a3` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/LazyWithArgument.kt | 1002 | `fedf00159aea09b8b1722b38ddf86d4a897096eba1d3025c817d30d1403db211` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/NoBackupContextWrapper.kt | 1606 | `02de36958958ed26a525b7caeecac91a80748443483dd233cdef18dc411a55f8` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/OrchardMigrationSdkImpl.kt | 94617 | `ba525aa40dc494721d6369adc270da6e3610b872c2e6a8c224626c1371520263` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/SaplingParamFetcher.kt | 2416 | `8bf2693842a150bfec8cf76f856b29b145cd3d48d21d2b22e6e5bd327cb8caf0` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/SaplingParamTool.kt | 16328 | `bd1e5e2072153e41bdc2dd68ec44fabbef5e1d066679dc5a0a5107c4d1083735` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/SuspendingLazy.kt | 747 | `25cf4ca6d476b7cc01aac278dba436a468d9fb3fcb0f378e5637bc2fe4c6353e` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/Twig.kt | 6122 | `06803b49e24f03ca81c04783803d9bc36f67f3fa7b6eeed9778eeb3acd97cdaa` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/TypesafeBackend.kt | 11290 | `a56c54c20144c6b7eaa404147d05c5992a907b3de7c94c3394ccbaec6bae50b7` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/TypesafeBackendImpl.kt | 14715 | `d4d3f915b3b938ff8927474ae0a28f3dd9c0df45a8464d1a16949ea34956ec59` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/TypesafeDerivationToolImpl.kt | 2708 | `370b0f1e354bd203a793b5e20c245179b004401b68967e2769344944b54ff161` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/TypesafeMigrationBackend.kt | 12380 | `4ff7b5f1b2c2c31071d3068d2860729f13110d6fdf63cbaaf38207a2dc1e7183` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/TypesafeMigrationBackendImpl.kt | 12063 | `f9d6d7fb8c550bff90922e942373d8df6fcdf4e33404cf6297db14b1cad37395` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/TypesafeVotingBackend.kt | 22477 | `4f22dcb372b4cf45fd20ebcd376bee9c3cd8a4e1c92d070dc79cdbbf16975184` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/TypesafeVotingBackendImpl.kt | 49983 | `3e60aaca6aaba9cadcf131c0b75312c44fa87cf60a234082b5c7ad3c95fcd9b9` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/VotingNoteInfoMapper.kt | 840 | `b67ecc3750760a2cf912b0596cf2740fbb4b304319130215e7373a83ad2176a0` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/VotingSdkDelegationMappers.kt | 3535 | `a1cfff3ccce87796b682422ff4e46bb175e4d1102a4860a67e3de86aa5fefb58` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/VotingSdkImpl.kt | 16226 | `00e484870e1ceef4ce7800645b6dd3b02ee620bcdfbc0af2fcbbcf19930e58a1` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/VotingSdkNoteMappers.kt | 3862 | `446a8e8caada197b4da93c470b25d994e6e6afa744e7ed1d7594a1fbe17a6579` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/VotingSdkRoundMappers.kt | 3021 | `09493218690f27ae3fa15f2596dbd1ec95f4d93bc3c566ef99e1df46a0005413` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/VotingSdkVoteMappers.kt | 3363 | `c7334ba9014e6ee44a9ae0c4a914fa0ab56c329cfed65c5ff928d29c85af7593` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/block/CompactBlockDownloader.kt | 11972 | `3bdbebd4aa4e8ce04522d110bf55e4fa05b7f15fb7d630e68bfd68909be6178d` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/db/CursorParser.kt | 634 | `7aa79d653e46f5aafb5c1bfaa04bb8263aa470e02cb449a7f8557fcd83c083f1` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/db/DatabaseCoordinator.kt | 16623 | `8bf7ecb7f38a1d87723adef30a2ce7e2519a246cc29b0d0bf6dd0ee6de54a41d` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/db/ReadOnlySqliteOpenHelper.kt | 1541 | `56993339efb8ecb3560ee5d53dfd3360967403b5de12f8b0c3c6f98fa3e60336` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/db/ReadOnlySupportSqliteOpenHelper.kt | 2096 | `fc5065c278d2a6fcc26cee401f1b94478251d1531fdad2598ade963a7753847a` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/db/SQLiteDatabaseExt.kt | 3787 | `941f990f944bb1f5769c6af89345c440629d836ef73af8e3d3740c4ef3378c18` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/db/derived/AllTransactionView.kt | 13314 | `1047158e12454a429abbf92c6ab9892727063149ca7cbf6ce5b659e554a6ee7e` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/db/derived/BlockTable.kt | 4075 | `76244faafd65b81aa3244bd83c3dc5e06468b1e379da7efbb2ab81d42b0c96d8` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/db/derived/DbDerivedDataRepository.kt | 4441 | `0d91651d665300a303ee8957dacff23a1704b648baf0036e5235ee65ccfbc867` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/db/derived/DerivedDataDb.kt | 7025 | `e94b99fffe12526fbd23c30de0fdb8bfa87a813ac0a5552e48b05f77efb80eaf` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/db/derived/TransactionTable.kt | 5209 | `83118710169ebb1bf5d15a013822d7fcbe24bfd73fac23b18a4bfb35778c4152` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/db/derived/TxOutputsView.kt | 8307 | `a083fcfc478f890b4f7c6b17d28ef9a4bbac9b2d4a7d4e137279424b94f822cf` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/exchange/UsdExchangeRateFetcher.kt | 2229 | `bf30d5b5ca87c086df9325a23d825fd80b9e3b3c673afb5bd8baf76b4ff12d6b` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/ext/BlockExt.kt | 460 | `476b87e99414743ca51cb87de2140d0dd7544e55301bf5e9b787325b73313504` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/ext/ClosedRangeExt.kt | 570 | `542fcaf7d08111686d07dd23c3e6a054283a873eaa31bda3d4cb5cbc31ea3542` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/ext/ContextExt.kt | 789 | `4b3aefe607b541e94ffb0f9f493b4c2b64626d387dd4ad2e27588acde7444c53` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/ext/ExceptionExt.kt | 2575 | `996fe9cc15c92016df407864738f3685dad247470599c91a56ac072279cf6cc9` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/ext/Placeholders.kt | 4539 | `5c2560b85c1fb1f79d9f38f5e9477cd0ad0478b8f743ec226cafb2ddebceebbf` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/ext/WalletService.kt | 5046 | `746d500073709fd7a75334b63abdaa6b6397ec4ca2af155c73dd4c5590cd5ec9` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/metrics/TraceScope.kt | 1274 | `969486dee0af293a0b1eb7af7f2a9c0b55e31c92e8cd67013569c2212bbc936a` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/BlockBatch.kt | 430 | `d363cfede9c4fa040e0f63ef1cd97b4907caf26c638d3f1aa8d9f2912174785d` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/Checkpoint.kt | 1567 | `400213030402749e2914e714d20eed613b5bfa8b3378a6dc11c0a000751bb963` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/DbBlock.kt | 284 | `1600661f959c9e7cca795f9efb6e21afa87334a93046fef25f1fcc1e426b33a8` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/DbTransactionOverview.kt | 1169 | `093119c3e9b7d77e7afc87c5df613a51b1e3f03c44691f4823939e08ab8d337c` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/EncodedTransaction.kt | 473 | `2ecddd155c753b2ebc67654ad5bbcddaebda3dca298b84ba9650f4f595cb3305` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/OutputProperties.kt | 696 | `d4f563f890fddcf42a49d4a0c8aa10642d119398bd8ad2fa7788bbc3e254238b` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/Progress.kt | 618 | `87220a4e155bda1454c97b9679c33d4bfacd77edb0575f5a1ccf78bff038b3cc` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/RecoveryProgress.kt | 683 | `ca30b3b71a897b14acb7cb16c3c54840e035ef92af4ba86fd369ef9eb82412ac` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/RewindResult.kt | 1036 | `8cdf149a3d69ced85a411f5a3fb52fa07db868de1f22614e8ffefc3f82b3d959` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/ScanProgress.kt | 559 | `233315f5b556c404a88227c0058ae8603a4ce8439a7bac53a0e49342c23bec43` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/ScanRange.kt | 1935 | `579d63a3f1ab29e4cbbb802ec47e5de61c1ef1830f6dd6bd961880f1d1201a5b` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/ScanSummary.kt | 831 | `dea370ab7713e3bc65f428d499c81b96d99f77435ccdeddd58c4161406a65cc9` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/SubtreeRoot.kt | 1421 | `60be555a85faef436a5e638a2f0af77ae8735a9a90c9e3f12bb44a372857db22` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/TransactionDataRequest.kt | 8140 | `a3b21fd908d94fecb13a72eae97ba22819756084f8e37a24082424a811d1b583` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/TransactionStatus.kt | 672 | `9dae56875f3c24508e8ceccb445628747a4deebe006606c5e02183782df34659` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/TreeState.kt | 844 | `532ae7a2640eb72994b4245dbacd108e7992ec30b39e7d2cca691049f8201607` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/WalletSummary.kt | 1416 | `c98a9dbc4714defc194a85266102ea935932dc9f8234b7cc2f90f1f68e23780d` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/ext/BlockHeightUnsafeExt.kt | 350 | `787b22ef6757efd04ed4aa7c54dac80c08ee9f945a316e5771b452cbd6fa3fa9` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/ext/CheckpointExt.kt | 3266 | `fb75c04af14c2c882cd250b899053d8a75ff51203bc352f03c8bbd6ab5fec74b` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/model/ext/RawTransactionUnsafeExt.kt | 712 | `371f96eeeb75fa1a0b370a59e759f80d547ff645d50a6544dea0d37e35e22ce4` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/repository/CompactBlockRepository.kt | 2132 | `89d2f6a2f0ac253ad60391963c1f53f7e967edda971654d9ceaee5f0e94e9e03` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/repository/DerivedDataRepository.kt | 5413 | `fad04b2375650e514f7977249197ff6be107414a8d199c791443ecd24d58b05e` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/storage/block/FileCompactBlockRepository.kt | 7532 | `6cc46b8af6df2bbb7c7c5190f6bd48e278e8b32cbeb4172f33bf4ac48ec8b2ae` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/storage/preference/AndroidPreferenceProvider.kt | 5066 | `5a8bbf0efe10365ee6935abf76f8d6c64ca1b62070973da065b2e088fc959f96` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/storage/preference/EncryptedPreferenceProvider.kt | 489 | `f4d0fb48eb3a8557d2043906861a6b3aa761abbd924e2a57577c52890eb421f6` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/storage/preference/PreferenceHolder.kt | 870 | `6fddc8e6863777ecbf27059fd63ea660fd5c79a10db46fff35154bacea3af9b5` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/storage/preference/StandardPreferenceProvider.kt | 477 | `3a7014432ae7a8d37e22e2b3a81b29525cf6b220b1a511564d098b64d5cddd05` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/storage/preference/api/PreferenceProvider.kt | 728 | `4d8654ade9e5a9a4dfee4fd30161f20f3d2b39c2b94e4f4c00c169f27c8ec56f` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/storage/preference/keys/EncryptedPreferenceKeys.kt | 2814 | `d245ae0749a738fdeef28b26b0da4be59f1f1a8a0780676dfc9f8abea0771a57` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/storage/preference/keys/StandardPreferenceKeys.kt | 484 | `cc5aa95d99846ed423019bd41c8981c0662acc1115de83df938346958d125776` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/storage/preference/model/entry/BooleanPreferenceDefault.kt | 1011 | `25a36ea055fa204958b804f843ef8e49d6ea5a1187e638f37986e61e8c15f01b` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/storage/preference/model/entry/IntegerPreferenceDefault.kt | 950 | `a0f26ad0903cae0e3408fc787d96e1af8d45e2519ed59f69cffcfd3c6f65f111` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/storage/preference/model/entry/PreferenceDefault.kt | 2183 | `5d60a0b8e798cf1c6920764b26e733472e1f98eeeb6a71e83c69061e74e366b8` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/storage/preference/model/entry/PreferenceKey.kt | 1133 | `6ff7c424c2bb6112b5a10590efee11582a02f784483cddb56b0a13dc6e3cd1b6` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/storage/preference/model/entry/StringPreferenceDefault.kt | 619 | `235f63ec897b50c479bee6a061ab925fe3ea88ab93e92190ab1c595edfc2f9fa` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/transaction/CreatedTransactionExt.kt | 336 | `b1000a9a2c55e9f392202209182827ef236fa3407f5a88455bb72dd560fc97ae` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/transaction/OutboundTransactionManager.kt | 5923 | `c7ced5f973cee37bdc755f5450387a4364597d724aac85eba2c5bd50194babf0` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/transaction/OutboundTransactionManagerImpl.kt | 4107 | `dcfdac512e040f1b6628580f8277f1df1cd88bbafa7b37e20f6f6c2d1f3b27b0` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/transaction/PendingSubmitPlanCodec.kt | 3667 | `7293cafede86aa6db9c4484c0bde7de70db32b7830b63caf3f5bcc3a53c33f41` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/transaction/PendingSubmitPlanStore.kt | 6760 | `2bcef01aee55180b30a2837a68ee5d6e6e6e73512ef7c2a8825860343e10ce72` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/transaction/SdkBroadcaster.kt | 5893 | `7a938e03748a03aac031fb50fd408c40b1ff84d094c058d3bcbfc563232b8aa2` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/transaction/SubmitPlanExecutor.kt | 778 | `7c89f80d38627a6ccb701fee1f5e1040c1480cab75113ac16790e2e2c2cdc940` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/transaction/SubmitTransaction.kt | 3740 | `71ac10bade79c775d054c3a1eb957b70511d4059b74634e61438936af7922610` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/transaction/TransactionEncoder.kt | 6108 | `af7ca847a2dce14092047131b2be8c94e6dafea7b29675ec588bbbb0998eced0` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/transaction/TransactionEncoderImpl.kt | 11825 | `bbb2803ef94d19b1478c927a2bfcf221c760ffa6cf2ab0202e3686af8cfbe60e` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/internal/transaction/TransactionSubmitPlan.kt | 359 | `fae5415927cbf3075b4a523319a841aa9e2f97bedf53a50030791c5bf8389df3` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/model/Account.kt | 4936 | `3aefcf680071e990fcb546cfd863274a6ae194ed3e4bc8f9a62a422e160eb2a7` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/model/AccountBalance.kt | 1570 | `91b08f121849502cb494ab64f3d2c07ed6d1156f1320699fdac24a29557629c2` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/model/AccountCreateSetup.kt | 808 | `0c7484d25cda6adf5dca945b39de87caef3060accb645bde1ad3e6da601dfbd0` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/model/AccountImportSetup.kt | 1129 | `6a22bd63b1747b2e5b54475302c0176e91352a2997cd6ef9d707a5ad3574d959` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/model/AccountMetadataKey.kt | 2625 | `536aec740fd4b4de22a011e669a1f0338254d7eb0d67b12ca1b5f6b033827bba` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/model/AccountPurpose.kt | 1001 | `39282822ebd448a8f9e7413163fdc9e20d12a74df81603504e7144a56e64ecb0` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/model/AccountUsk.kt | 1126 | `6697b11f5035e2e2c1378de8222b1fa4943755c465bfd9386e079c23b06cf258` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/model/AccountUuid.kt | 847 | `5ab0a58247960a5ae597158b6c59d182e87da32ea1ca936b82d6071d223c9716` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/model/BlockHeight.kt | 2507 | `db7c2698edd55f3f6b38534a902605d19b7491c6c41c62985a1cc9b32cb0ba82` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/model/CreatedTransaction.kt | 545 | `89f2a80b506dcf7e5b34bd336ef8a65020b7bb90caffde581db6382df936832e` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/model/FastestServersResult.kt | 631 | `deb67f285bf0d740028ebabdb2244547e92b7d196a4f71c6d059e7db360ce1dd` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/model/FetchFiatCurrencyResult.kt | 360 | `43680e376ed36061a26d63ef5cbdf7408cd1e9fb8f702c63f7d03e6595584580` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/model/FiatCurrency.kt | 995 | `2f7871c1684ce09b6e969b02a5b81ea44688d3bc8b3200949b489f24b084fb38` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/model/FiatCurrencyConversion.kt | 778 | `5b820d20c97aab01558f7b9ff9479539856f15d20fb6ccd3250c166550ac37a6` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/model/FirstClassByteArray.kt | 528 | `56e8ab9e8a9b61e1c855472ccddf68536c9fa4916a3c3746e6b80a7230780833` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/model/MemoContent.kt | 8663 | `9b306a57ce3cf940a1e7229137ae86c342cfc9cb81d19320ffce6e6a66338969` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/model/ObserveFiatCurrencyResult.kt | 174 | `73051b717627cf0200159cac055b1b78266c7c9cf8966d95bad2fa96746e7ac3` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/model/Pczt.kt | 446 | `4be9eec2c44831c5a932a81e59c23af64e07a98c5828a2378d7d782fa785620d` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/model/PendingTransaction.kt | 5482 | `cd9208ef994f1124e99a90373d8ff3feed075d7a2431940518091b9af452a42d` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/model/PercentDecimal.kt | 882 | `fcc6e0aa7dbfe2938990d1d89faf1e83843a6caa22f9cce2d050688f7eb288fb` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/model/Proposal.kt | 2292 | `4cf55b39f5b7468fec1cb896d92adf2952d92329aa6decf633491e874bae4a80` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/model/RawTransaction.kt | 1661 | `272552de6720669df5b3a10c11d46ade7a2dd2a9f92ac4275f86cc5463faa0b2` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/model/SdkFlags.kt | 464 | `7fbe1f2c16010788c0ae68e4114440255cfc4f19f887609ce83025c00be663ad` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/model/SingleUseTransparentAddress.kt | 958 | `4c5e33a3b0831031fd3bd21faef3278cb72a980eb77f12c37d1c478c2e45a646` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/model/TransactionId.kt | 2013 | `a680d2ddaa3f4bb8dfcb2f8e789cb3fe3be148133e27998c633d10be1a12b630` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/model/TransactionOutput.kt | 189 | `cab97a36aeeaf2d2af727c14f5c895754a1dfec47e3230be8bd0ce5475d7e5e7` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/model/TransactionOverview.kt | 6714 | `6a521c8ec82e2500f2f128f0e7c313d6f915d6ba3741650f3f5bfd201b196a4e` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/model/TransactionSubmitResult.kt | 1992 | `01d6fb49fced00c39aeb5eac156dd9cda926c0900b6169ced1354b04859d9f91` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/model/UnifiedAddressRequest.kt | 1069 | `095a7f2ce546f5c6f12a9b8b211f775719b7f0a5d18320afa22ebbb213242004` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/model/UnifiedFullViewingKey.kt | 440 | `c8dc3d1238197a395e79f3d92ed5abd34fce4b6dfb5fb2682d5797e2a73da9ee` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/model/UnifiedSpendingKey.kt | 2506 | `6d166e98ea45daec368fdc087e6c0ad2461e438fa57ff7f05e302398196d5677` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/model/WalletBalance.kt | 2165 | `7adc1bbbd6923848cc954a23f07587fbbb2d2d63b03124895a3e9ac0ef525cb5` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/model/Zatoshi.kt | 1163 | `946f9695a267d2e07e211199fe8df9709a1cc872cc532e1fa9251c89f8cd2991` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/model/ZcashNetwork.kt | 1461 | `962a2f02a08b5aed201b3f5b2aed78f183d2f090b9c9b75dfe5a3d4fcd90bdbc` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/model/Zip318Kind.kt | 2079 | `4ab35d5506d38cff129994b5e9f07bb194eb51a971b863adc1eac78d307a783c` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/model/Zip32AccountIndex.kt | 558 | `00aea12278ca7a4ce4d72f069318bf82a70280668b6cc255460a60f14b2c2c8d` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/model/voting/VotingModels.kt | 17280 | `8665a5117a282e9fe754516ec93b2dc143f2a52e3d12609908a74949e503aab6` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/tool/CheckpointTool.kt | 12623 | `d3fc4ad8378f2065e3ad4e1fbc82c15779cc5ce09c5ac6bc08433ceb9a031ae1` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/tool/DerivationTool.kt | 6701 | `328f4d6a59432fd7ab0742c33b63aca8627086b376b4784def114468090a53ac` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/type/AddressType.kt | 1305 | `2fe46fdd9c496943c3ebb4cf2306fc39a19c4c1dc7a3990d970159fbdead7f41` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/type/ConsensusMatchType.kt | 2272 | `8abfbe498b521c2b255ca4be7108cb150871be4b0fd723c7214177d8b695e93e` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/type/ServerValidation.kt | 328 | `6f0bb359aa8c6b709423b48348b6a0b1f682cc0ac868b95b10d41b9a4172b86e` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/type/WalletTypes.kt | 324 | `024b322b920107bdcde5e3b83f86fe6ebda28a7df73338789cb78991b996a87f` | 0 |
| sdk-lib/src/main/java/cash/z/ecc/android/sdk/util/WalletClientFactory.kt | 1604 | `d2ccdcd1f2bcd3047c374625474b3537bf854d3f48bc8f950e64089a80e00c97` | 0 |
| sdk-lib/src/release/java/cash/z/ecc/android/sdk/annotation/OpenForTesting.kt | 579 | `7411e0ad18d1946c30823762ba8891c0254f0e3a2fb1b0039ef94b88925f7496` | 0 |
| settings.gradle.kts | 16977 | `55e67069d951e3d1ddd39cf66c50363096f8f7b12a1a78c4bec8a6898917800b` | 0 |
