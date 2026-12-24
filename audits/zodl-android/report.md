# Отчёт об аудите безопасности и постквантовой готовности

**Проект:** zodl-android @ 229dd3bff749 · Zodl (ex-Zashi, ECC) — публичный репозиторий (пассивная проверка)
| | |
|---|---|
| Организация | QSI |
| Дата отчёта | 2026-12-24 19:52 UTC |
| Версия отчёта | 1 |
| Запуск аудита | 0a952c3c-77f1-4225-bf33-1acf5d410eca (Документальный аудит) |
| Версия анализатора | qsi-engine 1.57.0 |
| Профиль риска | Криптобиржа, кастодиан или кошелёк |
| SHA-256 содержимого | `0c9da82d000d7bf9c83d2417f7073db7af17a81732acbcc6e271a7bfe6e17f6f` |
| Ключ подписи (отпечаток SHA-256 ключа Ed25519, затем ML-DSA-65, если он подписывает вместе с ним; подпись — отдельный файл report.sig.json) | `5b3cf9c9bd0fa54447e2b5dfa7a6bab569bd0c666fa46949599e5c348d17083e · ML-DSA-65 dbd4e297b3213d1d7577a565e76de14cc5ad0e409f1dc68291c67266fc95066a · SLH-DSA-SHA2-256s 6d1e94f1a2f2c7ceed060a843da4796a70d77a620ca38ecb63595b344dbfdbe5` |
> Отчёт содержит результаты автоматизированного и документального анализа в указанных границах. Он не является юридическим заключением, сертификацией или подтверждением соответствия какому-либо стандарту.

## 1. Резюме для руководства

- Критическая: **0**
- Высокая: **0**
- Средняя: **1**
- Низкая: **0**
- Информационная: **1**

- Подтверждённая техническая уязвимость: 0
- Известная уязвимая версия компонента: 0
- Подтверждённая ошибка конфигурации: 0
- Потенциальный криптографический риск: 0
- Долгосрочный постквантовый риск: 1
- Рекомендация по улучшению: 1
- Недостаточность данных: 0

Неравенство Моски (x + y > z): x = 10, y = 5, z = 8 → при этом сценарии миграция завершится слишком поздно. _z — плановое допущение профиля риска, а не прогноз. Публично известного криптографически значимого квантового компьютера сегодня не существует._

**Постквантовая зрелость: Уровень 0 из 4 — постквантовой криптографии нет.** Следующий шаг: Проведите инвентаризацию: где классическая криптография с открытым ключом защищает долгоживущие данные и ключи, и выберите первую миграцию — обычно гибридный обмен ключами TLS и обёрнутые ключи.

## 2. Область и границы проверки

Режим: Документальный аудит

Репозиторий: <https://github.com/zodl-inc/zodl-android> @ `229dd3bff7490ea90ca4d7d79f3c539d71976f66` — ссылки в доказательствах открывают строки на этом коммите.

1597 файлов, всего 6605107 байт, редактирований: 0; список SHA-256 по файлам — в приложении C.

## 3. Методология

| Область | Статус | Количество | Примеры |
|---|---|---|---|
| source_code | проверено | 1587 | app/build.gradle.kts: 393 lines scanned with 34 rule patterns and 547 registry patterns; app/src/main/java/co/electriccoin/zcash/app/CoroutineApplication.kt: 21 lines scanned with 34 rule patterns and 547 registry patterns; app/src/main/java/co/electriccoin/zcash/app/ZcashApplication.kt: 167 lines scanned with 34 rule patterns and 547 registry patterns |
| dependencies | проверено | 11 | build-conventions-secant/gradle.lockfile: 189 dependencies parsed (189 pinned); build-info-lib/gradle.lockfile: 49 dependencies parsed (49 pinned); buildSrc/buildscript-gradle.lockfile: 27 dependencies parsed (27 pinned) |
| entropy | проверено | 1 | random-number generation: 1555 code files read with 0 macro definitions from the tree and 0 build file(s); 0 ineffective guard(s), 0 weak random-bytes provider(s), 0 weak key-generation site(s) |
| crediting | проверено | 1 | payment crediting: 0 file(s) read incoming transfers on TON, the XRP Ledger (Xaman sign requests included), Tron or an EVM chain, 0 credit from a Tron or EVM node, 0 from fetched Solana transactions; 0 lead(s). A wait for confirmations or finality is recognised by its words, not traced; reorganisations and duplicate crediting are not checked |
| key_storage | проверено | 1 | key settings with a fallback in the code: 0; decryption fallbacks: 0; derived nonces: 0; key columns: 0 (a KMS, HSM or vault service is used); author warnings: 0 |
| Java and Kotlin cryptographic calls | проверено | 1 | 1587 Java/Kotlin file(s), 5 with calls to Java's cryptography API: algorithms, IVs, salts, keys, passwords and seeds followed through variables, fields, constants and parameters |
| osv_advisories | проверено | 1 | 340 pinned packages queried at OSV.dev; 16 affected (16 of them only in development or build dependencies) |
| bn254 | не проверено | 1 | the map of what rests on the BN254 curve is not part of a public report, whether or not the project uses the curve; it is made for the project itself and given to it on request |

_Длинные списки здесь сгруппированы; полный список по файлам — в JSON-версии отчёта, подписанной тем же ключом._

## 4. Проверенные и непроверенные активы

- bn254 — не проверено: the map of what rests on the BN254 curve is not part of a public report, whether or not the project uses the curve; it is made for the project itself and given to it on request

## 5. Краткое описание архитектуры

Static review of the source tree zodl-android at 229dd3bff7490ea90ca4d7d79f3c539d71976f66. 1597 files analysed; of 3100 files, 475 are test, fuzzing, benchmark or example code and were left out, 1028 are not read by any analyzer, 0 exceed the per-file limit and 0 did not fit the total limit. Files no analyzer reads include: configuration-impl-android-lib/proguard-consumer.txt, crash-android-lib/proguard-consumer.txt, preference-impl-android-lib/proguard-consumer.txt, sdk-ext-lib/proguard-consumer.txt, ui-lib/proguard-consumer.txt. 33 files in build-output or dependency-cache directories (.git, .hg, .venv, __pycache__, build, dist, node_modules, target, vendor, venv) were not read. No requests were sent to the owner's systems.

## 6. Общая оценка состояния безопасности

- Ориентировочный индекс состояния: **100** / 100 — _Рассчитан по находкам в области проверки (подтверждённые и потенциальные проблемы, взвешенные по серьёзности). Ориентировочный; не сравним между аудитами с разной областью._
- Доля квантово-уязвимых элементов инвентаризации: 37.5%

## 7. Подробное описание находок

### QSI-2026-71098 — Квантово-уязвимый RedDSA: подпись транзакций и сообщений (3 файл(ов))

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя · _предварительно — требует дополнительной проверки_
- Затронутый актив: `source-code:RedDSA:transaction_signing`
- Источник данных: feature-voting/src/main/java/co/electriccoin/zcash/ui/common/provider/VotingCryptoClient.kt
- Метод обнаружения: Сопоставление регулярных выражений с криптографическими API; роль определяется по словам в путях, именам охватывающих функций и строкам рядом с совпадениями.
- Анализатор: source_code 1.57.0 · 2026-12-24 19:52 UTC
- Балл приоритета: 35.6 / 100
- CVSS v3.1: неприменимо

5 упоминаний RedDSA в 3 файл(ах), например feature-voting/src/main/java/co/electriccoin/zcash/ui/common/provider/VotingCryptoClient.kt:375. Роль по путям, именам функций и соседнему коду: подпись транзакций и сообщений. CRQC восстанавливает закрытый ключ по уже известному открытому (в блокчейне после первой траты, при повторном использовании адреса): средствам и подтверждениям под этими ключами нужен путь миграции.

**Возможные последствия.** Долгосрочный риск зависит от назначения: подписи (подлинность до миграции) или обмен ключами/шифрование (ретроспективная расшифровка записанных данных).

**Шаги воспроизведения.**

```
Откройте feature-voting/src/main/java/co/electriccoin/zcash/ui/common/provider/VotingCryptoClient.kt:375 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [feature-voting/src/main/java/co/electriccoin/zcash/ui/common/provider/VotingCryptoClient.kt](https://github.com/zodl-inc/zodl-android/blob/229dd3bff7490ea90ca4d7d79f3c539d71976f66/feature-voting/src/main/java/co/electriccoin/zcash/ui/common/provider/VotingCryptoClient.kt#L375) · line 375 · SHA-256 b7d02a73e93f8ee2dc66f7964ab07914161b6d5399a84a4965f8a493b3961e03_

```
  374 |     @Throws(RuntimeException::class)
  375 |     suspend fun extractSpendAuthSig(
  376 |         signedPcztBytes: ByteArray,
```

_file_excerpt · [feature-voting/src/main/java/co/electriccoin/zcash/ui/common/provider/VotingCryptoClient.kt](https://github.com/zodl-inc/zodl-android/blob/229dd3bff7490ea90ca4d7d79f3c539d71976f66/feature-voting/src/main/java/co/electriccoin/zcash/ui/common/provider/VotingCryptoClient.kt#L740) · line 740 · SHA-256 4ccbb4af280217f40315dd60e6cbb6a7d76a2b7b300c319293e7b7efea7f1be3_

```
  739 | 
  740 |     override suspend fun extractSpendAuthSig(
  741 |         signedPcztBytes: ByteArray,
```

_file_excerpt · [feature-voting/src/main/java/co/electriccoin/zcash/ui/common/provider/VotingCryptoClient.kt](https://github.com/zodl-inc/zodl-android/blob/229dd3bff7490ea90ca4d7d79f3c539d71976f66/feature-voting/src/main/java/co/electriccoin/zcash/ui/common/provider/VotingCryptoClient.kt#L745) · line 745 · SHA-256 f787a3c12e0d5fe888086ef57dda2c2f0aff4bc5997de85a54a118ee90c47763_

```
  744 |         withContext(Dispatchers.IO) {
  745 |             votingSdk().extractSpendAuthSig(signedPcztBytes, actionIndex)
  746 |         }
```

_file_excerpt · [feature-voting/src/main/java/co/electriccoin/zcash/ui/common/repository/VotingKeystoneRepository.kt](https://github.com/zodl-inc/zodl-android/blob/229dd3bff7490ea90ca4d7d79f3c539d71976f66/feature-voting/src/main/java/co/electriccoin/zcash/ui/common/repository/VotingKeystoneRepository.kt#L285) · line 285 · SHA-256 f1f21eb3f5a82e4d22686fe9f05be8ebeb90679c03eca7b29531284baeebae74_

```
  284 |         val spendAuthSig =
  285 |             votingCryptoClient.extractSpendAuthSig(
  286 |                 signedPcztBytes = signedPcztBytes,
```

_file_excerpt · [feature-voting/src/main/java/co/electriccoin/zcash/ui/common/repository/VotingRecoveryRepository.kt](https://github.com/zodl-inc/zodl-android/blob/229dd3bff7490ea90ca4d7d79f3c539d71976f66/feature-voting/src/main/java/co/electriccoin/zcash/ui/common/repository/VotingRecoveryRepository.kt#L40) · line 40 · SHA-256 5a4fe774c8756d39c81fb8cf5422bc4b8b3071a98c83d8d4ea431fa933ed2373_

```
   39 | ) {
   40 |     fun decodeSpendAuthSig(): ByteArray = Base64.getDecoder().decode(spendAuthSigBase64)
   41 | 
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня. Эвристическое сопоставление шаблонов в исходном тексте без анализа потоков данных. Контекст использования (влияет ли на безопасность) требует ручного подтверждения; находка предварительная.

**Рекомендация.** Следите за постквантовыми планами каждой сети, не используйте открытые ключи повторно и держите подписание готовым к постквантовым схемам по мере их принятия сетями.

**Повторная проверка.** Повторите инвентаризацию после рефакторинга.

### QSI-2026-71099 — 54 бюллетеней в 16 пакет(ах) Maven, нужных только для разработки или сборки

- Серьёзность: **Информационная** · Классификация: Рекомендация по улучшению · Уверенность: Средняя · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependencies:Maven:non-runtime`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch по точным версиям; область применения — из devDependencies, флагов dev в package-lock.json, разделов importers в pnpm, графа Cargo.lock от таблиц Cargo.toml и — для yarn.lock, который область не записывает вовсе — графа файла блокировки, пройденного от package.json. Если рабочее требование в файле блокировки разрешить не удалось, файл остаётся без классификации, чтобы пакет не был отложен в сторону по ошибке.
- Анализатор: dependencies 1.57.0 · 2026-12-24 19:52 UTC
- Балл приоритета: 15.5 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает 54 бюллетеней (25 с оценкой high или critical) для 16 пакет(ов) Maven, которые подтягивают только инструменты разработки или сборки (build-conventions-secant/gradle.lockfile, buildSrc/buildscript-gradle.lockfile): например, com.google.guava:guava@33.3.1-android [build]: GHSA-xxph-c9ww-hj94; com.google.guava:guava@33.3.1-jre [build]: GHSA-xxph-c9ww-hj94; io.netty:netty-codec@4.1.110.Final [build]: GHSA-3p8m-j85q-pgmj, GHSA-558v-64gr-wgg4, GHSA-mj4r-2hfc-f8p6; io.netty:netty-codec-http@4.1.110.Final [build]: GHSA-38f8-5428-x5cv, GHSA-4mp9-239f-g9hg, GHSA-57rv-r2g8-2cj3, GHSA-6cqp-g7gg-8hr5, GHSA-6jqx-86gh-f27w, GHSA-84h7-rjj3-6jx4, GHSA-8c42-7qj2-3j46, GHSA-f6hv-jmp6-3vwv, GHSA-fghv-69vj-qj49, GHSA-gcjf-9mgh-3p7g, GHSA-hvcg-qmg6-jm4c, GHSA-jppx-w49h-x2qq, GHSA-m4cv-j2px-7723, GHSA-mvh2-crg5-v77c, GHSA-pwqr-wmgm-9rr8, GHSA-q4f6-jm68-57ww, GHSA-v8h7-rr48-vmmv, GHSA-xxqh-mfjm-7mv9; io.netty:netty-codec-http2@4.1.110.Final [build]: GHSA-563q-j3cm-6jxm, GHSA-5x3r-wrvg-rp6q, GHSA-93wv-jw9v-4972, GHSA-c2gf-v879-257j, GHSA-c69g-56f8-xwqj, GHSA-f6hv-jmp6-3vwv, GHSA-prj3-ccx8-p6x4, GHSA-w9fj-cfpg-grvv. Манифесты помечают их так (devDependencies, "dev": true в package-lock.json, [dev-dependencies]/[build-dependencies] через граф Cargo.lock), поэтому в поставляемый продукт они не входят.

**Возможные последствия.** Пользователей продукта они не затрагивают. Они могут влиять на машины разработчиков и CI (цепочка поставки): скомпрометированный или уязвимый инструмент способен изменить сборку.

**Шаги воспроизведения.**

```
Найдите пакеты из доказательства на https://osv.dev и проверьте их область применения в build-conventions-secant/gradle.lockfile, buildSrc/buildscript-gradle.lockfile.
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev (Maven)](https://osv.dev/) · build-conventions-secant/gradle.lockfile · SHA-256 a6900229c8e685727f337ab8235505e512db452941fb9aba553301992b165aff_

```
com.google.guava:guava@33.3.1-android [build]: GHSA-xxph-c9ww-hj94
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
org.freemarker:freemarker@2.3.32 [build]: GHSA-27j2-h3m2-8237
org.jdom:jdom2@2.0.6 [build]: GHSA-2363-cqg2-863c
org.jetbrains.kotlin:kotlin-gradle-plugin@2.0.21 [build]: GHSA-r937-wjx7-w2jp
org.jetbrains.kotlin:kotlin-gradle-plugin@2.3.10 [build]: GHSA-r937-wjx7-w2jp
```

**Ограничения проверки.** Данные получены от OSV.dev в зафиксированное время. Области применения взяты из манифестов; собственные build-зависимости крейтов реестра в Cargo.lock не различимы, поэтому множество runtime может оказаться больше реального, но не меньше.

**Рекомендация.** Обновите инструменты в рамках планового обслуживания; в первую очередь пакеты, которые выполняются в CI с секретами или создают релизные артефакты.

**Повторная проверка.** Повторите сканирование зависимостей после обновления.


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
| **подпись транзакций и сообщений** | RedDSA (3) | QSI-2026-71098 | Следите за постквантовыми планами каждой сети, не используйте открытые ключи повторно и держите подписание готовым к постквантовым схемам по мере их принятия сетями |

_Роль определяется по путям файлов, именам функций и коду вокруг совпадений; проверка её подтверждает. Сначала — ключи корня доверия и обёрнутые ключи: их трудно заменить или можно записать уже сегодня._
Анкета готовности для проекта не заполнялась.

### Квантовые алгоритмы, значимые для этой инвентаризации

| Квантовый алгоритм | Действие | Модель атаки | Алгоритмы из инвентаризации (строк) | Что это значит для аудита |
|---|---|---|---|---|
| Алгоритм Шора — дискретный логарифм на эллиптических кривых | взламывает | Q1 | RedDSA (3) | Ключи на эллиптических кривых, по оценкам, падут раньше ключей RSA сопоставимой классической стойкости. В блокчейнах первыми под угрозой монеты, чей открытый ключ уже опубликован (повторно используемые адреса, выходы pay-to-public-key и Taproot); планируйте переход на постквантовые подписи и до этого избегайте повторного использования ключей. |
| Алгоритм Гровера — поиск ключа и прообразов | ослабляет (более длинные ключи восстанавливают запас) | Q1 | ChaCha20-Poly1305 (2), SHA-2 (1) | Не взлом. Ключи 256 бит (AES-256, ChaCha20) сохраняют хороший запас; AES-128 соответствует категории 1 NIST, но некоторые регуляторы требуют 256-битных ключей в квантово-устойчивых системах (см. запись AES-128). Для долгоживущих данных предпочитайте 256-битные ключи; 256-битные хеши для стойкости к прообразам менять не нужно. |
| Брассар–Хойер–Тапп — поиск коллизий | ослабляет (более длинные ключи восстанавливают запас) | Q1 | SHA-2 (1) | 256-битные хеши (SHA-256, SHA3-256) остаются достаточными по стойкости к коллизиям; 160-битные хеши слабы уже классически (коллизии SHA-1 практичны). Где нужны категории NIST 4–5, используйте хеши на 384/512 бит. |

_Действие: взламывает — алгоритм нужно заменить; ослабляет — более длинные ключи или выходы восстанавливают запас; учтено в стандартных параметрах — при стандартных наборах действий не требуется; только при суперпозиционных запросах — к обычному применению неприменимо._


### CNSA 2.0 АНБ и эта инвентаризация

**Пока не CNSA 2.0. Строки инвентаризации: вне набора — 6.**

| Алгоритм (набор параметров) | Строк | Что требует CNSA 2.0 |
|---|---|---|
| **Не входит в CNSA 2.0** | | |
| RedDSA | 3 | ML-DSA-87 (для подписи ПО и прошивок — LMS или XMSS) |
| ChaCha20-Poly1305 | 2 | AES-256 |
| SHA-2 (SHA-256) | 1 | SHA-384 или SHA-512 |

_Не оценивались: строк видов, для которых в наборе нет алгоритма (режимы, хеширование паролей, протоколы, форматы, системы доказательств), — 0; строк библиотек — 2: CNSA 2.0 оценивает алгоритмы, а не пакеты; строк, не сопоставленных с реестром, — 0._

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
| P3 | QSI-2026-71098 | Внесите RedDSA (исходный код) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P4 | QSI-2026-71098 | Запланируйте переход с RedDSA на постквантовую схему подписи, которую примет сеть или протокол; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь RedDSA только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-71099 | Обновите зависимости разработки и сборки из доказательства. | устранение первопричины | Сканирование не сообщает бюллетеней для пакетов инструментов, либо оставшиеся зафиксированы. |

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
7. Common Vulnerability Scoring System v3.1: Specification Document — FIRST. <https://www.first.org/cvss/v3.1/specification-document> (final)
8. D. J. Bernstein — Cost analysis of hash collisions: Will quantum computers make SHARCS obsolete? (2009) — cr.yp.to. <https://cr.yp.to/hash/collisioncost-20090823.pdf> (paper dated 2009-08-23)
9. D. Litinski — How to compute a 256-bit elliptic curve private key with only 50 million Toffoli gates (arXiv:2306.08585) — arXiv. <https://arxiv.org/abs/2306.08585> (preprint (2023-06-14): 6000 modules × 1152 physical qubits, one key per 10 minutes under its architecture assumptions)
10. F. Valsorda — What to Make of the NSA Advisory — words.filippo.io. <https://words.filippo.io/nsa-advisory/> (expert reading of 2026-12-02 (re-affirmed 2026-12-04) that quotes the advisory: 256-bit elliptic curves (P-256, Curve25519/X25519/Ed25519) are likely broken or much weaker than thought; RSA and P-384 an interim; ML-KEM and ML-DSA fine. An interpretation: NSA has not named the affected algorithms)
11. FIPS 203 — Module-Lattice-Based Key-Encapsulation Mechanism Standard (ML-KEM) — NIST. <https://csrc.nist.gov/pubs/fips/203/final> (final (August 2024))
12. FIPS 204 — Module-Lattice-Based Digital Signature Standard (ML-DSA) — NIST. <https://csrc.nist.gov/pubs/fips/204/final> (final (August 2024))
13. FIPS 205 — Stateless Hash-Based Digital Signature Standard (SLH-DSA) — NIST. <https://csrc.nist.gov/pubs/fips/205/final> (final (August 2024))
14. G. Brassard, P. Høyer, A. Tapp — Quantum Algorithm for the Collision Problem (LATIN '98; arXiv:quant-ph/9705002) — Springer / arXiv. <https://arxiv.org/abs/quant-ph/9705002> (peer-reviewed article: collisions of r-to-one functions in O((N/r)^{1/3}) expected evaluations)
15. J. Proos, C. Zalka — Shor's discrete logarithm quantum algorithm for elliptic curves (Quantum Inf. Comput. 3(4), 2003; arXiv:quant-ph/0301141) — Quantum Information & Computation. <https://doi.org/10.26421/QIC3.4-3> (peer-reviewed article)
16. L. K. Grover — A fast quantum mechanical algorithm for database search (STOC 1996) — ACM. <https://doi.org/10.1145/237814.237866> (peer-reviewed article)
17. M. Amy et al. — Estimating the cost of generic quantum pre-image attacks on SHA-2 and SHA-3 (SAC 2016; arXiv:1603.09383) — Springer / arXiv. <https://arxiv.org/abs/1603.09383> (peer-reviewed article: SHA-256 about 2^153.8 surface-code cycles on 2^12.6 logical qubits; SHA3-256 about 2^146.5 cycles on 2^20)
18. M. Cain et al. — Shor's algorithm is possible with as few as 10,000 reconfigurable atomic qubits (arXiv:2603.28627) — arXiv. <https://arxiv.org/abs/2603.28627> (preprint (2026-03-30): P-256 in a few days with 26,000 physical neutral-atom qubits; RSA-2048 one to two orders of magnitude longer)
19. M. Jenkins, A. Becker — CNSA Suite 2.0 Profile for Certificates and Certificate Revocation Lists (draft-jenkins-cnsa2-pkix-profile-08) — IETF Internet-Draft by NSA's Center for Cybersecurity Standards. <https://datatracker.ietf.org/doc/draft-jenkins-cnsa2-pkix-profile/> (Informational draft, revision 08 of 2026-12-02; read 2026-12-04. NSA selected ML-DSA-87 and ML-KEM-1024 from NIST's post-quantum standards; with SHA-384 (preferred) or SHA-512, AES-256 and LMS/XMSS they make up CNSA 2.0. Certificates are signed with ML-DSA-87; HashML-DSA is not permitted.)
20. M. Mosca — Cybersecurity in an Era with Quantum Computers: Will We Be Ready? (IEEE Security & Privacy, 2018) — IEEE. <https://doi.org/10.1109/MSP.2018.3761723> (peer-reviewed article; source of the x + y > z migration inequality)
21. M. Roetteler, M. Naehrig, K. Svore, K. Lauter — Quantum resource estimates for computing elliptic curve discrete logarithms (ASIACRYPT 2017) — IACR / arXiv. <https://arxiv.org/abs/1706.06752> (peer-reviewed article: at most 9n + 2⌈log2 n⌉ + 10 qubits and 448 n^3 log2 n + 4090 n^3 Toffoli gates)
22. NIAP Policy Letter #33 — CNSA transition for Common Criteria evaluations — National Information Assurance Partnership (NIAP). <https://www.niap-ccevs.org/Policy/policy-ltr-33.pdf> (as summarised by atsec on 2026-09-04 (QSI could not fetch the letter): from 2027-01-01 NIAP accepts into evaluation only products at least CNSA 1.0 compliant (non-compliant ones not posted after 2027-07-01); from 2028-01-01 only products CNSA 2.0 compliant for every cryptographic function (non-compliant ones not posted after 2029-01-01))
23. NIST IR 8547 — Transition to Post-Quantum Cryptography Standards — NIST. <https://csrc.nist.gov/pubs/ir/8547/final> (final (2026-10-27; the initial public draft of November 2024 is obsoleted). Tables 2 and 4: ECDSA, EdDSA and RSA signatures, finite-field and elliptic-curve DH and MQV, and RSA key establishment are deprecated after 2030 and disallowed after 2035 at every key size — the draft deprecated only the 112-bit level. A composite (hybrid) key establishment stays FIPS 140-validatable while one input comes from an approved scheme. Repeats the federal deadlines of OMB M-26-15: post-quantum key establishment by 2030-12-31 and signatures by 2031-12-31 for high value assets and high impact systems)
24. NIST — Post-Quantum Cryptography Standardization: Evaluation Criteria, Security (Call for Proposals, Section 4.A.5) — NIST. <https://csrc.nist.gov/Projects/Post-Quantum-Cryptography/Post-Quantum-Cryptography-Standardization/Evaluation-Criteria/Security-(Evaluation-Criteria)> (security categories: AES-128 key search 2^170/MAXDEPTH quantum gates, AES-192 2^233/MAXDEPTH, AES-256 2^298/MAXDEPTH; MAXDEPTH 2^40–2^96)
25. NSA — Announcing the Commercial National Security Algorithm Suite 2.0 (U/OO/194427-22, PP-22-1338, Ver. 1.0) — NSA. <https://media.defense.gov/2025/May/30/2003728741/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS.PDF> (cybersecurity advisory for U.S. National Security Systems; the file at this 2025 address carries the September 2022 Ver. 1.0 text (PP-22-1338). Read in full on 2026-12-07 from a copy the owner saved (automated download is refused). Table IV: AES-256, CRYSTALS-Kyber and -Dilithium at Level V (now ML-KEM-1024 and ML-DSA-87), SHA-384 or SHA-512, and LMS and XMSS for signing firmware and software ('All parameters approved for all classification levels', LMS 'SHA256/192 recommended'; 'all NIST SP 800-208 algorithms are approved for this use case', with SP 800-208's state management and signing in hardware; the FAQ v2.2 of October 2026 narrows this: 'The multi-tree algorithms HSS and XMSSMT are not allowed'). Table V, CNSA 1.0: AES-256, ECDH and ECDSA over P-384, SHA-384, DH and RSA with a 3072-bit minimum modulus. Per-category transition dates (signing 2025/2030; browsers, servers and cloud 2025/2033; networking 2026/2030; operating systems 2027/2033; niche equipment 2030/2033; custom and legacy replaced by 2033; complete by 2035), which CNSS Policy 15 of 2025 overtakes: CNSA 2.0 mandated by 31 December 2031 (FAQ v2.2). Footnote 1: hybrid solutions 'may be allowed or required due to protocol standards, product availability, or interoperability requirements', but CNSA 2.0 algorithms become mandatory to select. 'Using any cryptographic algorithms the National Manager did not approve is generally not allowed, and requires a waiver.')
26. NSA — Immediate Actions to Push Toward Post-Quantum (Cybersecurity Advisory PP-26-4956) — NSA. <https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF> (cybersecurity advisory of 2026-12-02 for National Security Systems, the Department of War and the Defense Industrial Base, cleared for broad release. Six actions: inventory; TLS 1.3 with post-quantum settings ('If needing a hybrid key exchange, configure according to IETF RFC 10024'); CAs and roots for the new algorithms ('RSA 3K or P-384 as the base size for roots', 2K only for legacy support); re-issued certificates, PKI and code signing; vendor updates; isolation and traffic monitoring, with CNSA 1.0 as the interim where CNSA 2.0 cannot run yet. The inventory is to flag 'algorithms not approved in CNSA 2.0 or CNSA 1.0 (e.g., DSA, elliptic curves other than P-384 or P-521 for ECDH or ECDSA, EdDSA, deprecated Diffie-Hellman groups, pairing-based cryptography)', and weaker curves and 'deprecated DH options (e.g., IKE groups 22-24)' are to be removed from preferences. Names no affected algorithm. Its appendix repeats CNSS Policy 15's tables: CNSA 2.0 (ML-DSA-87 'in any use case, including signing firmware and software'; LMS and XMSS; SHA3-384 or SHA3-512 'for internal hardware functionality only') and CNSA 1.0 (ECDH and ECDSA over P-384 only). Read in full on 2026-12-07 from a copy the owner saved (automated download is refused).)
27. NSA — NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems — NSA. <https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/> (press release of 2026-12-02, read 2026-12-07: 'Frontier SI companies have engaged with the U.S. government to responsibly disclose recent discoveries that impact the security of some cryptographic systems currently in use'; firmware signatures and hardware roots of trust first; CNSA 2.0 in acquisitions; inventory, assess risk, triage and implement)
28. NSA — The Commercial National Security Algorithm Suite 2.0 and Quantum Computing FAQ (Ver. 2.2, U/OO/6072712-26, PP-26-3194) — NSA. <https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0__FAQ_v2.2.PDF> (October 2026 (PDF dated 2026-10-13), the version NSA's advisory of 2026-12-02 cites; read in full on 2026-12-07 from a copy the owner saved (automated download is refused). Only single-tree LMS and XMSS ('The multi-tree algorithms HSS and XMSSMT are not allowed'), LMS SHA-256/192 preferred, signers CMVP-validated, verifiers CAVP; SLH-DSA 'not approved for any use in NSS'; validated ML-DSA for all signing uses, HashML-DSA not allowed, external mu fine; SHA3-384/512 only for integrity checks inside hardware, SHA-3 and SHAKE not general-purpose; no FN-DSA, no Ascon; hybrids not required, and NSS PKI without composite certificates. CNSS Policy 15's dates: new acquisitions CNSA 2.0 from 1 January 2027, no new product with a non-quantum-resistant burned-in root of trust from 2027, NIAP archiving from late 2027, equipment that cannot support CNSA 2.0 phased out by 31 December 2030, CNSA 2.0 mandated by 31 December 2031. Cryptocurrencies are 'typically not considered NSS' and 'may choose whether to follow NSA public guidance'.)
29. OSV.dev — open-source vulnerability database and API — Open Source Security Foundation. <https://osv.dev/> (the database QSI queries for each exactly pinned version; every advisory id in a finding resolves at https://osv.dev/vulnerability/<id>)
30. P. W. Shor — Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer (SIAM J. Comput., 1997) — SIAM. <https://doi.org/10.1137/S0097539795293172> (peer-reviewed article)
31. R. Babbush et al. — Securing Elliptic Curve Cryptocurrencies against Quantum Vulnerabilities: Resource Estimates and Mitigations (arXiv:2603.28846) — arXiv. <https://arxiv.org/abs/2603.28846> (preprint (2026-03-30, v2 2026-04-15): 256-bit ECDLP with < 1200 logical qubits and < 90 M Toffoli gates (or < 1450 and < 70 M); < 500,000 physical qubits at 10^-3 error, minutes)
32. S. Jaques, M. Naehrig, M. Roetteler, F. Virdia — Implementing Grover oracles for quantum key search on AES and LowMC (EUROCRYPT 2020; arXiv:1910.01700) — Springer / arXiv. <https://arxiv.org/abs/1910.01700> (peer-reviewed article: lower cost estimates for the AES key searches that define the NIST categories)

## Приложения: Криптографическая инвентаризация

По происхождению: собственный код 8 (3 уязвимы для алгоритма Шора).

| Алгоритм | Параметр | Библиотека | Расположение | Квантовый статус | Классический статус |
|---|---|---|---|---|---|
| ChaCha20-Poly1305 | ChaCha20-Poly1305 |  | ui-lib/src/main/java/co/electriccoin/zcash/ui/common/serialization/addressbook/AddressBookEncryptor.kt:8 | сниженный запас (Гровер), одобрен | допустимо |
| ChaCha20-Poly1305 | ChaCha20-Poly1305 |  | ui-lib/src/main/java/co/electriccoin/zcash/ui/common/serialization/metadata/MetadaEncryptor.kt:10 | сниженный запас (Гровер), одобрен | допустимо |
| SHA-2 | SHA-256 |  | feature-voting/src/main/java/co/electriccoin/zcash/ui/common/model/voting/StaticVotingConfig.kt:150 | Гровер: допустимо по NIST, ниже рекомендаций ECCG/ANSSI | допустимо |
| Crypto library | 1.79 | org.bouncycastle:bcprov-jdk18on (Bouncy Castle) | build-conventions-secant/gradle.lockfile:121 | н/п | допустимо |
| Crypto library | 1.79 | org.bouncycastle:bcprov-jdk18on (Bouncy Castle) | buildscript-gradle.lockfile:132 | н/п | допустимо |
| RedDSA |  |  | feature-voting/src/main/java/co/electriccoin/zcash/ui/common/provider/VotingCryptoClient.kt:375 | уязвим (Шор) | допустимо |
| RedDSA |  |  | feature-voting/src/main/java/co/electriccoin/zcash/ui/common/repository/VotingKeystoneRepository.kt:285 | уязвим (Шор) | допустимо |
| RedDSA |  |  | feature-voting/src/main/java/co/electriccoin/zcash/ui/common/repository/VotingRecoveryRepository.kt:40 | уязвим (Шор) | допустимо |

## Приложения: Входные файлы

| Файл | Размер | SHA-256 | Маскирования |
|---|---|---|---|
| app/build.gradle.kts | 14989 | `255547ad32a592028c134c3c82426720368b9db087cb184871d2698e96dde731` | 0 |
| app/src/main/java/co/electriccoin/zcash/app/CoroutineApplication.kt | 590 | `b444ec80dc1324a65955b3bc943a1df783d57cd3efa5f06634791cc4712880b9` | 0 |
| app/src/main/java/co/electriccoin/zcash/app/ZcashApplication.kt | 7375 | `f8fb5f44196362ceeb581e7a8cbf66ebf086cf161ad93e470852e70b5269d0a1` | 0 |
| build-conventions-secant/build.gradle.kts | 2029 | `4560a59d58c05c291c7ee6bbecf4d985630294c0f6cb6db232a0a410c3d56f6c` | 0 |
| build-conventions-secant/gradle.lockfile | 13783 | `36c7f9ed02cbec309e683a3cce411b65666a6c8fb128a3bca745da5274e76a48` | 0 |
| build-conventions-secant/settings.gradle.kts | 1154 | `0d454621514f2f8b656ca2aa57892b14704774575168fe767778b2e3b54aeba8` | 0 |
| build-conventions-secant/src/main/kotlin/model/BuildType.kt | 136 | `7c6e05a8d96d03f42603bff0cc827652c324b072c6706892ae929cfde2b85a5d` | 0 |
| build-conventions-secant/src/main/kotlin/model/Dimensions.kt | 412 | `1dd57ce2668e906422b5e17169dc232faa15e1be33c099351211c1623b3c800f` | 0 |
| build-conventions-secant/src/main/kotlin/publish/ChangelogEntry.kt | 1548 | `331091b51d9e95c725715da546c4c853241aac7d39cc8da2ccba87b4007784ec` | 0 |
| build-conventions-secant/src/main/kotlin/publish/ChangelogParser.kt | 7586 | `685655968aedd89c3bc54ceaf97b0f1ff1d791099ddeb8b8081353ae5d00abd7` | 0 |
| build-conventions-secant/src/main/kotlin/publish/secant.publish-conventions.gradle.kts | 16580 | `31c4dbde955f54bf631472d04b69511f580474940b9a5b14dc5f95b1266e85b6` | 0 |
| build-conventions-secant/src/main/kotlin/secant.android-build-conventions.gradle.kts | 10054 | `969ac231a6e210e58813ad574ce6b3de7609adb9ef883c8d3fd7f759e6f49d7f` | 0 |
| build-conventions-secant/src/main/kotlin/secant.dependency-conventions.gradle.kts | 585 | `a2a118d1af2fa94300ffb32a1e1f91ac818c2ab62f7016300d6bee38b05a25a2` | 0 |
| build-conventions-secant/src/main/kotlin/secant.detekt-conventions.gradle.kts | 1309 | `a3758325e7ea22108340aa456bdb009c2ba6379bcd85febc01c83c7b2ef9018b` | 0 |
| build-conventions-secant/src/main/kotlin/secant.jacoco-conventions.gradle.kts | 1190 | `3bdd77aaa8bb7e19f15a5425bb81d2398a4768895bc998b4d985d9ec36c44bd6` | 0 |
| build-conventions-secant/src/main/kotlin/secant.kotlin-multiplatform-build-conventions.gradle.kts | 798 | `78647bc967ac9af55eeb17e0a9b1fe33ba38a72d8f9e07cfa4e301547c8b49da` | 0 |
| build-conventions-secant/src/main/kotlin/secant.kover-conventions.gradle.kts | 674 | `94256fe1be161162e02e95bf43d5bce261162284769e0239eebb36d8c7c5db16` | 0 |
| build-conventions-secant/src/main/kotlin/secant.ktlint-conventions.gradle.kts | 1297 | `cfca62bc91fa4dfb84fdd5249c0b0009f3754cbc92c4a6a22585023db8bad7b5` | 0 |
| build-conventions-secant/src/main/kotlin/secant.rosetta-conventions.gradle.kts | 1463 | `57d28a87672a1c2abed373c9ff0992116d5e7ccf8f0b5d51fa26ebd5797d8088` | 0 |
| build-info-lib/build.gradle.kts | 3613 | `5bce1548972ed9d84038580b7e35186cd1d1c45782552d2aea4efe6a241e5abf` | 0 |
| build-info-lib/gradle.lockfile | 10031 | `8ad76d5860b9e064816169b11d70930b30191e2bde4f7e372334c10947f346da` | 0 |
| build.gradle.kts | 7206 | `a1beabea0474f9569b1384e395838039624a01bc87bf105768a7cf8677637101` | 0 |
| buildSrc/build.gradle.kts | 1843 | `0ce3002f16bb5cf225276b22132b5593ac122f9e51c8b0927f56f5952b0a45a7` | 0 |
| buildSrc/buildscript-gradle.lockfile | 1828 | `0127ef82be92530d94f3644dbbd83e839de199c1a0da261b11fa93beec188340` | 0 |
| buildSrc/gradle.lockfile | 2632 | `828db4a23aab80e28835443e24868f49c715ed33741027147d095c9ef2fa4ad0` | 0 |
| buildSrc/settings.gradle.kts | 30 | `b8470bc512f9ada4677ceb3a576d2fa89017c1fb82024737c384453311b449d3` | 0 |
| buildSrc/src/main/kotlin/co/electriccoin/zcash/Git.kt | 663 | `a60af3e4c5829197535c0398bf264f1d7241f4ea6afaacc4a22c273af8023171` | 0 |
| buildscript-gradle.lockfile | 10086 | `81132b192ac1bef540721c9d21392f8ec53474685fa4994ce5f9e41ed91149e7` | 0 |
| configuration-api-lib/build.gradle.kts | 870 | `6823826ed08b4a36fa8a564c18082811b4a9ce24b54755287a9fad4ac565121d` | 0 |
| configuration-api-lib/gradle.lockfile | 12858 | `9428fd966f641e75dce609a5e07b1ca2874548f7fefbc7a4426f55670f58b2ef` | 0 |
| configuration-api-lib/src/commonMain/kotlin/co/electriccoin/zcash/configuration/api/ConfigurationProvider.kt | 681 | `704639907206fa24cb0b0d70550104bf41db99bfb6617349d0ab73284253b598` | 0 |
| configuration-api-lib/src/commonMain/kotlin/co/electriccoin/zcash/configuration/api/MergingConfigurationProvider.kt | 2811 | `4d3dd37fb4eadaea12e0452a5dcea55cc6f69c9d4472620f6c260fc82226e35d` | 0 |
| configuration-api-lib/src/commonMain/kotlin/co/electriccoin/zcash/configuration/model/entry/BooleanConfigurationEntry.kt | 525 | `26695d294835deff41411c3c6ecdec825c581e9b416192bda92712d015904613` | 0 |
| configuration-api-lib/src/commonMain/kotlin/co/electriccoin/zcash/configuration/model/entry/ConfigKey.kt | 1214 | `86f51235e30b97953ed74504b4d7fbfc569bb418630084208082ad4df1484160` | 0 |
| configuration-api-lib/src/commonMain/kotlin/co/electriccoin/zcash/configuration/model/entry/DefaultEntry.kt | 1358 | `4b958e25487943d0a2bc5f5485b2496fe8ddbcf03dc66787facab7eee92132c4` | 0 |
| configuration-api-lib/src/commonMain/kotlin/co/electriccoin/zcash/configuration/model/entry/IntegerConfigurationEntry.kt | 513 | `731f843636dfcb5206ec3ccf915dae1d9e2ab43d5b15ef74e3becfceace7b7f4` | 0 |
| configuration-api-lib/src/commonMain/kotlin/co/electriccoin/zcash/configuration/model/entry/StringConfigurationEntry.kt | 362 | `0ce5d558832295eabd700e131436d2c3aae6384b4bf359c449d1ecca9bc3ff03` | 0 |
| configuration-api-lib/src/commonMain/kotlin/co/electriccoin/zcash/configuration/model/exception/ConfigurationParseException.kt | 348 | `7011b44e40b5b126ddb6ebaf4d4fa720486fd2f76ccab90291b922d84f6c091d` | 0 |
| configuration-api-lib/src/commonMain/kotlin/co/electriccoin/zcash/configuration/model/map/Configuration.kt | 1851 | `a0b9bb98956582feec6edd027aff4783437bd654881756ffcbd3a15c98d7daa9` | 0 |
| configuration-api-lib/src/commonMain/kotlin/co/electriccoin/zcash/configuration/model/map/StringConfiguration.kt | 1875 | `18a826f55dada1f4e27acde62e3880cb80eec74b60eb16019e20a2277c285834` | 0 |
| configuration-impl-android-lib/build.gradle.kts | 1037 | `49160ef9121ccf4b1de4562dd85c27ffca4118ad316d8fe40ac14a8335b7c1e6` | 0 |
| configuration-impl-android-lib/src/main/java/co/electriccoin/zcash/configuration/AndroidConfigurationFactory.kt | 961 | `f8736b3dc47d7a06365e5ce0eaacbf0d69798178b4c47c0ff57c814b0b8139c4` | 0 |
| configuration-impl-android-lib/src/main/java/co/electriccoin/zcash/configuration/internal/intent/ConfigurationIntent.kt | 208 | `b786120ad1f8437aa948c1933ab01bab0efa945007139a8074abe3615b1e0648` | 0 |
| configuration-impl-android-lib/src/main/java/co/electriccoin/zcash/configuration/internal/intent/IntentConfigurationProvider.kt | 1052 | `c5736646692c6c2f3f4fb3e7b8c79d8c74913cb13983cb4eb8e657802e5950ad` | 0 |
| configuration-impl-android-lib/src/main/java/co/electriccoin/zcash/configuration/internal/intent/IntentConfigurationReceiver.kt | 1529 | `c2adcd2bd74067d06d08fd93c9ab6638cc9983fdab3048a6585e8570a9dbca85` | 0 |
| crash-android-lib/build.gradle.kts | 2367 | `8d131059ca9cf400baa78d4f8fe7bf65a7d74f76ebcf3bcc58c26d609c203f90` | 0 |
| crash-android-lib/gradle.lockfile | 6678 | `1b9251d6a27450e54e1cc26d169ddbb98166f3b043c1dbaf0456ad00eeb6ae30` | 0 |
| crash-android-lib/src/foss/kotlin/co/electriccoin/zcash/crash/android/internal/ListCrashReportersImpl.kt | 378 | `efa0d88bba57d49633279dcb98ab4f84c68f8fde227ef35c7dea2aec198595af` | 0 |
| crash-android-lib/src/internal/kotlin/co/electriccoin/zcash/crash/android/internal/ListCrashReportersImpl.kt | 378 | `efa0d88bba57d49633279dcb98ab4f84c68f8fde227ef35c7dea2aec198595af` | 0 |
| crash-android-lib/src/main/kotlin/co/electriccoin/zcash/crash/android/AndroidExceptionPath.kt | 1273 | `7549fb24b7e229c1aad35245c244397f8c58c4e4cb79694cb824e86edbc7b4fb` | 0 |
| crash-android-lib/src/main/kotlin/co/electriccoin/zcash/crash/android/GlobalCrashReporter.kt | 2124 | `c1283acdba902e40a252f4d08804008a57565bb1b926a13ff3ac7a07425c5fe7` | 0 |
| crash-android-lib/src/main/kotlin/co/electriccoin/zcash/crash/android/di/CrashReportersProvider.kt | 210 | `8c530e90ebb04463166558b57f29f59b8a8f015ab5f1d963223422191f3e9ed9` | 0 |
| crash-android-lib/src/main/kotlin/co/electriccoin/zcash/crash/android/di/ProviderModule.kt | 207 | `d53c14f89ea93f28f079c0d443ef825be4eebe709cda7aa0a36494e2a5c1f266` | 0 |
| crash-android-lib/src/main/kotlin/co/electriccoin/zcash/crash/android/internal/CrashReporter.kt | 490 | `3cd98eed8d261a0baa32dde02f737e702fbd41b165d6197db3655bd890514045` | 0 |
| crash-android-lib/src/main/kotlin/co/electriccoin/zcash/crash/android/internal/ListCrashReporters.kt | 183 | `845c7e8ce73b0ca56f3739bb961d262e7dd6b608ed6b304cb7804b3bec78e950` | 0 |
| crash-android-lib/src/main/kotlin/co/electriccoin/zcash/crash/android/internal/local/AndroidExceptionReporter.kt | 1059 | `7eff9c921f69fe6ee8aef9c4b8bc11dd0307a254292bd6e40a68e7cc2ab6786f` | 0 |
| crash-android-lib/src/main/kotlin/co/electriccoin/zcash/crash/android/internal/local/AndroidReportableException.kt | 2702 | `b52d57889c90d74fc185dab2007a4c178a39bc635085534739e82088b5153c3a` | 0 |
| crash-android-lib/src/main/kotlin/co/electriccoin/zcash/crash/android/internal/local/AndroidUncaughtExceptionHandler.kt | 1975 | `5f2d1915396b773da03e8060233e9d7237fa931f8927248132bb45414d866892` | 0 |
| crash-android-lib/src/main/kotlin/co/electriccoin/zcash/crash/android/internal/local/CrashProcessNameContentProvider.kt | 218 | `7e6f95b9456a936056979ba0c21a137f089b79702764486b085686524a9143ee` | 0 |
| crash-android-lib/src/main/kotlin/co/electriccoin/zcash/crash/android/internal/local/ExceptionReceiver.kt | 1490 | `94bcf034627a167eee58fe5e231d3fb9acacd085f11c71ab1fd65b47e2ac157d` | 0 |
| crash-android-lib/src/main/kotlin/co/electriccoin/zcash/crash/android/internal/local/LocalCrashReporter.kt | 1626 | `b1432f6be25bedf8ec100714586b3cbdd5ce3bc2cf556b15ff085486dddea408` | 0 |
| crash-android-lib/src/zcashmainnetStoreDebug/kotlin/co/electriccoin/zcash/crash/android/internal/ListCrashReportersImpl.kt | 811 | `20923f2ef88b1abf12fa5bd7b56012e816f160d0cbd310a14368a4c0e6b7f7c2` | 0 |
| crash-android-lib/src/zcashmainnetStoreDebug/kotlin/co/electriccoin/zcash/crash/android/internal/firebase/FirebaseAppCache.kt | 1148 | `652faa02417ac090701d32a54bda0a6b782ce47737c56c450ee2e047a8c04798` | 0 |
| crash-android-lib/src/zcashmainnetStoreDebug/kotlin/co/electriccoin/zcash/crash/android/internal/firebase/FirebaseCrashReporter.kt | 5023 | `8e8d26e9e43632b2a4b0a0c86175a71a056d65f7816d4cf65315e5d09eb9b1fc` | 0 |
| crash-android-lib/src/zcashmainnetStoreRelease/kotlin/co/electriccoin/zcash/crash/android/internal/ListCrashReportersImpl.kt | 938 | `a7ab4b8f1704e7f49841a97760d97802e6c1a0d36e701814fe95969dbe2d59fd` | 0 |
| crash-android-lib/src/zcashmainnetStoreRelease/kotlin/co/electriccoin/zcash/crash/android/internal/firebase/FirebaseAppCache.kt | 1148 | `652faa02417ac090701d32a54bda0a6b782ce47737c56c450ee2e047a8c04798` | 0 |
| crash-android-lib/src/zcashmainnetStoreRelease/kotlin/co/electriccoin/zcash/crash/android/internal/firebase/FirebaseCrashReporter.kt | 5023 | `65c4965bfe09e48956a738a1771fef6694de4fd855dfe0ab09733dacedaa02ba` | 0 |
| crash-android-lib/src/zcashtestnetStoreDebug/kotlin/co/electriccoin/zcash/crash/android/internal/ListCrashReportersImpl.kt | 811 | `20923f2ef88b1abf12fa5bd7b56012e816f160d0cbd310a14368a4c0e6b7f7c2` | 0 |
| crash-android-lib/src/zcashtestnetStoreDebug/kotlin/co/electriccoin/zcash/crash/android/internal/firebase/FirebaseAppCache.kt | 1148 | `652faa02417ac090701d32a54bda0a6b782ce47737c56c450ee2e047a8c04798` | 0 |
| crash-android-lib/src/zcashtestnetStoreDebug/kotlin/co/electriccoin/zcash/crash/android/internal/firebase/FirebaseCrashReporter.kt | 5023 | `65c4965bfe09e48956a738a1771fef6694de4fd855dfe0ab09733dacedaa02ba` | 0 |
| crash-android-lib/src/zcashtestnetStoreRelease/kotlin/co/electriccoin/zcash/crash/android/internal/ListCrashReportersImpl.kt | 938 | `a7ab4b8f1704e7f49841a97760d97802e6c1a0d36e701814fe95969dbe2d59fd` | 0 |
| crash-android-lib/src/zcashtestnetStoreRelease/kotlin/co/electriccoin/zcash/crash/android/internal/firebase/FirebaseAppCache.kt | 1148 | `652faa02417ac090701d32a54bda0a6b782ce47737c56c450ee2e047a8c04798` | 0 |
| crash-android-lib/src/zcashtestnetStoreRelease/kotlin/co/electriccoin/zcash/crash/android/internal/firebase/FirebaseCrashReporter.kt | 5023 | `65c4965bfe09e48956a738a1771fef6694de4fd855dfe0ab09733dacedaa02ba` | 0 |
| crash-lib/build.gradle.kts | 941 | `2ddf675916196fa9ce332648e98301cc72b046812d911809a99b9f2c594b01be` | 0 |
| crash-lib/gradle.lockfile | 22360 | `d57e6812af712d0eecece6bb49351baf894de2f89a56b31b608217ce43fb3100` | 0 |
| crash-lib/src/commonMain/kotlin/co/electriccoin/zcash/crash/ReportableException.kt | 267 | `8750373c79d7a570e48f665e18ae6bcdbe14a5d9559e7514f3c45b0dbb676183` | 0 |
| crash-lib/src/commonMain/kotlin/co/electriccoin/zcash/crash/ReportedException.kt | 235 | `0431d751b63caafc006483a7c29e1aa8f1075c4389385ba28c83ef93a7cf822d` | 0 |
| crash-lib/src/commonMain/kotlin/co/electriccoin/zcash/crash/fixture/ReportableExceptionFixture.kt | 805 | `6401a470d6c008b9d3cd90342c90526a6ba3ebfcff2913d6e74648a4442dfa92` | 0 |
| crash-lib/src/jvmMain/kotlin/co/electriccoin/zcash/crash/ExceptionPath.kt | 1386 | `a3a879e8a4c58a6c71d6f8ac50c6fdfa4ee3ade65a0373225cfd3e533fd4666e` | 0 |
| crash-lib/src/jvmMain/kotlin/co/electriccoin/zcash/crash/ReportableExceptionExt.kt | 663 | `6a39b40946ed9a21b105b3a408a0aa3d377eb8901dfb2955db83984ab9a13f72` | 0 |
| crash-lib/src/jvmMain/kotlin/co/electriccoin/zcash/crash/ReportedExceptionExt.kt | 936 | `124cc4b40e07350640ad92615cf5ecc8e1b3b250234552c2561572b0c5336910` | 0 |
| feature-ledger/build.gradle.kts | 2494 | `8755f1595ae58b2b71690553254d4550c72950999c80a1a181134eaa0da3e6a7` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ledger/FeatureLedgerImpls.kt | 3508 | `3f9d765bd6cf7744bad69eda09b789b4d6ef95e61f804d6137a2fab27f845939` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ledger/di/FeatureLedgerModule.kt | 5515 | `533ad9c55771c446d319a1ebf48b36b960642d4c1f330ddbf75f80ef6abf7788` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/common/datasource/LedgerDeviceDataSource.kt | 8534 | `4ea00428be0e13fa7ab6c39a6736f2b568d3bfb1a8fde584e87b8adfe73b919a` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/common/datasource/LedgerSigningDataSource.kt | 8672 | `59ee99ee7a746f14956657b79629de309888b5c71f057b30d82ade6409d81d2e` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/common/model/LedgerIssue.kt | 17815 | `fea94b18f690c41c27a451063fcef235e703c4ae01228e3f7cfdf03d54053342` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/common/model/LedgerPairingTimedOutException.kt | 363 | `49fc07d106be466db20c9e21b7361118d36347e54f255fd39db7ce749c283cfb` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/common/model/LedgerSigningState.kt | 1850 | `8643614648b7fff249f043c18278e65266fb95cd16fee99c2d714641fe43e43d` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/common/provider/LedgerScannerProvider.kt | 1841 | `cfa808eae74ca10c82708ce6ad498ebd363566f08f3e0696e234a6144d6e745f` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/common/repository/LedgerPairingRepository.kt | 1196 | `d8a70960fe6ea8a77383e3f87bd60982e4c63b5e0864dd4b34f9ecfda80836f4` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/common/repository/LedgerProposalRepository.kt | 26137 | `71c876afb72e0a5247e5cb6f99434719eaee163d30aafeec7ad1218afa85c72a` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/common/repository/LedgerRepairTargetRepository.kt | 1783 | `734e97f463931018fc1b2875988a438e98398efd47ec593082911d628e974fe5` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/common/repository/LedgerSelectedDeviceRepository.kt | 1815 | `fd3c49d395e6fa348b47ff1e1af51754e29e66488e58dde3448a1eafce661313` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/common/usecase/CancelLedgerSigningUseCase.kt | 1299 | `dd4adf605957341a01d047cf139d807cfb91e76699d6a3dd5e8735efcf4a72dc` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/common/usecase/ConnectLedgerDeviceUseCase.kt | 1208 | `b0495eb9030e484e49442288b47159ee0d960793b4947c86d70ce5651a66d7ac` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/common/usecase/CreateLedgerAccountUseCase.kt | 2167 | `8055ceca2032d20ec5130b58f4e7dcd0f1a888b9e7153175218743c9f6476381` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/common/usecase/NavigateToLedgerRepairUseCase.kt | 1558 | `80134d8fc243a64253661fd6cd5af2016a4441c6186017b04b75f7fa69abc6dc` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/common/usecase/ObserveLedgerDevicesUseCase.kt | 632 | `9e0f51a0fcd33fafe06a82d78d0e61626d1b54f249a546549ad892dc2d0a348d` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/common/usecase/ObserveLedgerSigningStateUseCase.kt | 305 | `964ab5d5b152c9d2d94cbcea4389f3f9d04e5be7dd99dcc1fa045302f437ee51` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/common/usecase/OpenLedgerZcashAppUseCase.kt | 1246 | `2d6d55b54ba32e41d06b7a3b734182898b055fc3f3d56f0dfadfa5e0fb7f20a7` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/common/usecase/PairLedgerDeviceUseCase.kt | 4875 | `75bcc8c19b45468d2f2da36bf28103137e7d788139ce2c09c927d71be886ec23` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/common/usecase/RetryLedgerSigningUseCase.kt | 293 | `c10d0810937f70894c5c644a867cfcef0e346135216dcbcb303857fa282c37c7` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/common/usecase/SelectLedgerSigningDeviceUseCase.kt | 335 | `8a0925bea64553ba3204cac79c8aa0b90c4256617c6516bee6829b9a3b8ddf12` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/common/usecase/StartLedgerSigningUseCase.kt | 300 | `757ead48edfc77274b1f8175b8b14cd9e7dc882cc714cc7782148c925fe0288d` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/common/usecase/SubmitLedgerProposalUseCase.kt | 2551 | `aab48350498c018f865e4c5db62efedd414c3755f4dbbdab6c7ca16b8b354732` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/connectledger/common/LedgerBluetoothPermissionGate.kt | 6238 | `bc9309c5fc14f502864ed98c179e463f57953a234c823c9ee6913217b954509b` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/connectledger/common/LedgerDeviceRow.kt | 7016 | `c0fbb6628281383445d323aa7ff02cbb77b635b81cc4ae4ae46e435f1f6b6bf6` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/connectledger/common/LedgerDeviceSkeletons.kt | 4987 | `6d4560678d5867b7c34b5ed092868277b6a05f00e4bf82953833cdc26d4ccbf3` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/connectledger/common/LedgerErrorContent.kt | 3656 | `3ab6c967cbf4f6efd9254410ba57b50deceb8154f0ddfab2a8bbee59602ef640` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/connectledger/common/LedgerErrorContentState.kt | 692 | `76c77447b958e14971e726dcc26a7cd6bc5a890a23a8652d8aeccaf0a3bc4c7f` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/connectledger/common/LedgerErrorSheet.kt | 4822 | `1176facdc2cf02829e7289410e73c98a864729afadd7a77dc57bf290fa9db9ef` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/connectledger/common/LedgerInlineIssue.kt | 4950 | `b31fd17de1deeda4d3e6810f1ac7048c21b0a33c53232635a1918fc0312bbd2d` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/connectledger/common/LedgerIssueSheetBuilder.kt | 4814 | `a78a8c1c4e4f582c49cfdb730be2a21aee3a923dfd25a095c8f38353aa83d0e8` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/connectledger/common/LedgerStepLayout.kt | 12529 | `c0a113be4bc9aa4583c332496e930ce5adac1227e2a033fcb03a63b6e6e0c2bc` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/connectledger/common/LedgerWaitingIndicator.kt | 4090 | `79793d9dfd1a421ccb2ea5ce2481da5b907189326a3915fe2b123ad96820941f` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/connectledger/connect/LedgerConnectScreen.kt | 597 | `9437cc99a5123d37925ed06d1e0819cab6351dd3b4173b763f056cd539a5358a` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/connectledger/connect/LedgerConnectState.kt | 329 | `c18c05d68c1fbb01b4feba4972136af5227563b64e79e49005521d6d34e9ac2f` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/connectledger/connect/LedgerConnectTag.kt | 140 | `3e07ffb636531f2302ab4498bb1e3f514807f241c6eb1d26af123ebf831bb185` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/connectledger/connect/LedgerConnectVM.kt | 806 | `d10a437c49d4884f45f87f32ddf10285629baa3ad47d10c71df4906b8c85601d` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/connectledger/connect/LedgerConnectView.kt | 2650 | `633155082837e3c082aa42f9d14f324d467ec17613eb69d7eba9ac1f7017e899` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/connectledger/connected/LedgerConnectedScreen.kt | 607 | `f5bb05b8900fb1ce413a660d808bdd7bdcebac3f95b5b2c71641f44c541d9c33` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/connectledger/connected/LedgerConnectedState.kt | 217 | `365acf61abef0a9fb0eb836cda67513695f99c099944af1a46f042384c3cbe40` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/connectledger/connected/LedgerConnectedTag.kt | 146 | `69b3c5fe61a2e823afe420ebb6e765f0a81574344d715e747ec3eefc6d3de24f` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/connectledger/connected/LedgerConnectedVM.kt | 677 | `60f93dae6e33eea1053603a99d14f3f911925d93ed9454afb8cf49460e548370` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/connectledger/connected/LedgerConnectedView.kt | 3812 | `f88ca6106bbd2682fafa40939dfde6bdf9c3d481f9d1d6204bc4fc8582a128c1` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/connectledger/handshake/LedgerHandshakeScreen.kt | 1109 | `412f02f63a28c14c559cbdcf979792c7e87f07526704592719b68ee734e73c34` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/connectledger/handshake/LedgerHandshakeState.kt | 2501 | `a2f907d00c980bd8023f2b6713237f9ac93189451522e11f2d6cd9a2b378befd` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/connectledger/handshake/LedgerHandshakeTag.kt | 221 | `e31d65a395169d8b5d4ceca9027cc667677aac9c5283838d799081863b916ba2` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/connectledger/handshake/LedgerHandshakeVM.kt | 14746 | `2cf8b1c8960bfe346849906d40e609a2ef270179ba1d02c393fd128d852a40f3` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/connectledger/handshake/LedgerHandshakeView.kt | 3973 | `e2dbc476f03a918a2ce8d927a0bf46e09770cd28fecfe1deac235354a0405655` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/connectledger/openapp/LedgerOpenAppScreen.kt | 1511 | `237b96dab14415bd350de0c55e0f8343f3d0e6b303eb2a8538ddf56bbc62a429` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/connectledger/openapp/LedgerOpenAppState.kt | 2141 | `bd45358b8373db81aca05bc553060ecb3d0831a80a163e4386756b8e97fedfdc` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/connectledger/openapp/LedgerOpenAppTag.kt | 151 | `422bdb22bd501f2044343739574d8bec0642da8bc9bd805bd41987bad4fe7c2f` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/connectledger/openapp/LedgerOpenAppVM.kt | 11588 | `7b2adc1d342f26a0b9e8a14f4f6c53e73315ce3087543c167bd3cc73cc461f67` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/connectledger/openapp/LedgerOpenAppView.kt | 2601 | `4bba4f3b87569ed701c008c4b6c9a9a4c87966bc0fed2f234dd4160476f1a9a5` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/connectledger/scan/LedgerAdvancedOptions.kt | 8774 | `3c6dfdde9b9f706e1fa50e1342a6fc8cd18e40122503ab3a8f3bc3e5ceae9cf9` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/connectledger/scan/LedgerAdvancedOptionsState.kt | 1855 | `2dfc2f97ba43a37356b78cc51bc4ec16f53afab0449f7ae3159db2b9760d7fd0` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/connectledger/scan/LedgerDeviceScanScreen.kt | 1108 | `460d1ddaf17ad84d47eb0be1a200fc388741434dc04368feb9f5e8d25e1639d3` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/connectledger/scan/LedgerDeviceScanState.kt | 5570 | `d12eafa0527bb291b959d5f83c486a9a68841a11f5bcfb451fca2ea88a03396f` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/connectledger/scan/LedgerDeviceScanTag.kt | 455 | `e77556eedab08de3c8aea2b06c1104c8a75410efe9ea412c44efce22b2dc813f` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/connectledger/scan/LedgerDeviceScanVM.kt | 25084 | `b64ee17869b17b665a00b45b2e1720a01eee5830e4e53fd8f2c4681815385e4b` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/connectledger/scan/LedgerDeviceScanView.kt | 5342 | `3e3369a3ee6297d8345ca15cb9cf75afd78ed030bf8f593d806b80bd706a0838` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/connectledger/turnon/LedgerTurnOnScreen.kt | 592 | `b4dd9921a390817fed770034e1a028f208fdd96172d2b45806f3aabb9440864d` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/connectledger/turnon/LedgerTurnOnState.kt | 326 | `2609fae61b1ebed1ec4295b9c271f7fbac958c43671e6d2735caf64ac87e635f` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/connectledger/turnon/LedgerTurnOnTag.kt | 148 | `1a3877e65a134084529451bf87409613fb2bdf86eae5c37edb1c04489b36a481` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/connectledger/turnon/LedgerTurnOnVM.kt | 808 | `605a8ce6e6b12e4cced8d328f5c4f0679723e7409aa0975362e3fb595b1bda55` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/connectledger/turnon/LedgerTurnOnView.kt | 2334 | `afb2f9c7962906a39ad77b83a15ee73d243e5c129b32a37efcee950c12d7aff3` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/signledgertransaction/LedgerSignScreen.kt | 1019 | `be185c9b7a5556a89dd865f07b720caacc4c2c4f58cd92becaca1d0d183bafc4` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/signledgertransaction/LedgerSignSheet.kt | 10603 | `90d0873eb2b9ab6579911b1eacae74bfd8f46a1b5fb83c290af88e10662000f9` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/signledgertransaction/LedgerSignSheetState.kt | 5445 | `5170fe1a32b926a7a77ff0960d497f365848b2d4f82cbccd3b8f14c90e1ce922` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/signledgertransaction/LedgerSignTag.kt | 284 | `8238030d7fbf86dcb2f02ce5c0be26fbc2e675ceb35c3f352d916ef5f788302a` | 0 |
| feature-ledger/src/main/java/co/electriccoin/zcash/ui/screen/signledgertransaction/LedgerSignVM.kt | 13548 | `8494ed7a943cb0f646b212e62586f1fa7e5ca479881feb9ccd777cd35f543232` | 0 |
| feature-migration/build.gradle.kts | 2926 | `c881dae709a783ea34d5a4f0c3267c93afb79ba52f26a288d409cad614590bc9` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/migration/FeatureMigrationImpls.kt | 16543 | `e6f15b45bc414fe7004636ebb6e22af0710f9fbdc78f7da2007696f07285700a` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/migration/MigrationLogger.kt | 1080 | `22e49788adbc69e5d431970543e94d334220e79568406152c64fbd7fa1db0eeb` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/migration/di/FeatureMigrationModule.kt | 9995 | `5a20f7a4bf59f3a736c633f7d5f4abf9eb62d2c55e981d0ac37b146b694968c6` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/common/model/migration/LiveMigrationSnapshot.kt | 5337 | `996b79103c450e9589fdb351cd149591c6ba324a1329da4dbe63404cad63f21a` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/common/model/migration/MigrationAttentionKind.kt | 3250 | `593b8c4942ebb4066620482ef7ebe1432d5f84aeace8663266d3b091be0dcd92` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/common/model/migration/MigrationDurationFormat.kt | 4338 | `b1c95c35b73f9cfb9c8df9e7a6da545ae212687cab38e12fb764c0f92b7509c1` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/common/model/migration/MigrationKeystoneRound.kt | 959 | `c7da128eaea45dea0dc8e55e7e03a4e0dab3fd1295a24633901474ad64deb7f7` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/common/model/migration/MigrationMode.kt | 544 | `804cc9e366fa7c1db8dc7c1c3997ac7df8ce3ff6a689c4b77a279e567122e4b7` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/common/model/migration/MigrationPreparationDetails.kt | 5233 | `a4264299c82643eeabd15a00d60c6b01284f5e796c8b80d8633c1f42e57e7856` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/common/model/migration/MigrationTransferFailureState.kt | 1130 | `0d37677f5d10d963b7007754f903216643afd9ae866a9a1083582fa8b258011e` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/common/model/migration/MigrationTransferStatus.kt | 2423 | `f58403ed26ea94cd3bb6546164bed27da68d9a2999d936ce373d4e9a5f82ac6e` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/common/provider/HasLockedOrchardDustStorageProvider.kt | 2479 | `fde68a5d89c625b74c7a65a577ad99219d10b40fd8cd385a5044dcda936cd5a2` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/common/provider/HasSeenMigrationCompleteStorageProvider.kt | 2585 | `4fd34eb4b4faeb23656e037dd24880efc0fe25cba042bac05a8cfbd653c074d5` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/common/provider/IsMigrationTorEnabledStorageProvider.kt | 2938 | `9b14ffa23672f6b9f8ba58d99b8785cd355e9d68b5f841ff8af3b959b5347c30` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/common/provider/MigrationNotifier.kt | 21973 | `ffd423d38494c09187a27f2d65e3958b756a6186c9132dd9aaa0c0a6b9836df2` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/common/provider/PendingMigrationTorFailureStorageProvider.kt | 3183 | `3ac9ab40bd72240eb35eea01a06ce6cd4e51bd227b6e6ac0f33973a7df6be987` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/common/repository/MigrationHomeMessageData.kt | 2248 | `42ddf86eaf2f8746171da4e1ab315759bbd2b868003b0a4d6d6dec5d409971ef` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/common/repository/MigrationTransferStateRepository.kt | 6221 | `9fe6bfadb0035f179cb2eb9d8272e5eabefb7ff1552e91477a86c74697b9e9ea` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/common/repository/PendingKeystoneMigrationPcztsRepository.kt | 3578 | `6abefe9b36d7d9323f19680b2e2ed4fa2d80bea9de23449a2439cd318415cd3c` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/common/repository/PendingMigrationScheduleRepository.kt | 3850 | `879849820769b6e2696fa05b91d1fc3f5ee13f9f460f3115ac8a488369d4aa77` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/common/repository/PendingMigrationTorFailureDecisionRepository.kt | 2693 | `c6644e59ea6c0ad6e795380980c5759dfa1cb4b362d985f1af2989b17eb1c9a9` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/common/repository/RestartMigrationScheduleRepository.kt | 2649 | `ec1a8479a30ae2d9dcd04b43bc626a0dad0d10e98e3eaf1461db51d7c6224db1` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/common/usecase/CheckMigrationRecoveryUseCase.kt | 16933 | `0301ef4eb92838f420920f761ff9e6df89aba36357ecf8dce570fa2fcbd35345` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/common/usecase/DebugStartMigrationE2EUseCase.kt | 7278 | `f0dc4be582cbf3d9ed7118073ab7459bc105443b369f22501b445170d7f6f0a0` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/common/usecase/FinalizeMigrationScheduleUseCase.kt | 9602 | `c8fc00d9d397b372ba37ce65f4e9989c2152b456b19ac0a1be044e34029799ff` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/common/usecase/GetMigrationPrivacyOrReviewDestinationUseCase.kt | 2472 | `ff2f2ecb3b318784d6a531992b4174815a9c22b453654a66c279c7f8f46088d3` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/common/usecase/GetMigrationSnapshotUseCase.kt | 2358 | `d397375ca465d87df818687efa92740bf4230d11b7a137cb4168d7c83ee53e89` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/common/usecase/GetOrchardMigrationSdkUseCase.kt | 5564 | `dc36dcd08c863f8d8dc976decbaa184eae64e6baaad6a85e581833579810b53c` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/common/usecase/LockOrchardBalanceUseCase.kt | 502 | `14a91d1b5724a43dbca2365cef0d594d6784da1ac519fd4049ba0a0012bc5ce4` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/common/usecase/MigrationHomeMessageSourceImpl.kt | 26566 | `1b0c0f90aeac50202a4f8671dbbc282f2fd24db1eb9993bb3466aa7438a33849` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/common/usecase/ObserveMigrationLiveReadoutUseCase.kt | 2780 | `26e3a0d1f09637cf9a43791da7138f9dafad8a7797d5d9a21c804426949de10f` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/common/usecase/OnMigrationSyncCompletedUseCase.kt | 3258 | `1a569d58b49bdaa0726cbf2ab7a9c8628f05a7e3be20a57089c7196ac706710c` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/common/usecase/RestartMigrationUseCase.kt | 5103 | `eb5e45bbf538bf42fabc112942d0dfe99f16ca2f967582e56c9a0cd514387eae` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/common/usecase/ScheduleNextMigrationWindowUseCase.kt | 1511 | `b53bc19a9e3cba039a3877f07c0f286334f5f9829c6bf530804ff21ea6e70f5b` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/MigrationFlowPreviews.kt | 22088 | `b51c671389fcd2ed71783fd092c25e9c5c9c8968058a0b5096f0a55eb901cdbf` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/battery/MigrationBatteryArgs.kt | 11135 | `77bc262c62787f59810e32608f2a129f6b9bcb0c35d06cc9fcd415d6af6eba89` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/battery/MigrationBatteryState.kt | 212 | `e1fcb07a3aeeaa05b68a3ceaeccfda90d77ab1c163c25ba80bbb8a38036d6e12` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/battery/MigrationBatteryVM.kt | 3160 | `a439e470d65491983742bcc5325b8261f3751bd2f97eae66ecd26bd34e395696` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/complete/MigrationCompleteScreen.kt | 18979 | `3a58e5a8e9c1c69688defc75c1740fcf6e3a2beeec39597bdd5ee71c4d3cfaa5` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/complete/MigrationCompleteVM.kt | 20450 | `7a36ecc6b117396d496cd24d5a8e7c6787306fc412a4652e5e1b81397dd648ed` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/component/MigrationFailureBottomSheet.kt | 2965 | `3b5a21bc9639fcb00c117c632cdb8356f3fbedfdcf90e770c7aeaf3abf743ff9` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/component/MigrationPreparationDetailsBottomSheet.kt | 12159 | `0fa694c94dfe089775bd5a1e89e725329cc76c014517d10fc47a169e055aea25` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/customservertor/MigrationCustomServerTorArgs.kt | 7077 | `e0036c456047abf5b8b4a320f00044c38ce610e658de419779047b9fc26bd1c0` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/customservertor/MigrationCustomServerTorState.kt | 445 | `a778b2e656f5870623d64106ffee6d140d0fcf3ad782c81f801db41e1470dec9` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/customservertor/MigrationCustomServerTorVM.kt | 3122 | `5b284cae9be48f90092ffaaaf2a6b5b00c3fd8c08171c79c4872ef785307d443` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/howitworks/MigrationHowItWorksArgs.kt | 8337 | `de57210c8867905df4151d3735de159ca4fbb501537d22b0947dad140e4e4a33` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/howitworks/MigrationHowItWorksState.kt | 161 | `881ed572438ce3109660aa4344f984138494d210bf15a962ef673e90e44c3aaf` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/howitworks/MigrationHowItWorksVM.kt | 1730 | `e8ea52ed0faa381ddb34e764b8525adfb55b97acfa54db75dcdeb0ff723f1141` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/invalid/MigrationTransferInvalidArgs.kt | 10322 | `b023af8c19f45f81b3411835df8bcf2a02360cd891e82a4b1ae1424ee3beed8c` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/invalid/MigrationTransferInvalidState.kt | 905 | `2c7cde3a673d553f72b5552b6eef3b9ff2560513a0eabd607b2383f4a53f8be8` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/invalid/MigrationTransferInvalidVM.kt | 6026 | `15b78170caa87b020ea445ba131647ccfd8583a8e78446d44386f1fde6c73e63` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/keystonescan/MigrationKeystoneScanArgs.kt | 2364 | `97b0d3c1aa1b67347a775484c83ca71c58d2d74e4530129a7883318d74930d50` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/keystonescan/MigrationKeystoneScanVM.kt | 13770 | `35e7085c1f6ebb960cfd1707b6dcfb7e3fdd26bb1cc1da9215ddc2a4373cc990` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/keystonesign/KeystoneBatchRoundSlice.kt | 4582 | `ae7a014c16b53fbfe76e3efbe690f2b6098bab6fc709d4e248e72baff695c934` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/keystonesign/MigrationKeystoneSignArgs.kt | 1158 | `ff56ac852918e5d1ce7c42efd2f8a10099b613ba2084f4a57a944a68f68c50a8` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/keystonesign/MigrationKeystoneSignVM.kt | 15442 | `dbca8e1899762c5ac4db1fef6c5ca4b86de08718972569fff69256571cf29c4f` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/lockexplainer/MigrationLockExplainerArgs.kt | 6682 | `d978bf1e4df6f130a99d26b58f5194d889320dd058a07066b220bef995d49a68` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/lockexplainer/MigrationLockExplainerState.kt | 269 | `783289395c01cabaaaf06ac04e41fb2c7433ee5c1f110ac4f0139d36387d5a63` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/lockexplainer/MigrationLockExplainerVM.kt | 1064 | `11700ffe3bf7905363c4903a26bfde8a93eef77aa3de34bd0757e6a74c009419` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/notification/MigrationNotificationArgs.kt | 9492 | `893880638d6b647b75bc2624cfc1c57f3f6183ec230b2fc1322e98f23806c68f` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/notification/MigrationNotificationState.kt | 222 | `ee8ed288519328c2b3b1f328b2de78e3f9ef4b71d238c2565d45402120f8ecbb` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/notification/MigrationNotificationVM.kt | 3485 | `601281fc4bec5f0160cf15d326ad08d97e4950a25906a6611a25759ea80990f2` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/privacy/MigrationPrivacyArgs.kt | 9637 | `3bea3f4176ba9586e616a0306753bb25d482e720b0cfd969a46d93d2cb785504` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/privacy/MigrationPrivacyState.kt | 444 | `e9e8310778ec29fc44360b25e727a91f6dc96fbee1836d588b9fee7aedaa313d` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/privacy/MigrationPrivacyVM.kt | 3609 | `502d410a2b0c8db267976f4215fb50a31bf0a04bf493c9665b474dd675cd2e39` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/progress/MigrationProgressArgs.kt | 151 | `3070e04b2e3157c1f31dcedde05ec69d4f0cbf6aa72bb55b81e8d32ce209281a` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/progress/MigrationProgressScreen.kt | 25843 | `3c164267ca9058ab768728033dffaa430bfbf68c11bc0f210ac30bdfd0d71ae1` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/progress/MigrationProgressState.kt | 3900 | `99a4d4fe1c8990594d5284c171fa09a66ec9827266ff0bbceaa1227f13fcee29` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/progress/MigrationProgressVM.kt | 27950 | `24544adc17d187cfa36293c409a73e4276a2cb88ed8c1ac70d65e71f329e56bc` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/restart/MigrationRestartArgs.kt | 149 | `a6604840defbad3900f7fc586e961f2d9b3745c8fb65ce76875766c861e68338` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/restart/MigrationRestartScreen.kt | 609 | `c52b420c0f96b3a945d501c4c5468050952b9d44fd1062f6aab18f8cb335961f` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/restart/MigrationRestartState.kt | 656 | `346339def3d63985ed7612f7faaa91b415df5479c08cf05182e2038da4384dcd` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/restart/MigrationRestartVM.kt | 4903 | `f023e467c0f444045e3eed179044d80ed091acf0b4c1e6b209b828d3b95f49df` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/restart/MigrationRestartView.kt | 8237 | `901a1b6939f6934288b77b5d86877b6d99e418c6ed6b4267ae95824fb57c1f2b` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/review/MigrationReviewArgs.kt | 247 | `816e922f25a86fb00cb3ca9f108a6d22572d1f327df29b5273fcc0dd93a2b9d7` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/review/MigrationReviewScreen.kt | 37461 | `2fdfd9b27fd27103c5eff0be122da3c4e2af86cd3fbd8afb0c5bf049052e919d` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/review/MigrationReviewState.kt | 2826 | `951566c929f3ecb1e8b49a9990d6eb48533eb299d9c5022088bfb4fe1dac1bb5` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/review/MigrationReviewVM.kt | 35360 | `1aa2293125bbbe44f8e540155e7b7d8cc300cf7d64b6feeb7a31f886ca142d14` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/scheduled/MigrationScheduledArgs.kt | 153 | `07bc651ac3ef89447547190c3bfef7f337a217c3c5c714c727bf02ca79b5fca1` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/scheduled/MigrationScheduledState.kt | 11669 | `ca9431d7e2fa802eaa8408bf8121b24640ce7f01a32d737ae7b5c52d33228b72` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/scheduled/MigrationScheduledVM.kt | 10735 | `41ec4e39dfa550358c120726e50ed33f9e442ccbe2fa62ff08f5c42f7ea845ed` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/sending/MigrationSendingArgs.kt | 149 | `5e639683c11b604677ba38320f260f191b2af60540d386f856769a7c687f15a8` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/sending/MigrationSendingScreen.kt | 4699 | `f41ad51e376659897be6738e0e7fc0d33976ee4036efe5bb85dd885fe2c560c6` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/sending/MigrationSendingState.kt | 275 | `ba90629bdc924ce518ea47d83b21895f051220d370d319a638ed235bbc3abb55` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/sending/MigrationSendingVM.kt | 12562 | `c78b793c148cab2dad1c4b126d7e50f225229165c4543fa0b2bdb9ab1374dac8` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/setup/MigrationSetupArgs.kt | 145 | `a3fd3ce95068eaacb14fbb0b18a2cb308ff827a7a10c840cd2c9ec98e61cdd63` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/setup/MigrationSetupScreen.kt | 16003 | `7114aed5523aafd1110a6169cdeb027a3f1ba4a604719a604af8c31a90ba583c` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/setup/MigrationSetupState.kt | 497 | `08040d7afdc29732e07ff3eb5f19b262b1bd2418d1a2adb5e154687fe4016302` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/setup/MigrationSetupVM.kt | 4689 | `e37e0b59a1ba9135b09d1ddea211df9c970613920dee731349ea6da944639f21` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/success/MigrationSuccessArgs.kt | 180 | `22fd17b1cf025491a079743277eb99f85515e30f0b9e70ba8e5f0553ac9e0556` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/success/MigrationSuccessState.kt | 5301 | `480c0db9ed615c7fa77d7eb11fb1f981323ad6428314580f01ab47df4fd145d0` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/success/MigrationSuccessVM.kt | 1342 | `111d3ac6f3f48c8319fa522262471facd411ccb203470c340fd0ef34ea144320` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/torfailure/MigrationTorFailureArgs.kt | 6685 | `e0b464593f8c73b0db5ea5fccb07412149b66d4dba80fea04a12e0b73bb5f5b4` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/torfailure/MigrationTorFailureState.kt | 308 | `7cfe4c89a8b3bdd7d273e29e8231c8d5c0bc5b3b7e027a36a4ade2b4074d2009` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/ui/screen/migration/torfailure/MigrationTorFailureVM.kt | 3184 | `0f14096c0c1dcfb618ca1dcd273f3d6e1e9087a36a099c9b972cb8e966e1a552` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/work/MigrationDriveOnce.kt | 55259 | `be84af9ea2ae41fb26627256a217d743c692afaac321815309cd229404d78d57` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/work/MigrationDueAlarmScheduler.kt | 3594 | `86685ad08a07e7c867deb35f4513b7aed6deb6c2e929fa23654c088787279587` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/work/MigrationLiveDriver.kt | 15707 | `89e1cd6b0510dc42cadb727f36b502aee4f6b653d0a29e75dbc0429a08225f69` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/work/MigrationScheduler.kt | 4525 | `78865cfc3986f9c89e67be5a4db201d7d6a3c4784051fac9f52a1bba29eb76f1` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/work/MigrationTransferDueReceiver.kt | 2945 | `8420a88918a216d14d4c191ad4b70663e6d42ff5e422f1ea342c6be0c7b16cbe` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/work/MigrationWorker.kt | 4660 | `007206dd48a0de06f886d6d0895660fa216295bb089163389134a0bc245b612b` | 0 |
| feature-migration/src/main/java/co/electriccoin/zcash/work/MigrationWorkerHeartbeat.kt | 2082 | `06e263da77ebb98f4c14f93c04592e138c2807f5bfbfccd8eabbd6502bf631de` | 0 |
| feature-viewing-key/build.gradle.kts | 3285 | `0c52a795fa2d8084b8e6412f1ed4b2dad60ef5ead41a813d9f41de3d6836fe26` | 0 |
| feature-viewing-key/src/main/java/co/electriccoin/zcash/ui/common/repository/ViewOnlyPendingImportRepository.kt | 1644 | `1ec0c1414e4830b8811d085705eeef6b83ae5d9874211bfdbbc8aff484d13b3c` | 0 |
| feature-viewing-key/src/main/java/co/electriccoin/zcash/ui/common/usecase/GetViewOnlyAccountUseCase.kt | 1432 | `78accbe9d1b514225d17469a9eebc74bf38fff03df055ec4fed4d31f0322c9c0` | 0 |
| feature-viewing-key/src/main/java/co/electriccoin/zcash/ui/common/usecase/ImportViewOnlyAccountUseCase.kt | 5792 | `321e7d679f58f654dbf692740fc51702a57d4623eaded57c2ea77b25c5bd954f` | 0 |
| feature-viewing-key/src/main/java/co/electriccoin/zcash/ui/common/usecase/RemoveViewOnlyAccountUseCase.kt | 2961 | `bb52512150b4fa224a0986dddab2d56ea50c93705628ef19c3b90a927468f7dd` | 0 |
| feature-viewing-key/src/main/java/co/electriccoin/zcash/ui/common/usecase/SubmitViewOnlyKeyUseCase.kt | 3654 | `91708ff7e615a98689b3d807fd64701869e2bcc26abbe3a0fa20a1e6e50c041e` | 0 |
| feature-viewing-key/src/main/java/co/electriccoin/zcash/ui/common/usecase/ValidateUfvkUseCase.kt | 6023 | `73bc48f0a06f7f289af484cf3427864bb44bc2f5b30cb05eaa60344f2d178239` | 0 |
| feature-viewing-key/src/main/java/co/electriccoin/zcash/ui/screen/viewingkey/VKAvatar.kt | 796 | `0e7940e3135ea12d7c9f1103b60026aa308d3b865344625aceb950539268c9ed` | 0 |
| feature-viewing-key/src/main/java/co/electriccoin/zcash/ui/screen/viewingkey/VKComponents.kt | 2707 | `27606be6ced4ad0439b7bdef3ae7651ec4ddc60a363bcf4cd6ebcf1dd22a5413` | 0 |
| feature-viewing-key/src/main/java/co/electriccoin/zcash/ui/screen/viewingkey/addaccount/AddVKAccountScreen.kt | 1188 | `15a8072872af8c63024f07f7eb3f3f5d33b3a5b5c0643af295e3f6073f3a5f2e` | 0 |
| feature-viewing-key/src/main/java/co/electriccoin/zcash/ui/screen/viewingkey/addaccount/AddVKAccountState.kt | 2849 | `807c9f20980abdbdfc48e2841a0af99654de8d05bc4951dac9d48fe4767b73d8` | 0 |
| feature-viewing-key/src/main/java/co/electriccoin/zcash/ui/screen/viewingkey/addaccount/AddVKAccountVM.kt | 2623 | `84f17d7f2b6b0495310db301e0e75a61ee936a320fcfeb2767a83060d04b0d59` | 0 |
| feature-viewing-key/src/main/java/co/electriccoin/zcash/ui/screen/viewingkey/alreadyimported/AlreadyImportedVKScreen.kt | 640 | `3c02728d84796dea5b6b36dda015ce76d9c4f4a86d73d7982ab4df971d9734bb` | 0 |
| feature-viewing-key/src/main/java/co/electriccoin/zcash/ui/screen/viewingkey/alreadyimported/AlreadyImportedVKState.kt | 1606 | `934fa13f53e58ac898e74fa7cd5214bdd1b1347db14580b87600af9d709d39b2` | 0 |
| feature-viewing-key/src/main/java/co/electriccoin/zcash/ui/screen/viewingkey/alreadyimported/AlreadyImportedVKVM.kt | 694 | `1105f1872669cb5208b150867ed4c7d0330abc5bdf90e5784e4cb0b0b0a127af` | 0 |
| feature-viewing-key/src/main/java/co/electriccoin/zcash/ui/screen/viewingkey/alreadyimported/AlreadyImportedVKView.kt | 1805 | `e0bfdfa49b0345f323a84bc9b7f2b960040b1bd03a0f30970b27ec06a3fe7fac` | 0 |
| feature-viewing-key/src/main/java/co/electriccoin/zcash/ui/screen/viewingkey/imported/ImportedVKScreen.kt | 635 | `f8797a9272065c979318ee785937c94576ec397b697dc58eade1419e26e9422e` | 0 |
| feature-viewing-key/src/main/java/co/electriccoin/zcash/ui/screen/viewingkey/imported/ImportedVKState.kt | 1677 | `239079aa0e74e8de98bcf72e968be94c522a76c1e34f5517aaf642ef30a10fc5` | 0 |
| feature-viewing-key/src/main/java/co/electriccoin/zcash/ui/screen/viewingkey/imported/ImportedVKVM.kt | 1667 | `04712bb767aa7c4e61a2a9a9fc58e40fb656cd7d1d5e851e5871a5ad208d683d` | 0 |
| feature-viewing-key/src/main/java/co/electriccoin/zcash/ui/screen/viewingkey/imported/ImportedVKView.kt | 2813 | `1a83f544d2702933130d951b08918484c25821669bb20af5ffb308b431619172` | 0 |
| feature-viewing-key/src/main/java/co/electriccoin/zcash/ui/screen/viewingkey/importvk/ImportVKScreen.kt | 1168 | `0dc760f34709119a2d26925f1084d613b41bd75c534bdc624e5bdccc7b08ec4e` | 0 |
| feature-viewing-key/src/main/java/co/electriccoin/zcash/ui/screen/viewingkey/importvk/ImportVKState.kt | 4386 | `cea2c7e63f28b955a655a686dc7873368ac200ff54cc523ea23e4340fd3e5eb5` | 0 |
| feature-viewing-key/src/main/java/co/electriccoin/zcash/ui/screen/viewingkey/importvk/ImportVKVM.kt | 6893 | `2ccedd1f235c2f3ab0bbf74e3615f9f3f8d3b1d913649c91fdf7eb50ee8fdb6e` | 0 |
| feature-viewing-key/src/main/java/co/electriccoin/zcash/ui/screen/viewingkey/importvk/ImportVKView.kt | 4575 | `732296e84702d725d5feb307078051826ed44fc91a98079c0271e8dfb2bee5e0` | 0 |
| feature-viewing-key/src/main/java/co/electriccoin/zcash/ui/screen/viewingkey/importvk/InvalidVKSheet.kt | 1612 | `e3eaf1cf3ad7fded5e8ea4a141e81e3ef1234b9dad0378ce54ed3ff89068c5f3` | 0 |
| feature-viewing-key/src/main/java/co/electriccoin/zcash/ui/screen/viewingkey/name/NameVKScreen.kt | 729 | `3a1459ee61a6f9ccb8192325b004f3ac6f2aee949e6758a4cae32fbe03c795b1` | 0 |
| feature-viewing-key/src/main/java/co/electriccoin/zcash/ui/screen/viewingkey/name/NameVKState.kt | 4453 | `5b11e542f86a9e843ac107ebd50f61d48799020864fcddf0c148becf7c80ed77` | 0 |
| feature-viewing-key/src/main/java/co/electriccoin/zcash/ui/screen/viewingkey/name/NameVKVM.kt | 6347 | `991a514d5893686066b5046d3dddf8546d6d6db9a76dddf1ed73b386d0133bd0` | 0 |
| feature-viewing-key/src/main/java/co/electriccoin/zcash/ui/screen/viewingkey/name/NameVKView.kt | 1922 | `58d632f0c8cceb87a236812111629e461e7c1e4f594ab8f2a092c009e4d4c58d` | 0 |
| feature-viewing-key/src/main/java/co/electriccoin/zcash/ui/screen/viewingkey/remove/RemoveVKAccountScreen.kt | 849 | `e2227e9dfcb74da19506d9019bb5441d35ab5cb2fa5285eb5a7d3b42f5d60d68` | 0 |
| feature-viewing-key/src/main/java/co/electriccoin/zcash/ui/screen/viewingkey/remove/RemoveVKAccountState.kt | 2913 | `67681822b3d06b9019b3d3b3e47da11381822208d0393cc10bc0bb5005287f62` | 0 |
| feature-viewing-key/src/main/java/co/electriccoin/zcash/ui/screen/viewingkey/remove/RemoveVKAccountVM.kt | 4307 | `5c70c4eab7e34e6a526c793ef90ce14a6abf5d90f79b9b4e5da64339e06bbad7` | 0 |
| feature-viewing-key/src/main/java/co/electriccoin/zcash/ui/screen/viewingkey/remove/RemoveVKAccountView.kt | 3244 | `0935edf68ff638c1ba34b4dd4e61fe777f4b41db7312cf7d786404f6783a9003` | 0 |
| feature-viewing-key/src/main/java/co/electriccoin/zcash/ui/screen/viewingkey/scan/ScanVKPreviews.kt | 1204 | `240e1dff256598fee6c78f88491dc67e75d69478b6958da4d0205ab05462ee6b` | 0 |
| feature-viewing-key/src/main/java/co/electriccoin/zcash/ui/screen/viewingkey/scan/ScanVKScreen.kt | 2179 | `6463fecc0d42fb6329ea1e758259604ac28d590deced050d74d1308b3a4688e9` | 0 |
| feature-viewing-key/src/main/java/co/electriccoin/zcash/ui/screen/viewingkey/scan/ScanVKState.kt | 2711 | `314a193a6980905ec215a3418617f38aedd0760eaed129876614601c1f054058` | 0 |
| feature-viewing-key/src/main/java/co/electriccoin/zcash/ui/screen/viewingkey/scan/ScanVKVM.kt | 6116 | `b2448a25c1f444f7a85ab74fcbebe4a302973f2bab0356b6926bdc0f5b09ef0e` | 0 |
| feature-viewing-key/src/main/java/co/electriccoin/zcash/viewingkey/FeatureViewingKeyImpls.kt | 6352 | `e249287f93bc4948cc58da1fcdcf4ecd32348497434bf863f29672dd60f5f4ac` | 0 |
| feature-viewing-key/src/main/java/co/electriccoin/zcash/viewingkey/di/FeatureViewingKeyModule.kt | 3351 | `06e2596fbd5a21a50ece10c14aca0e5d9cbfba20a775c7a263b788ef77835776` | 0 |
| feature-voting/build.gradle.kts | 3333 | `ba9144e102ce57833f0060fa70d17b4a16a758087b2963ebb53b93168206847a` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/model/voting/ChainDto.kt | 10344 | `23373d6c76312cdd08b2e19e3832f6cfb6295e4a27470e4c808ed7bd5d14d4e9` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/model/voting/Proposal.kt | 405 | `7111467b606731d403e34ca65b0cd2c9543db2c47e488becfcdee7402b86ce81` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/model/voting/RoundAuthenticator.kt | 7343 | `89cc4aea2136e1dc79d6c7ebd7e8818a5b6cda47f419266e1a74173e62a1840e` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/model/voting/RoundPhaseExtensions.kt | 1684 | `16f2de79e7278af466f7a2d275f6babc1972c1ca1bf2802771f5ea8eb7212cdc` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/model/voting/RoundStateInfo.kt | 1460 | `b09a3e6fa9b3061ee5cf5f1b21ef776ce4eb6c3ce45a8730098e74f54d76f9a4` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/model/voting/StaticVotingConfig.kt | 14339 | `87c0a5413f2f76bed7ff0a5fbbb2ead0f45a73b84903aad99598859e231cc955` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/model/voting/TallyResults.kt | 1717 | `46eb7ad0cb932c033372cb40de14436f4cc992669b3b9281758653cc8ac3b5af` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/model/voting/VoteChoice.kt | 184 | `8c4d29f2b8909e3ce9318d485c3bf78e76e45a1c6484eb6566d569ffa9051d75` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/model/voting/VoteIneligibilityReason.kt | 792 | `de38261aad1a67bb20c6ffdef35b1bce92b3b1b787c229e65da08eb09eed7253` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/model/voting/VoteOption.kt | 367 | `15e5c5a33767503e50033f3ea0a62805ff96d887d9175a03cb4cd6f3745e385d` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/model/voting/VoteOptionDisplay.kt | 2169 | `13e483b9402feead2d9c6bdecbcec3b05c8f2afa05b430e70d55013461cbc34c` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/model/voting/VotingBundleMemo.kt | 2509 | `97b7bb2d201e5390c244dcd9bd78499f06dbbc9e62d777afc773dae4bd2ed55f` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/model/voting/VotingCryptoModels.kt | 5976 | `e75405b67d62f8e79672fb4eb8ccfffacc1093afa5aece5b804d590c95efb157` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/model/voting/VotingErrors.kt | 6840 | `8829b1e2ba98a8a8bf01a775527e9478c5752f9b36bce703239bd48adbc8fe2e` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/model/voting/VotingRecoveryModels.kt | 1680 | `b97736e990e8a0f0c951ae9a91cf9f7d05f4ae7b0771820072adcb46252e9ffb` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/model/voting/VotingRequests.kt | 7472 | `c9a6c18958e5aa5fc73590ff5b6bd3ed9a36024f1aca270d0b85c483ea317a44` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/model/voting/VotingRound.kt | 452 | `9170ad42869427713e4781b38e87e49eb24cdbc2cd39f1b28876a598044b4263` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/model/voting/VotingRoundPreparationResult.kt | 598 | `c24fbf71f96703a92e0b0a4d0263eceb4426d489ac2da27888a7715440693c8f` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/model/voting/VotingServiceConfig.kt | 6561 | `5386cdbf5bef270359a9117aa4fbf077b8cef82f64dc31a3a544fb098e8dbe93` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/model/voting/VotingSession.kt | 1975 | `77fb83130c52c71605cc7da62e603935fae26c048519ea3aac2aa26379ebff59` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/model/voting/VotingSubmissionParsers.kt | 4597 | `c45df289c84148873627445d7fb769bedf17d81f27e3a983da9abb0d08db8cab` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/model/voting/VotingSubmissionProgress.kt | 3019 | `4fe55784e837e19c1bdcc64db997469c09a79dc38fd6584f307896d8613a084a` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/model/voting/VotingTransactionModels.kt | 1138 | `3e5dd97a764c5696516ca264ad288d227f45702fb81991f49fe68b82579207e4` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/model/voting/ZodlEndorsedRoundsResponse.kt | 703 | `dafaec9ee9cb93cb039857192d05e6716411bb5854fdf81430e603b62f595408` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/provider/PirSnapshotResolver.kt | 5931 | `bfcbc0d6854a3f50fc9574227c8321c67158b725c7327ecdaaa046220d612db0` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/provider/VotingApiProvider.kt | 79079 | `ea6746ed8c0c46683374be01155cf6f30f92c9d88541d054b015f3735f4255e3` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/provider/VotingConfigMirrorWalk.kt | 2858 | `ae0186006c1b3d46b1db60edcc07ad3f0abb26365a0e590688d5f2aa0fcee392` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/provider/VotingCryptoClient.kt | 34934 | `3bcaaf7f069410c47c0534af5832eeee167f337e8fd6be8ae1d913283e9cfd3d` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/provider/VotingHotkeySeedProvider.kt | 1337 | `fffe44951aefefa9a9040224aa9cf4a83bf6b7a2cc180f2f808d21c1166b7e76` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/provider/VotingServerFailoverException.kt | 3178 | `846e0e910468af462d46090d00f829c53dddd9fd5db43138aa878e149606622f` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/provider/VotingTorLeaseExt.kt | 1090 | `5cd0204f6efe8186dce346eb9492138124500074ac4641ca947a9f2f93ba92cd` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/repository/VotingAccountScopeExt.kt | 655 | `8ad8168997ae65ce9af7f014eb37ef6db8fba130439548987bc8604e5a368eb6` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/repository/VotingApiRepository.kt | 3551 | `88b01f7d7d9f30eed2f8c051322e54f67047add0f3960b574c7a8ebfdedbfc6c` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/repository/VotingChainConfigRepository.kt | 8891 | `ab63267c7eba89d15c00650f628850427f208f95c4508293d1569b6c52521e9a` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/repository/VotingConfigRepository.kt | 3950 | `69fd0153587595565f75c7e02396513918df6b76666b0ecf580b4ee86a9fce43` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/repository/VotingKeystoneRepository.kt | 22456 | `3f3fd98b03dabf2f4c2c282e0b4f43addd235fc0a50c255d0aab7e346e970a0f` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/repository/VotingKeystoneSessionHolder.kt | 11973 | `829c9c15e843350d7f55675b3d8e14841bf58d6e729dd3e97915c56175a14084` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/repository/VotingLogger.kt | 1039 | `8a0fcb0d09a94dbf411a78bb143f8ff9454131fc80e8762c3a8edf34394a2a25` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/repository/VotingProofPrecomputeRepository.kt | 19554 | `c69ecfff0bcee2e523cd7a6d832e28fe208532fd81414b6e3b6b0fc3cf4757f7` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/repository/VotingRecoveryRepository.kt | 41048 | `1dc4fcb8f25565bd2329d345a65b7a48969a5078597b2bfa1f414bbe43962256` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/repository/VotingRecoverySnapshotExt.kt | 2847 | `606f8d7ed39f731f8f159719ea7ec679c0743420e9ddbfd14505850ab0065b6a` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/repository/VotingSessionStore.kt | 4387 | `d20c5aee56a1ff30c3f0d619a7a5ff64c245144353ac2a35859bedaff9cc2748` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/usecase/AuthorizeVotingSubmissionUseCase.kt | 1658 | `231e2a0b80ee0aa8df2898d4c846f7855367ea7191aab3bae39b91532cd2dc86` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/usecase/GetAllVotingRoundsUseCase.kt | 557 | `d1db27527ff88e85a783ec218a247e923f8ac3d3a27be6a80c031e291e29d80a` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/usecase/PrecomputeVotingSnapshotBundlesUseCase.kt | 5252 | `ec18aa40eb5587f0f4bfbf54967fff44a151301299f02b753fe3e5002fec3630` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/usecase/PrepareVotingRoundUseCase.kt | 15829 | `50383877bae0cb0a6240ef79a5357fddcc638749be1f9fb6b6e05e82d5478f70` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/usecase/RefreshActiveVotingSessionUseCase.kt | 1121 | `f1f13d8485de216d641ebaca1a567df24696bb9d45a20eff08a7392dac2fcf38` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/usecase/RefreshVotingRoundsUseCase.kt | 1430 | `2c1793a6d55f0ebea78da3a50d1b3b11ae756f7c6b54b8465a6475f5d6bf6b70` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/usecase/RefreshVotingServiceConfigUseCase.kt | 1742 | `5ffc20f07f8c8871c3549ae7238ccc2e725be6085077bf1b408b59b3bf97c943` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/usecase/ResolveVotingRoundSessionUseCase.kt | 1960 | `882e7d20b21be6b80a34eacfb567906d079047a6752cf3f166dbf4751eac55c5` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/usecase/SkipRemainingKeystoneBundlesUseCase.kt | 5752 | `52c4d556049e58be432618a13edc22036b91caa5c164e8c56099e400f4b37ea2` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/usecase/SubmitVotesUseCase.kt | 44567 | `4cde73fe91d28511518ceb1133c79b9f9a7e0ab66fbf15d4339293c7560ec543` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/usecase/TrackVotingSharesUseCase.kt | 11492 | `7a1fee0da9945aae262f603b341f19fa65835386e08d7585984eaf0e036e659e` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/usecase/VotingBallotIntentBuilder.kt | 1211 | `01b896faf7c7d52108063d9f0779b5bfaf90896604d8bbeca66028bf0c085ce1` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/usecase/VotingKeystoneUseCases.kt | 2101 | `d9d9111f406755e643ac4d30ce1e30b714e34ab6b10059716cb661d12aeecaf4` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/usecase/VotingRoundProgressTracker.kt | 20136 | `b2dd4b681c107325dac2551abee8f87a981c3bb01d87838e4e0d2a7b0576461b` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/usecase/VotingRoundQuiescenceMapper.kt | 8654 | `9a0f2e3f0fec3f3ad58d03907dfe3aee295dc8d3e6733a27f3675b4910d819c7` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/common/usecase/WarmVotingPirProofsUseCase.kt | 7456 | `1b05e6bc4a3dc569049845f66e1133e6486d67ed2e1e201e0483673e7968ddc0` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/VoteColors.kt | 1711 | `9ab28a5ea1ccc579f65edd7243e2259126720e3d345b393ddb587616e6d78d84` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/VoteModifiers.kt | 725 | `310c9c7c3739a87612e36964cee8d0f8f5b22080ab02650895e4963c70bbfe6a` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/VoteOptionLabels.kt | 185 | `237bd628ada42f6267ef749d4c30d9b26f864820667a857bf626c16a78f16f43` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/VoteTrustIndicator.kt | 552 | `239bc37105bcb849752a79885337055c93c0639905a9ddcbf5794f6383abead7` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/VotingConfigTrustPolicy.kt | 544 | `de3af6d4de2f5c2a3350aada8f6842052693ed98cc433052b1f8b503dda8d4ab` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/VotingConstants.kt | 276 | `d9b08d16a1ce55b74a00aa7f5d4c80ff51ef9e338ec878bbf316ff63b771d791` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/chainconfig/VoteChainConfigScreen.kt | 618 | `ce331c167be98272d35c8a61cff87e25beb63b3c0c2ec2a532e5929510156bca` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/chainconfig/VoteChainConfigState.kt | 3116 | `55c9ce4dd5e0113aa509e3aa0ad74b3981d051a2ca48d6a5fdfcf4c76e010add` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/chainconfig/VoteChainConfigVM.kt | 16904 | `43609e11aedaa183707ab24459228daaf1b51cca7e558f8886cb9dd9a76e0c82` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/chainconfig/VoteChainConfigView.kt | 24579 | `5f30509289e972df9fd36fc4efd4cafcbfb0ace1d2ce97a493908a4203321150` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/coinholderpolling/VoteCoinholderPollingScreen.kt | 1706 | `c725e0c84ee76d64c0351bc4d55aa8acce34a9edde2478deec232e05c1a5cf42` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/coinholderpolling/VoteCoinholderPollingState.kt | 2890 | `4e19cfb6a0ab329da498cf046e49ad91f2a156b67b16fab5fb3865bbb0d8b42a` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/coinholderpolling/VoteCoinholderPollingVM.kt | 41956 | `460aae72015d89b4f02f89d26b986bf951504841f29a2333621eab1909fe6c30` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/coinholderpolling/VoteCoinholderPollingView.kt | 18240 | `80c79cc4ea6e18d55adc13b21b9a86c6ef4674bc506b2803ceddd16db65e5945` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/component/VoteAppBar.kt | 2810 | `7d2d4510d012b1afc7e22f637f0af6a6898bafbc85eb8c1ea4cfb9b9f255d942` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/component/VoteRadioIndicator.kt | 1185 | `6d844824ea2b2b4c6f8bba86bce5dfffaae92fced94959ce629d33f2f71a38eb` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/component/VoteTrustIndicatorView.kt | 2625 | `85da8cc88990b148917b5137e2e3e0a909fdf4959476c12695126d02d1d01c6a` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/component/VoteViewMoreChip.kt | 2003 | `70bf82cff68b39ffa27068f489582cf9749d0e10931e7f3b6bca7b2849e63017` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/component/VoteZipBadge.kt | 1219 | `8207be739203ae8b4aad6ff526223da6d1a0b482592da979ed97384aac572ee7` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/confirmsubmission/VoteConfirmSubmissionComponents.kt | 11002 | `8ca93e50466d172036df9cabad2d4cd208b325c488acc00aa7929d424c0cea52` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/confirmsubmission/VoteConfirmSubmissionScreen.kt | 1209 | `195bbf031561422645ceb9651bff4c62dfaa2a6c83b00b7222fdfc0065ab1cda` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/confirmsubmission/VoteConfirmSubmissionState.kt | 3462 | `d2a6ba511a5d5216ef999df63cbacc91af98b7bb24a58b95a92b80d217fbed8d` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/confirmsubmission/VoteConfirmSubmissionVM.kt | 27158 | `3333095937f180b58fca6b7f7c5ee344212b75b13676e2d7617e37a666d40f05` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/confirmsubmission/VoteConfirmSubmissionView.kt | 11499 | `8caee3b97733b86eac40ac16f172042a7fee05e8f9960edd84101efca842c51d` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/howtovote/VoteHowToVoteScreen.kt | 683 | `96d9c934ed18bc62e0dee7ff22150b449f1eee5fa349614d1dd37c7305d83cd2` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/howtovote/VoteHowToVoteState.kt | 1691 | `5f5674e18d53cb47bb3bb2d29143b7549fc84c2d8528a86fb7717a2dad724521` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/howtovote/VoteHowToVoteVM.kt | 4556 | `f2f061ea3af66046e1075e01e674a43d742da5d0eb515d57bffb8b02f5100f3f` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/howtovote/VoteHowToVoteView.kt | 6782 | `cc9a5af13565fb73e5a1188725eb1b532a3ce379ac2b8c8c0ac06962509e8bb3` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/polldescription/VotePollDescriptionScreen.kt | 1287 | `ef74e882fa22052f16a45785fb8c7f80cb6ef1b48d1e41577a683ffe424a20fe` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/polldescription/VotePollDescriptionState.kt | 1010 | `1d9d51fec7585512b2bb1b6ea1b5962479b93daec479949ce6a8251318b75c70` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/polldescription/VotePollDescriptionView.kt | 7952 | `a42d7d93032c827c6ab09a2d8a33b53d96961b1b5bad13940ef721a034dbe0c4` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/proposaldetail/VoteProposalDetailScreen.kt | 936 | `bcb72dd10ca45e9e235c8d47224cd5de83daf6d92b70429f08b3fa25d4f36f82` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/proposaldetail/VoteProposalDetailState.kt | 2499 | `71fa317f1566e88ceac1f24700e637cc0e22f4b55dc725fc688dfcb6b66e78a4` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/proposaldetail/VoteProposalDetailVM.kt | 15638 | `22f80c73c1ed880ec7328901a31ca33321bf9b0e47c8d6d222ab52f5e5469ed9` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/proposaldetail/VoteProposalDetailView.kt | 14124 | `293a3e64a314ff6c05a5cc48aab6c4ac79dee3e1dc9bedc73cbc43a1f87be85a` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/proposaldetail/bottomsheet/PollEndedBottomSheet.kt | 4346 | `e684212f29b367c71834303a3440af352698d9537ae787fd64d5cada710d29d4` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/proposallist/VoteProposalListScreen.kt | 1380 | `a8c98500f7f8970a6fe606aa04d25531cf63e268b013295a629ec9c7b6b8f0cc` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/proposallist/VoteProposalListState.kt | 3376 | `c02bdfe45680bce38b92d78253e41ea9ae3c2eb8b722256a0e5cd3cf02f4b69a` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/proposallist/VoteProposalListVM.kt | 26334 | `fb9b936bdb87a5ee591b1d7b88ca58a4a6b41a058b1d7ac5e32943705c993f5f` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/proposallist/VoteProposalListView.kt | 17089 | `7521ad1798eb991ff1960dbd64cff5b9c3dc99d3293888c9bb0b1abf9293ddbc` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/results/VoteResultsScreen.kt | 1027 | `08622766537b3af84a05144a85d2eff27e1c58290e81ae030f47bc43fc6dac9e` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/results/VoteResultsState.kt | 2510 | `74904e896b66851128c804a41df45dcdacbd63e1fd22c7768179a51a8016d359` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/results/VoteResultsVM.kt | 9816 | `37e5b18f870f42667deeda5b3a87671d8513838fff7f2279e37113edc989861a` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/results/VoteResultsView.kt | 15476 | `a61187b2eb8d9a63876fba2b1fdc3a8991caa3e54a67c67a725ef601c40ec2df` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/scankeystone/AndroidScanKeystoneVotingPCZTRequest.kt | 2537 | `c4bab5aca01439338230b45747bf1d049de37a31a31902488e6f401ab294092c` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/scankeystone/ScanKeystoneVotingPCZTRequest.kt | 241 | `229df19c3e04f351c3de62b405d940d49e066c66f3b1e819496e1368fcde4b8a` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/scankeystone/viewmodel/ScanKeystoneVotingPCZTViewModel.kt | 6096 | `b79692d9206cb9df7793c253a03641e8e53cc8287e9230d5e2abf9a4a2e059ee` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/signkeystone/AuthorizeVoteSignKeystoneState.kt | 1279 | `c06cfb09215e576058952cdb243d273165f04d44f158ce796dc7a06a906ca1d5` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/signkeystone/AuthorizeVoteSignKeystoneView.kt | 16177 | `1217a5646ecce40585358b2242cb88566ec5e7e77ec32247f88b40c941dd2bdf` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/signkeystone/SignKeystoneVotingScreen.kt | 6804 | `23750275aa24c5d2b4ef5b519bed82d89f89d77f49aa1566b66abe100108f6a3` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/signkeystone/SignKeystoneVotingVM.kt | 16295 | `7e682ce2864d8bf526de3ef1f4ed94c38c215f27e6d177ceacde7b41aa74029f` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/tallying/VoteTallyingScreen.kt | 795 | `04aeab4961adb0688d33357a9084415eba37e4facfc991d9210a931dcfa4a975` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/tallying/VoteTallyingState.kt | 700 | `4cb72f0de6b63752c605dd3c8f79f96f45217b08d8e136bf6948a333ee5c2390` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/tallying/VoteTallyingVM.kt | 3456 | `166649f54c3bec4e8d00b78c69aaa76398f300bb967dca3062cb9e7ec8f26fe3` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/tallying/VoteTallyingView.kt | 9275 | `34e09c8f1954a8d76533c421c35bb6b3a7fdc2802da8df94ee7193ed9531d674` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/ui/screen/voting/votingerror/VotingErrorMapper.kt | 10307 | `5420d08c25553475306d57109b3ac2f4e76a22c59f6413c3dff1eda31ba4f3a3` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/voting/FeatureVotingImpls.kt | 14835 | `90fc0c18637f6ea4675ac73eef9697bdc350bd4a446a7348e2f9b37b64fe8fef` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/voting/di/FeatureVotingModule.kt | 8178 | `95ae0f7beef1790ae0687fa096c7b03dfac52ab8f09953305da8337a0de64236` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/work/VotingShareTrackingScheduler.kt | 1733 | `cf5db9ae443896543b39590fc8e80925c09fd5422ad4864b3e0e68ab0dbed6f9` | 0 |
| feature-voting/src/main/java/co/electriccoin/zcash/work/VotingShareTrackingWorker.kt | 5121 | `a885884a7e2867aaa8cb297ca74038782f2cf0a7f15f7d86373081b689ad22d2` | 0 |
| preference-api-lib/build.gradle.kts | 793 | `a636d4bb33176230b1a1cb578e1ef7dd1afd6aa64ceef99e3f1eeae65142a0b3` | 0 |
| preference-api-lib/gradle.lockfile | 14244 | `86075c9766b3b4507b756c7a6071cab78de3c70a56f4501daf7c63c83f60c125` | 0 |
| preference-api-lib/src/commonMain/kotlin/co/electriccoin/zcash/preference/api/PreferenceProvider.kt | 806 | `96d50ee670159ae3e163a1298c837ad058eb8e9098f9e0cf62f4277590a29e33` | 0 |
| preference-api-lib/src/commonMain/kotlin/co/electriccoin/zcash/preference/model/entry/BooleanPreferenceDefault.kt | 980 | `cc21a1b36c9b354819a1fb3b3643d5a3a0a13166c68d389480bded089d3fab31` | 0 |
| preference-api-lib/src/commonMain/kotlin/co/electriccoin/zcash/preference/model/entry/IntegerPreferenceDefault.kt | 919 | `1c80304bd0030e046d56e030e7eef7deb68c15ab05e0ed23293fa916c76776f5` | 0 |
| preference-api-lib/src/commonMain/kotlin/co/electriccoin/zcash/preference/model/entry/LongPreferenceDefault.kt | 920 | `2c75ff0c1c62d89b895d1a287bf2280edc0b9a363dfd23b958b750a62cf00c30` | 0 |
| preference-api-lib/src/commonMain/kotlin/co/electriccoin/zcash/preference/model/entry/NullableBooleanPreferenceDefault.kt | 929 | `fc82bcd184e1b50e7ad15559fd878ef4693dfbfd07a8595f5c91132f96f57b2e` | 0 |
| preference-api-lib/src/commonMain/kotlin/co/electriccoin/zcash/preference/model/entry/NullableSetPreferenceDefault.kt | 519 | `03a14367fc40006aca5d09d5618b77a63836663b554816a9563d934abea1ca04` | 0 |
| preference-api-lib/src/commonMain/kotlin/co/electriccoin/zcash/preference/model/entry/PreferenceDefault.kt | 2289 | `99c55a247921647bebf6e4b81d1d5e5cba7706554186c00ab9ca5ea322809d4a` | 0 |
| preference-api-lib/src/commonMain/kotlin/co/electriccoin/zcash/preference/model/entry/PreferenceKey.kt | 1115 | `393cdb73a26e06092479d8dd72d002b3c8b3cb24b19356b331314774a0c45ab8` | 0 |
| preference-api-lib/src/commonMain/kotlin/co/electriccoin/zcash/preference/model/entry/StringPreferenceDefault.kt | 583 | `e66eda4b9451a5f9b9df9c7e2ee9216cf148aaeeb16403f7997f3033687b7ddf` | 0 |
| preference-api-lib/src/commonMain/kotlin/co/electriccoin/zcash/preference/model/entry/TimestampPreferenceDefault.kt | 576 | `332d3d716b922872ff777e883b29b1d2290b3b770115ba6c1d9dee5ff6e41476` | 0 |
| preference-impl-android-lib/build.gradle.kts | 1468 | `093a51709c131a58396e89cdf840f34002bf9c6e6e3a6c425ee6bb08a28360ea` | 0 |
| preference-impl-android-lib/src/main/java/co/electriccoin/zcash/preference/AndroidPreferenceProvider.kt | 25708 | `e50579561d46b8af419a12e65f87ebb1889c1c78fec02cb3cf666e913eeba608` | 0 |
| preference-impl-android-lib/src/main/java/co/electriccoin/zcash/preference/EncryptedPreferenceProvider.kt | 482 | `d04a32d8c2679aa1eeb4196238fe9f6b3843f3beb88172f65bea339951fd0fa4` | 0 |
| preference-impl-android-lib/src/main/java/co/electriccoin/zcash/preference/EncryptedPreferenceQuarantine.kt | 7493 | `6df52b2f424d540466950edd812921ca292962db20e74280d022fd208c7f7141` | 0 |
| preference-impl-android-lib/src/main/java/co/electriccoin/zcash/preference/PreferenceHolder.kt | 889 | `19e7324ef9b71ce8d77df6c2595155645c4200b2091394688852444e8244c8ae` | 0 |
| preference-impl-android-lib/src/main/java/co/electriccoin/zcash/preference/PreferenceProviderCache.kt | 1768 | `16818f307080267dbeb480c5404fdf844595da1cbf4b7fc3848a9d1cb4deb013` | 0 |
| preference-impl-android-lib/src/main/java/co/electriccoin/zcash/preference/StandardPreferenceProvider.kt | 367 | `696942422d6c9219cae5c6619884b367440adadf0699ea3c0f49f2df6e1f1575` | 0 |
| sdk-ext-lib/build.gradle.kts | 1173 | `021ef33ec78b1c894ea60a7434b3bc4566ea4a39849af6e4ef39710f5ed57186` | 0 |
| sdk-ext-lib/src/main/java/cash/z/ecc/sdk/Constants.kt | 114 | `9b193fbd35e31bc085f74f2e78118afbc19e150fb25047b6b66ade49f8218e1f` | 0 |
| sdk-ext-lib/src/main/java/cash/z/ecc/sdk/extension/ZatoshiExt.kt | 572 | `cd99816c5b4956b1fa6cb025ba7763e3f628eccd463b24008290764474517d79` | 0 |
| sdk-ext-lib/src/main/java/cash/z/ecc/sdk/fixture/MemoFixture.kt | 210 | `c3c193beab9081551ec031d24d01f3cacdcb020169834a33a53b915d9d8dd793` | 0 |
| sdk-ext-lib/src/main/java/cash/z/ecc/sdk/fixture/SeedPhraseFixture.kt | 403 | `10eda048dbc51ce669186626a7526cba9b3b03949cbe0bbe9e669d4cf974033b` | 0 |
| sdk-ext-lib/src/main/java/cash/z/ecc/sdk/fixture/ZatoshiFixture.kt | 230 | `686e775e8fcbd42a08c4ecd4bcfef0b4cae314fc009ffc17c8c0ad7ee77bd43b` | 0 |
| sdk-ext-lib/src/main/java/cash/z/ecc/sdk/fixture/ZecRequestFixture.kt | 700 | `45b2db884943daebf8a866a25dfab1cfe5f91673fe42260b51e2be3ec9b7fe84` | 0 |
| sdk-ext-lib/src/main/java/cash/z/ecc/sdk/fixture/ZecSendFixture.kt | 825 | `088266db59302d3e10904236b1fb65e0b14442594f63d690a6365db09ffa92eb` | 0 |
| sdk-ext-lib/src/main/java/cash/z/ecc/sdk/fixture/Zip321UriBuildFixture.kt | 1142 | `432b338ea7681a7ab6176bb028c52403434e526e947b7e120b9c15a84e6ef580` | 0 |
| sdk-ext-lib/src/main/java/cash/z/ecc/sdk/fixture/Zip321UriParseFixture.kt | 1024 | `149250b0bb02879d45b964250bd8863a985f462c198f56b4bfc2b0221a101884` | 0 |
| sdk-ext-lib/src/main/java/cash/z/ecc/sdk/model/AddressType.kt | 825 | `f6814bec559d3e77b03ac2d23db634aa293e170fbbe7672e51f505ffa75005f5` | 0 |
| sdk-ext-lib/src/main/java/cash/z/ecc/sdk/model/ZecRequest.kt | 1385 | `1110ba465930e41dcd2effa2b553f3cb445f5717a3dfd9db49fdf05aef99edbb` | 0 |
| sdk-ext-lib/src/main/java/cash/z/ecc/sdk/type/ZcashCurrency.kt | 1636 | `6d10fe385bb16eea9d6ad4c20003d8176c9883758486e63faa15a517cc3980d6` | 0 |
| sdk-ext-lib/src/main/java/cash/z/ecc/sdk/type/ZcashNetwork.kt | 1421 | `56b12c1c7005cbf9dbf887bd53e270bdf6c28796edc447e217046fb783278a05` | 0 |
| settings.gradle.kts | 21856 | `992abb7106143e19758dc06d91308439ea71d4224be17961471b6488010355ee` | 0 |
| spackle-android-lib/build.gradle.kts | 1126 | `0b6e468928587862e81cf334bcaacce8c3254279c4fd8c5a99c66f995b24cf78` | 0 |
| spackle-android-lib/src/main/kotlin/co/electriccoin/zcash/spackle/AndroidApiVersion.kt | 1968 | `8360d8b5ee4132fd8d506375ff3d4718b875de2fea2e4e164abdcf2979855999` | 0 |
| spackle-android-lib/src/main/kotlin/co/electriccoin/zcash/spackle/BundleCompat.kt | 349 | `0a0da025b9dcd94daca5fc8f6c0fed5a2e78487531579f4751a4bfdcfbf6b5c6` | 0 |
| spackle-android-lib/src/main/kotlin/co/electriccoin/zcash/spackle/ContextExt.kt | 839 | `c4720810e384880d502c3299a3199f27ff2d94bfab587b57b966a5ee3b6bcd08` | 0 |
| spackle-android-lib/src/main/kotlin/co/electriccoin/zcash/spackle/CoroutineBroadcastReceiver.kt | 1350 | `238cdd7f51ab25d88dd0cdd36124b12ba801e06572d5ea1c92d0781a7e09cd7d` | 0 |
| spackle-android-lib/src/main/kotlin/co/electriccoin/zcash/spackle/FirebaseTestLabUtil.kt | 1468 | `1e8d8492bb543fa54aa617eb965e54e307d191d67fba7ba7717b94f0895c8902` | 0 |
| spackle-android-lib/src/main/kotlin/co/electriccoin/zcash/spackle/PackageManagerCompat.kt | 1228 | `9a0aee270ec208085ea595452c7c7163ceacf139d9e020193118793fe075aaaa` | 0 |
| spackle-android-lib/src/main/kotlin/co/electriccoin/zcash/spackle/StrictModeCompat.kt | 1849 | `a13ed3aa194975ae59a1b5cffd6acd4abaec29bee76ce9dcf7ea206b2e5532a6` | 0 |
| spackle-android-lib/src/main/kotlin/co/electriccoin/zcash/spackle/Twig.kt | 4812 | `1b346b51ce23bc9a324b7a59a9eeb71ed7b0e5e6dd576b77ad8832d5c85689ec` | 0 |
| spackle-android-lib/src/main/kotlin/co/electriccoin/zcash/spackle/VersionCodeCompat.kt | 519 | `8c56e62772b7182eebc6a04044583300f7d8efe36e58033066b24d1819a6c703` | 0 |
| spackle-android-lib/src/main/kotlin/co/electriccoin/zcash/spackle/process/AbstractProcessNameContentProvider.kt | 2465 | `89bc1a5723ba946d49a4601a40276b445f1eb774207c28b94dfa79418a7e5c78` | 0 |
| spackle-android-lib/src/main/kotlin/co/electriccoin/zcash/spackle/process/ProcessNameCompat.kt | 3105 | `652561c78a5c288374d1492423ebc3d822cef40674da4b8800db0585c202ae04` | 0 |
| spackle-android-lib/src/main/kotlin/co/electriccoin/zcash/spackle/process/internal/DefaultProcessContentProvider.kt | 355 | `8e80f1899e0fbdd16cbc73270521a77aa7f082c1a944850bd8c5fc3520ae8ff7` | 0 |
| spackle-lib/build.gradle.kts | 794 | `3cf813387ed41e6982bd44571a200e598374eef1ec721ddd290b4bc374859f30` | 0 |
| spackle-lib/gradle.lockfile | 20552 | `72706cb98ee21dbef1b42506289efc84f88f697b25233760077d16f5804d3e47` | 0 |
| spackle-lib/src/commonMain/kotlin/co/electriccoin/zcash/spackle/LazyWithArgument.kt | 991 | `2d70b38e087b3b040df0f24111c078984b78b61fa8e539c5fc92288c592c4fbd` | 0 |
| spackle-lib/src/commonMain/kotlin/co/electriccoin/zcash/spackle/SuspendingLazy.kt | 736 | `e805826786f5b8976e760be4fc6a137a304538535e0c5fa6759478fade514c24` | 0 |
| spackle-lib/src/commonMain/kotlin/co/electriccoin/zcash/spackle/model/Index.kt | 301 | `6dadf348301f5ba46aa49d1f8a541a152368a4ad00a1212afa93d18d84c5cdaa` | 0 |
| spackle-lib/src/commonMain/kotlin/co/electriccoin/zcash/spackle/model/Progress.kt | 375 | `ce206708f7a5c06e047aad112a48cadb5ad37bf80459c3923338546e885050eb` | 0 |
| spackle-lib/src/jvmMain/kotlin/co/electriccoin/zcash/spackle/io/FileExt.kt | 2760 | `53bb5f967035343569a9de256f877c43790a2f72359d2a2326c49bf8e609f777` | 0 |
| ui-design-lib/build.gradle.kts | 2331 | `264e0356ff7fc9391f8b60ae9abc2016bc8d55d81b955c4b13134b42c84a5c3d` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/Constants.kt | 145 | `0604f84304df975ad8c66fc1b394df1d0ceec7b085f81d98e93aa8109fcc6689` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/KeyboardManager.kt | 3259 | `aee7a5bbf1a83d4c3881766a8088b265a8111b512a184e3d458b8d9694492789` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/animation/ScreenAnimation.kt | 1500 | `9975785f3350badde97ce77bf592370d551e7d58d8b8b9fa1ab8f66c322050a7` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/Balance.kt | 5261 | `1f5328a7cb2a15c984fe16e5da4acf1bd4c8edca63341da9266ec47813aa2c52` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/BlurCompat.kt | 507 | `e0ea571ef50ba01b31dced29c77f8d6cd1b4f8f376b4cf928b6b2ac1d33bb64f` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/Checkbox.kt | 4694 | `d76f53ccbd2f4c652c76b204c46573d94a068eee49a1fde732c89c417f9566b6` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/Chip.kt | 4055 | `526bd483d8d019100cfea67c480239098070bccddb7d9f97615178ea3262b58b` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/Column.kt | 1215 | `bb9b32a39b504398e8c77a717625f62cc968d1d59cbb9215a3782c938ff838ae` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/CommonComponents.kt | 2586 | `89922a05a5b495165c3a146cd36c05227e26481ca95748eb2af5d00ca73bd8b2` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/CommonTag.kt | 184 | `42aa51c6fd4e8a439bb8a72ea3c85b137ad4152f99d279eb7cda9efd29fed2bf` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ConfigurationOverride.kt | 1195 | `b42bc6b0207e2f06777e5e9e7e054df58d1fe8682be656e2eb903df7435c1239` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/Dialog.kt | 7744 | `af91ef25929010a5921d13f166c9ef0c1457a605bf5c6698011fefaf61b0a9a0` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/LottieProgress.kt | 1316 | `ec25d9cfca00c70ba11e51f593d1c1ab38e14a863473a1bc09dc678f9179a3ac` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/OldZashiBottomBar.kt | 1949 | `f680275fd6affdda7549f4de5dcc432a3c76ff7d232360caf5877ce490040a1d` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/Override.kt | 2304 | `52cbdf81b379815ef37eace89280128bc89326edf857b0c75cde950f90c03d5a` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/Progress.kt | 3088 | `ebc6ad1e19445268903da25167057510be8254236d27f3a8531947c0f18afab4` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/Scaffold.kt | 2876 | `1f2cfa691b9fb1967e44b81c325da708189d99d4ccff4232089b88a555292a19` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ScreenBrightness.kt | 1252 | `6254a0fdea56d5c42808ae1f6b956f15536d39aed640b7728b4bfbd66f6e6d62` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/Surface.kt | 970 | `97f8e4848c54e2ece7b7ae2d37d983f109bd474863b733c392052d9e6d2660c9` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/SwitchWithLabel.kt | 2768 | `3bbba07d8876b102d200a9df67651f6d52ee81de8226ecda1198361ece37792d` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/Text.kt | 9865 | `e3eb986c61ca045fd61c4e8bff5d3a3271e13953570c9223299004661ecadb7c` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/TextFieldColorsExt.kt | 1269 | `318240c037819cffe3e205e9e2eb5e932b4798520099f90bf4157af58363bae0` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/TopAppBar.kt | 13949 | `5624f50ba4d8db658ee4d3183b1be3f28a42e932b03f2adc1b1f5fc4e950d232` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/WithoutPersonalizedLearning.kt | 1504 | `2b6f18ee33c5f495e814982595401b1e03e800db6ebe8c47040aa3d161d41b0d` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiAddressTextField.kt | 5721 | `7c4421b0370774093a31baa20cedf2a09eeb8a72d114e4f81748783cb01b91e0` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiAssetCard.kt | 11884 | `22c7d86624c4bdde1a43b732cb4c32eccaa6c70804d640e24ae3f4aab09ba23f` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiAutoSizeText.kt | 7203 | `e4cb45b8460ab1aed903334824d5aaa35a1b33e574b30996cc790cb538175885` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiBadge.kt | 5277 | `ac311c667751e6a4e69edc9405a29f50cd28923c31840237ac0ee75d268dc30b` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiBaseSettingsOptIn.kt | 5552 | `c1d49341116285d5fc45f87be8b2631af5499b762c9efd152ef8be5b6022776c` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiBigIconButton.kt | 4522 | `6d2cfe1c4093600971cdefa16dc67f8c2077255341ba59ed8d202348272749d1` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiBottomBar.kt | 2154 | `aaa168ee2752550620def4008d0be0bd8b545b00bf99f5ce6f2cec8b743966a7` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiBottomSheetScaffold.kt | 1919 | `94535613b61695a72de3062d1d3fb70faecc9d6b73e5c90ad93372362200ac96` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiBulletText.kt | 2525 | `2e7c24410de4def3c5f9b69ba47ca83295fd840b24233206f84c37c38fbb1479` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiButton.kt | 17069 | `61cf9ec2cd04384d23efe919cfefe5c6582f18a869a17bd5ee02fb007507169b` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiCard.kt | 1463 | `627a23fde4db2679ce556f294d50cde30721ea5341a59a6befd4fa3c63df8044` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiCardButton.kt | 4034 | `d2428472a20b8c62262f31fa1321fbf664a607f55f64cfcfe1157e00530c5c10` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiCheckbox.kt | 6113 | `2d13bb147fee9096acd9548b3f9d6ef8f864b5f0d518ab9770ce9a76e8f62d18` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiCheckboxCard.kt | 3428 | `4a422a38389c3e5ead04892cb024fb09e090ec1d405dc2e830b3e513c6a1cd3a` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiChipButton.kt | 5503 | `2488ac4cb7ec5b61e0dbf9b097663b842c6179ee4a6ffb90f2eda7f398deb9a4` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiCircularProgressIndicator.kt | 2259 | `ec2075c94dc642a677e2e0f610a3d716eddff11d19db5614412d8b35d349c8a7` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiConfirmationBottomSheet.kt | 6860 | `2d169fec804921ab0c0251782dfb3c49d3880ab2a5a1fe320e174ea00b3c2ac6` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiDisclaimer.kt | 2917 | `b9a8ad1b3e75dc9944f571b4801fe07d8594f08f66866ed3004efade20e38adc` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiDivider.kt | 998 | `cb08aa9472dd59ea837a5593c3ba53bc3163f2e8eb41222ec9222934b3ef9b36` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiFrost.kt | 8528 | `5ae241999b2dacd38a1d9e46e3a37497a946b48450eaef4378d3dc29cc12d04b` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiFrostedSheetHeader.kt | 3573 | `47c03da12f7e2b98e7b2764585efdd4b51bcf48b0efffbc4e1d9a6898b9a6745` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiHiddenContentOverlay.kt | 2727 | `59861047a533e61bf61f6a6247f339c6ee5abe4e857338081b21d068f801fae2` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiIconButton.kt | 7161 | `89c79af992a1cba21d681745699d48f7d9c2f9fb7b7d7ea567c4ef77055c1c2e` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiInScreenModalBottomSheet.kt | 3569 | `93f143076de76bb39233a4e680ee433b2b25b7cfa684029a8b416153c4b108d4` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiInfoSection.kt | 1271 | `b50811fb7f3aa4c70d518b4a335b9834eabe0e6c29190d2b84ad81782e2c449c` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiInfoText.kt | 1858 | `4911154f4af65f40fc1f1ff6ff0f1efab94532984dafa99ee841f637447de04b` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiLinearProgressIndicator.kt | 2495 | `45aeb1823b8405598e9875164284539301b9adaabe1293d7ad50ddf7898ec361` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiMessage.kt | 4778 | `26bcaeacacfc9ecafc3e7899639b12b7d4558dd0160fedff7fa07dcfd93624b2` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiModalBottomSheet.kt | 5917 | `8257fd521ce8e7266b3dcc0034757599d2bb332e4c10555d3e16ffdf5560cea0` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiNumberTextField.kt | 15173 | `1141090f7ee3e5fe78c1ff1353448e42428397cb5818a7978330b04190d28318` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiOverlappingIcons.kt | 3778 | `d4fc35c78f6e3f9d9f7551565cfb4fde1262ea2a784c28e72c9cbcb5d8df7dda` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiPicker.kt | 6560 | `85add667a412e79dc67dd102216b4f11cba3a8b536fa1d3995d53670a6f70f75` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiQr.kt | 9308 | `7d27540c9c5a217e7a60ed7aa447c97088748438b5ff50792feb23b0d97fc3b9` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiRadioButton.kt | 9275 | `9e3b2403c50b066ebcc7c13714fd4b49dd0a03c66f931bd3bf7ddd58c49cdcc0` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiScreenDialog.kt | 4070 | `b6d786973ceb5fdf67bb6e08d3d246874069124c8c60fef38fc6a58a975fda85` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiScreenModalBottomSheet.kt | 8090 | `c60cc872eb33c58a83b8420be8aca7da4f6ad994f2908257302a114a41533abe` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiSeedText.kt | 5659 | `806344505e38fbeec8a110183d5a84820f6e11686d8e398fa1ac13a93a46f30c` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiSeedTextField.kt | 10846 | `7103dad2acc93406d85ba807f0416396a36694e84e380860aa9c31601f9f9e2d` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiSeedWordText.kt | 3629 | `a15b15d5435864a2371d6f5c4325b2a162186ba30ca322a1ec92e0d35190bc90` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiSeedWordTextField.kt | 4723 | `f78efb873505e7928e56215b372091bf51bcd6b514ac7b67c20d769e4af744e7` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiSheetScrim.kt | 3127 | `d9114a5564784988fbc795aa5e8d354fc7989719c615c58f1518721713a16027` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiShimmer.kt | 5878 | `d7d550b8e2666ef7f48b89e0b53f05fd95a03c1d56aa043bbd263506789309ed` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiSlider.kt | 6612 | `299ed8a97dc12f7a4ecef56c52433d99a538eb84f105c6ae6f408ca81b864fc6` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiSpacer.kt | 932 | `6c6e55177a7b09825aa55ca0579db976f9d87bf3bd264b955c9e607cbd330b2a` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiSwapQuoteAmount.kt | 9762 | `bf8a91541b1e728e845328db3b3a09cf4fef0e0346ab1c312ede1971ba31e275` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiSwapQuoteHeader.kt | 4275 | `593a32bcbb92e49c817bf7102357b0e5cd130f8c5f19ef6609d8178776bbfbb0` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiTextButton.kt | 1842 | `91f9f9cfc7780ce3ab1147f93f0e1128acf13a3c3722d55f29c2c5c339da50d5` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiTextField.kt | 25084 | `5321b62c04e67bab54cd757395390bbc1bf35cb3eaf022b9a79bc7945f8e8b48` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiTextMeasurer.kt | 781 | `f09c46fe14a2810f828dc268ae11a0cc16d02bf768d0a076a6cac2b972a09250` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiTextOrShimmer.kt | 5035 | `16cfa3899d9967ca7616fe0444731a20748ba532c85fa48887a162af15c9b929` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiTopAppBar.kt | 2507 | `4409b38def3db29300810e797236733887780dcc7f89824a02b5386a8229a245` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiTopAppBarNavigation.kt | 3733 | `2733479724c443c299dc2f9338a87cdff0bd1a369b42e65864276346659e9a53` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiVersion.kt | 2451 | `17e67794f542f14a20e868d37a7b7f48c36d07980c8b14cf8195d6fedccf8488` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiVerticalGradient.kt | 837 | `a8f4f00907567af01df0f36ebf05800256987226b17ceb2da60cc02e65292ba7` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZashiYearMonthWheelDatePicker.kt | 15192 | `dc8cf8cae8513dfd9e5d3c5a158e3f381da022944967c7592478cb7416977792` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZodlAccountAvatar.kt | 5234 | `09fb40f8a756ba465f01af582dde36fce7fae0e32f9cb47e7115c1fc04d0cd91` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZodlCircleTapTarget.kt | 1714 | `a50dc9f2c8459c52cfb65e2e0beaf06b1230abc81dd5c2054170a272cc65f052` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZodlRadioOptionCard.kt | 6182 | `e9cb0a21fd1c71e0dba86f8a005f45358d29728d53be9e5b67290f480d6ea4ad` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZodlTabLayout.kt | 7977 | `f6521870ac85fc602c39fbe4073740b0edf695e9af4018d37f9c0df7fb97a89d` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/ZodlViewingKeyTextField.kt | 2784 | `e38d4ee6e0648d6ba18ba6b73ae35b46427c0b2d7bb13e5ff64b35c7c873b0bf` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/colorpicker/ColorContrast.kt | 911 | `1c5b1d1e59da9f60319a88f05fc4e7a2d15e0edc733d6eae56ff6a88b8c44960` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/colorpicker/ColorHex.kt | 1820 | `f844ec30d0ce3d2fcd3668742c5e87b3262f3772a4455b9ba8ebf031bfa4ab43` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/colorpicker/ColorPickerDrawing.kt | 2315 | `f3f0629ab63a53cbef85707bd2c2460fee108953caaa4396e662951a2436d5f2` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/colorpicker/ColorPickerMath.kt | 3134 | `50ce1dab64ca96f9c341d864b2f18553d97f1d55ae537fbee6ea0b96970e5ac6` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/colorpicker/ColorPickerPalette.kt | 3734 | `f93988e56115206f55e8d55e57aca0506874d2cb4a37ad5ee8e93b2812a64850` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/colorpicker/ZodlColorGrid.kt | 4686 | `bd8a9234ecd9668b7ba4af10343013b6df07e82dad2801fa1b863258b0422a63` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/colorpicker/ZodlColorSlider.kt | 4061 | `f4506533fddc1b66f52770bad5026800a151abf72bb81ef3d75c9f09febb6ae6` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/colorpicker/ZodlColorSpectrum.kt | 3918 | `22ce7901d2bb3bd3dadd9d4ba7aedfdfac7066f3f74ee70abbd77020e8aedc82` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/colorpicker/ZodlColorSwatches.kt | 5399 | `2d9050a330bb9a867d6bd90e7a28e79b11d0a40490acdb46372a8283b6967062` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/colorpicker/ZodlColorValueField.kt | 4036 | `d98556d74480ea7031b92c04281aed87e161127ac182e047a39835067578c08c` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/listitem/BaseListItem.kt | 3632 | `891aa0e0d79ead8e5dbb2689bf003ccef22573b44febf1a2bbdd0e84b064c18a` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/listitem/ZashiContactListItem.kt | 6541 | `420ae3464d7f7524b03f80fa50fe5fed3664b36c5f2e558a9f47ece16e1b1679` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/listitem/ZashiListItem.kt | 12279 | `81bb88db2fdb85b7cb1c8a6d3454c42c0729f5035daf9336359759694f23e197` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/listitem/ZashiListItemDesignType.kt | 118 | `da17abc0160023f31d795bbaac28ecdef34e010a5650768cc54dfaefe5389efc` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/listitem/ZashiSimpleListItem.kt | 3024 | `e80eec9a8507d348a07d7615a2d293e6976c73a2314176510da14e4b4467ea24` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/listitem/ZodlSheetListItem.kt | 3450 | `17a2215e3b422d07c3496d27e5223634568f33b9f1392ec8c007fc9b3c58a29d` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/listitem/ZodlWalletListItem.kt | 10519 | `c8f983d312058c9c350b7f366e2542e0b636e70cd6b484a9abe8c7e10c9508bb` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/listitem/checkbox/CheckboxListItemState.kt | 108 | `31db6b7f181d35081415829fbfb9563cfd47fa4e3094f43ef88780cfb23b5f13` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/listitem/checkbox/ZashiCheckboxListItem.kt | 5367 | `2131c6f7a00af669f7c87f503996dcb5fd3ccd23f8384d111317b380ae136bca` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/component/listitem/checkbox/ZashiExpandedCheckboxListItem.kt | 9224 | `655e356c5f8c7c5ab7463c5dd66a241807810c4ad070941256c077db1abd9551` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/newcomponent/PreviewScreens.kt | 989 | `2515f23b8976e7a2b06f9709514d399d179b5e81d1734dec0fb4ee5afb499188` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/theme/AppearanceMode.kt | 442 | `1f000a75f45aed4a95a4f07a30d371529c71521f80d2e30d219b3748905e8aab` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/theme/Dimens.kt | 5280 | `dbd6ee3877c1c12521882546c7f61a3a9136a54c603a124b980d083148450020` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/theme/ExtendedColors.kt | 1761 | `3d97e027ea2774660b01aab5c64529fc99a9c8551f89a0e4b1d39ba6241d5e99` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/theme/ZcashTheme.kt | 14203 | `4ea2b91eda85fa0976af059f86bb969d86c88d6dff021e0e710b175d60e2b2ec` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/theme/balances/BalancesAvailable.kt | 247 | `5e27c887ae57b09ad2c3aa3d739ebe36d1a682897829f9e3a27de2b9cdb80b55` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/theme/colors/BrowserChromeColors.kt | 536 | `04858941710f45da669cacdb6a5d181aab4eab8a61fb9b70601e709501dc3787` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/theme/colors/DarkZashiColors.kt | 24489 | `dd6679f35a245e6fe7caab31f773787c6b2c29f85410423ed6d90d2140328179` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/theme/colors/LightZashiColors.kt | 24192 | `e148590ff39316db61f8bd7897e0e397d0ae7a8d2d9d259e5cd3a603e80e9da5` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/theme/colors/OledZashiColors.kt | 7622 | `8f32bafb6d8006f82033719c95e62ff32f6ada8d117a34fa1005d56157d63d8e` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/theme/colors/ZashiColorPalette.kt | 5316 | `5643c8fbca1a74a41dfc8bce02d3bcc8b1ded7693d20e2a882032a2e31a7b6f5` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/theme/colors/ZashiColors.kt | 875 | `5cf42b0a7e063e8246c39fa430949b5cd33140a8aaf3622308394af6e423f5e0` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/theme/colors/ZashiColorsInternal.kt | 14954 | `793a8b3e2baf2302a6f261d24e0a7f7232a49c5f278bf2d92f710865d131363a` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/theme/dimensions/ZashiDimensions.kt | 957 | `ffb92586b3bf2d1f963bf85d7e624a06563200b87e406eb50774e24946bbe974` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/theme/internal/ButtonColors.kt | 5391 | `1beae34cafbef10745ef6698bfad8051f6b07e29604044a8e6c58a183509adfd` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/theme/internal/Color.kt | 13090 | `fe3d508cf54fc9f9fd158d7ff419ecbcb1c194bb1a8f881c17e2682feecbf545` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/theme/internal/ExchangeRateColors.kt | 941 | `d0d41b6c96bcc1a6b4e3122407dbd86ac508b05b0270096dbc8be220aa9e2bf1` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/theme/internal/TopAppBarColors.kt | 4164 | `34ba43aee3011948faca4a4300087c7d5d5ea6b304baffda9d3ac57e1ccdedaa` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/theme/internal/Typography.kt | 13775 | `a1d87e1254c19b266a7e37f90fc12855d92e58638bd8a5770257d36b5722e0bb` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/theme/typography/ZashiTypography.kt | 455 | `b6843450ce91240e0142b6bd5d0d3322f350b6ec0baf156c2dc7cd0bf3d25080` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/theme/typography/ZashiTypographyInternal.kt | 4010 | `f832824fbe89979bec177f4c53a82679d62b1b0b2ab2c9be75aa54b7e0f0eac3` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/util/AndroidQrCodeImageGenerator.kt | 1289 | `136afc85b70f9d735035fe920c23a84fcd12b7bdc9a196fb8e00b8183c5c039d` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/util/ConfigurationExt.kt | 613 | `5c8631c768e3f1226db0c98cb19db6fb3eeda59dff1fb3ad2232692d787a9178` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/util/CurrencyFormatterExt.kt | 1577 | `8a9456ca90504011d2178c67100a2f10fa97206c155210f08d5d87c63862478c` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/util/ExceptionExt.kt | 320 | `b1fec52464af6afa52fc9d593f0efa0e4b16efa22b709116fd6983291544ee94` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/util/FlowExt.kt | 5306 | `1013d98f340b15850fbd468dae6f31798e6517206d08bfdeefa050ea4d1be6b2` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/util/FocusRequesterExt.kt | 418 | `de187d2fa9830e6b01bfd553c86ad433bc1697b1253528e463c82d57f1edb614` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/util/ImageResource.kt | 3774 | `dd35b51052a45a40fd1f6f86a57742b66441a6a4519b7c8dde2ea0181c0d4c6b` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/util/Itemizable.kt | 179 | `af6e0fff51545685cbf3380024ad86c04c81e98baa5930ec6427c19287d62d08` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/util/JvmQrCodeGenerator.kt | 1173 | `26ce167a67d7cef0ff46a5a76d43f021e6e73ee651526f59380f86f6ca78d55b` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/util/LightOrDark.kt | 307 | `0fb6977dabdf47ea5a388b031a4476135e3cb28653ade95f546f5a5b8e923d07` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/util/LocalNavController.kt | 301 | `eb89553e53572c759486a843d79a500a4837ac1febef2377a619391fa0c1eff8` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/util/LocaleExt.kt | 670 | `7b7215bf7b4b9a95667bdd29b3c882bfa262aa7fc15a06233c4a7f6e7a8d5af9` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/util/OrHidden.kt | 615 | `0f5dd77ef8399e0f0b837c59f22b1dea6fcad92d383cb11ce6b811e250366255` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/util/PressMorph.kt | 2156 | `4a2dbd1145a3fb557628a91dc23b079c1696851f8fe867764999c5761a2f8412` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/util/QrCodeGenerator.kt | 399 | `46d9f085833719e7eba4a90ad45d7f4fd7ec13c8e1ca428a3abe193d62700207` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/util/QrCodeImageGenerator.kt | 371 | `598cc2c015a9ac75493dc2d195189feb004ad8a08a366f9f61ae1208406ac27e` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/util/ScaffoldPadding.kt | 1937 | `99741ca1f7d33c1baadb816796be4258410896d969010bb01d91be7e72a70fa3` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/util/ScreenHeight.kt | 2528 | `7417deaae591cad65a03c8df8837f1a4f25b8ef0bba7ec5812fd190f69765fe8` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/util/SteppedRotation.kt | 1142 | `37530ef6e7dd16955b0f48132708199523141dcf285f76e5995282dd82a520e3` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/util/StringResource.kt | 15384 | `ff868f488c256362abf2be1f3a1b98f4ae6d59b805d98d76ae170a12e8718e71` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/util/StringResourceColor.kt | 1277 | `da4f13caf18eeb70b659f8961ca9269e6b0a149c11b7c8957d1f158f5cdbbc35` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/util/StyledStringFont.kt | 545 | `bf883cec37d303d85ae6fac8f9bd3cbc442a9d166f78261874bc3de68cfd47b5` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/util/StyledStringResource.kt | 6437 | `8bd35ebfae5578b7ed152555c3ec23767959e098ff25c9d20bf5ed759ea28c16` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/util/StyledStringStyle.kt | 593 | `b80841c21d25b384fece7e0ae35566970ecd9769a185cac436f06925fa6b03e8` | 0 |
| ui-design-lib/src/main/java/co/electriccoin/zcash/ui/design/util/SuffixVisualTransformation.kt | 966 | `a2afee1bc110f54500d96497b0f78ed8e29c57ff879e131eea167ff1245bb972` | 0 |
| ui-lib/build.gradle.kts | 10008 | `6039e8c5f0673aef85c7c81230406d39cab15b7524540a98c772313b6c565089` | 0 |
| ui-lib/src/foss/java/co/electriccoin/zcash/ui/common/provider/CrashReportingStorageProviderImpl.kt | 452 | `198d8755f65122f8068d0ef43fe3db23aa9aa65e0452e15bdd49cc45213b5f44` | 0 |
| ui-lib/src/foss/java/co/electriccoin/zcash/ui/screen/scan/util/QrCodeAnalyzerImpl.kt | 937 | `97db06934d535c43b3f3d14656bec64c4df0fd210bc6dd3de5d2be9928e4bc76` | 0 |
| ui-lib/src/internal/java/co/electriccoin/zcash/ui/common/provider/CrashReportingStorageProviderImpl.kt | 422 | `3d9f2fcb10bedfc0354e5fbfff34c235238ae2c0d585236232d7e496851659b5` | 0 |
| ui-lib/src/internal/java/co/electriccoin/zcash/ui/screen/scan/util/QrCodeAnalyzerImpl.kt | 4489 | `e287c47aa2c6e06db840df4e9fd5fdac94127044a99dace885f4dbb725f89618` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/di/AddressBookModule.kt | 1772 | `2d61564f5782a7de07c18b615daf1c091e16d3e716a0bb23daf354cf13569621` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/di/CoreModule.kt | 917 | `c28f0a842f1e006542cb1f6ac8362aa4c6b48accde57c6d52b56f02af057e09a` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/di/DateSourceModule.kt | 2486 | `b402c9e46ea09bacd9ec8832a75540c1f17d42ea6717d1df241191a38217051d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/di/KoinActivityViewModel.kt | 2164 | `fe4e11b5cf64a3c6e598c56571357c3d3c10aa79f807b147c751f910c934bf08` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/di/MapperModule.kt | 780 | `6f32ec7b6d1d8941d5ccce6c3e7cd4fa258401b0ddb320296dcd049dbd1413a3` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/di/MetadataModule.kt | 2059 | `62924cb148784608c4581bc5a5c47283e8f806afe398c67adfc0172abeac8ef2` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/di/ProviderModule.kt | 10539 | `47c2036c03456851dba6783ed25567d9ac54d5166bdd730f3d4e7aa9ff9f0495` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/di/RepositoryModule.kt | 4810 | `3580555ed85048962e933dc4ad6542929db2a2be57b088ba55041786855a9154` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/di/UseCaseModule.kt | 20468 | `8e07f5dbb73f8d3845ab77d17c2e4816eeb1790c7cdeaa60e52fad0734657fab` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/di/ViewModelModule.kt | 12502 | `6d710c76d0acbb26b7e8ada2fa5a7295ab62572e0bcb0c0fe4c7ca4804970cf9` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/global/ShareFileProvider.kt | 269 | `b95784ff7c74ac4f3f259739db72a29f1f6f7644f293f64284ebc15bdc44d284` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/global/StorageChecker.kt | 831 | `957271a79c746004b6d32df19299b1330a6a12a6e7b0a2b08b0cbbeec333ff1e` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/global/WalletCoordinatorFactory.kt | 2644 | `2018fde0631022dee1738a65599e453008404908f498326a2cf30899b2a07179` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/BiometricActivity.kt | 3028 | `a913af51b7d1827d30f931e22d67a0c543e81ec1ba8f77d32c118fef3e0df84f` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/MainActivity.kt | 14590 | `6e980e51dc0108c77f2f811ee8f3de39ffe7a1232f560e47cfddd62dc99ed16c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/NavigationExt.kt | 955 | `c61f8d619e32a9b52be012d42d32e213d85cff8377786fad40063f722b1cc5fb` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/NavigationRouter.kt | 3840 | `4270fdce0ee382f483b7f37f624a843053a20af0aa57d57de828b606470344a2` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/Navigator.kt | 9817 | `c4b920a8d4511b534540235de3df5c6feaef26ca410255f30a672197dcc49e11` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/OnboardingNavGraph.kt | 4441 | `a9bdcbb41a55a1783345ae499dabdfe621ec70890c4176a14db9976e183eb76a` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/RootNavGraph.kt | 6451 | `56e394d2b94b87ea8938dce0973a8dabb9332b8d5734a59ad9f2fdf265d188f5` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/WalletNavGraph.kt | 27784 | `2fe4a2100fc2bf2aea8934cb153dd87ee2d6a8ada02aa8341438891f7ca660d7` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/appbar/ZashiMainTopAppBarState.kt | 2582 | `b578a5784214be389b2b573647ebf74bb3510086a3120ab9328c44c3fb379896` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/appbar/ZashiTopAppBarTags.kt | 106 | `b4117c6fce0a4a3d728fbdef17df79e8baa08a712b76e76fde113fa979058da1` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/appbar/ZashiTopAppBarVM.kt | 7140 | `7930550eb46e3ef46d3be1807172185774b48ecd6e95d29f331d995cce77957f` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/appbar/ZashiTopAppBarWithAccountSelection.kt | 7067 | `20a2a7b54f3701450943cc66d6a94033ae3982fd50047b39fe28b10ee6e8661e` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/appbar/ZashiTopAppbar.kt | 1830 | `cd879d2f05d00e33cb6bc482b14409a06f6c695821405608a37d6347b7c2bf7f` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/component/SettingsListItemLeadingIcon.kt | 1124 | `3f9f435b97f2f6d79a09dbd90a1d85e2627347bf3c6f0b3e755e2ac21bd53a6d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/component/ZashiConfirmationStateExt.kt | 3392 | `ef7f9d054347d71333c6573bebcbd5726ed6ef4ca4eb98ceed0b7ca1fb0403cc` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/component/ZashiEndpointTextField.kt | 8572 | `a90d2bd08c7dd21957090ffa778962a9a4a0b71bfa6062f8cf76ec911a355528` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/compose/AccountFormState.kt | 4904 | `24bc4f929262d3216d51dc26792ff072504d628fe26f929d27e9e02ac61183e8` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/compose/AccountFormView.kt | 6970 | `d07484d736121d5f3cfda687058ede469d65787a870a46ec26bc92dd3a76787b` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/compose/CompositionLocalBinder.kt | 4519 | `e9627fcef2356d473180567040877ff3d51de03c9827084e7bcfa1922975057c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/compose/LocalActivity.kt | 276 | `ceac646caf62ae9ad07bd7d0d6afd8c668faf0425e605e1193033df3fb2d3630` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/compose/ScreenSecurity.kt | 1819 | `f0e35c79ecf4629c715c6cc92c01df7f9454c68fa71fea8b641b2c593441f5f3` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/compose/ScreenTimeout.kt | 1180 | `f90f700a0fce5c1ff9ea15d0b10420701331c35355e18f03db49087501e18ce9` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/compose/ZashiTooltip.kt | 3055 | `306559c94378e1c473f720b9845cfe208ceb4cd619e6d2bedadf9a80ee822623` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/compose/ZashiTooltipBox.kt | 1481 | `9629252d87e81c958b54b3aa7efe9b48e8f9b6a01bdfdf0718253dc6dbcd6920` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/datasource/AccountDataSource.kt | 31366 | `e84a0f5ac050ef3da29667cfd13797f5b49fdbd93667aae1aead58a6e70fe7d2` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/datasource/AddressBookDataSource.kt | 6458 | `dbcc3b31af4f801db1894a08882d5288383d99e08434359195da546a4ad15179` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/datasource/ExchangeRateDataSource.kt | 3782 | `c04d4b83c4978506ade21d86c37a8181f9736ebc551a49dba2aa77088ba43e0d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/datasource/FiatCurrencyDataSource.kt | 2000 | `c1f8e75938becaa3aa069ff6066218ce2c9fd0e8b850d7b9a79f8c4e930ce152` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/datasource/GiftCardDataSource.kt | 18480 | `34c5268511177761497111e3d81199571b17280772aa50e9e8bd98da73a89f88` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/datasource/MessageAvailabilityDataSource.kt | 2512 | `37fa8a33d48fc4dc7cc9b5d2c92f957d5dd010cfde255202c1ac10433bfab4cd` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/datasource/MetadataDataSource.kt | 36359 | `70029548f21c627299bdc45a00c209a55edf3d2a9d641a07053a545e8d92bd95` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/datasource/MultiEndpointTransactionSubmitter.kt | 15375 | `2c43efd032052de670d1d2b74b360d841647f0197ec08567efbd1e8163c6362d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/datasource/NearSwapDataSource.kt | 12187 | `df18f4be4ddc93b4c7ddf9b84a19c8de7c55feb5fb248da53dfd58dcc6496e34` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/datasource/ProposalDataSource.kt | 21774 | `c8aa0920fb6583647d0e781e49d20c4538b4f8eeb33c2b01151a706ffd88dc43` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/datasource/RestoreTimestampDataSource.kt | 1024 | `a93976d47072d5b1c02d0e54199a54e796ec580cb838864cec4894a2678e32b3` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/datasource/ServerSelectionPolicy.kt | 1544 | `26838e5244951afbf98005cd60116444030b7fea6383e8c01456eef3ff788ba4` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/datasource/SwapDataSource.kt | 2010 | `059dc8aee8b55d53e440f58b932e60fd79dc325666f87335273738ce179d2311` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/datasource/WalletSnapshotDataSource.kt | 3245 | `6ec08588dcb6daf81f90989622152e179f9821133173eb1075663c1d3a351d43` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/datasource/ZashiSpendingKeyDataSource.kt | 1249 | `2732d37afaf69ef4fdcfda2d038b13677271e4d86dadbcf22a031e402c82f64d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/extension/ComponentActivityExt.kt | 2604 | `3dc93bc8cd22ec4aec0c3e6f578422dcd46dd4df59c9442d57076cecb40c2213` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/extension/CoroutineExt.kt | 447 | `912abc5fb7d86a63fc80e600063fa5dabc830999577efe3058dc2e3f110f6890` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/extension/ListExt.kt | 162 | `e1f736220b6dcf374f061b9b6b9c2b9ad13379fad1139a0b1df73d0ca78774b1` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/extension/ZecSendExt.kt | 222 | `74a2ba28cd9f575f7b0a220137d912944c13cb3dc81027c0d0ed7ca119322f38` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/ledger/LedgerContracts.kt | 5329 | `1eda48f8000a71aecd97bcccf1607f453a88329ab013fec14d95392ea140346d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/mapper/ActivityMapper.kt | 18113 | `ae83625e9ccd496539c19508a9b5de6a5547636f18f59a73a5923eef40c60094` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/mapper/SwapSupportMapper.kt | 5222 | `ceec361167d4521263932260f228f1e66c91857c4618c3c819e588207c8c3fbb` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/migration/MigrationContracts.kt | 3822 | `9d5cf206b3c00293c8f60d3eefc86b6db2124b7af3d9c6b0edc10e10677c6699` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/AccountExt.kt | 371 | `94b8676c0fd562c0236b3daf5aedaa524f00827024860da326b9fd5808fd0b00` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/AccountNameLimit.kt | 1370 | `59b50f5e2ac6c90d1305c38cf918dd7eae3531b5d124dedbb3f7adf4d475c5a1` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/AccountOperationUnsupportedException.kt | 3655 | `1190375f8bcc0feffcd628db9782be1532d1c522805f3e478d39ad76a5a6a008` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/AccountUuidExt.kt | 1371 | `ff387eef05adcb07c98ec48655de2cc80815d76e4aab4ad301179d6710664b20` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/AddressBook.kt | 311 | `254feef312c38c25483d27065b6b740203ad1a6082b4b47bad48b9faff222ccf` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/AddressBookContact.kt | 209 | `15aab7c53c980f132dbeb5021b150a9fffb7df719a1db26b5e41062a38656af3` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/Changelog.kt | 588 | `91a1e96a259679da668bf1abd839a34f0f5963260c3f252e8ce6c7720b79402d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/EphemeralAddress.kt | 154 | `2adf4e83e0308076dd2f61b2095b3c82604fc0a9ea9437931f40fd3d2f28e276` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/FastestServersState.kt | 386 | `35f4ee7a9176d1952bed4bc17ec2a3a48db6eb4f4ff639b414c8f7efc63bec3b` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/GetCMCFiatMapResponse.kt | 590 | `588ce06a37e63e2890121b4c9162a57e4b65b996f029978377197081162cb28f` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/GetCMCQuoteResponse.kt | 833 | `820931cbd805acc63e371a11ae1d3fcaa495864b87e16713eca8dd8c131ff7bf` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/GiftCard.kt | 7766 | `285ef60ec6409a67b176f5cc961876c2794b6c9dace7d9a656d01187ffa165e4` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/KeystoneFirmwareVersion.kt | 7827 | `3d5b305871e16f53da421dfb9349431e0f3147cc1884d5e8de4eb70d0e057cdb` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/Lce.kt | 540 | `0259af309a7ee7c3f286467536b378296125d4d69b12df56d7e54f891376cf9f` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/LceState.kt | 964 | `786e991269a2c197f2b12dae8131000d3aa943a07d33830f7aa39f52a6d0cae8` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/LedgerAccountBindingData.kt | 722 | `eeeabbf5e5fc1c6d3d1b01408b98b077f4aacc95023cd6a3a7daa006b4921706` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/LedgerPairingMissingException.kt | 504 | `28a46713b2727a888f30dfb436ad090638106f16d2004349813a3dbb6ce9b021` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/MutableLce.kt | 2559 | `bdd01f2052ec48364e5920185782d78eb666e33f775e1f4a07cbff7f89150440` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/OnboardingState.kt | 438 | `cc7059d6c7b0da403ce1d5379b09dfbdb399a8c711aa8373ec4c2b3eb7d87b01` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/SimpleSwapAsset.kt | 1927 | `ce6ea8392237b2a2aa70619316c989ab2a9b6029b82df018d42f8e9470e58d6b` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/SubmitResult.kt | 910 | `879705447301f098349f510169481aedf6bb339b020c8f4c37c44abcbd67cd51` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/SwapAddress.kt | 457 | `f2141174d1dbf9a196978add914a0d12be6424b598d33238d6620976ce81e343` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/SwapAsset.kt | 987 | `bd23dda4ef7d9a480f2064853c1bed2a9fe66e6211bce98e1ffdd52d8362adde` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/SwapBlockchain.kt | 292 | `3efcc312bacd5939e270caf3c4cb304445d6c5d7defee9d07cbe9ad83b493be1` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/SwapDirection.kt | 454 | `3f1b99a3c83549342b0476749660d7513e58964d1cadcdb8d549b5e9b3ce5862` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/SwapMode.kt | 122 | `ea79ef77cd776bf93bef5c4ce46149144cad508734608697e4d31b1638fde786` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/SwapQuote.kt | 1094 | `bcfce1e29b183bd783db0d935d10c43a264a892da5920c818971de589d7f322e` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/SwapQuoteMismatchException.kt | 9395 | `0dd5c0b3dcc747a1015bb2358ea1955a7b73c82f2a136b3e9898f41708cdc6c1` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/SwapQuoteStatus.kt | 720 | `77eaf80f787cb7d2139b8d79c63dde3f484ccdcabcbabff45d01bec9af813ea1` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/SwapStatus.kt | 412 | `d86498abd2717e1c11e0048af91308ce546ae81e6e2bdbb3e77ef7eb8cb637ff` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/SynchronizerError.kt | 1229 | `452878b503216fe8a3d6a31b5aeb9e5487b4faf130dbd5de89b7ebd15470758f` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/TopAppBarSubTitleState.kt | 246 | `a2755e1e5c825d8b32146fb1e21088ab7ec94c7a1bc2002afc0410ed4c851e70` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/VKType.kt | 284 | `91f95b0ee599c78e510cd52f802ad826b4d9615de3ba5ac958ec867e4fbcff12` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/ValidContactName.kt | 112 | `bef9965e89bb6d6852fd06a515880f42b098cbfeca11dcfbc8883dfd842ce165` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/VersionInfo.kt | 3304 | `94d293d1c216bea205ee31c7c3b2afd19cc39e5b05e8764db6edb651a8dcd44a` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/VmHelpers.kt | 1601 | `f1df06d5ba82f63a8da73b217200565eeaedbb86d5a167c39c132251beae8e20` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/WalletAccount.kt | 17796 | `0be98fd0333fe2e5c2ab96b4c69e89c31e8d80a94b7de3a2c8841d9db6b4526f` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/WalletRestoringState.kt | 673 | `bce4e6ae515072d04673c716f2d25535e0b8587ca3890d7591641568676288c1` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/WalletSnapshot.kt | 538 | `d9de491b0f8c916dad232017c50455f8423ef709906e63d84c49be2fef880810` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/metadata/MetadataSimpleSwapAssetV3Serializer.kt | 981 | `cb3db6d83423ea37be8ec8a8a3e1c749d2ec6a8e570a1c5e07f1bffe1f528b05` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/metadata/MetadataV3.kt | 4549 | `b1430285cfe15dc7e4c59786b02f86b8a6a281f3214724380eae36fc9c329f33` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/metadata/v2/MetadataV2.kt | 3007 | `e83d93eae037a2c6100ee3df4b3b9008e961e687dfd078afca66b9346158e2c7` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/metadata/v2/SwapProviderV2Serializer.kt | 1064 | `fe1c68dc41254dca60ac6f98990bb335a28e492571406e7b5ae0483cd0edd341` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/migration/MigrationDustThreshold.kt | 1394 | `67af00e6055a190dd28f1beefb84ab710591b245c876257ce6b2cd6aa310ae90` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/near/ErrorDto.kt | 513 | `50f4cd25ced5b0d2137a1c185e841671c4cd6e220f628392c97c91e4d7c57fe8` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/near/NearSwapAsset.kt | 629 | `f6bb2a9e75bfdc98c2c237dd59439cad8ee3ae4e4c360c72841c1399c263a277` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/near/NearSwapQuote.kt | 13414 | `2dbe4198bdf48d0f9e187354efc351899523cf9e62c2419f88d90565ead33519` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/near/NearSwapQuoteStatus.kt | 4983 | `0dc1043b4e6bb4d20992d541ffbdc0e06af39d6db1d81789e9139eba757acb7c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/near/NearTokenDto.kt | 937 | `84ce6967a769bf290251e86576244ff6d3cc42e1003426ffa914d97231b4b734` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/near/QuoteRequest.kt | 2466 | `98daaab61afea8258fc0981b9e106f9be35a0411857f143f4df130b7b2ebc15d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/near/QuoteResponseDto.kt | 1823 | `3349327d46be9a90271612a955d0478f3bdef85720cec2ba2a18fa6dd922bdc6` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/near/SubmitDepositTransactionRequest.kt | 310 | `44c3e424b2cfe9fbdd88aad65a79959c9cd82b5a49f450f6de75c55500462744` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/model/near/SwapStatusResponseDto.kt | 3425 | `794687e7ddd8290b3a67ef8d81cb5f91cd2bf1eecaa49213e53dbb46deaa6843` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/AddressBookKeyStorageProvider.kt | 2298 | `9a6e54ebe55511a1d0ffb6ff2c335ab40adc6a97c31fea3a5df405e80e2d2978` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/AddressBookProvider.kt | 1834 | `f53cfcfe8f156db85998c44a4f0a4e5c6c4e299adf72bd67c83fc8ae188b7e57` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/AddressBookStorageProvider.kt | 1519 | `627a6d431392a386a5791da0155edeea46033a8aed983679b3df70450652cf4e` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/AppearanceModeStorageProvider.kt | 1734 | `595cd41cf7cd145a61b78df62b06403fa956fd436b8a2d2b83b4f08c3d145cce` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/ApplicationStateProvider.kt | 3329 | `53ea9d11d0efbfee89a0b5dc1b87ca383e605307ae49fd63d0bc424d48381fc7` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/BlockchainProvider.kt | 2801 | `6413e871622b35364e56888a8a67f1113d499dd3282237b3400927bec68b3d7b` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/BooleanStorageProvider.kt | 986 | `43cfebc7900e73e2aced3ef598484743298a7b621b71e2b3f670149cfe144a9b` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/CMCApiProvider.kt | 2493 | `d3bacd8742b1d429dbb91475ef30929e9d170aa077b5657684b1e9dd094e8386` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/CrashReportingStorageProvider.kt | 123 | `3dfa9f83f424f5f52d78fd0d4ea5bf73cde08b7528cc04157f64b55a5999a042` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/DebugForceBackgroundExecutionUnavailable.kt | 1546 | `7c1f74d5c7c654bbda4a8b60822d8693b1b07d6105728b23e15d3962ce8608c3` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/EphemeralKeySetProvider.kt | 2505 | `ab7c3bcdf182454f24d0531f580630ccff75f30c8f65c4f4644ce5d9b75e9d03` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/GetMonotonicTimeProvider.kt | 534 | `48f54b3bb897fece1679982b6c85c3b3d24dbb125bb2382fa6f3f3b647b259f9` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/GetVersionInfoProvider.kt | 273 | `afde408d7893c5050047452d2e3851dde00063d7fc4be572f146e19c38efd646` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/GetZcashCurrencyProvider.kt | 345 | `601fe0b7caa03b0c67f979052973f60d2fbf94f4f8f9a101b274ba3576a2fea1` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/HasSeenHowToVoteStorageProvider.kt | 792 | `b6312b640fe61f0992321f35fd7d5805f56a422ce56a5a6060704effa2bc165a` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/HttpClientProvider.kt | 6306 | `dbd3115006db131b0b22442be93a4c862c39f34085e4c4900a9834b46915cb85` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/IntStorageProvider.kt | 449 | `3c15f44d4889fcf928c6f5f7917ed2d6171214a37d8773d04e6c68f89f71d890` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/IsBackgroundExecutionAvailableProvider.kt | 5002 | `6ac309a4d4642a0339959b982531b603fdbe257a921fdbc5e5f824878fdee08b` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/IsExchangeRateEnabledStorageProvider.kt | 1857 | `23c622f550390b0cc912e89467b0f6b6cc9f4063aafc6ff4e1e2f52f3a176386` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/IsIronwoodAnnouncementShownStorageProvider.kt | 545 | `6efaf4c2df29640ef17731c1b8315919b30e2f78ca3083cb264a57699775d48b` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/IsKeepScreenOnDuringRestoreProvider.kt | 523 | `efd1957b751225a9640a54dfccb453761f67709e3f3a2cd2ef582da0c1ee609f` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/IsOledEnabledStorageProvider.kt | 725 | `972019cb7e74fc5f35335a2d946eb76433cdcc6130927942022c563538b73daa` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/IsServerSelectionAutomaticProvider.kt | 500 | `e7ab01f3825e192a310e32a7dcc6e4c15fab63749727aecf19a4c0a05b01c37e` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/IsSwapRefundWarningDismissedStorageProvider.kt | 2005 | `d79ae75bfd26559ceffaf2032dcb03eff0e8c01d3a49673a2d54cda9233da1ea` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/IsTorEnabledStorageProvider.kt | 486 | `e70918e67827f52814f10dfefbf68d6c02c60a4862ee35db091edd6819e12b78` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/KeepScreenOnSyncSessionProvider.kt | 909 | `550c39a02b3d26640d5faaa2a9cdcadf8882e8db0e8d506b7f09e311ca15b073` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/KeystoneSDKProvider.kt | 2059 | `4ab9583b2c0f766fb2a18683aa119854f7b9ab985bfddb5127dd689a7241dbd9` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/LastNetworkActivityStorageProvider.kt | 1364 | `71fa282d4ca0e5a96f70ce6a4a672256bc3a59150d1500d198b8df6346b6f065` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/LedgerAccountBindingProvider.kt | 4336 | `71c3c75c6fba5989f0d8f084ebe63bb32c9e5a469d4a540a8a87e477472eb158` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/LightWalletEndpointProvider.kt | 1609 | `012b3229b2e7ed6c75f33285e2c78ccf040eeb1837cc9d6f8c6b0a9452488718` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/MetadataKeyStorageProvider.kt | 3810 | `723c1c943449f9bbfdd75be037806626b130299bfc3fa8885dc8631eee0cbe5e` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/MetadataProvider.kt | 3204 | `ab9cde6f24dbe29e05898db653430b743b765010b0355ed1a88bef63ba268078` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/MetadataStorageProvider.kt | 5578 | `e0ed2a8438cb2e6ec61bad8736312d4125324383c0e7ea6d6bb33438258f5f55` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/NearApiProvider.kt | 4679 | `67a73e8a3b1a7e23715f9c80cef47ed5841ddd9eca04bd0a3e9c5e207becd301` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/PersistableWalletProvider.kt | 2544 | `c203e679d4de652502a96f189beb46409c4ec6f9878712d53de316361e529833` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/PreferredFiatProvider.kt | 1591 | `44138b68f52fb3ba1980864afff826ffe673c08be94a46ac27ee3041094c4653` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/RestoreTimestampStorageProvider.kt | 467 | `adb24013d4552c0c00d079bd133e0595326f0959045ff1f368d5664210f86846` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/SdkEncryptedPreferenceRecoveryProvider.kt | 1140 | `447b1e1b0a57eb0aa95f7f750c92d4b9f96568af318739e77acbe51c85a9f04f` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/SelectedAccountUUIDProvider.kt | 2225 | `72ded3f3b13bc60410e5701ab01543912a4b245741a720d36233793f308a4522` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/SetStorageProvider.kt | 495 | `a3088574a9af26f547861c1bff8af653d189a7a044ef76310c48addb6d157a74` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/ShieldFundsInfoProvider.kt | 461 | `977512d99299fffea06d0f58bdc07faa53b7d0c29b9f757e60834e3354fb61ad` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/SimpleSwapAssetProvider.kt | 2907 | `9e603801fab019c87084b559ff82422637878f8b857159dfdb7988b4dbc4d67c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/StorageProvider.kt | 1983 | `853d03c7fc2425d8ba51db9760c22cd92388696a05c046cdfc78b305f5eb20e2` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/SwapAssetCacheProvider.kt | 3014 | `a22e72f1c7d92d51446bb5a4b1b74290a8e1399c8202b98c22cf6b4acd7ba026` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/SynchronizerProvider.kt | 8763 | `3196bdf2660ab714b9d03e6526733c4f0d2d65621974135b9c91a1f7e65a2b8a` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/TimestampStorageProvider.kt | 496 | `81d8c8a351eff64415415530dff8a5464712214ac0988e4399b39a8aba14930b` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/TokenIconProvider.kt | 798 | `e7a356f73c1e5fbd9fcbd689a6daa802accf2444569ddc90b35db1e86ed01ef7` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/TokenNameProvider.kt | 925 | `64d435c1b0782a4a8093df808c4abe8eaea830f1320f920f2381e9e9de997ee0` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/WalletBackupConsentStorageProvider.kt | 482 | `f55272f1a1abf3f600ebc83c85dfdf36c4700001aece7ff17e10ff9994d663b0` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/WalletBackupFlagStorageProvider.kt | 470 | `233617376cf3deee0ecfc64519e0cb8288a437524ec4d5ae8a659cdb81d1e240` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/WalletBackupRemindMeCountStorageProvider.kt | 500 | `31a05e5ce6c9da4f239f4fa701c531538d0c0b49374dbd2d11aa6acef7474cee` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/WalletBackupRemindMeTimestampStorageProvider.kt | 528 | `352c4a5dc5ca7e9163ca2459b717e9bd77478b318e4a6ca4512ddfeb07b0c27a` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/provider/WalletRestoringStateProvider.kt | 1777 | `4abc55cf35e4949fd6526d6c0f1a3bce331a4decd16411cef92498304d2f1f1f` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/repository/AddressBookRepository.kt | 7981 | `115de3efedda9b8049637c42a94e1fe0197345765ca5365af42e96be2b3ff76d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/repository/ApplicationStateRepository.kt | 1791 | `459ff7a0725d81cbd34b0cef20b08ae2735d197790fe74780c4a86c316a4739a` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/repository/AutomaticServerRepository.kt | 12533 | `d354a78caa0dfe5959f3dc4e49def7c643268eb94bd0dc1561bbe65a0cc612d2` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/repository/BiometricRepository.kt | 3999 | `89e37dd6243531f37839deb4f4ed2966ba033dc90651c2ce219d7103ce1c5ef8` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/repository/ConfigurationRepository.kt | 2406 | `59415ff4cb1e27919acb9b4f953ea57a1c05f933a53216c0a4ffd0adac073893` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/repository/EphemeralAddressRepository.kt | 2823 | `7e02ad2d08d80f3174ebb05d9aacc3ace25e8ca16956987144e4b45a4441d54e` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/repository/ExchangeRateRepository.kt | 11884 | `1816a748f6c4f4c14da67426edd41a4c21ab6af9356d8af9d0ee7fff88886658` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/repository/FiatCurrencyRepository.kt | 2612 | `9c3b4797d387837c4216610df5685f9ef5f7a3b3d95759eeba6f2bfe19d5ad33` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/repository/FlexaRepository.kt | 5652 | `d65ae80b1f715945b31fbc0c1c0462d467c20a69ac918f0a044373f50e7ef9d9` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/repository/GiftCardLinkStore.kt | 2523 | `273434d228dc4da75953f3aec004009e6de7176c48d0ae5fb8b65d7530c291a9` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/repository/GiftCardRepository.kt | 29321 | `1830e383fcf14716a2d97537c0a4cf2d0978f677cc48164d5d4c51c48e888dac` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/repository/GiftCardSecretDetector.kt | 5351 | `685c96be28b90533deb6843bab45338814c062351d8ac687bd6c629b639f23d2` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/repository/HomeMessageCacheRepository.kt | 4018 | `197f6a837b67de4753c4752a5ac37fcf6dc6011f848a79df6d63bd3cce3b23d0` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/repository/KeystoneProposalRepository.kt | 14801 | `cb267d716ed6b60fca73d1709375f25e43b83ad1fb37f0dd72b1ff368d122216` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/repository/MetadataRepository.kt | 18074 | `2b279f8dedb5813c2092547e5f51368cc41acb4851fea2e0072220705b2f8bb5` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/repository/MockOrchardBalanceRepository.kt | 2139 | `52ad21bab29585d4afe42cd4d9df392453d06a4b28eef2be0be76cc22b168c48` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/repository/SwapRepository.kt | 25184 | `29eeb42408a3f1d3ee5175ff12d74efc4581e883054583ab6f76b8c75bf660c9` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/repository/TransactionFilterRepository.kt | 1150 | `1663b73afbe4bcfe8a89f052f99e354bdf0cc802d516a5d312e6d57cd507e05d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/repository/TransactionRepository.kt | 27513 | `689d4a661b80bc396cb5561662222fce6958a3e571faed3c408533ac93031a79` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/repository/WalletRepository.kt | 18250 | `a43173348bce88ac7587479a94da0cc5bfc8930720e81046e362bc9e081110c7` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/repository/WalletSnapshotRepository.kt | 2124 | `d8ff5dcee4ce2d653bfdf430e943e79de15444ae36fa14073e65ac9d64c67535` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/repository/ZashiProposalRepository.kt | 7555 | `b341026caa1a30b220b7213627dd62415ade71f70baa01306ce8296bf3f1ffa1` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/serialization/BaseSerializer.kt | 1163 | `cb2d156de6ed198511ccb156cc39a12b68f6c7af025edd48b8c447f1eb0d2f80` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/serialization/BigDecimalSerializer.kt | 817 | `8e3f258578e4fcfa7a35e4bba1fe70882f89dc8c8adad3ad86bf0879c0f29eb9` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/serialization/ColorSerializer.kt | 1329 | `bcda9bfd635fd76beb825ffbb0bb03aa94ec4be1760535437d57eb6e023d2f35` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/serialization/Constants.kt | 896 | `716b40318d3c499e84f57f3e8dd7c48103d352df3c48fafcfb95df86bee5111b` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/serialization/InstantSerializer.kt | 802 | `e7325e7ebc104f9f79e33ce600b436316eb9e1484eee1d808d036493915bef13` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/serialization/Key.kt | 229 | `b0f2d10069c492b07750b175365dedf72b4860b4f93481f3e6be3cd085a22e6f` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/serialization/NearRecipientTypeSerializer.kt | 1031 | `9633f2ad1cd3ab141167d1f84ccb19f957e2652e8f490e9948964f81ed7ae210` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/serialization/NearRefundTypeSerializer.kt | 1010 | `ef11fa7df7b0491a48875c05653e6984c63e463f62390cc3e7ab6600fd684510` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/serialization/NearSwapStatusSerializer.kt | 1010 | `ea1801b6a8c9a6a4ea5210ba7cb73ba54859e64fb17b1529f9337cc117823ffb` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/serialization/NearSwapTypeSerializer.kt | 996 | `b9dc02290dc51085946a4afa9d3f395e4d1362f34560b39b236f25f051b8546c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/serialization/NullableBigDecimalSerializer.kt | 1086 | `e5cd0aacb2b690390d0de5d6bb196e3060b128492fbe85024f23226f45aaee1f` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/serialization/SwapStatusSerializer.kt | 1050 | `c089e5de49aaa0e5d5406fd0bb9115ae720f3fa9ae2f5107b0e6c3181da40ecd` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/serialization/UnknownEncryptionVersionException.kt | 144 | `68beb0ff2b790297ea6110f52f75f014c881840189132ddb63fc3b26dcd291a2` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/serialization/ZatoshiSerializer.kt | 777 | `ca2dd53c7e8ecb7cae4360e542edbb6cd3dcf07567648ce5b733cc75c25363c3` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/serialization/addressbook/AddressBookEncryptor.kt | 2751 | `8b9314d5ecc4ebc9de90b0c3937412f7eefecd9ce2c72d3f575046328529a934` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/serialization/addressbook/AddressBookKey.kt | 3184 | `3e1025f8ff19e20a8125deaade33321696eb7a30ce51ac879d02f44f2e391d7a` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/serialization/addressbook/AddressBookSerializer.kt | 3297 | `242caa237d2a6b0eb02f214cf8af10f756fcec3a72cfe31a5c4c5820c60ac233` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/serialization/metadata/MetadaEncryptor.kt | 3692 | `3a31b41a59f3758be744a0962522f4d61d6888115407b7e0a383e1ef18d8bec9` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/serialization/metadata/MetadataKey.kt | 3663 | `e161088af7ba283691e5063049579c417c58e03709eec10f3accf257ad6e9267` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/serialization/metadata/MetadataSerializer.kt | 4569 | `35e93035e1fea2a0842ac9945589f19bdaf8fa34a62b695954fd1ded708c4be0` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/ApplyTransactionFiltersUseCase.kt | 564 | `998f2cc0f030ec0f74bcc7fc2971062f49f959d1be4fecd0ad48109cf07b9016` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/ApplyTransactionFulltextFiltersUseCase.kt | 361 | `901454ef394ad23b4b4a5983a32eb61c08b5ecf084bfad5837e2410b2eb1861d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/CancelProposalFlowUseCase.kt | 4140 | `4c81276b9a0caab746bc85c64321ef8595472592f14bc762f58501ded74ea9b6` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/CancelSwapQuoteUseCase.kt | 946 | `784639dfb2820e658306e6e63873f319c77c7f0eedd969f57f674db8f0971d33` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/CancelSwapUseCase.kt | 398 | `1d76a5a25c2672b251a3f7b15867114b1efe87d0894b4050a047b93029774e6d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/ClearClipboardUseCase.kt | 1075 | `ef0c04928872b2d862cf9bd6ac7175b85244655f50e483f1adc0dc2074fe0263` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/ConfirmResyncUseCase.kt | 1311 | `b06d4b60f4ef2703430010bb8befd7e495eda1d05dafb5df20ca7d7c7a9c5736` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/CopyToClipboardUseCase.kt | 2142 | `7d063d61a94c98a2b08a1cf75a3a169defe22002b9ba8635cf852341486183e4` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/CreateFlexaTransactionUseCase.kt | 5021 | `996ee9b984316075a2c131bc6e0459eb44e4aff6860229788562b272ae4da6e5` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/CreateHWWalletAccountUseCase.kt | 3662 | `0098f15f3d240c5b84420dd282bfddd045ed53feb390cc37e08aea45bb3f2aec` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/CreateIncreaseEphemeralGapLimitProposalUseCase.kt | 2522 | `1f93a3b55d87966772fe0ebdfc274f93ff9ca380955228361246c440f0d70690` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/CreateKeystoneAccountUseCase.kt | 1990 | `ab3ac81ec33f07a5f2ca56502b66cc11a9a3d00561c963931f63b007077904e0` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/CreateKeystoneProposalPCZTEncoderUseCase.kt | 394 | `b89ab58bdd61bb52c53f71a057d663a92224e6b602b30c22aca225a5cad70194` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/CreateOrUpdateTransactionNoteUseCase.kt | 768 | `d6b978e5f8e52deee2dcdc023bb92c090b0a859bec515fd6d48f9dc8d1216807` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/CreateProposalUseCase.kt | 3323 | `a905e9861b579e6daef623c244faa411e2d2fa219d0812d4310c234921794e0d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/DeleteABContactUseCase.kt | 533 | `8d19fc3de15101ca21fbff7d6feaa035c50742bec847d3abb5ede32a9c1cbcf4` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/DeleteSharedQRImagesUseCase.kt | 982 | `a41e9896ff611d8d52f2dca18cb9caaca48efe19189697e93cbcb41130732e2e` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/DeleteTransactionNoteUseCase.kt | 735 | `5ba6699f08da22df5a8e2f181787b1739683cbf0b7fbc6886c81e5c7373ac4ec` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/DeriveKeystoneAccountUnifiedAddressUseCase.kt | 680 | `a091460b34360dd1caf2b5145fea3fd84a7e627af5b23ec2309888a3e6ca6476` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/DisconnectUseCase.kt | 2561 | `acedf722f6ad761cbc7a107a0b6e732a4424cde17d5a2a62b17570b7bbea2717` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/EnsureSwapAssetsLoadedUseCase.kt | 636 | `322911952c803986d5ae2918e639150028395bf8900530b30eedb71996bb8dfc` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/ErrorMapperUseCase.kt | 3441 | `1dbf82a85c019fe221e4b74add9e98c20ed54408288db486323050dd4f440e4c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/ExportTaxUseCase.kt | 8431 | `bc4d6134d46808ba19c449373113f71940fde81406a7b7655a9225cfa3b9d73b` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/FilterSwapAssetsUseCase.kt | 4340 | `5599733a3b1c2828662d1e76ae478218914bac302a3c43d3b432b84d901bbd7c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/FilterSwapBlockchainsUseCase.kt | 2017 | `fecbf69ba46fa2b1ecdc2d6d4eb81f18a124fa47b53981125178be8571188f46` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/FixEnhancementUseCase.kt | 959 | `bcbde045e9f16fdf6ab11e27c0fa4387845c040aa413d5709ca3e08624acaad6` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/FixEphemeralAddressUseCase.kt | 3165 | `95036896dacb2495fb7708a9e89181f6a54496e7d29434636164b6af42a32021` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/FlipTransactionBookmarkUseCase.kt | 547 | `32f8e14f6737994f95f4772b705e9114c542410ccd3cae19460fa0053195279a` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/GetABContactByIdUseCase.kt | 717 | `5e57a33331743753cd9e7e50f254b583cc80e66d4b534066bc880793cbc60d51` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/GetABContactsUseCase.kt | 485 | `c7a3d192167bfdc37676ae5239316c4ae6ca6609529685bec251f6c9df9dfbe5` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/GetABSwapContactsUseCase.kt | 815 | `9db8c6b9d68a992807838065345901a37a771072e788f968d3d9461862fccb0e` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/GetActivitiesUseCase.kt | 3610 | `d64219a44029476f17121f7a18a7f24eb66f6fa5848ec5e3f3bcb60f87e11de7` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/GetAutomaticEndpointUseCase.kt | 1325 | `9ceb0f347478b2060413ab8eb1330aedd57abd4506b55605f7bf9616fabfbc2a` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/GetBalancePoolsUseCase.kt | 4425 | `f72eaaaf96506e1167d317a2d9c80e69fdba38330d09cb7ac1b8f7d824dac834` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/GetConfigurationUseCase.kt | 288 | `f6335f6b0dcc285c67b66db0c5ddd45c8f629fd5ad83ff53fd9228d4d085b7c1` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/GetCuratedSwapAssetsUseCase.kt | 1417 | `ed3f28dfcc0b6facb8d1b12bddc8f39963d910a44b83e84a174d21475ab2791b` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/GetExchangeRateUseCase.kt | 332 | `caa078c593e146103bb13afaad809ff181f7113683cee38fa55d6abd7a4bb488` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/GetFilteredActivitiesUseCase.kt | 14059 | `8c7ae0613248c066407af15f98e2aae0a02c3b09c506dd854e6d97742865e565` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/GetFlexaStatusUseCase.kt | 1376 | `05b1fbc2c0d6ee26b23780ac83598c1c0f4e67de67bf403bb604a35f5ca70511` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/GetGiftCardDestinationAddressUseCase.kt | 785 | `7ce3eae8244b2c76a81180297df2ad9c0d12f67df81e3ad1851db0bff7bc5cc3` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/GetHomeMessageUseCase.kt | 15637 | `78ebdf0fe0ba427e069d4e4e744d404d8270d41859dab894a006c598eab63513` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/GetIronwoodBalanceUseCase.kt | 1698 | `53b1bdc46892e1ad1185fcd13995870e3753258b0445d5650b4339254a8f9f48` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/GetOrchardBalanceUseCase.kt | 2596 | `676bfa0beea5b1355cf9c12d26ec70efbb9d049c8de315b4a1dfeb1028dd1038` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/GetPersistableWalletUseCase.kt | 415 | `fedf504c0ad2739d1cbfa71b3595b46fb45bff7b3d54c079d3bb05c3bc7c7641` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/GetPreselectedSwapAssetUseCase.kt | 2449 | `1b0a9a4afe0baeaf57a6b2e971210e6d7034a981069affcc1ec9e49dc8a3a08c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/GetProposalUseCase.kt | 1472 | `c73cd5073fa52b3cb9c84d88b6cd68f7cafbe2b520390dee75a684664f0747ad` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/GetReloadableSwapQuoteUseCase.kt | 1853 | `a0dbe833fef4cb3811ca5df84b7f464eb0492b8a7d0aec50ed1e5e4c75c61c2d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/GetResyncDataFromHeightUseCase.kt | 1136 | `a65edc5cf9ce7bda2e6851617568f1592db42afcec6804cc7d45b844600b185d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/GetSelectedEndpointUseCase.kt | 558 | `2a51ca562420e1866014a7e47a3b5a1576b8db416ffc8590d9797071684f06a2` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/GetSelectedWalletAccountUseCase.kt | 346 | `199d9b836a52427fccfc8adeaeb7f1bba63c58a6379cb9e1a9cef11c2efda83f` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/GetSupportUseCase.kt | 632 | `2dc0ecc0d9cb1ff4134a9ca1d16c7a070f3b18ac50eb5938f36e3331d2705b01` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/GetSwapStatusUseCase.kt | 3123 | `b0ff81c6e8d9a332fb3323395b783e675c1def89f3c81ec2664898552a7c23fd` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/GetTotalSpendableBalanceUseCase.kt | 439 | `829cc7004a1786c68de3eacb97aea06fece0d8924a84ec0f286352bb75e3110d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/GetTransactionDetailByIdUseCase.kt | 5835 | `8197b2be838d39ed74bd2081866a1ea4550281cb000373019aaed3067941dc4f` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/GetTransactionFiltersUseCase.kt | 370 | `0f83151d28c38f1957bb9c2516c91ce299e078ed220df4990fca7d22f2790f90` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/GetTransactionMetadataUseCase.kt | 884 | `524f7da4d12b464d94435bb83858d6b0f694d871cac8ccbcf634359981a71f8f` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/GetTransactionsUseCase.kt | 1480 | `8e0b828bb955f842ef0f7670b6560ce59f236fd1c369553c427e99b6d943dd9c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/GetVKUseCase.kt | 718 | `fd84707b817cdb75ca4dd4c85db5ab02d87dc2bc271ea2614701700cc1648972` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/GetWalletAccountsUseCase.kt | 371 | `b8e05fd09dd5fcd824b86a591fdbbb64d2448d2a327b40a835e0c1eb3aea1e46` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/GetWalletRestoringStateUseCase.kt | 452 | `7d91d5107cd2581b20a02570f37eea56a9166e8d9d56f40af019a24a80a0ed18` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/GetWalletSeedBytesUseCase.kt | 662 | `5434a4e80db66ec3651e6b2b4701b03969bf789d5414f952a734ea328a1393e0` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/GetZashiAccountUseCase.kt | 380 | `ea067b07fbef799d854872a5e7966f37b2d750b68b691dc3cad90b9dfadfbc12` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/HandleExternalLinkUseCase.kt | 1738 | `bba92e54991f8298718478b86140e3b6d22f12a379f0e005ebededd03c6c4663` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/IsABContactHintVisibleUseCase.kt | 1267 | `09be4409843a90c69ec959b85d29b3eff1c0191eac63a862ff4780a21f118008` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/IsAccountNameTakenUseCase.kt | 3045 | `a063ad5bb355b06e9932d72e6231e6edf5cefc41267221953a2884908e3b88a8` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/IsEphemeralAddressLockedUseCase.kt | 2965 | `df4b8b4c4a333b5f42e6c6ae7a4cf82de294e58bc2b821c2c0e7ca345abab0ce` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/IsRestoreSuccessDialogVisibleUseCase.kt | 824 | `b096aef23c717b2eb9e2951efe5b3e04b1d86579b133e0f7e5a78e56bf39a259` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/IsScreenTimeoutDisabledDuringRestoreUseCase.kt | 2859 | `d88d17b164aabee57ce5f2d25642f240e14709a27c83df44a2e3f4889cec7c0f` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/IsServerAutomaticUseCase.kt | 297 | `0e6d0f198726112809bf09b3fe6c9d744e511852026b39acbd0f2dac1651de5d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/IsTorEnabledUseCase.kt | 517 | `85d0ae072cf7029a813f658d702ef26940dbabc86f5be2e4206a7d414faf1035` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/MarkTxMemoAsReadUseCase.kt | 307 | `d142182e395b1e598b8c7f8cb946ce36e3683ab0c02329ed53a3addc2fa4b8ce` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/NavigateToAddressBookUseCase.kt | 1336 | `a200dde48769d0a7872fad99e144b302f1c01e1a3d6d8f5afb9ba8d38a7b390a` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/NavigateToColorPickerUseCase.kt | 3936 | `51d10d5666bb4f11e4fd75605343c38b8e54717e40bf1386142ba9483b5bbfd3` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/NavigateToExportPrivateDataUseCase.kt | 1349 | `9c1b7599fd02d1618dd520ba735c7f83b31a236f2741d89ff72d8a113a6e958d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/NavigateToNearPayUseCase.kt | 1787 | `6932ade43f5eb52e8d8e15d4ac0b60cf16b7ccca6495bfb7677ef5499b924757` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/NavigateToReceiveUseCase.kt | 512 | `d3919259fd7cac29c9f086d170efd6db57941e63a250d7f1087b9850ecd0977c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/NavigateToRedeemGiftCardUseCase.kt | 2255 | `1d6a2cb245801c0753d04b7d150deaaf29504efb16e72cabdfef5c2bb4acf5d0` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/NavigateToRequestShieldedUseCase.kt | 593 | `a753741c0fedde8f81f6dbe48b3759e72516c631ada63a58dfaeea1b782768ec` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/NavigateToRequestZecUseCase.kt | 1219 | `8eafebbb6d337aa05ab9037c7e53df96bd4c93c6543bdcb876496ded96e8d3dd` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/NavigateToResetWalletUseCase.kt | 343 | `e0dd0acdfbf35f79121ba16f7e8a69a5215cda7b4238bd7dc5632214a372452b` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/NavigateToScanGenericAddressUseCase.kt | 2055 | `ce285df299ac730c80f8d115f828ad85bfddd33c681ab20b75354c9c74df6d65` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/NavigateToSelectABSwapRecipientUseCase.kt | 2693 | `9ed4080450f208c877830e5dd07da51451a61b8cb37fec58952a07383d362cf2` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/NavigateToSelectFiatCurrencyUseCase.kt | 2216 | `63dc2c88c17100d7dec0988fd9cbd3321f3437542383d7a8577adf6fa29c008d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/NavigateToSelectRecipientUseCase.kt | 1352 | `571f23e8688e037856f2e992f8add099a8455f227e4e067ac3610cb205524b67` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/NavigateToSelectSwapBlockchainUseCase.kt | 2087 | `be6be130fbe2c3b366e7ea6c3d722be47b0eebbbcfb3aaa55c16e803294d4dc6` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/NavigateToSendUseCase.kt | 1320 | `ea1a839c4433591f083309632b9e745929fb14d67c693caf269249ac5a31c2d1` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/NavigateToSlippageUseCase.kt | 2184 | `b000359c04e6595f56e99399d98a200484c222959c357292453eff17cf170984` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/NavigateToSwapAssetPickerUseCase.kt | 1954 | `0f2b8df2ff47d20cd528215ed57a2311944b221bfc9aa108a052648d77028483` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/NavigateToSwapInfoUseCase.kt | 332 | `bb7495c14ce2cc69ef10dc801641c9b0d93eebac0ea33bd470c420e2b219f46a` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/NavigateToSwapQuoteIfAvailableUseCase.kt | 1108 | `da29b0cf851f5cc8780c7a2307721de0da18696034d47cc2178eca09073aea72` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/NavigateToSwapRefundWarningUseCase.kt | 5424 | `17bd524bdd021a6b420909a1b8742a2e17a4dae54d6c77d3208c3376194a0573` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/NavigateToSwapUseCase.kt | 1464 | `e07aadb6775ef7a571bd80373501ad8b2d7ff6a994b7a0da457b2f3c4a61028d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/NavigateToTaxExportUseCase.kt | 1319 | `34cba792e667289b00fb4e962207346bb95368260e3186b35bde4c16aa5e02d1` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/NavigateToVotingUseCase.kt | 2469 | `03fa947ec43cc3afd795070efa4069e908e176e016ef3e0fc08897b689bfc737` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/NavigateToWalletBackupUseCase.kt | 432 | `044c46dd66651edb2445a5a2d369d24c06a1d0e46c74e1cf65846fd65e963e93` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/ObserveABContactPickedUseCase.kt | 1450 | `ee4405a0e85aa26de07ac3eb41c605899ba0396f53e7f8d29b67c524bf8b70da` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/ObserveAccountIconUseCase.kt | 2667 | `e886567c8cacf35071f6b982f4eefe3c3ef8ea56e5f87614fe151eacecedbb20` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/ObserveClearSendUseCase.kt | 576 | `d82c392ac725d63919d4b8c71fcf274c249178e69da0afb219b16e683f776738` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/ObserveContactByAddressUseCase.kt | 325 | `e814ff7249d1ce1f4fd667ef6ef6d4392fd46bb8a6a48f5d823e1f3cab634040` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/ObserveFastestServersUseCase.kt | 272 | `9ce099dd79691ebeb2e2a40f6392d948f941a8b66baf41e1b8b4e4bbe730c918` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/ObserveKeepScreenOnSyncSessionUseCase.kt | 2206 | `34b8825b09e194ffe944e7582a7679e8fd2a27dd7a5a200c74bfea38eb9a8ed3` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/ObserveProposalUseCase.kt | 2346 | `881c017d0a0da3cc8edd9ce970119e11433c83cee0db6c56cb32bf2662d19430` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/ObserveSeedMismatchUseCase.kt | 1618 | `ab11913486f81abc45bbf765ad5701a6435e3c5ed77d632e469f757ed4968350` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/ObserveSelectedWalletAccountUseCase.kt | 398 | `a813da471e8bf8d5d031a1276125278ee6893d3e3c8ca46f6b3bcebfa7175cf6` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/ObserveTransactionSubmitStateUseCase.kt | 1580 | `5fdf6fcd59d61a3185f246791147f658252c7149fb44631e9cadc72d51007918` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/ObserveZashiAccountUseCase.kt | 270 | `7e97cc1cc686ad6b9000a8a9e6b468c900e7615e6f76754e1d326ffea8be71a9` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/OnAddressScannedUseCase.kt | 2203 | `02b8f6614807b01a44ecd03e01e594c96e35b50e612ed5597c9ac9202528bf44` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/OnUserSavedWalletBackupUseCase.kt | 488 | `56038ee23fe320cfa6ec993857e29f896c3cac390d35fb9980f7b0cbd06c262a` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/OnZip321ScannedUseCase.kt | 8746 | `48b3245de72b1acea5eb5105cef70766db4ea8743db7313487c8c87eef0603f7` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/OptInExchangeRateAndTorUseCase.kt | 481 | `e96dc3f170bae2d1883b01583ba80fb4ce42564c7351027c7626e03d33cc4556` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/OptInExchangeRateUseCase.kt | 1042 | `6c5411490e9dc848b3fded57d0a287eef9be352255ce8b225d82c7e63fe5d712` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/ParseKeystonePCZTUseCase.kt | 4597 | `3b1efb98bdaddc2f92e82bda7a789b22b0708ce42a56656554e8d9a867b29cfa` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/ParseKeystoneSignInRequestUseCase.kt | 1167 | `78b3ff04d17fab6cd955cc09345c4f42693cf6fa75ca8c976c2a7fd556fb00ae` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/ParseKeystoneUrToZashiAccountsUseCase.kt | 1040 | `73c6bbdef92c6031ca6da8cc5ba622de3a037b56143646f0496a9811dd844d3c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/PersistEndpointException.kt | 162 | `b0d5d30cb800d0ac0747a589955790a16ebdb7ce32967e3ff82a1c0521ab8446` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/PersistServerSelectionUseCase.kt | 1825 | `b68ce6c6fa6702f37b384ce8467b8531615048c38a827dfd3690da6af0aeab71` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/PrefillSendUseCase.kt | 2385 | `c9e752538b673626260f78f84eb56cf1d6061ff33eccb72cefef931b21fbd29c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/ProcessSwapTransactionUseCase.kt | 2774 | `145b484ca8ad76a9d5ab2d5a91cd6c2fd1ac3163bffd169132b51c23a518c177` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/ReadClipboardTextUseCase.kt | 627 | `75540e1816514c98f9f25eb6e0f68ffe3618d74976e0f9104d2998fb88676951` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/RecoverFromSeedMismatchUseCase.kt | 3909 | `bd2dc82dfd3dd12f0b7c4371aa0d39117cd6dd647143d3aad5330e4a6062a693` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/RefreshFastestServersUseCase.kt | 294 | `686168564f16e1925a895979980825fb9aba850494b84204780983856ac6d841` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/RejectIfSelectedAccountCannotSpendUseCase.kt | 1316 | `2c40cb1dbf8d6093b92b427d196ec40124e61f33a5c4747754a3a3b2709a5fb1` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/RemindWalletBackupLaterUseCase.kt | 1296 | `6e03623e1212d2bfbcb591c34e25a76956a7e309733195ee8ac6aff4cc3e0c4f` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/RenameViewOnlyAccountUseCase.kt | 1085 | `af25922072e4793f617029569d963c2e61e909a0ead176b7177ace9712401789` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/RequestSwapQuoteUseCase.kt | 10172 | `6fee3d7f83a0182149db224581ab7f7085f0072ecf2231e0459890d385306581` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/RescanBlockchainUseCase.kt | 754 | `a9610f687b265f6221b6996ffa904565c1c2a74ed79bcabbe31f76b43575dbaf` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/RescanQrUseCase.kt | 679 | `823d3fea8a4fb26dfc643df75772b3d8fef64a32fe7121373056834f646f2e5a` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/ResetTransactionFiltersUseCase.kt | 376 | `7a1e8089bad676fe552626148de24bd1ba19d5feb151f6ec175e50392b89fe1b` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/RestoreWalletUseCase.kt | 1005 | `b44d3d695d9f71f861c58b48498614d14b0aa6956adcb9e50529757bc609bade` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/ResyncErrorMapperUseCase.kt | 546 | `138cdd535581416dd1aabf86e2c3bccaa0371c4035d2587732dc879cbf2e2c6b` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/SaveABContactUseCase.kt | 1610 | `656792cdd33a83eb04d404dc8558574856cbc77af7e8db2d9edae41d2b3b9b4d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/SaveORSwapUseCase.kt | 1473 | `78b8f7be78d99b39a7a32dce05b44c9a561b81304319738b7b1b32810a261424` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/SelectWalletAccountUseCase.kt | 891 | `d7bbbce50c345750b393876ee9a20cbe543885bf11e37e0c788001630d821926` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/SendEmailUseCase.kt | 16027 | `e0f838ac305bfd33b8b06c3580a651e76008aa46c5f655cceece4472e5152921` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/SendSupportEmailUseCase.kt | 1526 | `36c5f81a17d541a2a779470d1ff3c699bc74b6838b61b519d167166737ebab4e` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/SendTransactionAgainUseCase.kt | 834 | `bbff9f854e80161a739294e6253b1f03e0bec573aea632a7896082b79ef20ec4` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/SetAppearanceModeUseCase.kt | 896 | `7821a85a123da2fc9702798f8d60b2d3a68b2e9da9c1fc90f2fb261f8f8950f5` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/ShareImageUseCase.kt | 2780 | `9dff6c051af8f3827b133c85be22a9135b5d4643fa332d10e2d8c01b165b7b13` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/SharePCZTUseCase.kt | 1525 | `2fc60dcc53d36d8873e80ba1b4cf3fb0cd5de65a8844b91f211c28381fa5b3fb` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/ShareQRUseCase.kt | 3030 | `b9f7f42ce3deaf779f0cc258f5e05853786c9d00ad8dda69f56329c3c9b62c24` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/ShieldFundsFromMessageUseCase.kt | 673 | `62735a30d1c2920e1371e34a5fe17e9b61e11f8a036b5bfe32d6ff5afc5022bc` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/ShieldFundsUseCase.kt | 5054 | `4efb018947c82da99de51d059cdd9a6dace5bd647da33eee870e615ae7b0f7cc` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/ShowErrorUseCase.kt | 649 | `74a6215b5da4ec431acf91e15d70b659e4a95a858e399908afe61305b4f2d338` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/SubmitIncreaseEphemeralGapLimitUseCase.kt | 3764 | `262f88ea130f1b290055cf36630cb50939e5ebdbca8dc02339dfdbca61cdc05f` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/SubmitKSProposalUseCase.kt | 2008 | `6c6a2dfc9fed2986648e836a1fbdb4f297be4e5dcf475cad7b7ff826ad639c6c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/SubmitProposalUseCase.kt | 6010 | `ea65373d9207cadb5571d029d806f1e71da66328e4a1c6c0ba789de496fe3098` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/SweepOrphanedGiftCardWalletsUseCase.kt | 546 | `bedb8175a7f5f0c61f0ef0c8f55acc0bbd6bc904d14b5d39837680177846f610` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/UpdateABContactUseCase.kt | 1280 | `309b907d3348ff77d9c8f4f0eb8da41492df7184118f3a8c2915abae5347b50c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/UpdateSwapActivityMetadataUseCase.kt | 6172 | `1a261aa36d4d68f6d03334124f0a73b4e9031850a619487432c531eb8dc663af` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/ValidateAddressUseCase.kt | 329 | `16e3508453dd4155c973fdbbc6bc60cb5d9cd8af87ada0498333d120eba8389f` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/ValidateGenericABContactNameUseCase.kt | 1152 | `fc58a4aca6a083da4afb972f551aba2a36efa010b7435b01c3a0866273324aec` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/ValidateSeedUseCase.kt | 700 | `e09581d5b0c4b35fe615efe1c042eab9ee07e5ea95c3dd6571c129c01f3f6ecb` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/ValidateSwapABContactAddressUseCase.kt | 1378 | `5e01b4b59e0bd3ce8a56b4e3658464825e7e73703e18775c35d2a9407d5bb2f4` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/ValidateZashiABContactAddressUseCase.kt | 2010 | `c8f60b1d1c6e5b6ebfc7bde2e6f81c6473420bacee6fce194c7cbd0a0a349632` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/ViewTransactionDetailAfterSuccessfulProposalUseCase.kt | 950 | `8be0e8e2dae0794aa9d1311ccd3d9bca389cc0d3c0f255f7f27bb91e1614ab63` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/ViewTransactionsAfterSuccessfulProposalUseCase.kt | 904 | `6dbafad788dd12da221dbf74d3467656d5ab45d1284e44f4da488a71ce285d51` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/WalletBackupMessageUseCase.kt | 5099 | `890bbb2719694605da9b60bfb0c93ff0528cdec5a6ae9bc996687e64060ed079` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/Zip321BuildUriUseCase.kt | 2070 | `ef639bfae5789b51dd520d826a10831203fbca9d08a89b7baae30b9a233879f4` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/usecase/Zip321ParseUriValidationUseCase.kt | 3562 | `be9ac0a30c6839dd5d3d7b7676b3d46a7266027ab31d88821bcd5608a393432b` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/viewmodel/AuthenticationViewModel.kt | 21723 | `9f0e3f8d49e67dce62f47e1dd9742684e60b7427b237cd4bc0009878813002d4` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/viewmodel/OldHomeViewModel.kt | 1451 | `948bb38ccb4d8b1e2152d2e4858f62c971f6ef9d1b7d7ed6eeb479bfd0ea2da6` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/viewmodel/WalletViewModel.kt | 4457 | `e98e68c37f61f448fb2e7267c4d2099f822b417712b7c044ede49a0935105a10` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/viewonly/ViewOnlyContracts.kt | 5442 | `78ab0a44a96c367272a5866e46e855dde75481800204af8369eb37a258fe07fa` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/voting/VotingContracts.kt | 3471 | `42a486d5a2ced7c99e78203fabac59d75dae57f4cdf8ed9d5e21a872aaa5b58b` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/wallet/ExchangeRateState.kt | 957 | `2998fee789ffccb0936bb72b8ed030a9f88ae1652f097d09db962701a60552ae` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/wallet/RefreshLock.kt | 1536 | `5439edaa3586cca71ccfa88ed8bda0686e26f3e4b203372c0cbd0ef6ea0ec498` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/wallet/StaleLock.kt | 1616 | `76c1570c8c7fe65a8d6bbb5bf775fc6ea1bed53dcfd8de9c4c6a1cfa2f1d7be5` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/common/wallet/TimestampFlowLock.kt | 155 | `cc1c5b73a97aa2dd306dec89df22e252af3919d5a98e391f7a7a46ebc3e03ba2` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/configuration/ConfigurationEntries.kt | 579 | `aef2c71c1cc5ab2eca622a4cc5012d4995e2f34f226f211e245dece05dbe1df3` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/fixture/ChangelogFixture.kt | 2155 | `bdc901abc040227194ef02a6a957d6ea43129093c280892c615391cd1adbda82` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/fixture/ConfigInfoFixture.kt | 297 | `818b6043d50d8804089b1edb14d766f38ba3a4a392da3d00de48c20ccf4ca101` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/fixture/FakeGiftCardDataSource.kt | 4505 | `5e1497087db42142d9ba07d62f4dee10812e734f19853b3c3fc706b31f021df9` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/fixture/ObserveFiatCurrencyResultFixture.kt | 851 | `788863e61bceb7d66ee860d966eecfdb725a858c5664a6e029f7b0612a4ebd3c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/fixture/VersionInfoFixture.kt | 1629 | `b9fcd8b7adc0651771ac9c6cd8e60a2e1a42e1b5e2d4342ab75419cf83dd33ea` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/fixture/WalletFixture.kt | 194 | `9c02095ff8ba5db5416d33d999c47de63a1362a32924e68ce9714b10419542c7` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/fixture/ZashiMainTopAppBarStateFixture.kt | 1459 | `d2447ac1d64efe79eebb36022400db43332e9de86fa2810ec24db28f0fdda93c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/preference/StandardPreferenceKeys.kt | 1117 | `6b1fdd1f4b19aee6801f0eea2db00fb73e8facbe681d5639963be4f2a063c7d2` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/ExternalUrl.kt | 144 | `6e4c1987ead18ffecf9c79b0523ab29cd75633ba277e3b028016486d35db505a` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/ScreenTimeoutVM.kt | 814 | `1a324135d8434d399b01517d6519a84d463a68adddb9199ab21fed1ac042453b` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/about/AndroidAbout.kt | 1560 | `2bc14c79f234809e1990b0bf1e2e7fd37f06a817a194001cb646727deba2cbea` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/about/util/WebBrowserUtil.kt | 1981 | `8292fa12c1619f8a05d9999039338b7e972f8ddb2e9832820d74e70fd3ea18e0` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/about/view/AboutTag.kt | 208 | `a8022a2d5e4b0477171a990adb079d329f07fd51ad381f8f2602be6b3f6467c3` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/about/view/AboutView.kt | 9032 | `47d61d9ac1a077f0cd59b43fd626011f9bd2c1cdd13ba01c8ffeee3f21cb0c48` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/accountlist/AccountListPreviews.kt | 1767 | `f37b9a68bb409fd1035640bb7f19dd8500ddc231f3f93880783235eb5b4fe887` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/accountlist/AccountListScreen.kt | 588 | `debbd8680f8d76605d146434a747029027f098194bcf97c87ea0b6244a180992` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/accountlist/AccountListState.kt | 13680 | `d449bbd14dfedd7c5d9eabb51df660407237a0bfc86b9389f5ba2df287212d25` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/accountlist/AccountListVM.kt | 6747 | `fa293b4371ae81e62c5d138a812b5674645a67343b60e167d31b0c57c2f1cecc` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/accountlist/AccountListView.kt | 11988 | `db99d4da71dd01374f19ed39e2a5fcbab13a0da507b1cbdc2d08b91d4b0a1d25` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/accountlist/options/WalletOptionsScreen.kt | 745 | `5f1eaa9307b0a1ddede06a292ceef543e72eda36188def529509ee7ff98ffceb` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/accountlist/options/WalletOptionsState.kt | 2950 | `541cc5d523e7e9febe2d19c87fe701dae47090bd6fe661104549131eaa196fac` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/accountlist/options/WalletOptionsVM.kt | 2901 | `8e96903f70a184f35dd557723177bcce064c2468ff0ca3cd671ef7413fe023f5` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/accountlist/options/WalletOptionsView.kt | 3494 | `5503e8b1db8d21a285fba1637b8b86ee820c9a5fe872e8ca5748fcab14ed4c64` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/addressbook/AddressBookPopup.kt | 5329 | `7b8f6fa957f1d3a4d8391a22e44f151dda868339fa528aff020c006ca95eb0c2` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/addressbook/AddressBookScreen.kt | 654 | `fcf1b17fd558ea75fcb1c35b75e1962d3fdc231fdb7b41e29a06ad11ca9bd2e9` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/addressbook/AddressBookState.kt | 1173 | `f3ab9645e639a34a8db3713f8a07c44fbac90f6240c967c8e60d5beab471f19c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/addressbook/AddressBookTag.kt | 286 | `bf739fbf67a310111bb4ac822ef6d389bebdc80614823046f8e36552d24e6abb` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/addressbook/AddressBookVM.kt | 4294 | `536641edf65e1a0d8e4995217f618435798053e0a4b84d14046fc8aeb2e05024` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/addressbook/AddressBookView.kt | 21862 | `8d12108b644c6ea258fde9e1492f46d24cf0f8286a9441529166bc60d16f1763` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/addressbook/SelectABRecipientScreen.kt | 619 | `a36cf255fe80147a3a735b26c0491b42217148f4516162256488c734ff6c5d7d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/addressbook/SelectABRecipientVM.kt | 7898 | `e23be86bf774dee07dad32084b7498c72639112999a5d8ca27bcac93c13047c0` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/advancedsettings/AdvancedSettingsState.kt | 327 | `106fb469b1b2c901cdfd471c48c8b71833eb668aeba92c69adc897d2f0f71888` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/advancedsettings/AdvancedSettingsTag.kt | 221 | `7fa5a1b3e02bb30fa113efbd92415ff1e5131a477b3de81379dcbf4ebc676b68` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/advancedsettings/AdvancedSettingsVM.kt | 9050 | `ae510359f94d81c092821cfcd405c0ec962caad81d93db3324dfd3cdfac6e699` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/advancedsettings/AdvancedSettingsView.kt | 8623 | `3d3c5c89ae1867f8a6832238c9068b92325e91f4c0b63056e360183a0b9b427b` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/advancedsettings/AdvancesSettingsScreen.kt | 643 | `7909a9d813158344f5ecb16251729701eed54340d184e0d90b97f14e0281bc04` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/advancedsettings/debug/DebugScreen.kt | 566 | `3730151555208af3ba8bb59d60230fecc450c48d2df0bb6c413293200f9ee1b0` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/advancedsettings/debug/DebugState.kt | 358 | `4c9b7a659468b69eb0ea14e1961deef3759a3826707850bc5c327124d42d493d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/advancedsettings/debug/DebugVM.kt | 12224 | `b625234f71d8d3f626e77be11d462813546d4fa264f36ddb594a420c2ed29196` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/advancedsettings/debug/DebugView.kt | 4333 | `03d7a9f5f4ce6f7bf994c1da168818c3e5ab14310e5a990e39df7a7d7980e8f6` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/advancedsettings/debug/SimulateSeedNotRelevantUseCase.kt | 1089 | `5ffd8ad05fc157c7f5868f77da7a436c3376898efcb8766eede6ae4cbc4788c9` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/advancedsettings/debug/db/DebugDBScreen.kt | 505 | `845eb5886ba10a9f4a5af6a27ad689e74ed661810df5f4b4678e256e3f099b67` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/advancedsettings/debug/db/DebugDBState.kt | 400 | `7881ee02c5c11735cfa74f141f20b13431fa23783495fbf19ace30754a57483e` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/advancedsettings/debug/db/DebugDBVM.kt | 2534 | `3da11e71e8ec4492c7ed22b8d1826ec8619ff5166907c35e058c8d35fcd4c2fc` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/advancedsettings/debug/db/DebugDBView.kt | 6356 | `699b4ae1659ad4975dbc9862832ed972f21f459ddc28fe306293fd548c0d0712` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/advancedsettings/debug/db/ExecuteDebugDBQueryUseCase.kt | 1410 | `b72e88e0a7d40a1ad73d71ca8c8de50ffeed5a854d04ac5d500a21b3e11d57c3` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/advancedsettings/debug/orchardbalance/DebugOrchardBalanceScreen.kt | 565 | `d913129bab38f92ebe3faee870858f2cbc4ff0945e2c140184f2b620729c34a2` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/advancedsettings/debug/orchardbalance/DebugOrchardBalanceState.kt | 438 | `d446ea512d80bc3cbb963f8e8317886c42269e54973a9f6f65e590430d5e6e65` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/advancedsettings/debug/orchardbalance/DebugOrchardBalanceVM.kt | 2786 | `cb1d85a99a11ca6b24e8c9ded9b083e626e084521b6fc8cdf4d088dc04ee3123` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/advancedsettings/debug/orchardbalance/DebugOrchardBalanceView.kt | 4694 | `4b360a6efa3367fb01e9c435bc4dc541c1727045797a6e81b378bc428512101b` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/advancedsettings/debug/text/DebugTextScreen.kt | 800 | `126a0d99814592a302553576cec1d1d1c4aa498a6b62023ed854440907dc1b58` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/advancedsettings/debug/text/DebugTextState.kt | 350 | `9fe3d53f10dbea3d313506442979afca702e2443a8af5099836f76a448267b19` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/advancedsettings/debug/text/DebugTextView.kt | 3978 | `dc1ec9293c2cebb7317d55157806ae0bee6510da8aedb3ccc5ac98cc6119031c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/authentication/AndroidAuthentication.kt | 7953 | `4f30866042fbac7ff19adc7a2865b6b2cb2e800e1e5fc22c6b1598b92a91123e` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/authentication/view/AuthenticationView.kt | 4805 | `8a9eea1b6444fcf08f94007abbd6709753f4dd3e2f7d3a7c9c3d9485539021d8` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/authentication/view/DynamicChartLine.kt | 3427 | `ec755608b0733fafde167a6cf70d3b0d85e711f7f5902a1725bde844409dbaa4` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/authentication/view/WelcomeAnimation.kt | 9255 | `5ba4c75542fc5259dd97193c83c412e98068e8f04c04aca3f2932981678643df` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/balances/BalanceTag.kt | 172 | `1b79339492e3fbe5d615bca90dcc1c2947fe05656b1bcfd1b46ae2a7c82fbda7` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/balances/BalanceWidget.kt | 4783 | `4a7fc549b2855ff542f2e8c8c626a58e0be83026ac92758cecd2f8fa4a6ff778` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/balances/BalanceWidgetButton.kt | 5135 | `e06dd223ae3a684255ba7725ca4728981da4c65c91c0beb994a256a54a5e0e4c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/balances/BalanceWidgetState.kt | 1632 | `7e0ff0de4486be48318589ea1ea7e61d47ea7eb1dd5429a81a56a1519c35e041` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/balances/BalanceWidgetVM.kt | 5600 | `1653000d3ebefb0cc158ddb5710e9c84cd0eae8f8e029a0e15c8a80a8b5d72f7` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/balances/breakdown/BalanceBreakdownScreen.kt | 625 | `ab3ae08e1886b3ed23d59a5101b57cfd17c725e2b4386fc3345d38503efa4619` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/balances/breakdown/BalanceBreakdownState.kt | 795 | `72698e43f0f67a4c3b78177e190c483abbb5b66334f7ee5320160447c463fd24` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/balances/breakdown/BalanceBreakdownVM.kt | 4107 | `0782d27987d36bd2bef94e3c7559447ff23b0bad63e27fd2c6842887e7deb6d0` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/balances/breakdown/BalanceBreakdownView.kt | 9885 | `c0296b73c177eb126f8ad8953adb196173c23c4b9a7b3f82351b4db754201c40` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/balances/spendable/SpendableBalanceScreen.kt | 625 | `d4f9a0fd8895fafaf835af797ffb18d5658938e717dd91367810d3b0669f9dae` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/balances/spendable/SpendableBalanceState.kt | 889 | `590f865c2fc48a790cd625bac34eddf7f0bc241de9fcdec61a7df2cc5a44c27e` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/balances/spendable/SpendableBalanceVM.kt | 6849 | `1b355c3ab76f4bf7d2b659ba6fcec4792348dda2176be5ede07b3d85f86c0673` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/balances/spendable/SpendableBalanceView.kt | 10189 | `16f4d0cf60684e7d86f0f86ffb230df7c0684fe0fc267fe192c9f6f260d63eff` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/choosehwwallet/ChooseHWWalletScreen.kt | 514 | `708b68300803b215c994206cf47d97e0bb882f3037552cb144f4393dac082ac2` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/choosehwwallet/ChooseHWWalletState.kt | 2051 | `f5256495c41526d8282f54121975a28a1909a795f70c31ebe9e8838d94664718` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/choosehwwallet/ChooseHWWalletTag.kt | 197 | `ab6dbfc4eff0a48d5816111e70546ae8da488428951d69a34f3b20338c56adcf` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/choosehwwallet/ChooseHWWalletVM.kt | 2848 | `dfc2d42efc5453dbaf25be450bbf32f15e52c1f19bc91f59793fdcae6f296120` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/choosehwwallet/ChooseHWWalletView.kt | 6061 | `50ef5604b3213e16382c674fa15ac5185dfa627eca096def1c0e1571916e4c08` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/chooseserver/ChooseServerScreen.kt | 661 | `8fe4e3228799eeb7512d96d14db2aa5acb07a1773531a5e5f5544c26d62d610b` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/chooseserver/ChooseServerState.kt | 2149 | `0e95fd165f1cfa1249376a572e9b550d3cb76895b55b60b5683c34ecc47a6486` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/chooseserver/ChooseServerVM.kt | 19274 | `06f6bea7373fe7b5ac693ae4c5039cf0d580e94628635df76346b5e4282098eb` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/chooseserver/ChooseServerView.kt | 28003 | `48bfcbd17de94c264c8be5e9fb9f79b8572d7bb98972fe9d2da5782a5e67ea62` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/colorpicker/ColorPickerScreen.kt | 829 | `a0cf856c9ea47c4dca9b291c42becede0e48ea9c3d45170408295d448fd8da45` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/colorpicker/ColorPickerState.kt | 9275 | `e686d35a6d572c6072f5f0ab31e24cc5de5bfa0766ef680a990825b269f3db69` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/colorpicker/ColorPickerVM.kt | 5007 | `6551d24019050c3cfe04705fead02eee3899377203b74784aa4ceef138f820d0` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/colorpicker/ColorPickerView.kt | 9137 | `501aac70298eca07f19c4a7cf94868c92db1bcb09f30616705e06b716682eac9` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/common/BirthdayPickerState.kt | 835 | `217731bd8505f8cc234ce7284119f37079a99847b630626af350efff914ec50e` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/common/BirthdayPickerView.kt | 5301 | `f6be68e0c13bd0de1b2b3e5867b01371f03b8b89e12ac5ba1873d2a4447f2e07` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/common/BlockHeightState.kt | 1213 | `09e572052c1e605badaf5403c28164dc911050ec8fe48332653fd71c8c1bc76a` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/common/BlockHeightView.kt | 6511 | `6a40b5fbfbe408f6186bfaeb57939b8d8d881b97146a5a0f2f7a9e262bf3c2e8` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/common/EstimatedBlockHeightState.kt | 916 | `3ee74be2e115c2a33c37b31b1cf59109ede2b99c06bd60da2022f019d1defe51` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/common/EstimatedBlockHeightView.kt | 5143 | `3cbffcf9f6a32dd4b234cf028e2e952ccb4cfc8a1fd5f044bb11cb4668101d16` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/common/HeightInfoState.kt | 211 | `1db804180d5741c818f09cfaaba56817f04f0e922ec546e5c73e90a6f8fb0d7a` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/common/KeepOpenState.kt | 866 | `61102f8af4dcb1d92323d94ae9db90c415696ef1dce103ad170751b090a96fa2` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/common/KeepOpenView.kt | 5278 | `c3316d1f2e55a68ac2ca8aeec5dee3098caa866d1509a80c7070f53cff6af337` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/common/LceRenderer.kt | 914 | `fd747b06dbd6fcbe1488b3382280a9da8512cc4630739d407e35d3c8f37da9de` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/common/PrivacyDisclaimerCard.kt | 2327 | `8283133534c9930df87f437d48da3183ee3c18d41396f603107935c33a562b0b` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/common/ScreenLogoHeader.kt | 2462 | `e21bfe6b941e56f05ac9fc0a12bf811e84b82597cf3f61ccdeacca93e40b285f` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/common/WalletHeaderIcons.kt | 4501 | `da50e7596f6f799789a4436d4afe9889b03c1c91f0c3f60522332d239faf7573` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/common/ZodlInfoBottomSheetView.kt | 6053 | `72bf1ff5f478e4630dff86d080f1bfea1e99966ccab6e92be4bb99c8f5f79b5f` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/connecthw/HWWalletBranding.kt | 4726 | `fa5a1b8eaada0a7f6c04ce30cfab6b327e7f113246cb472e0c2636e6be1b44ec` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/connecthw/HWWalletEnrollment.kt | 2141 | `cf2c2add466c18bcbc8f8d1cebd3ab50fdd33f9d8090389181cd94437a1664a4` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/connecthw/HWWalletEnrollmentTag.kt | 967 | `4acc385da0991696ad2fd907ba5f3dc4a58ed0fc73563a5a76c33c6e5917dce2` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/connecthw/date/HWDateArgs.kt | 245 | `8d44514990236cc2bb427b9f9b0b75023a6e086219a016542f276f36db4a9af0` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/connecthw/date/HWDateScreen.kt | 739 | `c57bc5cf4285504f1397cb4c55dda001f27aa0b756e17044fe5cd8d4c26b9fc7` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/connecthw/date/HWDateVM.kt | 5135 | `6f02b8abd8b273e9d8eda8eb73806466378f2cb08267fccbf790b3efcf76de07` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/connecthw/estimation/HWEstimationArgs.kt | 285 | `e1ad0be3d4c5adcc33c39b0ed6a37ac3ce26ba51165ad8ca4b9c03882d3e0278` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/connecthw/estimation/HWEstimationScreen.kt | 779 | `d899c38917cb9aa1df909d9e6342369691dff65c937decba4f3804dc85391b73` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/connecthw/estimation/HWEstimationVM.kt | 3829 | `ba6b7219e8e2c9a950e5609b99bfcf52a1d4a51a44b94a23cc301a0f63dc8340` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/connecthw/height/HWHeightArgs.kt | 249 | `a31b037bf7793f78fe0ff5ddb07c3fcde3e5a5cdd9ad52543a0c3417f62f3164` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/connecthw/height/HWHeightScreen.kt | 726 | `58147133ac0801fd64081cd586eddf832015ac6884abe73488a78b9210ec5b48` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/connecthw/height/HWHeightVM.kt | 4513 | `7c8a705b56e61d79d8063f18c505ced373c76509f684be46289591f31dd3919c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/connecthw/neworactive/HWNewOrActiveArgs.kt | 259 | `47c45087e73d55d294f858edc6f3d8aca8f00fde238a475e8a552ecbc21895d0` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/connecthw/neworactive/HWNewOrActiveScreen.kt | 689 | `8fb854d89a19a63187640423936720572822882e2c54f900d383fa21223e6fd8` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/connecthw/neworactive/HWNewOrActiveState.kt | 1858 | `0582f298d2412c44588fc7d75373710db01c269e66009273cee8c37a25a52bb8` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/connecthw/neworactive/HWNewOrActiveVM.kt | 4033 | `9556659c0a05ed0e87d68aa5cf0086befe5e4461631e37a69d1f08575117b196` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/connecthw/neworactive/HWNewOrActiveView.kt | 4918 | `baac98ddb6cad9f3e0b10186dd97d447d5b04ef00b6a647a62efa231c694906f` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/connectkeystone/connect/KeystoneConnectScreen.kt | 522 | `9e4e513178c1472e13e93acc6282026cae683182add3fcefc38f14e15ef5b4ea` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/connectkeystone/connect/KeystoneConnectState.kt | 221 | `f3e539089e1d2b46847bf4d55193cfac05f7594d220323acfdc7afefd46c5f80` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/connectkeystone/connect/KeystoneConnectTag.kt | 158 | `401417c23b67b1be2739344196b790adb1e1025cf5feaaca958d2749fdc997b0` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/connectkeystone/connect/KeystoneConnectVM.kt | 1094 | `0e4ad827c8f83823f5405c7f5ca5d06a3aca85e73485e424cdca29d03bada9da` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/connectkeystone/connect/KeystoneConnectView.kt | 7837 | `c2cc8489fc530261c820181aef4633a149a83b517578d1cd4925bf826e9a76c5` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/connectkeystone/connected/KeystoneConnectedScreen.kt | 660 | `b7576b3a6cf2973200b9cfa2a82288327e38d4373e22a1cac7528696dae4fe1b` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/connectkeystone/connected/KeystoneConnectedState.kt | 133 | `56636a4f3506f8a8015e4359f63a30df764c4a7084789ea056e93504c9ea0127` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/connectkeystone/connected/KeystoneConnectedTag.kt | 152 | `b4efbb2d94e9182bd100811b2740a39efd1015f817493ad2f34a53339f8d9e69` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/connectkeystone/connected/KeystoneConnectedView.kt | 3791 | `5b87c9714f00ed7455aec16d63576f8789c1c16231a4259ca3f8f94478eea395` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/connectkeystone/explainer/KeystoneExplainerScreen.kt | 654 | `984e4516910f143bfb345d155326b392173a82b39bdf470d7bf4e37a067ab7d6` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/connectkeystone/explainer/KeystoneExplainerState.kt | 237 | `5f2f252e26eb8b0d4ece8d341cc2f6d968ecea844e529fade958d25f8c4ef29d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/connectkeystone/explainer/KeystoneExplainerView.kt | 7757 | `8083d4e1b10d7b7c02217db33ecc3f9d37ff31e552c1c292085d37ec80aa1513` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/contact/ABContactState.kt | 660 | `6fa31223f5f7b8d68dd8574fcc7aa77a010447388ebf5d4249a42594b4261e81` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/contact/ABContactTag.kt | 418 | `c28f6c76eed327167fcdff1b54bee5afb8f94a91359ec10543e7083fc0ea92ed` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/contact/ABContactView.kt | 10568 | `51c3bdaa4a84b1329a889f58f3a709fe9b3ab0fd855c710f80ddbb39f988c2ad` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/contact/AddGenericABContactScreen.kt | 1564 | `f0395bb1d6427f3480915d27b69cedb8b62a975191321933d719aa74fe61e204` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/contact/AddGenericABContactVM.kt | 9259 | `a984b88a4098efc37a8aa50691f640b9b6eb74a9ad9396e466bf070c7c92d975` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/contact/AddZashiABContactScreen.kt | 1570 | `aa98819b750d1ddc52eb20a8e4d3cdeda26b5da1735b57935b5847e40b49ea2a` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/contact/AddZashiABContactVM.kt | 6665 | `945c8ffc1553025bafd10f2ab00c17ca500db353df9cbafb34f0f2ce72780de5` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/contact/RefusedGiftCardLinkAddress.kt | 1624 | `ecdee98c0df265b157295c1b31c1d49fd95d52d72dd86cc317c4a34ae7961ef7` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/contact/UpdateGenericABContactScreen.kt | 1055 | `d743961621fcd337acde383aab9bc41b7b82a60176f3b2f3d40d77619d3031ba` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/contact/UpdateGenericABContactVM.kt | 13364 | `74c79197ac67a7c1a866edc6b42c79c0e163e975d7c5f01ffde1e6996c112ae1` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/crashreporting/AndroidCrashReportingOptIn.kt | 737 | `b5ca6145a27b44898325616cdf16f1be31a3a3258710feb6e454e9814b55e287` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/crashreporting/model/CrashReportingOptInState.kt | 547 | `2be91723f88dc7cc17c18633323813ec4162fe3ab1012e2a58d953771046932d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/crashreporting/view/CrashReportingOptInView.kt | 8196 | `921b60c6f18a49c52895aa35251f97ae98beefceb5565ea94984ac5b35ef14cb` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/crashreporting/viewmodel/CrashReportingViewModel.kt | 1696 | `f5cae8c07c4fef1eca084a3e5eb984420b4b3d6f42143abc0993287cfb77e9f6` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/deletewallet/ResetZashiScreen.kt | 676 | `5487aa7cab46055fa2539ccd33f75221ab66baed9f2ab828566c7486d1e91bc6` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/deletewallet/ResetZashiState.kt | 434 | `00676cfbf420a0be57e9ef68c1438aaa23998a16ad0908a287dbaed594d633c2` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/deletewallet/ResetZashiUseCase.kt | 4699 | `bd6bf8ab239c342832054579a1068bed3fd43282b24f257382d3f6d3bfedb21b` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/deletewallet/ResetZashiVM.kt | 3694 | `6721fad1ee50df492842cf2fd28cae589dca1bf4088ebe62127ec0a3510eec23` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/deletewallet/ResetZashiView.kt | 6694 | `36167c6694dcf579bb1c7265116d291cf6edc90f498476ae52cc11d14560d8f7` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/disconnect/DisconnectScreen.kt | 1249 | `5d99380de67159d65b1d339f556a59ae0668d5c40cd6d62bb9d7994b2ffe68e8` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/disconnect/DisconnectState.kt | 2236 | `39bb0a08d2c7a102077c298e2af5ae13b2a9c5d47390b94895527571b441edf8` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/disconnect/DisconnectVM.kt | 8424 | `1fefa3882fb3133e51254ab3680d95d2c2ad381bfc1cd7f7d6272ab550e49379` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/disconnect/DisconnectView.kt | 9086 | `7b903379ee625790df9bafc51aea6841d07031ef23f8f6e634f3334ad3937b7c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/editaccount/EditAccountArgs.kt | 334 | `90d84d7a80a129b5aef59e04ee63e8af95bead6ca62063b31f9cb3dde1135598` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/editaccount/EditAccountScreen.kt | 625 | `71ae306dfab3b3dd6fa67d43682bb6202da69cd2a04b79d137c9428aa4687d1f` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/editaccount/EditAccountState.kt | 7282 | `9f16ac2f71a1ade77ad33f48607c42d742457ecc933f9d4501e773497230ea68` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/editaccount/EditAccountVM.kt | 10792 | `3c3bf455537dcc0e4c87e1f1df3742e2f5ffd0c34387a22a195616ca5a0e9870` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/editaccount/EditAccountView.kt | 3559 | `b8a0382c68956b498c6673e7dda78f57b5e8dd8e5872f186e475811d18dcbaa0` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/error/AndroidErrorBottomSheet.kt | 777 | `b6957d28d2d28a31a0d594d7e75e6b40af8ab601d408f7e93f3271deb7c39798` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/error/AndroidErrorDialog.kt | 658 | `aad11746e57bf8e32b6dce830fa5caefdd7dde5b5e1d8b84e1564703a1593a54` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/error/BottomSheetErrorView.kt | 3982 | `6302531799f18ac9a72240d4284f46b6d640a34fb3e71d0667a264bf2bab8fda` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/error/DialogErrorView.kt | 1478 | `9694e715657e2ad755f40000b9e21c12b947799632266b6022f0d65c7bcb639f` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/error/ErrorState.kt | 450 | `353796717bd970bf7a3dda2993ded46bc6bde303af4efe0fe801b8e3c122a390` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/error/ErrorVM.kt | 10179 | `f40ad1223708e3172be17e409994aa7f3378ecebf608a445b87660a7f427b32b` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/error/NavigateToErrorUseCase.kt | 4240 | `7fc600c152d01cb03b56ae3ebe55ad406fa01e4d34bbd380c160779ec6b787c0` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/error/SyncErrorScreen.kt | 905 | `77dd32c82bd76a22d2f6e2e5cb38b00e2fc6ef80e8621b247b990b6c725a14e7` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/error/SyncErrorState.kt | 399 | `63c5f1f8651c85427860a88c7918f697b6210c16f15bc4315f44f16913e1613c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/error/SyncErrorVM.kt | 3734 | `ed0a53377440e6fe48435498100d4fe395a8c7e01bb6c7cd91c69252f607321a` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/error/SyncErrorView.kt | 6757 | `0d3629fc7610c6892d8e9b1726ccd64a265cc92110c051537f1876bbf1806688` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/exchangerate/optin/ExchangeRateOptInScreen.kt | 626 | `78491cf765986af87e2d0729912ca1fa06868ac9353ed54a1b7ca8aea28571c9` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/exchangerate/optin/ExchangeRateOptInState.kt | 318 | `eaa4a250d7ac0bda00501e680fcfcecfa30173b91c1c4fff25ba469de6c03710` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/exchangerate/optin/ExchangeRateOptInVM.kt | 3161 | `51371dde1ae971a3670508f81ab7ea10c8b9184208808a2a3ae5aa0fa9d1a1b2` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/exchangerate/optin/ExchangeRateOptInView.kt | 4684 | `b3b4522772780c3cdbdf8065c2703832b9f8e4150eb374cd38da5358a0631b48` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/exchangerate/picker/CurrencyConversionPickerScreen.kt | 769 | `1bdeb81e63d07faff3ff31ef4642ce07208063d510e776e5a76f1cecbc22518f` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/exchangerate/picker/CurrencyConversionPickerState.kt | 3481 | `ff30bdc25f7297a8216cd809a9327ce24c4d73fd81f3161ca35870bb31dba896` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/exchangerate/picker/CurrencyConversionPickerVM.kt | 3825 | `77c7524c14cea2c66fd3cf6dcee2c58a6736aa845577c623dd64b2f633018a81` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/exchangerate/picker/CurrencyConversionPickerView.kt | 8923 | `92dbe5610aa9497483a5ac4287b3a169c89212bae331b8e0864b9fd3a9938c1f` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/exchangerate/settings/ExchangeRateSettingsScreen.kt | 646 | `7550d9294ef8f495c3eb88a2a555ba4d2969e948637009e9052cf9eb2dd9ecba` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/exchangerate/settings/ExchangeRateSettingsState.kt | 849 | `a6cd87823b13e6855f0e0675987320fe4842fc80ddff7b185f2b7c3d6b7ae461` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/exchangerate/settings/ExchangeRateSettingsVM.kt | 4740 | `a299152cb7a03c4216afcf8d2db130534893ed2b5f97912901c7a96e2f882ee5` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/exchangerate/settings/ExchangeRateSettingsView.kt | 9341 | `64c7361fb3a0a1b86c17cfe81a02cfc331e8f8c35677360c773923605695a136` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/exchangerate/widget/StyledExchangeBalance.kt | 14709 | `7314678d0b285bd4907b7d0363bdf91c25075ee0a320fdb6acde471807008fc3` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/exchangerate/widget/StyledExchangeLabel.kt | 2627 | `dacbef27ca1757b64d9eb04899d3c686eb775e34354141d4263e75eb88269b19` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/exchangerate/widget/StyledExchangeUnavailablePopup.kt | 706 | `35e1f8a713fc3ce75cd4e1d4795ed5307cc1fd43aecbc7f01df9b226e455bbf5` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/exchangerateunavailable/ExchangeRateUnavailableScreen.kt | 666 | `9aa90a813e3a21a30e9797558a222fc532d122809da28ac4583e7207dfadeada` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/exchangerateunavailable/ExchangeRateUnavailableState.kt | 1022 | `033348b6b94d3825b1e5daff151f4439961da95c6de3c51745408eb8dd15b5cc` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/exchangerateunavailable/ExchangeRateUnavailableVM.kt | 2558 | `46d1dac2300f77101324b054b11cf6f5b2911a9dffd7d7a6601d4c9e83bfe057` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/exchangerateunavailable/ExchangeRateUnavailableView.kt | 5254 | `dd7d57ec4c51388d9d25c1230918813220f4fdc38f66228f39482ef30c20453a` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/exportdata/AndroidExportPrivateData.kt | 4377 | `86006358c8a699dc805a805cdde633fcb52664f6b5817a45e17ffa8d92eedb90` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/exportdata/view/ExportPrivateDataScreenTag.kt | 249 | `43f9d4ccdbe0445f671abf88e4c59f9e0d5e54e92663a7b5f756f5b57e1115aa` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/exportdata/view/ExportPrivateDataView.kt | 5545 | `8d323d0cd5fa70baa0b75a4afe6b30c4dcf51d8c57e9a2e894088da1a8fc173d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/exportvk/ExportVKScreen.kt | 610 | `23efd186d3c0b2aa9acf39748fffefdd5f8c3b0bd3256f054d3959012fbe1d63` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/exportvk/ExportVKState.kt | 3014 | `9ab4373c7f3fd021f362d0451630fc3d9c3afe53526e8292e6926a28d4397d60` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/exportvk/ExportVKVM.kt | 4158 | `15e72ab6153f0bb4dc026eedfe53c35cc717800916a8bfacdcf721cb6642b62c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/exportvk/ExportVKView.kt | 6645 | `ff92d6d4a1761187bc29b886daceba0bd0b2a7f442fdc3611c9ecac1e2f5c76d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/exportvk/confirm/ExportVKConfirmScreen.kt | 627 | `c9690427e482ba8712affcce6fd639a9c7398a9ff2c3ae4da081445f97236ebd` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/exportvk/confirm/ExportVKConfirmState.kt | 1631 | `b396f22cdf3358d0e504b267b1b915068459062bfbb4efa8925e3125a8769cbf` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/exportvk/confirm/ExportVKConfirmVM.kt | 2755 | `444252b1b197b9e519852cc874ee32346c6b69b7b4dfcc89c1273512263389e3` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/exportvk/confirm/ExportVKConfirmView.kt | 5562 | `878d0748f4c768a7302f9d6fd59806e7b3ec24fcd4fe68483f990888b0b0878e` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/exportvk/detail/VKDetailScreen.kt | 775 | `05d4e6e7f6eb5321f3f73b842d3a215a604885efcf0208a9798b7d1200b090de` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/exportvk/detail/VKDetailState.kt | 4346 | `334e8f6455d0838c9043d6cff0a2ac3ca8f9b6eae64c67c97d055225fbbabb2a` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/exportvk/detail/VKDetailVM.kt | 8489 | `bb841ca9b9e9467b0b97aaed84a979774bd4aa4f99a33192ce685becfd052eda` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/exportvk/detail/VKDetailView.kt | 11588 | `891e26d9961b78c0c266b68dc72bf531d609ee82f85ce7d6bb68a1e479dc1964` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/feedback/FeedbackScreen.kt | 855 | `4d9f4e2bb46ff1375749bff30fd39ee3f8683d6cc0e90eacbb1f63e7e841d6d2` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/feedback/FeedbackState.kt | 1140 | `3c641fc9a1496c6d332754cac6d569d5d45570401368ae82d11794216138215e` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/feedback/FeedbackVM.kt | 3547 | `cad33f2298ff5b03b68bce9f45133cd912a47d96c6307dbf31a2c46014e4db96` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/feedback/FeedbackView.kt | 9611 | `8ff700abf3a930d07624893bfd6f596b394a85f024de3b53d3c35b32e73b5162` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/flexa/Flexa.kt | 122 | `b8d265821a1448955ee20f36a2bf7b7ea9ba29384d06a12bafeede62e68bb25b` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/flexa/FlexaViewModel.kt | 540 | `ffa011ffcf1d35683d5b197a5cad1ec933d579b504561732cbbf24e25055879c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/heightinfo/HeightInfoScreen.kt | 667 | `f634db6cb974435e1a10425817174afe92d8b5156f43fc7d8bc1a24f65f79658` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/heightinfo/HeightInfoView.kt | 3591 | `e9acf1ca26727dca89792566775d74f9c682744fc4f696744a4b51ac5438126e` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/AndroidHome.kt | 1886 | `621461fc4cf02d2a56bcfc12e6814243f5d64f6bb21abd53fe22523cd1d824f5` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/HomeMessage.kt | 14959 | `f09fb71cfefac85458fa1aa4f48dc8e4b19a6c1ba44c860729fc6c07658d3f9b` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/HomeMessageMapper.kt | 1030 | `3db555d97fdfb5c38d89df3ebc938befe20605566154831d8593ff7ac5cdd160` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/HomeMessageWrapper.kt | 5206 | `59cc8273b8a9e1b8ecf877503902f768962ee6a7656a6872926b927ab471728c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/HomeState.kt | 1684 | `d47f23f634e42567194e25c53f33b224e1b383c62e02c73ecaedb21cf13fe4db` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/HomeTags.kt | 473 | `10b2cf7a2524a2203ae28f496cd07de91090990aa7aed9f21e19ce10e532a2ff` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/HomeVM.kt | 15704 | `a880ab9dd7d0e835682c7cb824d24266db725130d68cf3b2207bcb7e5a2cb64d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/HomeView.kt | 10490 | `f77bbe50a0de096fef5e9f4574ceb901a6333cfd5b544658165cecc1a80c69ec` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/backup/AndroidWalletBackupDetail.kt | 768 | `f1bfa2c3d8c8f5c4a2f09c38c268774847a900cbb65de618672bb25d95cee330` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/backup/AndroidWalletBackupInfo.kt | 637 | `05323596aac3b68bcf976fbca72cec5680ce9df3dcbb8534761ec201b94b6bb4` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/backup/WalletBackupDetailState.kt | 185 | `4741facbb4af523ed91e0ef878cf1aa6844d59cf5baa98c99d5b283fda0723a4` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/backup/WalletBackupDetailView.kt | 6750 | `12f07a0c7274798f2bcf63f840256cbed256adfdfa820144a3bada950465e016` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/backup/WalletBackupDetailViewModel.kt | 1297 | `9209169fd9e1c70fed2392464e57ebb0d3246fddaf92d145ac18b2e287521a6e` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/backup/WalletBackupInfoState.kt | 458 | `d33dc2da19f4f6f8363714303cd32d3cb188f0697087476cfc7643f5c806100b` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/backup/WalletBackupInfoView.kt | 4805 | `eea843019b717065419c3913e527abfa33291d056ae2dce45a83c19f53355023` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/backup/WalletBackupInfoViewModel.kt | 3705 | `d7a5d580c564670d8c6dd4311b0ad3e06ac69fc6d0d6fdad40eff3b2fcbb7b83` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/backup/WalletBackupMessage.kt | 2698 | `239470ce3b10519a6eb7f91baf8e22d79569ab51d30dbe5eed0bce59f4e35c75` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/coinholderpolling/CoinholderPollingMessage.kt | 3490 | `57dc572bed16b117d07ca93787a6ccbf3cc82857b225fe53e0c889e3597b400d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/common/CommonEmptyScreen.kt | 3483 | `220386dfa7692c7c8b80f0402297a7b71ce6bdc3a6f298d8e4df09cab45f3b1c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/common/CommonErrorScreen.kt | 4861 | `d58d095bec1fa8390fed3d572b372b496fcf2182598c89138ec6ee5282369798` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/common/CommonShimmerLoadingScreen.kt | 4905 | `239645e22dedd325d89c8ccf2e2fb4ab610d047eea5f49f0ae18fb8ff9b7e1c6` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/currency/EnableCurrencyConversionMessage.kt | 2797 | `b55f03aa61ce9e47b0d767809b87f20f894307a122515ebc99e602bf0eda5550` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/disconnected/AndroidWalletDisconnectedInfo.kt | 2023 | `1a8b7fc80166bc698f431900fd45138f3b42de7609dcf962ea1270db7d2639c4` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/disconnected/WalletDisconnectedMessage.kt | 2194 | `55da77d84e43482fe418222012d660458575e80ed8074ea435f0576c46f053c7` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/error/WalletErrorMessage.kt | 2148 | `5cffa45fb72685759e96224791e85535d4e58937aa2729e0028ec288ca988520` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/migration/MigrationMessage.kt | 10690 | `c42a0e1c86ff3b064ab84ef80d49765c4bedc39a18313548e08f8358981a5516` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/migration/MigrationMessageState.kt | 1161 | `dd12e9d9904e53245760a0ad864935cb033b005ec7a0afae3fac0bbd83a6c222` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/orswap/ORSwapMessage.kt | 2764 | `2a0ae2af958d1fc711bc558760cb0e4064316d54bfba51e7f0447ef0c606b345` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/reporting/AndroidCrashReportOptIn.kt | 623 | `e8ed36cced95dfea3760d3d0bc6250fd75b4af8bcfb0bdc8f2a8edb88faa4d68` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/reporting/CrashReportMessage.kt | 2731 | `a1c6370e7ae0e0ec44397f2e72483ebb4e3199b64c452a0120f40e85378869fb` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/reporting/CrashReportOptInState.kt | 189 | `adcc144a1987f69d0f98c078c626cfc741924b35f163aaa321dc90d31b830a21` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/reporting/CrashReportOptInView.kt | 3598 | `9d500b7ee08e711bc897fb0ac297214899d8a0ff6c00a6ce7034cec1c315b6e1` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/reporting/CrashReportOptInViewModel.kt | 1285 | `cf3feea4c3d6feb7fe4e5dbaa91681bba009b8bbdd37812a5da940de98c75ed1` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/restoring/AndroidWalletRestoringInfo.kt | 2437 | `e0a6182c45ad877de2cbc26d9b89e06fa4e3be79726d8edb975260735da18e2a` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/restoring/WalletRestoringInfoState.kt | 317 | `8e791481aefd8f9e7d059aea33ed108d247dd74ec31bf1f307d864de4c66a015` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/restoring/WalletRestoringInfoViewModel.kt | 1491 | `8f05a72995cc053d876b68ff06e1dc4a48e4d5f424fc1cf28852fc2e31e688a1` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/restoring/WalletRestoringMessage.kt | 2675 | `38834b2ae9ac36b5bfd363853f30676b23c58ce1600e8d877d8f5b9aa5fdc37d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/resyncing/AndroidWalletResyncingInfo.kt | 1791 | `41b42e70420b6d2902dbd004eff65d83277314ad2484e8c1de5bc3fae4ddf2f2` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/resyncing/WalletResyncingMessage.kt | 2430 | `8cd26d57ce8cebb89fe1431018bf2f0c5a171811b2dfc75f2e2304c0de074b93` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/shieldfunds/AndroidShieldFundsInfo.kt | 611 | `35976a878dd1e4c72836befc030d8aca1150c8e28cbaa010e33d548078f29dd5` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/shieldfunds/ShieldFundsInfoState.kt | 550 | `9853ab7bd323729828090d43c90986e45449683808e5e54f6b94b9de4eb83ccb` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/shieldfunds/ShieldFundsInfoVM.kt | 3366 | `1b0f4586552c74dbafb500f52bf9451944bff8201d41171d406f254fc5f4065e` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/shieldfunds/ShieldFundsInfoView.kt | 5569 | `891949b06e8d69dcb4f69548b3d4bd188656d451d77843f0d43b6eb4597237a2` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/shieldfunds/ShieldFundsMessage.kt | 3305 | `1e2ada8ed58c6727d736de88b75f72a4290ba553e5a966829ce5e6ceadfac0ae` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/syncing/AndroidWalletSyncingInfo.kt | 1782 | `452d7187f05122c3b65be23efc0bb44ed1fa97e71c6214fa05d3a1f60f0bce00` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/syncing/WalletSyncingMessage.kt | 2367 | `2ae9d53f7e48624973ac86119777aea46bac3b117149c91beb792da4cf257fcc` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/tor/EnableTorMessage.kt | 2682 | `56e7e2686f8e836343c474ae35b7e69c77564b2871a1e4baee9a76f3c7d8f390` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/updating/AndroidWalletUpdatingInfo.kt | 1807 | `0cf0193fc3ab8b4c1c8c39440eaacb014f1918e42f40fcb9259f3dd3b595124c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/home/updating/WalletUpdatingMessage.kt | 2117 | `ebb9b98265a8a10576a51d30d534f582523ce5db71601e8eca67cd31c453adb9` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/hotfix/enhancement/EnhancementHotfixScreen.kt | 1188 | `4e52ab8466f33ff6f189cd6973b2d661c18e5386e219fc399f180570eaeaf9aa` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/hotfix/enhancement/EnhancementHotfixVM.kt | 2565 | `3fa6ddcf0d085a7b50739d100181f6fef363057e44e66aecf5a76fddddf2bc27` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/hotfix/ephemeral/EphemeralHotfixScreen.kt | 1221 | `b1fc471e27562c8e16a35a4b87a16592211bfa6d58e53c7679162af41be60b5c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/hotfix/ephemeral/EphemeralHotfixState.kt | 601 | `9dcdac213ffee30145df28e8c706a164064599abc8830c109f51ad7fb4f3d81e` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/hotfix/ephemeral/EphemeralHotfixVM.kt | 3188 | `73153b47dd47db32aa65a561474e9ca06d3b677d017e8c2209219810776abcd9` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/hotfix/ephemeral/EphemeralHotfixView.kt | 4151 | `ce3fc9eabfa44845e3e31d2658d98b05102897af5edbbf9fe1e1a1d219a365b2` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/insufficientfunds/InsufficientFundsScreen.kt | 628 | `bd17d8da64d0d1d2bdcb04893d50a950570366af4c913b3c64b0f94f0940c603` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/insufficientfunds/InsufficientFundsState.kt | 229 | `626dd15840f857c52ef1f9a9b03b4f6368d0efa83795d025e56f4e7f20139b1b` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/insufficientfunds/InsufficientFundsVM.kt | 605 | `1714293fb9885726e4cec467618601f1a7c283f6fd2b7e48b3fc1c9d68b0f599` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/insufficientfunds/InsufficientFundsView.kt | 2350 | `a40f926e920a5a3d17fdf3d7ff43bacac3e92d37de93d3490564532fc3f7e7d6` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/integrations/IntegrationsScreen.kt | 609 | `6283b1931e5b987e684cc9c317f5026f5a5ecfb592f37b339ca8e9afb9956e6b` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/integrations/IntegrationsState.kt | 461 | `98d72c8e96dc80f52b56f9e6f4a80ab128bc1c5084586422f28afbc2ccb6079d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/integrations/IntegrationsVM.kt | 5493 | `ef6c412a3241ef26577abca3cce14531e528f41be0eb38f549f542e930c51dfd` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/integrations/IntegrationsView.kt | 7216 | `3781ae981019853ad1f1e046bcc076cb1eac2efc00cbb4bd56295f85ec6ec781` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/ironwood/IronwoodActivation.kt | 832 | `eda6881342018e3e05da75f4cec6df5ea92873211ebbc06a8ba7685751b934ed` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/ironwood/IronwoodAnnouncementArgs.kt | 139 | `d0497f031f884262b8f95bdc60ddb9ab698cde138fbe56ed62e0881afd8944d9` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/ironwood/IronwoodAnnouncementScreen.kt | 612 | `8327dffadaa53e6bcd59979b4e2ef28170c0e6ff797a403e4c9b29c2fd61e2da` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/ironwood/IronwoodAnnouncementState.kt | 222 | `d8d0953ec5beed4e9a6c78e27fdbf40e08c2e9d827e98b0377906a7d60038abc` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/ironwood/IronwoodAnnouncementVM.kt | 1866 | `ec04269b36925aee79c274e9c49a75c4c0af2263f9d5a58d5a5feb0bec1cbdba` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/ironwood/IronwoodAnnouncementView.kt | 6369 | `5012dea2e681627f94cecc6b54f1d6574442e518c19961ef2635c02275917f42` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/keepopen/KeepOpenScreen.kt | 769 | `9ae1512a8ace5cca0e99b5e1c443398673d7d2785a54aa3d316a5ba8971ab6d0` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/keepopen/KeepOpenTag.kt | 111 | `0ab7b687872d02a8d52b0c92494c769d02816853ef4a5ab26ae6643f51964e59` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/keepopen/KeepOpenVM.kt | 6490 | `f3f35388a4a008cafef0d1aeb4bfbe448db60f666e93b476d424b6f6c01494f0` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/more/MoreScreen.kt | 561 | `3d19b31da7f6c380fa45d0a0962135c7762b37a25dd19c91eb4ecf7cdabcd7e8` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/more/MoreState.kt | 441 | `fd16e09c19b04d0f2dd785cb4a469d2532c6f5de9967bf94b5ee35fe3a9784d7` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/more/MoreTags.kt | 180 | `f8888c0fc940f9213502d0a21247a6d49f69e067cf3e89d7bdd9aea9edf6b606` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/more/MoreVM.kt | 5259 | `6aea17ed0512a8620a09dd5412aa2e3d31d061ea87cb4af01e8b5a8e7c2c2436` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/more/MoreView.kt | 8086 | `7536229972cf798bd4d35871050d71ee3b79556db4aabdacd509c09ee16dbfc1` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/onboarding/Onboarding.kt | 132 | `3f36ef7494412350d8f2e56a20a7198c4626198f6def3481f290d69ef30d07e1` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/onboarding/OnboardingNavigation.kt | 1264 | `a092c5ad9af09a297ed11b6ed08c620abe04aa9602873174ce6c19c49b063207` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/onboarding/view/OnboardingTags.kt | 212 | `38edab5d688ecd66b7591385df036f53f0987a43b1b61cba386e53e02bd1aae9` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/onboarding/view/OnboardingView.kt | 6250 | `466e71a69bbee22f1652d4381d77f19684c63b5d296e3da56cfc29333804e9f2` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/pay/ExactOutputVMMapper.kt | 21406 | `5f90ac2c8551fcf16537470b5856fce401496ae1393f733ddb09f977a12ea296` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/pay/PayScreen.kt | 1497 | `c2d786c2bf48428ab357519603df15ec3f815cf50a9ba3b3700b87c3d031ee0f` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/pay/PayState.kt | 1286 | `d6833fca7bb09510a41530d010c09f05f7a604eda003dc7cafa52c0873ea3c86` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/pay/PayTag.kt | 461 | `430e543b3d0f5362d305b08e56f56a51fda8c6ed6ca4cf71e71a509d70acdd76` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/pay/PayVM.kt | 15884 | `9574123abc2c41deab010dec58e517a337898b3c80894b99d2a45c4690e81683` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/pay/PayView.kt | 21596 | `ff496ef9125726b16135d5027376a55bf18663841e0d20b7125796dde6f8f75e` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/pay/info/PayInfoScreen.kt | 716 | `2094d02177ef4b003cf475cd70fe88062a41980dec22e6b285ecc2fa74d7f707` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/pay/info/PayInfoState.kt | 247 | `7864c5b2c10f1b2f2aa36ba90035a768034271946d7f8e5995c9fbf6a1ac690d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/pay/info/PayInfoView.kt | 2623 | `cd221673ae6fade3fb986ce86b4db06b0987b3b1ae8035634384d9fcf410501c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/qrcode/QrCodeScreen.kt | 990 | `b5471125922c065d6acd4979abd9e33907fd9f98e3e68d3389191dc8a709b4b2` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/qrcode/QrCodeState.kt | 1000 | `23d2957c5a18693fe9e84179499c4a6de9400836a7977cf4469a92445017a1e1` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/qrcode/QrCodeVM.kt | 5587 | `5d272dcdedf802e1f0c54d25de7691144f0008617bdc0b2926086549e72f40f8` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/qrcode/QrCodeView.kt | 14145 | `d6ec281ec0a59a0a25454e811bdd91c689e7649eafe5abf1e41e8605a0b298e3` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/qrcode/ext/WalletAddressesExt.kt | 646 | `7a2aff55df9f6b3c851ca9b34ae4c564d95af14a96583a5084f5b3f9129c0300` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/receive/ReceiveAddressType.kt | 222 | `f30a576a8d21a7a83781cba24af3ce98347a5d6e35c8c65e40e965447d99fb39` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/receive/ReceiveScreen.kt | 925 | `2e91c308392c10c5075e99895905ec00c5de7d71f13ebb7f1c15852b08e56d8b` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/receive/ReceiveState.kt | 1030 | `91e98663b0007e5a5d3b2cbc2a22b11ef002eeb7d9054b6eaf22fddff2a1d95a` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/receive/ReceiveVM.kt | 8057 | `67e95d2c02b19308623207b92b9671f86c498c437896eff8c6844c2b1787a40c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/receive/ReceiveView.kt | 17156 | `8e2dc8225f69893cd81f7f4c6906249fa5572b7d511930130b98600c19646006` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/receive/info/ShieldedAddressInfoScreen.kt | 2916 | `8e449df6222d92b0e2e8ca12b03e9a355f99e2b8b256f0e2e9aa442aee1801c1` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/receive/info/TransparentAddressInfoScreen.kt | 2940 | `4390983071ba17fc5fffe54c7e24c44660be3cedeb723141867c10bd4a84955e` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/redeemgift/GiftCardStatusState.kt | 1217 | `f0bc709787e578a17254bcef3f1052a6cfdb2b432fbd2cd6c621029168dbe141` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/redeemgift/GiftCardStatusView.kt | 5801 | `2ab2a43f2962bcebeb2861b0b5bbe393a7a038901bd1c32c23f8140ae67af55d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/redeemgift/RedeemGiftScreen.kt | 975 | `904e1ef029ccddb5ad427312bc099a5462c4eee3c5cf9933b29d871712c1de7a` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/redeemgift/RedeemGiftState.kt | 13196 | `bce451589c600833137baf5addc32d0c64dd744f76cf4177ae8cf78c9f3aef80` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/redeemgift/RedeemGiftVM.kt | 7895 | `056e5e7968e59dfcd11682fe7e140884d4eec4cf7d18d3097f213d85b48e4289` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/redeemgift/RedeemGiftView.kt | 8842 | `a36e0a5c660128257fd40bde73ca64b156cbb91485d42bdafb30af1b62be5393` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/redeemgift/ScanGiftCardScreen.kt | 2435 | `0ea1ad437ebc31bdb1c07fbe922f9dc5c60a1c139ac9a2d1020270d3a53e6446` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/redeemgift/ScanGiftCardState.kt | 591 | `89238899036eea02cccae798a86489adc102794681b70e9ec4f562ea94a8dbfc` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/redeemgift/ScanGiftCardVM.kt | 3762 | `a5552b0d0178990c2f0907f71cbd1d58edf9b6fc04b725f97b2d58d036e331e3` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/redeemgift/paste/PasteGiftCardLinkScreen.kt | 1037 | `da44146834c525c8850862897098b9ba642dbb81b829c8880e54c148b732dfd9` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/redeemgift/paste/PasteGiftCardLinkState.kt | 4671 | `81a2634854e1adfeddddc47d16c98dedbaba69ad9ca140e8282cea3c53b7aed2` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/redeemgift/paste/PasteGiftCardLinkVM.kt | 3619 | `3da733491440b092fd8cc385f480e55404cdeb62261200b4651c3d38bd9b26b5` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/redeemgift/paste/PasteGiftCardLinkView.kt | 8389 | `fc4ad6ff6fe8f5eb153060763c1aeb7a96e461904320d0778e17a934a1ea3d98` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/request/RequestArgs.kt | 157 | `4524ed0c3d08ff1ad8588c4b3473f973961efaf8a9145dbaa3ca77b5cd5e6676` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/request/RequestScreen.kt | 1192 | `b0355cc9f6f7e1f4b8ac88a6ca9c6971d21f8d92ff4c563932fbe91ece6cf06f` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/request/ext/RequestStringExt.kt | 581 | `2855b573aebd430545975a268bb654ab7fcba01ad71929fe13b87dbb3f62cd16` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/request/model/OnAmount.kt | 269 | `69975f4de7cb998512e66313f50a291c8ea4f3585a520eb699e1c180b0ddb9dd` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/request/model/Request.kt | 2945 | `f67003b457c0879bbf672bb4d50a7169b52c6a0c054990eef60b445c8183451d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/request/model/RequestCurrency.kt | 96 | `fdc38a81c3219949755e8169c16a43c3a3665bb03a11da081e4f9193fec6f295` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/request/model/RequestStage.kt | 117 | `3e92cb2993abd6322b2186246fb222e113527c83924eb6c7fc5b2af3c46e9223` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/request/model/RequestState.kt | 1948 | `26c80c575f48edf373aba13ecf1afcca032d95b0f1b52940027a741cbc1dad4d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/request/view/RequestAmountView.kt | 16719 | `9e8b297a3ce7ef60afaef6428d2b25d45d35a2028911ad5a607249a40753e6f5` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/request/view/RequestMemoView.kt | 8140 | `f003156bf9da6cfa103a44590cddd8ffecde077994562953a8f0b278b43904fc` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/request/view/RequestQrCodeView.kt | 5158 | `b152f659d5f87ce9f22d5500d229f5531c4e71247147c4bec4695d62439864f2` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/request/view/RequestView.kt | 9854 | `8ebd735670b714b3c26f0f5125cd683e400d828e0fb3f98b49fe1259dbd0a33a` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/request/viewmodel/RequestVM.kt | 19747 | `3908094995cc7a7e2d6ef2228e1c7a8e03701e5f9c9c976719a3ba0bb99c47e0` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/restore/date/RestoreDateScreen.kt | 927 | `eea436944653642b539d3959cc3255531b07a46f7ce98c3c4ce89b8c280f2d88` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/restore/date/RestoreDateState.kt | 599 | `028cd08f0ca67ed513e2a213c54be73a2c4b969d2914d58f37ade23c8b079dfb` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/restore/date/RestoreDateVM.kt | 3725 | `d2d66959e0eda39fb431f65567d140cce7ebadb77ced53e7692400c7be9e6439` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/restore/date/RestoreDateView.kt | 6832 | `849caeae33c000cb900a4c63d51dd53cbf241083a5161f1fcfa2b5a16d62d5f1` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/restore/estimation/RestoreEstimationScreen.kt | 882 | `5e1f8a465a7ea0f8a15e12428c9cbfb2939b0dce50b551d68755ee7f2589e981` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/restore/estimation/RestoreEstimationState.kt | 607 | `d353424b37fbe755a034562d3d36bb4e476d91691b78109b319df1d3a347957a` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/restore/estimation/RestoreEstimationVM.kt | 2555 | `825a00c5dfe20fc4dbefaffc6833bce9771767b5ad5e8d7f03ba67bf434c7a60` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/restore/estimation/RestoreEstimationView.kt | 6246 | `f92d3b2e40b322657b0bd966673d0e7e517cfc371eb24517fe4224c45eeab4e6` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/restore/height/AndroidRestoreHeight.kt | 819 | `ddc358d7fdaf0538ec3e2875bd93fbbc59f8973d583872d196c0b309c8e925bf` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/restore/height/RestoreHeightState.kt | 731 | `bcbfd053f9ddabfb60ae50e889de0abb8b60b22ec20bb91a2e1d84114f28f29c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/restore/height/RestoreHeightTags.kt | 191 | `aa8f883f88dffdcd60f138048c0eb1ec31d64f18433a30083579af9361765dad` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/restore/height/RestoreHeightVM.kt | 3983 | `b5322ce4b834a9686d1b91a359c283bed5b2dd4eee834153f52d05b079eab260` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/restore/height/RestoreHeightView.kt | 7470 | `217ba444fc1754404a5b85a338b6b6468b7b5563c32fe87b974bd78e9529a81b` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/restore/info/AndroidSeedInfo.kt | 597 | `484b5ef042f9a54787f971c7e3fc704aae729842a4f1c59476dbba212ce830d2` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/restore/info/SeedInfoState.kt | 214 | `93a421bb64275e7a1a6060bcdcaabee5d6e66972f380213bae697982c2275d00` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/restore/info/SeedInfoView.kt | 6340 | `767632817ffc8c623606cbbc0863ded7d9dcb917591585fc4181a26af41bda51` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/restore/seed/RestoreSeedScreen.kt | 859 | `c6097ac3b6f6a7e97ccce8b44a9cdd8c4601881db409c4d3f4df2858e34dc07a` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/restore/seed/RestoreSeedState.kt | 520 | `cefc50c454e1de62828e487de3206f447e221ce4bdf79e89bec76940c42f4b80` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/restore/seed/RestoreSeedTag.kt | 301 | `2be510b1ff7c6e6751148790f5620ae9dce33b3ad26cd8e445821b4ea8526503` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/restore/seed/RestoreSeedVM.kt | 7078 | `97b4258246ac749fac9eaee84ca6c989eb67e85401896a6da519120937f151e2` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/restore/seed/RestoreSeedView.kt | 13921 | `12e627c07e805a1c5f706f78fea79c66e3d558cb0e0c45450a1ebdee0eb02759` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/restore/tor/RestoreTorScreen.kt | 708 | `7048369c717537978c4a6f0c84edcd53da360a337eb2add02f509062e402244f` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/restore/tor/RestoreTorState.kt | 434 | `70f346c648cf169cb5cb8a4f8737739e8647e8ed55909352ca7a42c7041f0f1e` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/restore/tor/RestoreTorTags.kt | 133 | `94b174a9a4a79ff538846c7eadb8abf1860e0ea6d8a4e2460444dd1bcc6b009d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/restore/tor/RestoreTorVM.kt | 2912 | `b960cdad7e3b6b42c3500c8bcc5ed091c41644d6609f26105042d5e96d5026f7` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/restore/tor/RestoreTorView.kt | 8683 | `71cd79b346b66a2ecf435dbd78a385f8f1eb26cae97054c1719fd0043062fb4d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/resync/confirm/ResyncConfirmScreen.kt | 588 | `a6cc098465187de4e183c3981e5ba2e8bdef03965896917af57a68afef7da618` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/resync/confirm/ResyncConfirmState.kt | 502 | `9f571fafcb561ae7809122b04c93867ed41fabb2a497725963ca5bd5b2cb7e79` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/resync/confirm/ResyncConfirmVM.kt | 5014 | `3679f2eac3afd49b7aa0a37077862e88b5ff6207befcda135af8a3b33c0fafca` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/resync/confirm/ResyncConfirmView.kt | 6235 | `04a3fc02195a4874fb92e8c417a799510bd90b65a9553577099fa9de236ed109` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/resync/date/ResyncDateScreen.kt | 956 | `e0b481828dcd1c9ee0a862406422a1327fc7f16fb059dcc2005ef7c367df8b9f` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/resync/date/ResyncDateVM.kt | 4342 | `6a55a728bfcb5f9af39c252b7e0cbf0ed8a7ecbb971ba9c5568b3f1a42d8022a` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/resync/estimation/ResyncEstimationScreen.kt | 991 | `4d463b570aeba3bf92b27c340870f820669f653eff1bb8867e38877718f15567` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/resync/estimation/ResyncEstimationVM.kt | 4905 | `1c0174fcd6a7967d6eb8bc0b6ce85f627fa47324abd34b843be34c0e5954f801` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/resync/height/ResyncHeightScreen.kt | 673 | `1d82b35b333e4eeafbde0d66b60ee636aea9dff6beca07a46691b723061658a0` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/resync/height/ResyncHeightVM.kt | 3729 | `e0e2b813d6839d229af5c92912f630ea82d1cf2db5aa6be5ce2c5fe20e47fc8a` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/reviewtransaction/AndroidReviewTransaction.kt | 540 | `0485e6250294ac22839ebc8b82357e14efbe3ee48c8ec6c65ca7ad2e00a9082b` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/reviewtransaction/ReviewTransactionArgs.kt | 150 | `7d4e056c5a9f8b5b304135a51064c96644c8613b82be272a3e218bb61c046c22` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/reviewtransaction/ReviewTransactionState.kt | 3135 | `92598200961a1a7dd38477c054d4e941a5b69a31ecac206ece8836f4c0fc36e8` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/reviewtransaction/ReviewTransactionTag.kt | 213 | `7b61f3f16a39c1dea406a1ae67e858b24ada75ac74289513db3e0a25a12fe23b` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/reviewtransaction/ReviewTransactionVM.kt | 17197 | `d20714c2dce849858f2552e3bfd1cd520346bb4be1ea732e68df2828c600ceff` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/reviewtransaction/ReviewTransactionView.kt | 32034 | `3e43f4afadd18c35f176464f0d95d905f6851b6362289a64c1ec9f2df2a762fb` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/scan/ImageUriToQrCodeConverter.kt | 2150 | `ac4d4685780f1bfdc8a6dc90949870676bd38a0076403f0939335c9fe57bf68f` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/scan/QrCodeAnalyzer.kt | 139 | `ee8972168dea4eaa09dcf36af8fd162832ee93df3aaa69923bc05979f05382a0` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/scan/ScanBottomItems.kt | 4936 | `1465bea9b0614c6e1a59483f52afe07a60bd46ab5f74a6cded7e55d8fb3aff88` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/scan/ScanGenericAddressScreen.kt | 2015 | `9c3c8753e3ababe43c05cb4dd1df483801a493279c93260951a8a5acc53b47ea` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/scan/ScanGenericAddressVM.kt | 4801 | `baac8467543b6b7f27c2bfd8ca4826ac4243fdbe553df3ada37ea54f2be1624a` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/scan/ScanScreenState.kt | 118 | `70c1da99b5998e8872bb9361fdc4a022e1280150b213e23772d1b0c3955772cb` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/scan/ScanTag.kt | 330 | `31a515375f905a3ed8cee398345b4d4915857fc00fd2f2890ff04c248c68eba2` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/scan/ScanValidationState.kt | 158 | `a1ab292aafa6bcca314d6b2100f6bec853858233c99a09d39697b1788aa6b5ec` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/scan/ScanView.kt | 24226 | `d174d586b22901cb0e7c47796ce266a7209a9bdf24f168c8e7fb0e5fc6200fd1` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/scan/ScanZashiAddressScreen.kt | 3153 | `3d08721f4c72e886ecce2ebf67bec058c0ef1a87d9574b0fd07fcdb2e31ca064` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/scan/ScanZashiAddressVM.kt | 5648 | `404933bacc9801771bd31071998bf44d8b10732664aeda6ba1d043d918eebd3a` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/scan/thirdparty/AndroidThirdPartyScan.kt | 594 | `d95c5beb24446650a62588505a6fd0d982893702afbf3a7ff6ab4a8617df5949` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/scan/thirdparty/ThirdPartyScanState.kt | 152 | `3871389c971c612726e9adc91aa81df7cbf9ee7bb11bb0dc658231537f073310` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/scan/thirdparty/ThirdPartyScanView.kt | 4771 | `a6699cde4875bc80a20fcb89929f52eaedd3627ff6e58308b65413e822333511` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/scan/thirdparty/ThirdPartyScanViewModel.kt | 830 | `8732d37474146f527c699e9f933dd0c524198610bbaf69bb0f24044a8ff4e93c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/scankeystone/AndroidScanKeystonePCZTRequest.kt | 3082 | `acc43fbef3e8efe35a34d5cace6ace1cd52b449552f59f4b090be669396e0d8d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/scankeystone/AndroidScanKeystoneSignInRequest.kt | 3104 | `a7429eb5229b793482185e1ca27876d96b372df22317faafc38b09394be9ca0c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/scankeystone/ScanKeystonePCZTRequest.kt | 142 | `4b0b5e07ee662a64bcb7dfefd0f6392cd1abb508f504042b8287344081d030dd` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/scankeystone/ScanKeystoneSignInRequest.kt | 144 | `f2b75090adf1563fcfea0e3685b6cdcb5a5c4838830c375ad8c37d95d9651e1a` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/scankeystone/model/ScanKeystoneState.kt | 280 | `1c983c07a897c2d9267a4e6d6b6bb8e4560ff8a89e339e94637121af8a4e49bd` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/scankeystone/view/ScanKeystoneView.kt | 29294 | `c8705c2be06febbaa47b08aad5b6a4bbdfc014364b47a78dca14f4b9d35265af` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/scankeystone/viewmodel/ScanKeystonePCZTViewModel.kt | 2395 | `490324cb0716f580a8f7346ba420da7d4e4a95b9dca82e3e2a687fec5ad3767d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/scankeystone/viewmodel/ScanKeystoneSignInRequestViewModel.kt | 1515 | `9b608a543986556a3d8b8cf730e33b9cbcb97d4c070bb92feeffc6bf32a60b8b` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/selectkeystoneaccount/AndroidSelectKeystoneAccount.kt | 880 | `36f4e46339987cd3cd93ccc9fdf15280a5362cf3131ed03e521c8d9c136c2197` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/selectkeystoneaccount/SelectKeystoneAccount.kt | 175 | `05b61b06a9cfaccd6804c6e29d1b0b781987b148c0141805094274f3a50fd2c9` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/selectkeystoneaccount/model/SelectKeystoneAccountState.kt | 503 | `a1220b5addd6ef1abf9f5940d4384a986de9412ad5ddcab440aefa1fdf2fe0c9` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/selectkeystoneaccount/view/SelectKeystoneAccountTag.kt | 160 | `c62a94b05e52d19722f2c6498c69754b634b0babfc3b70c887f029ca6d30f023` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/selectkeystoneaccount/view/SelectKeystoneAccountView.kt | 9065 | `9c51f7c13dffaff52863fd7c60202b7e5b0627c738ebc8dd481d3f0579764c66` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/selectkeystoneaccount/viewmodel/SelectKeystoneAccountViewModel.kt | 5483 | `88ee4c98aa34a9753979cf404becf5654b72e11b7baa16e896c53a546af1c58e` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/send/AndroidSend.kt | 13411 | `6a82a8751099cdc5ed84532569dfefc1d58594cff0ae7274d2091dc7a71176f0` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/send/Send.kt | 299 | `c53ae62b057fa3e3a54a7959f4e776f033985644f487cf90948989d6ea2c4f43` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/send/SendTag.kt | 345 | `85bf97f7f61a320aa1bb789d51fcd7ae6d3e7a5d74c024d045f720f2c968b8fc` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/send/SendViewModel.kt | 6736 | `d818861bd45a8943e2e5916d4424b12b13b69ab3b78b57c615afc021f809ed8d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/send/ext/MemoExt.kt | 638 | `acc46178cb094b762aeb6c3c9e955893e977c327102e9ab2ccd7197f9c763dc3` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/send/ext/WalletAddressExt.kt | 658 | `56b2f76256a8ccdfb27915ee3c6c209846d5487ff945e98a51db144e84b84eef` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/send/ext/ZecSendExt.kt | 1829 | `29e50b0ca25731046905bd46206670597447822e0317b9ad7e10263c6fbef4f3` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/send/model/AmountState.kt | 9097 | `a29a55109c0487050991b04347b9f726b4e888b09d25b6d16a78516fff745152` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/send/model/MemoState.kt | 2424 | `a68b24907531e0d59027f6ec8c6d6012563e2e319a9a6c76bb7ae923d474ece2` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/send/model/RecipientAddressState.kt | 3841 | `7bba6ca7397814514e922c5de93d21efa1f555ec8ba68f40889d264df569f5ab` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/send/model/SendAddressBookState.kt | 452 | `8505daa45777723da90a0d3566876bb5aea94d46ebc33bacd5f9c35e14551659` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/send/model/SendStage.kt | 2023 | `4e1bb595b4629ab0cfed90f703bbaff458011e7d9cbd722f494bb95e34d18e54` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/send/view/SendAddressBookHint.kt | 2535 | `ec4973182f5fb7f4801e71bb897d1a8532b04dd11435f0ac78abead64aba4d46` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/send/view/SendView.kt | 35266 | `886a505562a999701b9d696cb45a1d1aabe1bb007bbf357531e57eee4b5cb661` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/signkeystonetransaction/SignKeystoneTransactionBottomSheet.kt | 3914 | `2cd83668f4619e98c5de1914cdb3f37435d8e875d0682e32c80e6e74d46b99fb` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/signkeystonetransaction/SignKeystoneTransactionScreen.kt | 912 | `109d499ca72363cb3f0e59e971eae22940385b4be4096a0a266664a919d2bd7b` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/signkeystonetransaction/SignKeystoneTransactionState.kt | 1245 | `4478545af52f543f1b6548098482129d866ba8e2e43b2597b6cc65fe144e8c5c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/signkeystonetransaction/SignKeystoneTransactionVM.kt | 6361 | `d063a1aa547fe2abaaed9273da9e8dfd98e2d07c7a44cf9fec46fe624f74637a` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/signkeystonetransaction/SignKeystoneTransactionView.kt | 11966 | `8af8e4c70c21f0e810e5c5b19e1a361437bf3e3da3da066dd6dc7fc862e670d2` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/support/model/AppInfo.kt | 1143 | `497639f3a446ea20ba07f2b59fb3eb155f1a3460f8fa64fcd113ef326202366e` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/support/model/ConfigInfo.kt | 675 | `f2ea3971006aa6fb475072d50c9e2b3ea030be8f628c10a30e6bb3762c8fbd1f` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/support/model/CrashInfo.kt | 2111 | `3b084ebe12a553f3ff9ec7355f31d7c37fb169ab7860ab461564dd034126ff44` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/support/model/DeviceInfo.kt | 548 | `ed3a677e0759d87b626de102db72cf814583cfd0fb9cb110e2eae22d7dc173be` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/support/model/EnvironmentInfo.kt | 1916 | `b61ae811558ced48a1d61986fc0caee1ca385d0eb057346e7bcdce63b538b5d2` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/support/model/OperatingSystemInfo.kt | 753 | `52b3f2ed40aaf8afb5455f2cfaee9992e786848c2cf59e9825117bf0f172806f` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/support/model/PermissionInfo.kt | 2695 | `f2ba96779314f51bcaba2bf56aa37045d4f7f7ce6f5486d1270397654155a912` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/support/model/SupportInfo.kt | 3227 | `c83241a1e14b677ce0b8d32c4024d91a109ac26d92d6dd1782c47c91f5500138` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/support/model/TimeInfo.kt | 2021 | `b58c59cf1b1701085ddb8bc9cc4f26db36d119e606eca1d7cf58106b0574e8eb` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/support/model/TorInfo.kt | 379 | `3e36eb4a8d7affb893b443ba2ac0c1b9145cf030749524c65fde060183bc5de8` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/support/viewmodel/SupportViewModel.kt | 1493 | `5c76e47b4ad26fe2df70c5f3dff2a19b726721f665215fad1a46622ccb00b475` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/SwapCancelView.kt | 3120 | `ef5de71390f8c5aacac5822c9a4ca9f70d0d9967ac7b6c123081fbe7847c69f9` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/SwapScreen.kt | 1765 | `28cedc7360e21525a714d2612b181a26ab7e45ba61d583dfef7efc648dddbb93` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/SwapState.kt | 5595 | `c01fdefec5a5b5ed3fd2c6c131d2363278bc96b132e7c0420e88f8528599a6e6` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/SwapTag.kt | 465 | `bc24de5f34585996677fe4f085f550d3bc94a2e00378cfabec4009cfaf6cc641` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/SwapVM.kt | 19320 | `edad932901200b0e053cbd3fa081b4f59af4661cc0649c90e81f166165eabad9` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/SwapVMMapper.kt | 29196 | `e1f8bf04e3e3800090026845c62de1f2b28ff0e3e42bc890c6e63cde4df55841` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/SwapView.kt | 28907 | `63188ccc5f0166f595438e4d334c08142adac2c450a632a2e540ebea9138a4b3` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/ab/AddSwapABContactScreen.kt | 1613 | `d661d33090a850b8e2c2ac28e136bf8fc2ca9d5d02770e3837b59df8e09cd25a` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/ab/AddSwapABContactVM.kt | 8086 | `9c84cf7c69db56686027c6378b9e85ff41df681a1094ed68848d94f5c7933c03` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/ab/SelectSwapABRecipientScreen.kt | 871 | `d4612afbdf2cbc85aa803f366d002abc59837d21353cda3d38529219c4ecbbc7` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/ab/SelectSwapABRecipientVM.kt | 4571 | `300b1482c7313a7235ef48aa713cc4751d302802febd4c882a2f55348d0525c4` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/detail/SwapDetailScreen.kt | 985 | `2f78ec130462e8df9d2c44671758897f16f31c81e5b80854768e82c2afdf2284` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/detail/SwapDetailState.kt | 1275 | `0058cfcbed9fceaa2ca059224dd5bf0aed54d9ed98b4ac2f72b7d1415229af56` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/detail/SwapDetailVM.kt | 10196 | `b6f0d2521886724e184269289e7b9dc87eba61e3229b54e554d7e865c7287778` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/detail/SwapDetailView.kt | 15410 | `d714d40a6008def8481a97bafbf261e417a802812b392b32816df069e635bc40` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/detail/support/SwapSupportScreen.kt | 626 | `0451f24ad1e535aece747a60fdb3a967d9ab7fded190e4e9825769d159bacec8` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/detail/support/SwapSupportState.kt | 449 | `c48c1c78a6e1d5812e153fb861b847170ba8cbb14f06584a614562c48d6aed30` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/detail/support/SwapSupportVM.kt | 2090 | `77405da55ee92fc3a3a1d7cb78310ae7cda779835e50e8de062ffeb69e5a1cb7` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/detail/support/SwapSupportView.kt | 4302 | `594b5af24889b5a6f48a926dac94eaaec53c8242b296b572e0176e06ac80663a` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/info/DepositSwapInfoScreen.kt | 446 | `e2802daf3f02475fa3bcf4a1f491177d6b0fdccf09f530177178293a8c4489b3` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/info/DepositSwapInfoView.kt | 2512 | `2ff3452a2e8055d51d32246f930c7246a1a286de92de363346ea3286c986d039` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/info/SwapInfoScreen.kt | 711 | `d2c793fcb2e96d2fb1f723bbae811b907bba20516f9d99f9decafaddb22c9d7d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/info/SwapInfoState.kt | 249 | `f5d7ade53d30ea1d824989c733fcfb20301d0446d24b60cf70fef8ec3b4f8207` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/info/SwapInfoView.kt | 2756 | `62009e1d1bda0c4b3c804459543690aca6a9c17fef2c249c2763803abb10262d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/info/SwapRefundAddressInfoScreen.kt | 694 | `a24249521e48cd30a7246ac61c6bd7cb7210759f56e128060953f0521d24c7fb` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/info/SwapRefundAddressInfoState.kt | 316 | `ef18bc76b54a1485aa92adacf0d4586402e565ac9e97986589926b48d78c5b88` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/info/SwapRefundAddressInfoVM.kt | 1469 | `04680d5a66f4df146527095b244db2126e1d5e1cdcfad989f367819b1fbf188f` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/info/SwapRefundAddressInfoView.kt | 2083 | `1aa6fdb9a94b29976179bade9111e6af08d807f01e0766c82169727f53ee4edf` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/lock/EphemeralLockScreen.kt | 505 | `397963b7c6c51db1e36fc3a44965e760dd81ca37fe3de8e797b46c24b9bbe073` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/lock/EphemeralLockState.kt | 504 | `65e26c46764e706e723df6d5631b9e0c9f9ef9f12bc64dd14a1c6c57aaa3e526` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/lock/EphemeralLockVM.kt | 4522 | `6d879b603adf4eec162986f2ade2e4c9df409457e4d535fe4be06e50ddb4b68c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/lock/EphemeralLockView.kt | 8325 | `a4191f792633934c28944539c07f8061e53cced3016d101c82e6d30427ef0e9c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/mismatch/SwapQuoteMismatchScreen.kt | 2825 | `d96759c8ff0086d967ca5fd1be9be2f1f68d9eca10692d6d73ee87f689da2714` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/mismatch/SwapQuoteMismatchState.kt | 488 | `2880527db0e0d3e93d615fbe71fe38e41bd4cf3c018183fba02fa6f9d460b8ef` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/mismatch/SwapQuoteMismatchVM.kt | 1891 | `0a2bcfa811d67fbb83cfda800c11b531d943ae606a63cb817467f15d0131aaf8` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/mismatch/SwapQuoteMismatchView.kt | 2890 | `7b5a50436db396dd087a2037f826bbe3f27d1adb9fa449ce5826985f8d132479` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/orconfirmation/ORSwapConfirmationScreen.kt | 808 | `106be4785811e325064011785d51ed25c5e94435310d04379160a8d58eeea25c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/orconfirmation/ORSwapConfirmationState.kt | 917 | `e60d2c4fd3106d539a5f2aea45a135fa89e52b927d6a20ebaa17a3ec83483e2f` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/orconfirmation/ORSwapConfirmationVM.kt | 7839 | `511978139282b1ea80c1a651dfb87498b9f7021165726a7e9ddd693a6abd0f0d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/orconfirmation/ORSwapConfirmationView.kt | 14487 | `c4b801eb13a75847a226d36199c8a750c6c72ba1285c64daf3dea149f10c4a6d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/picker/SwapAssetPickerScreen.kt | 720 | `929c5a3558a560f3a1e271a52bb1c362fe1281dc883184ac6c0aed3d90f38aeb` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/picker/SwapAssetPickerState.kt | 1074 | `0e77d6d63094818918f110e54bbd8102d369bc13e45118b5b1ca408c70a0301f` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/picker/SwapAssetPickerVM.kt | 5029 | `d37d59b47478b1830105fad7755390935d6754410af7bb67ced056d01bfac5f5` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/picker/SwapAssetPickerView.kt | 14764 | `ec7c25128734c59176d5ead6aee899b09d37792209a53c3846d022d48021768c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/picker/SwapBlockchainPickerScreen.kt | 706 | `4c25decf68c0d452e9b0d30f35abe4e431d56183a53c35b7ab8ff05b0e678681` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/picker/SwapBlockchainPickerVM.kt | 5716 | `4945f4cab9a27dcd585402ff3eeb0265534daa9dfb438466ef2cf27ae14fe769` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/quote/SwapQuoteScreen.kt | 490 | `a64dedb14bf236c4bcffaf9cf48819952df3bb9d193a4121d33baa7c9c985a43` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/quote/SwapQuoteState.kt | 1332 | `a6e50a42df2b97bfc744fe31f18dbbd458613f30e0a3945a1590753a8507ea21` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/quote/SwapQuoteVM.kt | 7802 | `35bcf5739d4f65e083c3efba904e7df84feef5400845721b2987b612d11b3400` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/quote/SwapQuoteVMMapper.kt | 7750 | `537030b2df58206b8aebcabfe4c577b5745e82a9e245be8b3862eca21f2ee885` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/quote/SwapQuoteView.kt | 14405 | `8f51fbb71fdc2b51f1de660c098b2e6b4da26717d1bfe7a26e592b5ffa1a31b3` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/refundwarning/SwapRefundWarningScreen.kt | 880 | `dae2ebc79a2cf3a36d00c67f29aeba898bf275c2ea8184e67074660ff1cda485` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/refundwarning/SwapRefundWarningState.kt | 581 | `7ad8ee531901994db5b7ecb46ced46d72f4fe965bc3fdabfe90404eb3d2e525c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/refundwarning/SwapRefundWarningVM.kt | 3028 | `9e9decc3391a4a09361a347d6c7ef4bef351968cd94c9d5ed796a40a5db6bff7` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/refundwarning/SwapRefundWarningView.kt | 3129 | `56c5300a8ec311dfacc9c2b195054a75d3e3cd75a38d49ad84e1deafc9a1547f` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/slippage/SlippagePicker.kt | 15591 | `dc623184d9cde5ca887e7ae084ab3416cd6c50c7d5af5d7345a4a722c25ac973` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/slippage/SwapSlippageScreen.kt | 813 | `b5c64de2b71178a4c4f13fd7e101e2a820d09fcd74a2109ec5a55c4e72210df2` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/slippage/SwapSlippageState.kt | 790 | `492ba7324392ccaffa6687df7a7e29ec5dadab799d30a0c50c009eeb5780577c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/slippage/SwapSlippageVM.kt | 8494 | `94a6a12ec7750f790e9e2bf49b8faba6429d6d38625d62cc5260191a541edd51` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/slippage/SwapSlippageView.kt | 8752 | `baba9c34f226e1eb020f8f51dd70a51653913636fa819ff92e8e22497d3c8278` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/ui/SwapAmountText.kt | 4910 | `6290d77dad2f2a1bafcdae6d4c181f42756478764016a887cf1986af7120931e` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/swap/ui/SwapAmountTextField.kt | 13217 | `87037cd1b27762d4bd466dcbac07aed7c827963a539429d93e20b821e27c2fa5` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/taxexport/AndroidTaxExport.kt | 531 | `563111ec3ac599d4f20c23643935a6672c2161f59e16f30527e04dad9a890d16` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/taxexport/TaxExport.kt | 130 | `04511fd1b0a62daa508e9348318b9c0acab07949449c1b0844dd232031e6dd58` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/taxexport/TaxExportState.kt | 294 | `7b044064b632203ef0186e8605ef7c7ac6c26c755b59b48dae49390dbe2c5a74` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/taxexport/TaxExportView.kt | 4465 | `7ae302effc3a4b81fab7d92e81fd33b10c31f64fac27b30d19d39c9cede64ee4` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/taxexport/TaxExportViewModel.kt | 2656 | `fa4073d3cf33b28cf378a5a10646db9f99628e549981b681376ebb907359c45d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/texunsupported/AndroidTEXUnsupported.kt | 739 | `ee8c686eb4d4aa176b4d6008c115ab818f48f34c70dc0d7e9b55899b35e6bfa6` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/texunsupported/TEXUnsupportedState.kt | 258 | `03a8a467af2f2de02444e53a200ed8a7b2ba1e7c79ce0d26681afa604a061201` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/texunsupported/TEXUnsupportedVM.kt | 674 | `837c482e43e4be72b5303f7285ff056a91aea411f2fada018d464eff5fd77245` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/texunsupported/TEXUnsupportedView.kt | 5438 | `2775d14c6d75176b096b4a6a6781a3c50b1eea624d63a28a1372e9a7bce18f31` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/theme/ThemeVM.kt | 5813 | `bf3fad706e79abc901c2ed15d5f826f014f35d9ac979a8c35ca87228291fbdd9` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/theme/darklook/ThemeDarkLookScreen.kt | 788 | `cc8e18f3d025aa61216ef1e8f7044b1997afa3c7745e65b1fe014f1336183c95` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/theme/darklook/ThemeDarkLookState.kt | 502 | `46d6739468d4c8b69df1f1ec0b35ebff3cd4dc8b3f49df383827728a32555c76` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/theme/darklook/ThemeDarkLookVM.kt | 3757 | `ec3e5feff61914c4fd301197fc82c488e31267bd4a260d0438566450c130b0ed` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/theme/darklook/ThemeDarkLookView.kt | 4598 | `ce9440982d199097dad8362737c4f927b1d82c9626dd710844cdf58c37f96274` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/theme/settings/ThemeSettingsScreen.kt | 636 | `0d4799e0e6a9b044e4ed3c74558f0d8e3007e8e855698aeebf622e194fcb1364` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/theme/settings/ThemeSettingsState.kt | 468 | `5f9548d9f89e60e0f25fc23bf4cafab4b7534fac7f4b8b44b4964e7addbdf0dc` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/theme/settings/ThemeSettingsVM.kt | 3918 | `8052b9a7855569bc6edadbfb2cc043f3eaab887349d62c58cbcdf1d0117df5bf` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/theme/settings/ThemeSettingsView.kt | 7740 | `5ceb1031ce0f52f7d6839a80bd21da765d663c383d29237070075f87160abf7f` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/tor/optin/TorOptInScreen.kt | 568 | `97be9597eefa351197c2c862d1f193f82f52a66d8073b926aada6f204f2f2525` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/tor/optin/TorOptInState.kt | 175 | `e848d40d1fe57712c69508130d19dd7c438fa43fbf475f61cbc38a02fb320996` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/tor/optin/TorOptInVM.kt | 1018 | `f5207904195f3dcf00678a4081135ddb5883eb39f7270cc5e7e3212265f92e39` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/tor/optin/TorOptInView.kt | 3547 | `5ef222156e1c8e5a7964b9569e928de8575915d8325dae6682fe07d5ec30ba48` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/tor/settings/TorSettingsScreen.kt | 622 | `def83603cdac55d32491529afd6914b6b43a95a63524366b4b824bf7d523d892` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/tor/settings/TorSettingsState.kt | 191 | `7401a7b414baf0bff636bc7d6b85b8272c328dad078a0e720542cf6ebec2c5f5` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/tor/settings/TorSettingsVM.kt | 1429 | `79e72370e43a0c14ca5806fcae02c9bff026046e01f7b08803c55bc29662a3bf` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/tor/settings/TorSettingsView.kt | 3726 | `13b67ca6e1dc1a99043574a187b8c0e6561178b84d4dd09cf04010bc429131ef` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactiondetail/CommonTransactionDetailMapper.kt | 5553 | `c4d4e3c7268089edf18c8d7b005bbff136da18987a2815df9f998a4a6244ff8e` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactiondetail/Fixtures.kt | 4147 | `8a35ac28c1bbf6911d7e579c7230e75d90ff1e3e7ed24d52bf66c3dfd91d995e` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactiondetail/TransactionDetailHeader.kt | 5341 | `84379f673c4818705a94602fe8f8ac7cd0b90c5d50e64e7e1d123d043bdb92e7` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactiondetail/TransactionDetailScreen.kt | 1074 | `2758280e4325e41e2676521c0ddcef894ead3387250d17849cf5add5a925e2b1` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactiondetail/TransactionDetailState.kt | 769 | `bfadc4439626d7a64c660e779203fdc35a0c75e4461478715ee7679d00aeeb9b` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactiondetail/TransactionDetailVM.kt | 30091 | `fb0ce0fdb63e9344ad9b8742d0baa23c9df0458cf0090a24a8499ec773c18fb7` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactiondetail/TransactionDetailView.kt | 18051 | `55e36afcc7055ccc61de61011cef1eb90ebd050068c3b17965f0a4c3909e1894` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactiondetail/info/ReceiveShielded.kt | 4969 | `d2a2118355f5c9f8e8de1824e78323f7346056d7765233a403feea0e48da60c5` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactiondetail/info/ReceiveTransparent.kt | 4271 | `c7614514f9080f7daa2cd5cfdd7cf26744baa1de9a23392871cc1b48bbdaca62` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactiondetail/info/SendShielded.kt | 7226 | `bb5eed6360f6dd980b6bb407dc61b022f63573cc7e2c67b8937faa76b2f0f314` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactiondetail/info/SendSwap.kt | 9738 | `ab047b1473157d95e6dc64a17f8951072417c6f8d6e3c56e46a20a24fdafff34` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactiondetail/info/SendTransparent.kt | 6577 | `e0bb42887f58288250ce392da9fb9bf89a227c4864ded76d69f7b50f1538980f` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactiondetail/info/Shielding.kt | 4600 | `2f270adf4b916eed8d32d03adc5b85053d2bcd1065d744a41095786e468506c9` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactiondetail/info/TransactionDetailInfoState.kt | 3002 | `3fb6550e57acb2da175017571ffa354ec0ce5c30de723ad7131215012b722329` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactiondetail/infoitems/TransactionDetailInfoColumn.kt | 3953 | `c4dbf686c26fe7a06314fd3dbf2d3b424c5028aebb2b259055c1f7296f10e533` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactiondetail/infoitems/TransactionDetailInfoContainer.kt | 788 | `3601ff81aba98dcfd90058f6cc691790831dee66b2aa536c784e983db9fc646e` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactiondetail/infoitems/TransactionDetailInfoEmptyMemo.kt | 2379 | `6e36019b68b6bd59670b3af2b80191c5f8ee3535a43f2caecb61a55c427c0e03` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactiondetail/infoitems/TransactionDetailInfoMemo.kt | 11034 | `2898b613bbbb0a06aa72febc05de1c26ee1893a088ad7d0b06416a3d8bd46cc9` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactiondetail/infoitems/TransactionDetailInfoRow.kt | 6522 | `4a3240d2f241580e9842192b67e335ded7b0f50c5305a9000fcbada90c101e5a` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactiondetail/infoitems/TransactionDetailRowHeader.kt | 3858 | `fb785159afe5fd0be885432d8dbfba148335ae7651a297527cd50358bfb4e411` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactiondetail/infoitems/TransactionDetailSwapStatusRow.kt | 7032 | `84e8f24cff330825d8b17a82295ecd033d9ecdb0ac2f91f5948422bdad1daa73` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactionfilters/AndroidTransactionFilters.kt | 829 | `01d18e62c6f567ab5be7f617504be695c1540f68bc762360513dab4419206d8d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactionfilters/TransactionFiltersState.kt | 596 | `b6a7f04924c5ba108539c621f2e100c5b9ee3bd6d82c75d7a1ce0d3763074979` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactionfilters/TransactionFiltersView.kt | 7866 | `79749cbf5038be9ceb606deaf52817a5bd2ee9157b5bc87fe58ea81d890722c9` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactionfilters/fixture/TransactionFiltersStateFixture.kt | 2255 | `82091c77ad541423b697965e47022d221dbf25ca7100ca158c630c749122c36c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactionfilters/viewmodel/TransactionFiltersVM.kt | 6476 | `b9fdd4f42caef3043d21f74d937a93239e344af734cd0f0bbffcc120a48e523d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactionhistory/Activity.kt | 6838 | `00c2bb3fba4c8c0af1746bdae554cd7c3ac090c954c4d53f1e59ed0da8f5c4a6` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactionhistory/ActivityHistoryScreen.kt | 1038 | `553f91d8a100b08a9fc83d21821c874f0cdf1c809ef67a8c003986cfd3642b72` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactionhistory/ActivityHistoryState.kt | 1259 | `6f06718740e7e4b85643d3cf135feb588121c8fc3aa2f52ac27ee80b1c593fa6` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactionhistory/ActivityHistoryVM.kt | 10380 | `6bf961d89cb3e846037ea68fb2cce50393ec819945cfe5ec2128e9e4e2bd2aa7` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactionhistory/ActivityHistoryView.kt | 18842 | `9f61ee2ecf00f6bbbc49d3f27e1c469a91b25ad6360487f6151c4b311dc779de` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactionhistory/ActivityStateFixture.kt | 1271 | `00517aedf6b96de8c5ff4cd12b1cb19f28bb1ebd1fe4539dfe881e4a3a06827e` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactionhistory/widget/ActivityWidget.kt | 7544 | `bb2c1db4cb72065ca31ee785f523553ee9290d05717106755bd748639a76ce12` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactionhistory/widget/ActivityWidgetHeader.kt | 3260 | `7695068d873e14bdb7bb25245a3ec5edd6e6b945023d8c7a28e2bd12ba8ba3ce` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactionhistory/widget/ActivityWidgetState.kt | 668 | `9740126afbdb380ed9217c8ec0b73102409274e261e617d080d2c770ca5635ef` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactionhistory/widget/ActivityWidgetStateFixture.kt | 1021 | `28a94bcfe8935d8b00525f842d3730f5b6e57a073670739d1d016986ac542e92` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactionhistory/widget/ActivityWidgetVM.kt | 5361 | `b3cce6b212919f2ab0bbe068b1841e5f6bcbd1e550505a56083c80e39329a952` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactionnote/AndroidTransactionNote.kt | 1314 | `5a710d19d7bd35871d78a0f47871995bf2b8025749f714839c3f5257ce700c67` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactionnote/TransactionNote.kt | 165 | `b5a839f0f59e608abb82da3977e7600eb2ff6b40d73c9546c2ac71e39e9c58d4` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactionnote/model/TransactionNoteState.kt | 730 | `6bdca6d779b1c76d81ea7fcd2bad9d4d561f4a353c30d76cb1bd1cf9a2a1b80a` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactionnote/view/TransactionNoteView.kt | 8489 | `2ed41e98929230a294aa02b1c80ca7d77da36f879e01da2e43f1ffdc0f6f9555` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactionnote/viewmodel/TransactionNoteViewModel.kt | 6682 | `ac09fd4294fcf5bea841daee062cef7cd78c20712c491ca334a18baf9cf81d3a` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactionprogress/TransactionProgressScreen.kt | 734 | `ea54151006b8203e5cd9efdb64045b0b593161e377e9a369d937280440bc7aab` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactionprogress/TransactionProgressState.kt | 767 | `fe96cea629c536875617898b91077d1287f69ff5890215ab43dbf81378d4b9b4` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactionprogress/TransactionProgressTag.kt | 459 | `3a8069aac8695551fb5c3568c1b63f09abe6d4a368833ec0ce10681f05f62342` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactionprogress/TransactionProgressVM.kt | 20598 | `d73d7c17ea98daffb3d805696a3dc07d306ae824b011bef36eaa7aa21bdc3884` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/transactionprogress/TransactionProgressView.kt | 13656 | `4a95d64333a4a7f70e8e2d16f9962a3d8be820b6a1df5ce44c11b34fe19550a3` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/walletbackup/AndroidWalletBackup.kt | 769 | `bcba0854ea2150271a729b340237f1c7c960dad61c1ec283a7b5896b953b757e` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/walletbackup/WalletBackupState.kt | 832 | `edb5aa852aa72beac873c69a264a897339eac991acb34c6da80fa53fbe5a50b3` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/walletbackup/WalletBackupView.kt | 13000 | `2e6148371269e454608b7adb9ec884bdfe423a67aba1fc1a1c74d02962482b14` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/walletbackup/WalletBackupViewModel.kt | 7846 | `513ae546cea04a68bd47ca8c9d4edda4e44976c964a895fd43af6f0cd489c02a` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/warning/AndroidNotEnoughSpace.kt | 2781 | `169a0bbe6b836b205bd8d98f018b5f751907d2fde7982082b7e1a75cb877b8a5` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/warning/view/NotEnoughSpaceView.kt | 6136 | `567bbe8d22094598db3e751924c08d2a418b6052d7c3e8bbbb1d45474dacfe1d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/warning/viewmodel/StorageCheckViewModel.kt | 1384 | `536f961962b890855749160161f76665feb6b22e648c0c0ad568abfc070da91d` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/whatsnew/AndroidWhatsNew.kt | 847 | `9dbc173296c5f266e99b27ecf7420e85c674ec4f8023df19e7ccd80aae353c24` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/whatsnew/model/WhatsNewState.kt | 1400 | `d48833425c45b5daf0b514b1884dd7ba88f1f7aa64f865a49e5b0f62d16772ae` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/whatsnew/view/WhatsNewView.kt | 6663 | `fd240f5f367a124e3ba2e7b14810b551a3118ceaf396cd82a805b4032da0f2b9` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/screen/whatsnew/viewmodel/WhatsNewViewModel.kt | 1404 | `c42c4c997af47c9e4a418cc506fe9ea51c87b2a821e53425428a4fefd896e9f3` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/util/CloseableScopeHolder.kt | 971 | `34dd7fed427da6330705cea6dbc78f3826268d9a02510adec412e50bce8f59a7` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/util/CurrencyUtil.kt | 343 | `5af054e7c0bf3e28a4d7a0ce77cede6ac072dd732d12f7693d1097b0e03ad993` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/util/EmailUtil.kt | 4121 | `171ae35cd5b4f02f04535ce279abdab23db7d9c2eae4c623e31b15b712f7a82c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/util/FileShareUtil.kt | 6216 | `944fc7714b359ef4ead39d1269826cd8b36c21edb1dbdacf6efd928b8ff45f50` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/util/HttpStatusCodeExt.kt | 173 | `43669a030ff3684a4f47c1a529fec0e68d1ecf9b182875442e4c97cdb654d247` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/util/Loggable.kt | 688 | `77dbb92b818780084c656a1a2fd117cc1c35064d7d849d40e677d8832e1ccb64` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/util/PlayStoreUtil.kt | 996 | `196be3f3535679b23c913f9c5c4a7ae495f83ab4b0d9ca15469492634188e047` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/util/Quadruple.kt | 164 | `0bfca9cc985670a25a2ac6ab92957427f4fce9ec8574470204adf6dea8b60355` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/util/Quintuple.kt | 189 | `178fbefc151b26d4a6ef3e83b179887b7417a1f42ca3b75533b14eaf7a71c36e` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/ui/util/SettingsUtil.kt | 1222 | `23f6a755076a063ff6f24b51cec0172b04a9e71e913cd7af26751cfe0afa7a5c` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/work/SyncWorker.kt | 5726 | `2ad97a38f826e4e5d6081bb598c4e7cb0bde15c159668e5ccd4c78713c7ed615` | 0 |
| ui-lib/src/main/java/co/electriccoin/zcash/work/WorkIds.kt | 1402 | `c0182ef67442c3b10b3f5788ffce8a7c7c1f6fce6e5ce528c6586493273fdfdd` | 0 |
| ui-lib/src/store/java/co/electriccoin/zcash/ui/common/provider/CrashReportingStorageProviderImpl.kt | 422 | `3d9f2fcb10bedfc0354e5fbfff34c235238ae2c0d585236232d7e496851659b5` | 0 |
| ui-lib/src/store/java/co/electriccoin/zcash/ui/screen/scan/util/QrCodeAnalyzerImpl.kt | 4489 | `e287c47aa2c6e06db840df4e9fd5fdac94127044a99dace885f4dbb725f89618` | 0 |
