# Отчёт об аудите безопасности и постквантовой готовности

**Проект:** jade @ 2e8bb010d910 · Blockstream (Jade) — публичный репозиторий (пассивная проверка)
| | |
|---|---|
| Организация | QSI |
| Дата отчёта | 2026-12-28 15:04 UTC |
| Версия отчёта | 1 |
| Запуск аудита | 490ffa7c-b9c3-4d15-97e3-f313789d5f5f (Документальный аудит) |
| Версия анализатора | qsi-engine 1.61.0 |
| Профиль риска | Криптобиржа, кастодиан или кошелёк |
| SHA-256 содержимого | `8552f0c4b553b955c05d8117b4c7f89c63139b91c2cf1e9684d819f933b7e0ac` |
| Ключ подписи (отпечаток SHA-256 ключа Ed25519, затем ML-DSA-65, если он подписывает вместе с ним; подпись — отдельный файл report.sig.json) | `5b3cf9c9bd0fa54447e2b5dfa7a6bab569bd0c666fa46949599e5c348d17083e · ML-DSA-65 dbd4e297b3213d1d7577a565e76de14cc5ad0e409f1dc68291c67266fc95066a · SLH-DSA-SHA2-256s 6d1e94f1a2f2c7ceed060a843da4796a70d77a620ca38ecb63595b344dbfdbe5` |
> Отчёт содержит результаты автоматизированного и документального анализа в указанных границах. Он не является юридическим заключением, сертификацией или подтверждением соответствия какому-либо стандарту.

## 1. Резюме для руководства

- Критическая: **0**
- Высокая: **0**
- Средняя: **18**
- Низкая: **0**
- Информационная: **14**

- Подтверждённая техническая уязвимость: 2
- Известная уязвимая версия компонента: 6
- Подтверждённая ошибка конфигурации: 0
- Потенциальный криптографический риск: 0
- Долгосрочный постквантовый риск: 21
- Рекомендация по улучшению: 2
- Недостаточность данных: 1

Неравенство Моски (x + y > z): x = 10, y = 5, z = 8 → при этом сценарии миграция завершится слишком поздно. _z — плановое допущение профиля риска, а не прогноз. Публично известного криптографически значимого квантового компьютера сегодня не существует._

Проверка аналитика: подтверждено — 0, не применимо — 8, отклонено как ложные срабатывания — 0.

**Постквантовая зрелость: Уровень 0 из 4 — постквантовой криптографии нет.** Следующий шаг: Проведите инвентаризацию: где классическая криптография с открытым ключом защищает долгоживущие данные и ключи, и выберите первую миграцию — обычно гибридный обмен ключами TLS и обёрнутые ключи.

## 2. Область и границы проверки

Режим: Документальный аудит

Репозиторий: <https://github.com/Blockstream/Jade> @ `2e8bb010d9108b3b599317dbcd226300ee5c0557` — ссылки в доказательствах открывают строки на этом коммите.

759 файлов, всего 11134083 байт, редактирований: 8; список SHA-256 по файлам — в приложении C.

## 3. Методология

| Область | Статус | Количество | Примеры |
|---|---|---|---|
| certificates_and_keys | проверено | 14 | SECURITY.md: certificates/keys parsed; release/scripts/dev_fw_pub_key_A.pub: certificates/keys parsed; release/scripts/dev_fw_pub_key_B.pub: certificates/keys parsed |
| source_code | проверено | 715 | bootloader_components/bootloader_support/bootloader_flash/include/bootloader_flash.h: 73 lines scanned with 34 rule patterns and 547 registry patterns; bootloader_components/bootloader_support/bootloader_flash/include/bootloader_flash_config.h: 93 lines scanned with 34 rule patterns and 547 registry patterns; bootloader_components/bootloader_support/bootloader_flash/include/bootloader_flash_override.h: 130 lines scanned with 34 rule patterns and 547 registry patterns |
| secrets | проверено | 3 | libjade/selfcheck/descriptor.c: 1 redacted value(s) not reported (comments, test modules, fixture declarations, placeholders, values the source annotates as published, or hex values not bound to a secret name); components/libwally-core/upstream/src/swig_python/contrib/aes.py: value(s) at line(s) 12 (test_aes_cbc_ecdh), 15 (test_aes_cbc_ecdh) are declared inside a fixture and treated as test data, although the file itself is not test code; components/libwally-core/upstream/src/swig_python/contrib/aes.py: 2 redacted value(s) not reported (comments, test modules, fixture declarations, placeholders, values the source annotates as published, or hex values not bound to a secret name) |
| keys | проверено | 3 | release/scripts/dev_fw_signing_key_A.pem: private key block at line 1 is not reported: its path marks it as a non-production key ("dev"); release/scripts/dev_fw_signing_key_B.pem: private key block at line 1 is not reported: its path marks it as a non-production key ("dev"); release/scripts/dev_fw_signing_key_C.pem: private key block at line 1 is not reported: its path marks it as a non-production key ("dev") |
| dependencies | проверено | 7 | requirements.txt: 17 dependencies parsed (17 pinned); components/cUR/pyproject.toml: 0 dependencies parsed (0 pinned); components/libwally-core/upstream/contrib/requirements.txt: 7 dependencies parsed (0 pinned) |
| tls_configuration | проверено | 2 | pinserver/nginx.conf: nginx TLS directives parsed; pinserver/nginx.runit: nginx TLS directives parsed |
| entropy | проверено | 1 | random-number generation: 715 code files read with 1737 macro definitions from the tree and 16 build file(s); 0 ineffective guard(s), 0 weak random-bytes provider(s), 0 weak key-generation site(s) |
| mpc | проверено | 1 | Paillier in 1 file(s), 0 in a multi-party context; modulus proofs absent |
| key_storage | проверено | 1 | key settings with a fallback in the code: 0; decryption fallbacks: 0; derived nonces: 0; key columns: 0 (no KMS, HSM or vault service found); author warnings: 0 |
| size_limits | проверено | 1 | 4 place(s) in 3 of 576 file(s) fix the size of a signature or public key without naming its algorithm |
| osv_advisories | проверено | 1 | 187 pinned packages queried at OSV.dev; 7 affected (3 of them only in development or build dependencies) |
| bn254 | не проверено | 1 | the map of what rests on the BN254 curve is not part of a public report, whether or not the project uses the curve; it is made for the project itself and given to it on request |

_Длинные списки здесь сгруппированы; полный список по файлам — в JSON-версии отчёта, подписанной тем же ключом._

## 4. Проверенные и непроверенные активы

- bn254 — не проверено: the map of what rests on the BN254 curve is not part of a public report, whether or not the project uses the curve; it is made for the project itself and given to it on request

## 5. Краткое описание архитектуры

Static review of the source tree jade at 2e8bb010d9108b3b599317dbcd226300ee5c0557. 759 files analysed; of 1819 files, 673 are test, fuzzing, benchmark or example code and were left out, 386 are not read by any analyzer, 1 exceed the per-file limit and 0 did not fit the total limit. Files no analyzer reads include: ble_test_badkey.txt, ble_test_passkey.txt, release/.gitignore, .dockerignore, hardware/jade_v1/Jade_v1_schematics.PrjPcbStructure. 384 files in build-output or dependency-cache directories (.git, .hg, .venv, __pycache__, build, dist, node_modules, target, vendor, venv) were not read. 338 files come from directories a .gitmodules pins and are read as shipped source rather than skipped as a dependency cache: components/libwally-core/upstream (130), components/libwally-core/upstream/src/secp256k1 (129), components/cUR (55), pinserver (11). No requests were sent to the owner's systems.

## 6. Общая оценка состояния безопасности

- Ориентировочный индекс состояния: **100** / 100 — _Рассчитан по находкам в области проверки (подтверждённые и потенциальные проблемы, взвешенные по серьёзности). Ориентировочный; не сравним между аудитами с разной областью._
- Доля квантово-уязвимых элементов инвентаризации: 73.1%

## 7. Подробное описание находок

### QSI-2026-77596 — Квантово-уязвимый ключ RSA (4096-bit) в SECURITY.md

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Высокая
- Затронутый актив: `file:SECURITY.md#line 52`
- Источник данных: SECURITY.md
- Метод обнаружения: Разбор открытого ключа.
- Анализатор: certificates 1.61.0 · 2026-12-28 15:04 UTC
- Балл приоритета: 50.3 / 100
- CVSS v3.1: неприменимо

Найден открытый ключ RSA 4096-bit (строка 52).

**Возможные последствия.** Долгосрочный риск при появлении CRQC; для обмена ключами записанный трафик может быть расшифрован задним числом.

**Шаги воспроизведения.**

```
Откройте строка 52 в предоставленном файле SECURITY.md и изучите приведённые строки (см. доказательство).
```

**Подтверждающие доказательства.**

_key · SECURITY.md · line 52 · SHA-256 18fb5f0b9bd19412cb5c0404d29bd26dc62ba6e0ff99543463ebc0757b50ef09_

```
OpenPGP primary key: algorithm ID 1 (RSA) 4096-bit
```

_key · SECURITY.md · line 52 · SHA-256 484f2172c4dd53b29fd23e321304b308266950550fb37c83431470e8045649f0_

```
OpenPGP subkey: algorithm ID 1 (RSA) 4096-bit
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня.

**Рекомендация.** Внесите в инвентаризацию и запланируйте миграцию на ML-DSA (FIPS 204) там, где это подпись, или ML-KEM (FIPS 203) там, где это шифрование, — в гибридной форме, где это поддерживает экосистема.

**Повторная проверка.** Повторный аудит после миграции.

### QSI-2026-77607 — Квантово-уязвимый ключ RSA (3072-bit) в release/scripts/dev_fw_pub_key_A.pub

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Высокая
- Затронутый актив: `file:release/scripts/dev_fw_pub_key_A.pub#line 1`
- Источник данных: release/scripts/dev_fw_pub_key_A.pub
- Метод обнаружения: Разбор открытого ключа.
- Анализатор: certificates 1.61.0 · 2026-12-28 15:04 UTC
- Балл приоритета: 50.3 / 100
- CVSS v3.1: неприменимо

Найден открытый ключ RSA 3072-bit (строка 1).

**Возможные последствия.** Долгосрочный риск при появлении CRQC; для обмена ключами записанный трафик может быть расшифрован задним числом.

**Шаги воспроизведения.**

```
Откройте строка 1 в предоставленном файле release/scripts/dev_fw_pub_key_A.pub и изучите приведённые строки (см. доказательство).
```

**Подтверждающие доказательства.**

_key · release/scripts/dev_fw_pub_key_A.pub · line 1 · SHA-256 52a0aded6932261fc9c973a2a612f99bc4eaa602b4ac6c991be4b192ce07d277_

```
RSA public key, 3072-bit
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня.

**Рекомендация.** Внесите в инвентаризацию и запланируйте миграцию на ML-DSA (FIPS 204) там, где это подпись, или ML-KEM (FIPS 203) там, где это шифрование, — в гибридной форме, где это поддерживает экосистема.

**Повторная проверка.** Повторный аудит после миграции.

### QSI-2026-77608 — Квантово-уязвимый ключ RSA (3072-bit) в release/scripts/dev_fw_pub_key_B.pub

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Высокая
- Затронутый актив: `file:release/scripts/dev_fw_pub_key_B.pub#line 1`
- Источник данных: release/scripts/dev_fw_pub_key_B.pub
- Метод обнаружения: Разбор открытого ключа.
- Анализатор: certificates 1.61.0 · 2026-12-28 15:04 UTC
- Балл приоритета: 50.3 / 100
- CVSS v3.1: неприменимо

Найден открытый ключ RSA 3072-bit (строка 1).

**Возможные последствия.** Долгосрочный риск при появлении CRQC; для обмена ключами записанный трафик может быть расшифрован задним числом.

**Шаги воспроизведения.**

```
Откройте строка 1 в предоставленном файле release/scripts/dev_fw_pub_key_B.pub и изучите приведённые строки (см. доказательство).
```

**Подтверждающие доказательства.**

_key · release/scripts/dev_fw_pub_key_B.pub · line 1 · SHA-256 52a0aded6932261fc9c973a2a612f99bc4eaa602b4ac6c991be4b192ce07d277_

```
RSA public key, 3072-bit
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня.

**Рекомендация.** Внесите в инвентаризацию и запланируйте миграцию на ML-DSA (FIPS 204) там, где это подпись, или ML-KEM (FIPS 203) там, где это шифрование, — в гибридной форме, где это поддерживает экосистема.

**Повторная проверка.** Повторный аудит после миграции.

### QSI-2026-77609 — Квантово-уязвимый ключ RSA (3072-bit) в release/scripts/dev_fw_pub_key_C.pub

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Высокая
- Затронутый актив: `file:release/scripts/dev_fw_pub_key_C.pub#line 1`
- Источник данных: release/scripts/dev_fw_pub_key_C.pub
- Метод обнаружения: Разбор открытого ключа.
- Анализатор: certificates 1.61.0 · 2026-12-28 15:04 UTC
- Балл приоритета: 50.3 / 100
- CVSS v3.1: неприменимо

Найден открытый ключ RSA 3072-bit (строка 1).

**Возможные последствия.** Долгосрочный риск при появлении CRQC; для обмена ключами записанный трафик может быть расшифрован задним числом.

**Шаги воспроизведения.**

```
Откройте строка 1 в предоставленном файле release/scripts/dev_fw_pub_key_C.pub и изучите приведённые строки (см. доказательство).
```

**Подтверждающие доказательства.**

_key · release/scripts/dev_fw_pub_key_C.pub · line 1 · SHA-256 52a0aded6932261fc9c973a2a612f99bc4eaa602b4ac6c991be4b192ce07d277_

```
RSA public key, 3072-bit
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня.

**Рекомендация.** Внесите в инвентаризацию и запланируйте миграцию на ML-DSA (FIPS 204) там, где это подпись, или ML-KEM (FIPS 203) там, где это шифрование, — в гибридной форме, где это поддерживает экосистема.

**Повторная проверка.** Повторный аудит после миграции.

### QSI-2026-77610 — Квантово-уязвимый ключ RSA (3072-bit) в release/scripts/v2pk1.pub

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Высокая
- Затронутый актив: `file:release/scripts/v2pk1.pub#line 1`
- Источник данных: release/scripts/v2pk1.pub
- Метод обнаружения: Разбор открытого ключа.
- Анализатор: certificates 1.61.0 · 2026-12-28 15:04 UTC
- Балл приоритета: 50.3 / 100
- CVSS v3.1: неприменимо

Найден открытый ключ RSA 3072-bit (строка 1).

**Возможные последствия.** Долгосрочный риск при появлении CRQC; для обмена ключами записанный трафик может быть расшифрован задним числом.

**Шаги воспроизведения.**

```
Откройте строка 1 в предоставленном файле release/scripts/v2pk1.pub и изучите приведённые строки (см. доказательство).
```

**Подтверждающие доказательства.**

_key · release/scripts/v2pk1.pub · line 1 · SHA-256 52a0aded6932261fc9c973a2a612f99bc4eaa602b4ac6c991be4b192ce07d277_

```
RSA public key, 3072-bit
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня.

**Рекомендация.** Внесите в инвентаризацию и запланируйте миграцию на ML-DSA (FIPS 204) там, где это подпись, или ML-KEM (FIPS 203) там, где это шифрование, — в гибридной форме, где это поддерживает экосистема.

**Повторная проверка.** Повторный аудит после миграции.

### QSI-2026-77611 — Квантово-уязвимый ключ RSA (3072-bit) в release/scripts/v2pk2.pub

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Высокая
- Затронутый актив: `file:release/scripts/v2pk2.pub#line 1`
- Источник данных: release/scripts/v2pk2.pub
- Метод обнаружения: Разбор открытого ключа.
- Анализатор: certificates 1.61.0 · 2026-12-28 15:04 UTC
- Балл приоритета: 50.3 / 100
- CVSS v3.1: неприменимо

Найден открытый ключ RSA 3072-bit (строка 1).

**Возможные последствия.** Долгосрочный риск при появлении CRQC; для обмена ключами записанный трафик может быть расшифрован задним числом.

**Шаги воспроизведения.**

```
Откройте строка 1 в предоставленном файле release/scripts/v2pk2.pub и изучите приведённые строки (см. доказательство).
```

**Подтверждающие доказательства.**

_key · release/scripts/v2pk2.pub · line 1 · SHA-256 52a0aded6932261fc9c973a2a612f99bc4eaa602b4ac6c991be4b192ce07d277_

```
RSA public key, 3072-bit
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня.

**Рекомендация.** Внесите в инвентаризацию и запланируйте миграцию на ML-DSA (FIPS 204) там, где это подпись, или ML-KEM (FIPS 203) там, где это шифрование, — в гибридной форме, где это поддерживает экосистема.

**Повторная проверка.** Повторный аудит после миграции.

### QSI-2026-77612 — Квантово-уязвимый ключ RSA (3072-bit) в release/scripts/v2pk3.pub

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Высокая
- Затронутый актив: `file:release/scripts/v2pk3.pub#line 1`
- Источник данных: release/scripts/v2pk3.pub
- Метод обнаружения: Разбор открытого ключа.
- Анализатор: certificates 1.61.0 · 2026-12-28 15:04 UTC
- Балл приоритета: 50.3 / 100
- CVSS v3.1: неприменимо

Найден открытый ключ RSA 3072-bit (строка 1).

**Возможные последствия.** Долгосрочный риск при появлении CRQC; для обмена ключами записанный трафик может быть расшифрован задним числом.

**Шаги воспроизведения.**

```
Откройте строка 1 в предоставленном файле release/scripts/v2pk3.pub и изучите приведённые строки (см. доказательство).
```

**Подтверждающие доказательства.**

_key · release/scripts/v2pk3.pub · line 1 · SHA-256 52a0aded6932261fc9c973a2a612f99bc4eaa602b4ac6c991be4b192ce07d277_

```
RSA public key, 3072-bit
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня.

**Рекомендация.** Внесите в инвентаризацию и запланируйте миграцию на ML-DSA (FIPS 204) там, где это подпись, или ML-KEM (FIPS 203) там, где это шифрование, — в гибридной форме, где это поддерживает экосистема.

**Повторная проверка.** Повторный аудит после миграции.

### QSI-2026-77613 — Квантово-уязвимый ключ RSA (3072-bit) в release/scripts/v2pkdev.pub

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Высокая
- Затронутый актив: `file:release/scripts/v2pkdev.pub#line 1`
- Источник данных: release/scripts/v2pkdev.pub
- Метод обнаружения: Разбор открытого ключа.
- Анализатор: certificates 1.61.0 · 2026-12-28 15:04 UTC
- Балл приоритета: 50.3 / 100
- CVSS v3.1: неприменимо

Найден открытый ключ RSA 3072-bit (строка 1).

**Возможные последствия.** Долгосрочный риск при появлении CRQC; для обмена ключами записанный трафик может быть расшифрован задним числом.

**Шаги воспроизведения.**

```
Откройте строка 1 в предоставленном файле release/scripts/v2pkdev.pub и изучите приведённые строки (см. доказательство).
```

**Подтверждающие доказательства.**

_key · release/scripts/v2pkdev.pub · line 1 · SHA-256 52a0aded6932261fc9c973a2a612f99bc4eaa602b4ac6c991be4b192ce07d277_

```
RSA public key, 3072-bit
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня.

**Рекомендация.** Внесите в инвентаризацию и запланируйте миграцию на ML-DSA (FIPS 204) там, где это подпись, или ML-KEM (FIPS 203) там, где это шифрование, — в гибридной форме, где это поддерживает экосистема.

**Повторная проверка.** Повторный аудит после миграции.

### QSI-2026-77597 — Квантово-уязвимый ECDSA: проверка прошивки и загрузки (корень доверия) (2 файл(ов))

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя · _предварительно — требует дополнительной проверки_
- Затронутый актив: `source-code:ECDSA:root_of_trust`
- Источник данных: bootloader_components/bootloader_support/src/secure_boot_v1/secure_boot_signatures_app.c
- Метод обнаружения: Сопоставление регулярных выражений с криптографическими API; роль определяется по словам в путях, именам охватывающих функций и строкам рядом с совпадениями.
- Анализатор: source_code 1.61.0 · 2026-12-28 15:04 UTC
- Балл приоритета: 36.9 / 100
- CVSS v3.1: неприменимо

2 упоминаний ECDSA в 2 файл(ах), например bootloader_components/bootloader_support/src/secure_boot_v1/secure_boot_signatures_app.c:118. Роль по путям, именам функций и соседнему коду: проверка прошивки и загрузки (корень доверия). Эти открытые ключи зашиты в загрузчик или устройство: с криптографически значимым квантовым компьютером (CRQC) злоумышленник подделает подпись прошивки, а замена ключей требует обновления загрузчика на устройствах в поле.

**Возможные последствия.** Долгосрочный риск зависит от назначения: подписи (подлинность до миграции) или обмен ключами/шифрование (ретроспективная расшифровка записанных данных).

**Шаги воспроизведения.**

```
Откройте bootloader_components/bootloader_support/src/secure_boot_v1/secure_boot_signatures_app.c:118 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [bootloader_components/bootloader_support/src/secure_boot_v1/secure_boot_signatures_app.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/bootloader_components/bootloader_support/src/secure_boot_v1/secure_boot_signatures_app.c#L118) · line 118 · SHA-256 a4da63c83511cb381a5e58d21cdac2b5437c54d9eba5d14925b80671a41cc707_

```
  117 | 
  118 |     ret = mbedtls_ecdsa_verify(&ecdsa_context.MBEDTLS_PRIVATE(grp), image_digest, ESP_SECURE_BOOT_DIGEST_LEN, &ecdsa_context.MBEDTLS_PRIVATE(Q), &r, &s);
  119 |     ESP_LOGD(TAG, "Verification result %d", ret);
```

_file_excerpt · [bootloader_components/bootloader_support/src/secure_boot_v2/secure_boot_ecdsa_signature.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/bootloader_components/bootloader_support/src/secure_boot_v2/secure_boot_ecdsa_signature.c#L112) · line 112 · SHA-256 627da10f5178db6bf0c872718e69dabf983888aafbc0d485ff32e09bb0d59e4b_

```
  111 | 
  112 |     ret = mbedtls_ecdsa_verify(&ecdsa_context.MBEDTLS_PRIVATE(grp), image_digest, ESP_SECURE_BOOT_DIGEST_LEN, &ecdsa_context.MBEDTLS_PRIVATE(Q), &r, &s);
  113 | 
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня. Эвристическое сопоставление шаблонов в исходном тексте без анализа потоков данных. Контекст использования (влияет ли на безопасность) требует ручного подтверждения; находка предварительная.

**Рекомендация.** Запланируйте гибридную подпись прошивки (классическая плюс ML-DSA или SLH-DSA, обе обязательны) и способ доставить новые ключи обновлением загрузчика.

**Повторная проверка.** Повторите инвентаризацию после рефакторинга.

### QSI-2026-77598 — Квантово-уязвимый RSA: проверка прошивки и загрузки (корень доверия) (1 файл(ов))

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя · _предварительно — требует дополнительной проверки_
- Затронутый актив: `source-code:RSA:root_of_trust`
- Источник данных: bootloader_components/bootloader_support/src/secure_boot_v2/secure_boot_rsa_signature.c
- Метод обнаружения: Сопоставление регулярных выражений с криптографическими API; роль определяется по словам в путях, именам охватывающих функций и строкам рядом с совпадениями.
- Анализатор: source_code 1.61.0 · 2026-12-28 15:04 UTC
- Балл приоритета: 36.9 / 100
- CVSS v3.1: неприменимо

13 упоминаний RSA в 1 файл(ах), например bootloader_components/bootloader_support/src/secure_boot_v2/secure_boot_rsa_signature.c:26. Роль по путям, именам функций и соседнему коду: проверка прошивки и загрузки (корень доверия). Эти открытые ключи зашиты в загрузчик или устройство: с криптографически значимым квантовым компьютером (CRQC) злоумышленник подделает подпись прошивки, а замена ключей требует обновления загрузчика на устройствах в поле.

**Возможные последствия.** Долгосрочный риск зависит от назначения: подписи (подлинность до миграции) или обмен ключами/шифрование (ретроспективная расшифровка записанных данных).

**Шаги воспроизведения.**

```
Откройте bootloader_components/bootloader_support/src/secure_boot_v2/secure_boot_rsa_signature.c:26 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [bootloader_components/bootloader_support/src/secure_boot_v2/secure_boot_rsa_signature.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/bootloader_components/bootloader_support/src/secure_boot_v2/secure_boot_rsa_signature.c#L26) · line 26 · SHA-256 07a3b9a2a4b3210e62b4cfd43ea7623de12c3654d921256fa9fd5cb22544ef76_

```
   25 |     int ret = 0;
   26 |     mbedtls_rsa_context pk;
   27 |     mbedtls_entropy_context entropy;
```

_file_excerpt · [bootloader_components/bootloader_support/src/secure_boot_v2/secure_boot_rsa_signature.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/bootloader_components/bootloader_support/src/secure_boot_v2/secure_boot_rsa_signature.c#L56) · line 56 · SHA-256 bfda4b7c4b176a248fc05f7fa5fc5f528416f20ca19fef3b5210db92a93e92b1_

```
   55 |     };
   56 |     mbedtls_rsa_init(&pk);
   57 |     mbedtls_rsa_set_padding(&pk,MBEDTLS_RSA_PKCS_V21, MBEDTLS_MD_SHA256);
```

_file_excerpt · [bootloader_components/bootloader_support/src/secure_boot_v2/secure_boot_rsa_signature.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/bootloader_components/bootloader_support/src/secure_boot_v2/secure_boot_rsa_signature.c#L57) · line 57 · SHA-256 fb0254d7a02d32445f596f15614491f690c98a0a9f78e9c36a839081f26235c7_

```
   56 |     mbedtls_rsa_init(&pk);
   57 |     mbedtls_rsa_set_padding(&pk,MBEDTLS_RSA_PKCS_V21, MBEDTLS_MD_SHA256);
   58 |     ret = mbedtls_rsa_import(&pk, &N, NULL, NULL, NULL, &e);
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня. Эвристическое сопоставление шаблонов в исходном тексте без анализа потоков данных. Контекст использования (влияет ли на безопасность) требует ручного подтверждения; находка предварительная.

**Рекомендация.** Запланируйте гибридную подпись прошивки (классическая плюс ML-DSA или SLH-DSA, обе обязательны) и способ доставить новые ключи обновлением загрузчика.

**Повторная проверка.** Повторите инвентаризацию после рефакторинга.

### QSI-2026-77603 — Квантово-уязвимый ECDH: обёртка ключей и шифрование данных (3 файл(ов))

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя · _предварительно — требует дополнительной проверки_
- Затронутый актив: `source-code:ECDH:key_wrapping`
- Источник данных: main/process/pinclient.c
- Метод обнаружения: Сопоставление регулярных выражений с криптографическими API; роль определяется по словам в путях, именам охватывающих функций и строкам рядом с совпадениями.
- Анализатор: source_code 1.61.0 · 2026-12-28 15:04 UTC
- Балл приоритета: 36.9 / 100
- CVSS v3.1: неприменимо

6 упоминаний ECDH в 3 файл(ах), например main/process/pinclient.c:218. Роль по путям, именам функций и соседнему коду: обёртка ключей и шифрование данных. Кто скопирует сейчас ключи или данные, зашифрованные на эти открытые ключи, — из хранилища или по пути, — расшифрует их, когда появится CRQC («собери сейчас — расшифруй потом»).

**Возможные последствия.** Долгосрочный риск зависит от назначения: подписи (подлинность до миграции) или обмен ключами/шифрование (ретроспективная расшифровка записанных данных).

**Шаги воспроизведения.**

```
Откройте main/process/pinclient.c:218 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [main/process/pinclient.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/main/process/pinclient.c#L218) · line 218 · SHA-256 0cca7aae0b20856751822e30c3e477870f67bde18f5d2dfda5c8b64182b59afa_

```
  217 |     get_random(iv, sizeof(iv));
  218 |     const int wret = wally_aes_cbc_with_ecdh_key(pinkeys->privkey, sizeof(pinkeys->privkey), iv, sizeof(iv), cleartext,
  219 |         cleartext_len, pinkeys->ske, sizeof(pinkeys->ske), LABEL_ORACLE_REQUEST, sizeof(LABEL_ORACLE_REQUEST),
```

_file_excerpt · [main/process/pinclient.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/main/process/pinclient.c#L245) · line 245 · SHA-256 2935cc5cb7ea338727d97071d22aee34ba7591f46cb62c64d6f6e31f9df9b4fb_

```
  244 |     size_t written = 0;
  245 |     if (wally_aes_cbc_with_ecdh_key(pinkeys->privkey, sizeof(pinkeys->privkey), NULL, 0, encrypted, encrypted_len,
  246 |             pinkeys->ske, sizeof(pinkeys->ske), LABEL_ORACLE_RESPONSE, sizeof(LABEL_ORACLE_RESPONSE), AES_FLAG_DECRYPT,
```

_file_excerpt · [components/libwally-core/upstream/include/wally_crypto.h](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/components/libwally-core/upstream/include/wally_crypto.h#L876) · line 876 · SHA-256 fa474175c51ecfad7a6e44cce0c824ca70b84744e540fd29662cf408a1c80d09_

```
  875 |  */
  876 | WALLY_CORE_API int wally_ecdh(
  877 |     const unsigned char *pub_key,
```

_file_excerpt · [components/libwally-core/upstream/include/wally_crypto.h](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/components/libwally-core/upstream/include/wally_crypto.h#L998) · line 998 · SHA-256 a38369d2d6499f020ac8522344598e903216778c592b79107a224afca8660314_

```
  997 |  */
  998 | WALLY_CORE_API int wally_aes_cbc_with_ecdh_key(
  999 |     const unsigned char *priv_key,
```

_file_excerpt · [components/libwally-core/upstream/src/aes.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/components/libwally-core/upstream/src/aes.c#L264) · line 264 · SHA-256 3a7248295a661ed191080266becc0c12dd77c2bb2dfcfdf027f9871af778b85d_

```
  263 | 
  264 | int wally_aes_cbc_with_ecdh_key(
  265 |     const unsigned char *priv_key, size_t priv_key_len,
```

_file_excerpt · [components/libwally-core/upstream/src/aes.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/components/libwally-core/upstream/src/aes.c#L307) · line 307 · SHA-256 52eefa65a41f946b920e28c1461e5b64fcb2c79a2491a961c18eb141ab7ad078_

```
  306 |     /* Shared secret is ECDH(their pubkey, our private key) */
  307 |     ret = wally_ecdh(pub_key, pub_key_len, priv_key, priv_key_len,
  308 |                      secret, sizeof(secret));
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня. Эвристическое сопоставление шаблонов в исходном тексте без анализа потоков данных. Контекст использования (влияет ли на безопасность) требует ручного подтверждения; находка предварительная.

**Рекомендация.** Шифруйте на ML-KEM или гибридный KEM (X25519 + ML-KEM-768) и переоберните хранимые ключи, если они есть; для данных, которые уже могли скопировать, нужна отдельная оценка.

**Повторная проверка.** Повторите инвентаризацию после рефакторинга.

### QSI-2026-77605 — Квантово-уязвимый ECDSA: подпись транзакций и сообщений (40 файл(ов))

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя · _предварительно — требует дополнительной проверки_
- Затронутый актив: `source-code:ECDSA:transaction_signing`
- Источник данных: main/wallet.c
- Метод обнаружения: Сопоставление регулярных выражений с криптографическими API; роль определяется по словам в путях, именам охватывающих функций и строкам рядом с совпадениями.
- Анализатор: source_code 1.61.0 · 2026-12-28 15:04 UTC
- Балл приоритета: 35.6 / 100
- CVSS v3.1: неприменимо

158 упоминаний ECDSA в 40 файл(ах), например main/wallet.c:1139. Роль по путям, именам функций и соседнему коду: подпись транзакций и сообщений. CRQC восстанавливает закрытый ключ по уже известному открытому (в блокчейне после первой траты, при повторном использовании адреса): средствам и подтверждениям под этими ключами нужен путь миграции.

**Возможные последствия.** Долгосрочный риск зависит от назначения: подписи (подлинность до миграции) или обмен ключами/шифрование (ретроспективная расшифровка записанных данных).

**Шаги воспроизведения.**

```
Откройте main/wallet.c:1139 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [main/wallet.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/main/wallet.c#L1139) · line 1139 · SHA-256 cd984c1e85e17222857c882ca1f78c18cb9faec11b145e91183051d61d9ee327_

```
 1138 |     const int wret = wally_ae_signer_commit_from_bytes(privkey, sizeof(privkey), signature_hash, signature_hash_len,
 1139 |         commitment, commitment_len, EC_FLAG_ECDSA, output, output_len);
 1140 |     SENSITIVE_POP(privkey);
```

_file_excerpt · [main/wallet.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/main/wallet.c#L1179) · line 1179 · SHA-256 5639f8a46c8342dc798fdcb93cef3b527a2e4d26b1bdc9418fe92c12251550a6_

```
 1178 |         wret = wally_ae_sig_from_bytes(privkey, sizeof(privkey), input_data->signature_hash,
 1179 |             sizeof(input_data->signature_hash), ae_host_entropy, ae_host_entropy_len, EC_FLAG_ECDSA, signature,
 1180 |             sizeof(signature));
```

_file_excerpt · [main/wallet.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/main/wallet.c#L1191) · line 1191 · SHA-256 17456a0eb0a0125d2e2597ad2940eac31f9b0948be8a415204693ba94c33281f_

```
 1190 |             signing_key = privkey;
 1191 |             flags = EC_FLAG_ECDSA | EC_FLAG_GRIND_R;
 1192 |         } else {
```

_file_excerpt · [components/libwally-core/upstream/setup.py](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/components/libwally-core/upstream/setup.py#L58) · line 58 · SHA-256 faf6a0cba5f30b003359e096b202e6312b83d259b06c8c18493fc02a13b16467_

```
   57 | 
   58 | if (USE_LIB == 'no' or not PKG_SECP256K1) and not os.path.exists('src/secp256k1/Makefile.am'):
   59 |     # Sync libsecp256k1-zkp (only if needed)
```

_file_excerpt · [components/libwally-core/upstream/setup.py](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/components/libwally-core/upstream/setup.py#L75) · line 75 · SHA-256 07224e44121568888046b6db0a64d8c77d33d1715e2c4c0e03b44ebbcca10b36_

```
   74 | if PKG_SECP256K1:
   75 |     CONFIGURE_ARGS += ['--with-system-secp256k1=' + PKG_SECP256K1]
   76 | 
```

_file_excerpt · [components/libwally-core/upstream/setup.py](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/components/libwally-core/upstream/setup.py#L132) · line 132 · SHA-256 790764e66fa46e6f76061b300ae744943186e2a604de2f62962c3fae53c69b3b_

```
  131 |         './src/ccan',
  132 |         './src/secp256k1/include',
  133 |     ]
```

_file_excerpt · [components/libwally-core/upstream/src/anti_exfil.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/components/libwally-core/upstream/src/anti_exfil.c#L17) · line 17 · SHA-256 ca978913b4be378a9c0f913f861a82dccf092200d111cf381d2c45a1df69b2a2_

```
   16 |     if (!entropy || entropy_len != WALLY_S2C_DATA_LEN ||
   17 |         flags != EC_FLAG_ECDSA ||
   18 |         !bytes_out || len != WALLY_HOST_COMMITMENT_LEN)
```

_file_excerpt · [components/libwally-core/upstream/src/anti_exfil.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/components/libwally-core/upstream/src/anti_exfil.c#L47) · line 47 · SHA-256 97a4690693ca7d2991ecac4b603b8cb0a2727624974700ff3807186cf3fc18d8_

```
   46 |         !commitment || commitment_len != WALLY_HOST_COMMITMENT_LEN ||
   47 |         flags != EC_FLAG_ECDSA ||
   48 |         !s2c_opening_out || s2c_opening_out_len != WALLY_S2C_OPENING_LEN)
```

_file_excerpt · [components/libwally-core/upstream/src/anti_exfil.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/components/libwally-core/upstream/src/anti_exfil.c#L72) · line 72 · SHA-256 38a6257c59bd1576fcad77de26a0b8b07e8d637f0457829ebd386222ffc20554_

```
   71 | {
   72 |     secp256k1_ecdsa_signature sig_secp;
   73 |     const secp256k1_context *ctx = secp_ctx();
```

_file_excerpt · [components/libwally-core/upstream/src/psbt.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/components/libwally-core/upstream/src/psbt.c#L4900) · line 4900 · SHA-256 67a98b153f3750d2d5bda91413957585af54fc455599a676aea2f61717f005c8_

```
 4899 |         wally_memcpy(signing_key, hdkey->priv_key + 1, EC_PRIVATE_KEY_LEN);
 4900 |         flags = EC_FLAG_ECDSA | (flags & EC_FLAG_GRIND_R);
 4901 |     } else {
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня. Эвристическое сопоставление шаблонов в исходном тексте без анализа потоков данных. Контекст использования (влияет ли на безопасность) требует ручного подтверждения; находка предварительная.

**Рекомендация.** Следите за постквантовыми планами каждой сети, не используйте открытые ключи повторно и держите подписание готовым к постквантовым схемам по мере их принятия сетями.

**Повторная проверка.** Повторите инвентаризацию после рефакторинга.

### QSI-2026-77606 — Квантово-уязвимый Schnorr (BIP-340): подпись транзакций и сообщений (8 файл(ов))

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя · _предварительно — требует дополнительной проверки_
- Затронутый актив: `source-code:Schnorr (BIP-340):transaction_signing`
- Источник данных: main/wallet.c
- Метод обнаружения: Сопоставление регулярных выражений с криптографическими API; роль определяется по словам в путях, именам охватывающих функций и строкам рядом с совпадениями.
- Анализатор: source_code 1.61.0 · 2026-12-28 15:04 UTC
- Балл приоритета: 35.6 / 100
- CVSS v3.1: неприменимо

41 упоминаний Schnorr (BIP-340) в 8 файл(ах), например main/wallet.c:1198. Роль по путям, именам функций и соседнему коду: подпись транзакций и сообщений. CRQC восстанавливает закрытый ключ по уже известному открытому (в блокчейне после первой траты, при повторном использовании адреса): средствам и подтверждениям под этими ключами нужен путь миграции.

**Возможные последствия.** Долгосрочный риск зависит от назначения: подписи (подлинность до миграции) или обмен ключами/шифрование (ретроспективная расшифровка записанных данных).

**Шаги воспроизведения.**

```
Откройте main/wallet.c:1198 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [main/wallet.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/main/wallet.c#L1198) · line 1198 · SHA-256 4bc06448966e8004a6c5c24cab43fd11dfec3d2286a9dfcdc52fd98478074dd9_

```
 1197 |                 = wally_ec_private_key_bip341_tweak(privkey, sizeof(privkey), NULL, 0, flags, tweaked, sizeof(tweaked));
 1198 |             flags |= EC_FLAG_SCHNORR; // Update for signing below
 1199 |         }
```

_file_excerpt · [components/libwally-core/upstream/src/psbt.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/components/libwally-core/upstream/src/psbt.c#L4915) · line 4915 · SHA-256 464595f5530d289009a6b8b2bfd631861137f0a6af4c0f606e1d02fb74130ad7_

```
 4914 |         /* Only Elements flag is relevant */
 4915 |         flags = EC_FLAG_SCHNORR | (flags & EC_FLAG_ELEMENTS);
 4916 |     }
```

_file_excerpt · [components/libwally-core/upstream/src/psbt.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/components/libwally-core/upstream/src/psbt.c#L4930) · line 4930 · SHA-256 af07141473c7700e6d48b8ac6608233d7d7602dc88d1345ffefbca6f853de03f_

```
 4929 |     if (ret == WALLY_OK) {
 4930 |         if (flags & EC_FLAG_SCHNORR) {
 4931 |             /* Add sighash byte (if needed) and store */
```

_file_excerpt · [components/libwally-core/upstream/src/secp256k1/include/secp256k1_schnorrsig.h](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/components/libwally-core/upstream/src/secp256k1/include/secp256k1_schnorrsig.h#L82) · line 82 · SHA-256 6aae3b20f8f8b503597acb97fe491246b6777b5a9660b8a41542605d18aab6f4_

```
   81 |  */
   82 | typedef struct secp256k1_schnorrsig_extraparams {
   83 |     unsigned char magic[4];
```

_file_excerpt · [components/libwally-core/upstream/src/secp256k1/include/secp256k1_schnorrsig.h](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/components/libwally-core/upstream/src/secp256k1/include/secp256k1_schnorrsig.h#L86) · line 86 · SHA-256 43d5f6045ac4e6b23daf11fd6c10022dca16ca76afd775c3ee898ddbef44d5bd_

```
   85 |     void *ndata;
   86 | } secp256k1_schnorrsig_extraparams;
   87 | 
```

_file_excerpt · [components/libwally-core/upstream/src/secp256k1/include/secp256k1_schnorrsig.h](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/components/libwally-core/upstream/src/secp256k1/include/secp256k1_schnorrsig.h#L119) · line 119 · SHA-256 1e555d327421285c8a81345e58876f5f2f017571adb2f2168aafc7c44770594c_

```
  118 |  */
  119 | SECP256K1_API int secp256k1_schnorrsig_sign32(
  120 |     const secp256k1_context *ctx,
```

_file_excerpt · [components/libwally-core/upstream/src/secp256k1/include/secp256k1_schnorrsig_halfagg.h](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/components/libwally-core/upstream/src/secp256k1/include/secp256k1_schnorrsig_halfagg.h#L43) · line 43 · SHA-256 b3d54ae6f144846b9769cfe141d006f33bf49fa9572bafb7307c2ade17fd95eb_

```
   42 |  */
   43 | SECP256K1_API int secp256k1_schnorrsig_inc_aggregate(
   44 |     const secp256k1_context *ctx,
```

_file_excerpt · [components/libwally-core/upstream/src/secp256k1/include/secp256k1_schnorrsig_halfagg.h](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/components/libwally-core/upstream/src/secp256k1/include/secp256k1_schnorrsig_halfagg.h#L70) · line 70 · SHA-256 be378be4953e3b3d2e2b5a4ddab26874bc43e6f72392495b730cac093c057a7a_

```
   69 |  */
   70 | SECP256K1_API int secp256k1_schnorrsig_aggregate(
   71 |     const secp256k1_context *ctx,
```

_file_excerpt · [components/libwally-core/upstream/src/secp256k1/include/secp256k1_schnorrsig_halfagg.h](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/components/libwally-core/upstream/src/secp256k1/include/secp256k1_schnorrsig_halfagg.h#L94) · line 94 · SHA-256 b10de912dd2b9f3e510c8fe909f0b6db3a25cde95edbbe0af55b109a33026fce_

```
   93 |  */
   94 | SECP256K1_API SECP256K1_WARN_UNUSED_RESULT int secp256k1_schnorrsig_aggverify(
   95 |     const secp256k1_context *ctx,
```

_file_excerpt · [components/libwally-core/upstream/src/secp256k1/src/modules/musig/session_impl.h](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/components/libwally-core/upstream/src/secp256k1/src/modules/musig/session_impl.h#L595) · line 595 · SHA-256 518d3973cd11941e5332579b0be9a21372be1dba73b1ec9fa63e31bf9141dca6_

```
  594 |     secp256k1_musig_nonce_process_internal(ctx, &session_i.fin_nonce_parity, fin_nonce, &session_i.noncecoef, aggnonce_pts, agg_pk32, msg32);
  595 |     secp256k1_schnorrsig_challenge(&ctx->hash_ctx, &session_i.challenge, fin_nonce, msg32, 32, agg_pk32);
  596 | 
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня. Эвристическое сопоставление шаблонов в исходном тексте без анализа потоков данных. Контекст использования (влияет ли на безопасность) требует ручного подтверждения; находка предварительная.

**Рекомендация.** Следите за постквантовыми планами каждой сети, не используйте открытые ключи повторно и держите подписание готовым к постквантовым схемам по мере их принятия сетями.

**Повторная проверка.** Повторите инвентаризацию после рефакторинга.

### QSI-2026-77599 — Квантово-уязвимый RSA: аутентификация и идентификация (сертификаты, токены, аттестация устройств) (2 файл(ов))

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя · _предварительно — требует дополнительной проверки_
- Затронутый актив: `source-code:RSA:authentication`
- Источник данных: jade_attest.py
- Метод обнаружения: Сопоставление регулярных выражений с криптографическими API; роль определяется по словам в путях, именам охватывающих функций и строкам рядом с совпадениями.
- Анализатор: source_code 1.61.0 · 2026-12-28 15:04 UTC
- Балл приоритета: 34.2 / 100
- CVSS v3.1: неприменимо

10 упоминаний RSA в 2 файл(ах), например jade_attest.py:41. Роль по путям, именам функций и соседнему коду: аутентификация и идентификация (сертификаты, токены, аттестация устройств). Краткоживущая аутентификация безопасна до появления CRQC; долгоживущим идентификаторам (аттестация устройств, ключи УЦ и SSH) план нужен раньше.

**Возможные последствия.** Долгосрочный риск зависит от назначения: подписи (подлинность до миграции) или обмен ключами/шифрование (ретроспективная расшифровка записанных данных).

**Шаги воспроизведения.**

```
Откройте jade_attest.py:41 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [jade_attest.py](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/jade_attest.py#L41) · line 41 · SHA-256 864f2c726fc870e492b863bfd3c6e711eeb751ab71c28745a70fb92d9fb1e301_

```
   40 |     with open(filename, 'rb') as f:
   41 |         return RSA.import_key(f.read())
   42 | 
```

_file_excerpt · [jade_attest.py](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/jade_attest.py#L51) · line 51 · SHA-256 f27a8f01ad890716e8bcded04b7036144b00124e0daf2429a8b240819c95efbf_

```
   50 |     logger.info('Verifying challenge signature')
   51 |     public_key = RSA.import_key(attest_rslt['pubkey_pem'])
   52 |     challenge_hash = SHA256.new(challenge)
```

_file_excerpt · [jade_attest.py](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/jade_attest.py#L53) · line 53 · SHA-256 abfb1e9234abd8cbf300f4b65abc66bf1a60bdfe98d5bb51cc907a3202da5284_

```
   52 |     challenge_hash = SHA256.new(challenge)
   53 |     pkcs1_15.new(public_key).verify(challenge_hash, attest_rslt['signature'])
   54 | 
```

_file_excerpt · [main/attestation/attestation.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/main/attestation/attestation.c#L229) · line 229 · SHA-256 cf69761ce5981620d60fdf02fdef2dd7413b78b904409df3a5ede4579c6df5e8_

```
  228 | 
  229 |     JADE_ZERO_VERIFY(mbedtls_rsa_complete(mbedtls_pk_rsa(*pk)));
  230 | 
```

_file_excerpt · [main/attestation/attestation.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/main/attestation/attestation.c#L414) · line 414 · SHA-256 0f21f4bd17a7ca5a406f3a5db3d8bc2aa2e90315f774fe76a81f8e07c7ccca74_

```
  413 | 
  414 | static void rsa_ctx_to_ds_params(mbedtls_rsa_context* rsa, esp_ds_p_data_t* params)
  415 | {
```

_file_excerpt · [main/attestation/attestation.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/main/attestation/attestation.c#L422) · line 422 · SHA-256 e894f584d3c5e566f948facd4257e9e0234a4a13d6af5e7ca36328dc4bae1834_

```
  421 |     mbedtls_mpi_init(&D);
  422 |     JADE_ZERO_VERIFY(mbedtls_rsa_export(rsa, &N, NULL, NULL, &D, NULL));
  423 | 
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня. Эвристическое сопоставление шаблонов в исходном тексте без анализа потоков данных. Контекст использования (влияет ли на безопасность) требует ручного подтверждения; находка предварительная.

**Рекомендация.** Делайте учётные данные краткоживущими и планируйте сертификаты, токены и ключи ML-DSA по мере поддержки в экосистеме.

**Повторная проверка.** Повторите инвентаризацию после рефакторинга.

### QSI-2026-77600 — Квантово-уязвимый ECDSA: аутентификация и идентификация (сертификаты, токены, аттестация устройств) (1 файл(ов))

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя · _предварительно — требует дополнительной проверки_
- Затронутый актив: `source-code:ECDSA:authentication`
- Источник данных: main/identity.c
- Метод обнаружения: Сопоставление регулярных выражений с криптографическими API; роль определяется по словам в путях, именам охватывающих функций и строкам рядом с совпадениями.
- Анализатор: source_code 1.61.0 · 2026-12-28 15:04 UTC
- Балл приоритета: 34.2 / 100
- CVSS v3.1: неприменимо

3 упоминаний ECDSA в 1 файл(ах), например main/identity.c:251. Роль по путям, именам функций и соседнему коду: аутентификация и идентификация (сертификаты, токены, аттестация устройств). Краткоживущая аутентификация безопасна до появления CRQC; долгоживущим идентификаторам (аттестация устройств, ключи УЦ и SSH) план нужен раньше.

**Возможные последствия.** Долгосрочный риск зависит от назначения: подписи (подлинность до миграции) или обмен ключами/шифрование (ретроспективная расшифровка записанных данных).

**Шаги воспроизведения.**

```
Откройте main/identity.c:251 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [main/identity.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/main/identity.c#L251) · line 251 · SHA-256 e4f065671df536c8ac1aa4a99bc178b3d17ff42fa11fb09a36df34b5991b1488_

```
  250 |     // Use RFC6979 deterministic signatures
  251 |     const int ret = mbedtls_ecdsa_sign_det_ext(&keypair->MBEDTLS_PRIVATE(grp), pr, ps, &keypair->MBEDTLS_PRIVATE(d),
  252 |         challenge, challenge_len, MBEDTLS_MD_SHA256, random_mbedtls_cb, NULL);
```

_file_excerpt · [main/identity.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/main/identity.c#L254) · line 254 · SHA-256 35d28b1ee44fa915a5b1e3e193e36c19d55df56f5841f6b478e1cec3dd5462bd_

```
  253 |     if (ret) {
  254 |         JADE_LOGE("mbedtls_ecdsa_sign_det_ext() failed, returned %d", ret);
  255 |         return false;
```

_file_excerpt · [main/identity.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/main/identity.c#L275) · line 275 · SHA-256 039845d8802aeee967d9d03901cae13aa3efd9a0f0f29b8a4fa00132006a4ce5_

```
  274 |     // Sanity check
  275 |     JADE_ZERO_VERIFY(mbedtls_ecdsa_verify(
  276 |         &keypair->MBEDTLS_PRIVATE(grp), challenge, challenge_len, &keypair->MBEDTLS_PRIVATE(Q), pr, ps));
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня. Эвристическое сопоставление шаблонов в исходном тексте без анализа потоков данных. Контекст использования (влияет ли на безопасность) требует ручного подтверждения; находка предварительная.

**Рекомендация.** Делайте учётные данные краткоживущими и планируйте сертификаты, токены и ключи ML-DSA по мере поддержки в экосистеме.

**Повторная проверка.** Повторите инвентаризацию после рефакторинга.

### QSI-2026-77601 — Квантово-уязвимый ECDH: роль не определена (12 файл(ов))

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя · _предварительно — требует дополнительной проверки_
- Затронутый актив: `source-code:ECDH:general`
- Источник данных: main/identity.c
- Метод обнаружения: Сопоставление регулярных выражений с криптографическими API; роль определяется по словам в путях, именам охватывающих функций и строкам рядом с совпадениями.
- Анализатор: source_code 1.61.0 · 2026-12-28 15:04 UTC
- Балл приоритета: 34.2 / 100
- CVSS v3.1: неприменимо

23 упоминаний ECDH в 12 файл(ах), например main/identity.c:359. Роль по путям, именам функций и соседнему коду: роль не определена. По коду не видно, что защищают ключи; приоритет определит проверка.

**Возможные последствия.** Долгосрочный риск зависит от назначения: подписи (подлинность до миграции) или обмен ключами/шифрование (ретроспективная расшифровка записанных данных).

**Шаги воспроизведения.**

```
Откройте main/identity.c:359 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [main/identity.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/main/identity.c#L359) · line 359 · SHA-256 30c39f433fa16173a15ca7ff9fa9c8e600f05ebb40620723ac026232beba3d6a_

```
  358 | 
  359 |             const int ret = mbedtls_ecdh_compute_shared(&keypair.MBEDTLS_PRIVATE(grp), &shared_secret, &pubk,
  360 |                 &keypair.MBEDTLS_PRIVATE(d), random_mbedtls_cb, NULL);
```

_file_excerpt · [main/process/get_bip85_entropy.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/main/process/get_bip85_entropy.c#L90) · line 90 · SHA-256 639e893543d76d2c9f37ae2e5bae66a85fa3e39aea3c07d5670aab643d759c80_

```
   89 |     get_random(iv, sizeof(iv));
   90 |     if (wally_aes_cbc_with_ecdh_key(eph_privkey, sizeof(eph_privkey), iv, sizeof(iv), entropy, entropy_len, pubkey,
   91 |             pubkey_len, HMAC_BIP39_MESSAGE, sizeof(HMAC_BIP39_MESSAGE), AES_FLAG_ENCRYPT, bip85_data->encrypted,
```

_file_excerpt · [main/process/get_bip85_entropy.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/main/process/get_bip85_entropy.c#L144) · line 144 · SHA-256 f6115386d0826741187124edf0c02b01abc0f8ef85b867190afb25c70f649441_

```
  143 |     get_random(iv, sizeof(iv));
  144 |     if (wally_aes_cbc_with_ecdh_key(eph_privkey, sizeof(eph_privkey), iv, sizeof(iv), entropy, entropy_len, pubkey,
  145 |             pubkey_len, HMAC_RSA_MESSAGE, sizeof(HMAC_RSA_MESSAGE), AES_FLAG_ENCRYPT, bip85_data->encrypted,
```

_file_excerpt · [main/wallet.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/main/wallet.c#L1453) · line 1453 · SHA-256 6b90a32704ac5f4860cf43eb0c11f4fea6afe4a6d51561d173384c58d1d2586e_

```
 1452 | 
 1453 |     const int wret = wally_ecdh_nonce_hash(
 1454 |         their_pubkey, their_pubkey_len, privkey, sizeof(privkey), output_nonce, output_nonce_len);
```

_file_excerpt · [components/libwally-core/upstream/include/wally.hpp](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/components/libwally-core/upstream/include/wally.hpp#L420) · line 420 · SHA-256 710d4343296dae64bc1648683c523dc45578f9c36d221be470a5b8cacf73483a_

```
  419 | inline int aes_cbc_with_ecdh_key(const PRIV_KEY& priv_key, const IV& iv, const BYTES& bytes, const PUB_KEY& pub_key, const LABEL& label, uint32_t flags, BYTES_OUT& bytes_out, size_t* written) {
  420 |     int ret = ::wally_aes_cbc_with_ecdh_key(priv_key.data(), priv_key.size(), iv.data(), iv.size(), bytes.data(), bytes.size(), pub_key.data(), pub_key.size(), label.data(), label.size(), flags, bytes_out.data(), bytes_out.size(), written);
  421 |     return detail::check_ret(__FUNCTION__, ret);
```

_file_excerpt · [components/libwally-core/upstream/include/wally.hpp](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/components/libwally-core/upstream/include/wally.hpp#L892) · line 892 · SHA-256 07f227761d6c3e340b5ff2de1ea8ee2ce1756260aedd89cd18b3a1356ddcbac2_

```
  891 | inline int ecdh(const PUB_KEY& pub_key, const PRIV_KEY& priv_key, BYTES_OUT& bytes_out) {
  892 |     int ret = ::wally_ecdh(pub_key.data(), pub_key.size(), priv_key.data(), priv_key.size(), bytes_out.data(), bytes_out.size());
  893 |     return detail::check_ret(__FUNCTION__, ret);
```

_file_excerpt · [components/libwally-core/upstream/include/wally.hpp](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/components/libwally-core/upstream/include/wally.hpp#L2504) · line 2504 · SHA-256 127179bb835df77af3d9c5b03bfa500c4ed299efd4a12005acfd676663af1816_

```
 2503 | inline int ecdh_nonce_hash(const PUB_KEY& pub_key, const PRIV_KEY& priv_key, BYTES_OUT& bytes_out) {
 2504 |     int ret = ::wally_ecdh_nonce_hash(pub_key.data(), pub_key.size(), priv_key.data(), priv_key.size(), bytes_out.data(), bytes_out.size());
 2505 |     return detail::check_ret(__FUNCTION__, ret);
```

_file_excerpt · [components/libwally-core/upstream/include/wally_elements.h](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/components/libwally-core/upstream/include/wally_elements.h#L61) · line 61 · SHA-256 2b141a117280cc891ef590916ab52e5a58c0f323d74df715d55309bf108bfdce_

```
   60 |  */
   61 | WALLY_CORE_API int wally_ecdh_nonce_hash(
   62 |     const unsigned char *pub_key,
```

_file_excerpt · [components/libwally-core/upstream/src/ecdh.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/components/libwally-core/upstream/src/ecdh.c#L3) · line 3 · SHA-256 ce2c45bf89ff57e172bd6757a85b7804044bfc549dc253b41b9f317c86c8e922_

```
    2 | #include <include/wally_crypto.h>
    3 | #include <secp256k1_ecdh.h>
    4 | 
```

_file_excerpt · [components/libwally-core/upstream/src/ecdh.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/components/libwally-core/upstream/src/ecdh.c#L5) · line 5 · SHA-256 c11d4bdee4ffad78b372ec03e4d946d1e679d888b90acf99a864b82f32cdf2db_

```
    4 | 
    5 | int wally_ecdh(const unsigned char *pub_key, size_t pub_key_len,
    6 |                const unsigned char *priv_key, size_t priv_key_len,
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня. Эвристическое сопоставление шаблонов в исходном тексте без анализа потоков данных. Контекст использования (влияет ли на безопасность) требует ручного подтверждения; находка предварительная.

**Рекомендация.** Классифицируйте каждое использование, зафиксируйте сроки жизни данных и запланируйте миграцию на гибридное установление ключей с ML-KEM (FIPS 203), например X25519MLKEM768 в TLS 1.3 или mlkem768x25519-sha256 в SSH; введите уровень абстракции для криптогибкости.

**Повторная проверка.** Повторите инвентаризацию после рефакторинга.

### QSI-2026-77602 — Квантово-уязвимый ECDSA: роль не определена (12 файл(ов))

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя · _предварительно — требует дополнительной проверки_
- Затронутый актив: `source-code:ECDSA:general`
- Источник данных: main/process/pinclient.c
- Метод обнаружения: Сопоставление регулярных выражений с криптографическими API; роль определяется по словам в путях, именам охватывающих функций и строкам рядом с совпадениями.
- Анализатор: source_code 1.61.0 · 2026-12-28 15:04 UTC
- Балл приоритета: 34.2 / 100
- CVSS v3.1: неприменимо

33 упоминаний ECDSA в 12 файл(ах), например main/process/pinclient.c:408. Роль по путям, именам функций и соседнему коду: роль не определена. По коду не видно, что защищают ключи; приоритет определит проверка.

**Возможные последствия.** Долгосрочный риск зависит от назначения: подписи (подлинность до миграции) или обмен ключами/шифрование (ретроспективная расшифровка записанных данных).

**Шаги воспроизведения.**

```
Откройте main/process/pinclient.c:408 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [main/process/pinclient.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/main/process/pinclient.c#L408) · line 408 · SHA-256 23b12e51444b5c2b48a347851b5e338d0e840a35bc60296c4f3d178847e4008a_

```
  407 |     const bool ret = wally_sha256(shadata, shadata_len, shahash, sizeof(shahash)) == WALLY_OK
  408 |         && wally_ec_sig_from_bytes(pin_privatekey, pin_privatekey_len, shahash, sizeof(shahash),
  409 |                EC_FLAG_ECDSA | EC_FLAG_RECOVERABLE, sig, sig_len)
```

_file_excerpt · [main/process/pinclient.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/main/process/pinclient.c#L409) · line 409 · SHA-256 b543dd846bf17234ddfb29878b29dfb64dfb63137154fb874a9214e536d1d121_

```
  408 |         && wally_ec_sig_from_bytes(pin_privatekey, pin_privatekey_len, shahash, sizeof(shahash),
  409 |                EC_FLAG_ECDSA | EC_FLAG_RECOVERABLE, sig, sig_len)
  410 |             == WALLY_OK;
```

_file_excerpt · [pinserver/client.py](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/pinserver/client.py#L3) · line 3 · SHA-256 1a70c9f4722cc3f9e043944c49458df11eced9b30afd0b15f6c8106c5a98b2bc_

```
    2 | from hmac import compare_digest
    3 | from wallycore import ec_sig_verify, sha256, hmac_sha256, EC_FLAG_ECDSA, \
    4 |                       ec_public_key_bip341_tweak
```

_file_excerpt · [pinserver/client.py](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/pinserver/client.py#L26) · line 26 · SHA-256 dd27d12702dfdd379774fb7443a1b8eb76f84101b7f91f55a96e665f3a8c9670_

```
   25 |             sha256(e_ecdh_server_public_key),
   26 |             EC_FLAG_ECDSA,
   27 |             static_server_signature)
```

_file_excerpt · [pinserver/server.py](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/pinserver/server.py#L7) · line 7 · SHA-256 61542ca652925701e6bca3f8e0d1f7b04571f49d450eeacc066609080f3562ba_

```
    6 | from wallycore import ec_private_key_verify, ec_sig_from_bytes, sha256, \
    7 |     hmac_sha256, EC_FLAG_ECDSA, ec_private_key_bip341_tweak, ec_public_key_from_private_key
    8 | 
```

_file_excerpt · [pinserver/server.py](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/pinserver/server.py#L56) · line 56 · SHA-256 bbc72cbb19ac23992d8bfc432e2084a440c94e8f0fd6ac8462432f74926fffa7_

```
   55 |                                  hashed,
   56 |                                  EC_FLAG_ECDSA)
   57 | 
```

_file_excerpt · [components/libwally-core/upstream/include/wally.hpp](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/components/libwally-core/upstream/include/wally.hpp#L832) · line 832 · SHA-256 eb454edf498b9f62f264a6f99136c99036b369106caf900bcb2143d5986e7def_

```
  831 | inline int ec_sig_from_bytes(const PRIV_KEY& priv_key, const BYTES& bytes, uint32_t flags, BYTES_OUT& bytes_out) {
  832 |     int ret = ::wally_ec_sig_from_bytes(priv_key.data(), priv_key.size(), bytes.data(), bytes.size(), flags, bytes_out.data(), bytes_out.size());
  833 |     return detail::check_ret(__FUNCTION__, ret);
```

_file_excerpt · [components/libwally-core/upstream/include/wally.hpp](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/components/libwally-core/upstream/include/wally.hpp#L838) · line 838 · SHA-256 68f341dd145d50961d652c587f9f31d8cf56b61c95e4ec4b718cc31753a956dd_

```
  837 | inline int ec_sig_from_bytes_aux(const PRIV_KEY& priv_key, const BYTES& bytes, const AUX_RAND& aux_rand, uint32_t flags, BYTES_OUT& bytes_out) {
  838 |     int ret = ::wally_ec_sig_from_bytes_aux(priv_key.data(), priv_key.size(), bytes.data(), bytes.size(), aux_rand.data(), aux_rand.size(), flags, bytes_out.data(), bytes_out.size());
  839 |     return detail::check_ret(__FUNCTION__, ret);
```

_file_excerpt · [components/libwally-core/upstream/include/wally.hpp](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/components/libwally-core/upstream/include/wally.hpp#L844) · line 844 · SHA-256 537b448ea215a143ad72a557b5f2d416f108e026bbfef6cabcc7c64c748c4b4c_

```
  843 | inline int ec_sig_from_bytes_aux_len(const PRIV_KEY& priv_key, const BYTES& bytes, const AUX_RAND& aux_rand, uint32_t flags, size_t* written) {
  844 |     int ret = ::wally_ec_sig_from_bytes_aux_len(priv_key.data(), priv_key.size(), bytes.data(), bytes.size(), aux_rand.data(), aux_rand.size(), flags, written);
  845 |     return detail::check_ret(__FUNCTION__, ret);
```

_file_excerpt · [components/libwally-core/upstream/include/wally_crypto.h](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/components/libwally-core/upstream/include/wally_crypto.h#L371) · line 371 · SHA-256 3c4e8937fb035c5f6779cc57335026634d19e6909d54d873cd859cce12c7de99_

```
  370 | /** Indicates that a signature using ECDSA/secp256k1 is required */
  371 | #define EC_FLAG_ECDSA 0x1
  372 | /** Indicates that a signature using EC-Schnorr-SHA256 is required */
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня. Эвристическое сопоставление шаблонов в исходном тексте без анализа потоков данных. Контекст использования (влияет ли на безопасность) требует ручного подтверждения; находка предварительная.

**Рекомендация.** Классифицируйте каждое использование, зафиксируйте сроки жизни данных и запланируйте миграцию на ML-DSA (FIPS 204) или SLH-DSA (FIPS 205), в гибридной/композитной форме, где это поддерживает экосистема; введите уровень абстракции для криптогибкости.

**Повторная проверка.** Повторите инвентаризацию после рефакторинга.

### QSI-2026-77604 — Квантово-уязвимый RSA: роль не определена (2 файл(ов))

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя · _предварительно — требует дополнительной проверки_
- Затронутый актив: `source-code:RSA:general`
- Источник данных: main/rsa.c
- Метод обнаружения: Сопоставление регулярных выражений с криптографическими API; роль определяется по словам в путях, именам охватывающих функций и строкам рядом с совпадениями.
- Анализатор: source_code 1.61.0 · 2026-12-28 15:04 UTC
- Балл приоритета: 34.2 / 100
- CVSS v3.1: неприменимо

18 упоминаний RSA в 2 файл(ах), например main/rsa.c:18. Роль по путям, именам функций и соседнему коду: роль не определена. По коду не видно, что защищают ключи; приоритет определит проверка.

**Возможные последствия.** Долгосрочный риск зависит от назначения: подписи (подлинность до миграции) или обмен ключами/шифрование (ретроспективная расшифровка записанных данных).

**Шаги воспроизведения.**

```
Откройте main/rsa.c:18 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [main/rsa.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/main/rsa.c#L18) · line 18 · SHA-256 4de5814278573d001be1aa86f770940f7223be5b375d1b7ef38349664080415c_

```
   17 | // See: https://github.com/bitcoin/bips/blob/master/bip-0085.mediawiki
   18 | static bool get_bip85_rsa_ctx(const uint32_t key_bits, const uint32_t index, mbedtls_rsa_context* output)
   19 | {
```

_file_excerpt · [main/rsa.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/main/rsa.c#L38) · line 38 · SHA-256 1283a0a90cdebf5df669149eb9edd51b46983951aa762a578dc468221159240b_

```
   37 | 
   38 |     const bool ret = mbedtls_rsa_gen_key(output, shake256_mbedtls_rnd_cb, &sctx, key_bits, 65537) == 0;
   39 |     if (!ret) {
```

_file_excerpt · [main/rsa.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/main/rsa.c#L60) · line 60 · SHA-256 b5231dcecae96ecfb7189f50038257691b52e0585527034a2dcceea48d3477d9_

```
   59 | 
   60 |     mbedtls_rsa_context rsa = {};
   61 |     mbedtls_rsa_init(&rsa);
```

_file_excerpt · [tools/bip85_rsa_key_gen/main.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/tools/bip85_rsa_key_gen/main.c#L29) · line 29 · SHA-256 1038e210ceacaf3d6da43fdf98e2ccf71c08b6e65988f24cbb506e7ecd853a90_

```
   28 | 
   29 |     mbedtls_rsa_context ctx = {};
   30 |     mbedtls_rsa_init(&ctx);
```

_file_excerpt · [tools/bip85_rsa_key_gen/main.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/tools/bip85_rsa_key_gen/main.c#L30) · line 30 · SHA-256 f0ea2a972f1e04c376e6da30ecbd44aaeeda505138b9fe636d009d281e4752d2_

```
   29 |     mbedtls_rsa_context ctx = {};
   30 |     mbedtls_rsa_init(&ctx);
   31 | 
```

_file_excerpt · [tools/bip85_rsa_key_gen/main.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/tools/bip85_rsa_key_gen/main.c#L34) · line 34 · SHA-256 a06801d4c977b7120c1be7d5f88bdd772bffae58592216272dc96556623b9cb9_

```
   33 |     shake256_init(&sctx, entropy, entropy_size);
   34 |     mbedtls_rsa_gen_key(&ctx, shake256_mbedtls_rnd_cb, &sctx, bits_size, 65537);
   35 | 
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня. Эвристическое сопоставление шаблонов в исходном тексте без анализа потоков данных. Контекст использования (влияет ли на безопасность) требует ручного подтверждения; находка предварительная.

**Рекомендация.** Классифицируйте каждое использование, зафиксируйте сроки жизни данных и запланируйте миграцию на ML-DSA (FIPS 204) там, где это подпись, или ML-KEM (FIPS 203) там, где это шифрование, — в гибридной форме, где это поддерживает экосистема; введите уровень абстракции для криптогибкости.

**Повторная проверка.** Повторите инвентаризацию после рефакторинга.

### QSI-2026-77614 — Закрытый ключ присутствует в tools/fakeprod_attest.pem

- Серьёзность: **Информационная** · Классификация: Подтверждённая техническая уязвимость · Уверенность: Высокая
> **Проверка аналитика (QSI review, 2026-11-24 and 2026-12-28): не применимо к этому коду.** The keys of Jade's "fakeprod" mode, committed on purpose: docs/fakeprod.rst describes the mode as for development only and as not secure. They belong to development builds, not to devices in the field. _автоматическая серьёзность: Высокая._
- Затронутый актив: `file:tools/fakeprod_attest.pem`
- Источник данных: tools/fakeprod_attest.pem
- Метод обнаружения: Обнаружение PEM-заголовков.
- Анализатор: certificates 1.61.0 · 2026-12-28 15:04 UTC
- Балл приоритета: 58.0 / 100
- CVSS v3.1: 8.1 (`CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:N`)

Блок «RSA PRIVATE KEY» найден в строке 1 файла tools/fakeprod_attest.pem. QSI замаскировал ключ перед сохранением; исходный файл по-прежнему его содержит.

**Возможные последствия.** Любой, кто имеет доступ к файлу (репозиторий, резервные копии, журналы CI), может выдать себя за владельца ключа или расшифровать данные.

**Шаги воспроизведения.**

```
grep -n 'PRIVATE KEY-----' tools/fakeprod_attest.pem
```

**Подтверждающие доказательства.**

_file_excerpt · [tools/fakeprod_attest.pem](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/tools/fakeprod_attest.pem#L1) · line 1 · SHA-256 1bedb494a9196172315bee920615c60f99f1f558514afe760ed6514062607126_

```
Line 1: -----BEGIN RSA PRIVATE KEY----- … [REDACTED BY QSI] … -----END …
```

**Ограничения проверки.** QSI не может определить, используется ли ключ в продуктиве. Значение ключа не сохранялось.

**Рекомендация.** Считайте ключ скомпрометированным: замените его, отзовите связанные сертификаты, удалите из истории версий, храните ключи в менеджере секретов/HSM.

**Повторная проверка.** Найдите заголовки закрытых ключей в репозитории и его истории; убедитесь, что старый ключ отозван.

### QSI-2026-77615 — Закрытый ключ присутствует в tools/fakeprod_v2.pem

- Серьёзность: **Информационная** · Классификация: Подтверждённая техническая уязвимость · Уверенность: Высокая
> **Проверка аналитика (QSI review, 2026-11-24 and 2026-12-28): не применимо к этому коду.** The keys of Jade's "fakeprod" mode, committed on purpose: docs/fakeprod.rst describes the mode as for development only and as not secure. They belong to development builds, not to devices in the field. _автоматическая серьёзность: Высокая._
- Затронутый актив: `file:tools/fakeprod_v2.pem`
- Источник данных: tools/fakeprod_v2.pem
- Метод обнаружения: Обнаружение PEM-заголовков.
- Анализатор: certificates 1.61.0 · 2026-12-28 15:04 UTC
- Балл приоритета: 58.0 / 100
- CVSS v3.1: 8.1 (`CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:N`)

Блок «RSA PRIVATE KEY» найден в строке 1 файла tools/fakeprod_v2.pem. QSI замаскировал ключ перед сохранением; исходный файл по-прежнему его содержит.

**Возможные последствия.** Любой, кто имеет доступ к файлу (репозиторий, резервные копии, журналы CI), может выдать себя за владельца ключа или расшифровать данные.

**Шаги воспроизведения.**

```
grep -n 'PRIVATE KEY-----' tools/fakeprod_v2.pem
```

**Подтверждающие доказательства.**

_file_excerpt · [tools/fakeprod_v2.pem](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/tools/fakeprod_v2.pem#L1) · line 1 · SHA-256 1bedb494a9196172315bee920615c60f99f1f558514afe760ed6514062607126_

```
Line 1: -----BEGIN RSA PRIVATE KEY----- … [REDACTED BY QSI] … -----END …
```

**Ограничения проверки.** QSI не может определить, используется ли ключ в продуктиве. Значение ключа не сохранялось.

**Рекомендация.** Считайте ключ скомпрометированным: замените его, отзовите связанные сертификаты, удалите из истории версий, храните ключи в менеджере секретов/HSM.

**Повторная проверка.** Найдите заголовки закрытых ключей в репозитории и его истории; убедитесь, что старый ключ отозван.

### QSI-2026-77616 — В стороннем коде в дереве: Квантово-уязвимый ключ RSA (4096-bit) в components/libwally-core/upstream/SECURITY.md

- Серьёзность: **Информационная** · Классификация: Долгосрочный постквантовый риск · Уверенность: Высокая
- Затронутый актив: `file:components/libwally-core/upstream/SECURITY.md#line 52`
- Источник данных: components/libwally-core/upstream/SECURITY.md
- Метод обнаружения: Разбор открытого ключа.
- Анализатор: certificates 1.61.0 · 2026-12-28 15:04 UTC
- Балл приоритета: 39.0 / 100
- CVSS v3.1: неприменимо

Найден открытый ключ RSA 4096-bit (строка 52).

**Возможные последствия.** Долгосрочный риск при появлении CRQC; для обмена ключами записанный трафик может быть расшифрован задним числом.

**Шаги воспроизведения.**

```
Откройте строка 52 в предоставленном файле components/libwally-core/upstream/SECURITY.md и изучите приведённые строки (см. доказательство).
```

**Подтверждающие доказательства.**

_key · components/libwally-core/upstream/SECURITY.md · line 52 · SHA-256 18fb5f0b9bd19412cb5c0404d29bd26dc62ba6e0ff99543463ebc0757b50ef09_

```
OpenPGP primary key: algorithm ID 1 (RSA) 4096-bit
```

_key · components/libwally-core/upstream/SECURITY.md · line 52 · SHA-256 484f2172c4dd53b29fd23e321304b308266950550fb37c83431470e8045649f0_

```
OpenPGP subkey: algorithm ID 1 (RSA) 4096-bit
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня.

**Рекомендация.** Внесите в инвентаризацию и запланируйте миграцию на ML-DSA (FIPS 204) там, где это подпись, или ML-KEM (FIPS 203) там, где это шифрование, — в гибридной форме, где это поддерживает экосистема.

**Повторная проверка.** Повторный аудит после миграции.

### QSI-2026-77621 — werkzeug 3.1.8 затронут GHSA-g6x2-hccm-hh4m (CVE-2026-102598, PYSEC-2026-4312)

- Серьёзность: **Информационная** · Классификация: Известная уязвимая версия компонента · Уверенность: Средняя
> **Проверка аналитика (QSI review, 2026-11-24 and 2026-12-28): не применимо к этому коду.** safe_join guards the serving of files on Windows. The reference PIN server serves no files and is built for a Linux container (QSI review, 2026-12-28). _автоматическая серьёзность: Средняя._
- Затронутый актив: `dependency:PyPI/werkzeug@3.1.8`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.61.0 · 2026-12-28 15:04 UTC
- Балл приоритета: 35.2 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает GHSA-g6x2-hccm-hh4m (CVE-2026-102598, PYSEC-2026-4312) для пакета PyPI werkzeug версии 3.1.8: Werkzeug safe_join() allows Windows special device names. Бюллетень не называет затронутых функций, поэтому достижимость не определена.

**Возможные последствия.** Зависит от достижимости уязвимого кода в вашем приложении.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/GHSA-g6x2-hccm-hh4m
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev GHSA-g6x2-hccm-hh4m](https://osv.dev/vulnerability/GHSA-g6x2-hccm-hh4m) · line 11 · SHA-256 c3a6afa22ebbaa84e3d9f44b2101d42f4dfe309d0d74cb96f50a8ee60da629a3_

```
{"id": "GHSA-g6x2-hccm-hh4m", "aliases": ["CVE-2026-102598", "PYSEC-2026-4312"], "modified": "2026-10-15T14:56:11.020811348Z", "summary": "Werkzeug safe_join() allows Windows special device names", "severity": [{"type": "CVSS_V4", "score": "CVSS:4.0/AV:N/AC:L/AT:P/PR:N/UI:N/VC:N/VI:N/VA:L/SC:N/SI:N/SA:N"}], "declared_in_manifest": true}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Обновите до исправленной версии (3.1.9).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-77622 — setuptools 82.0.1 затронут GHSA-h35f-9h28-mq5c (CVE-2026-59890, PYSEC-2026-3447)

- Серьёзность: **Информационная** · Классификация: Известная уязвимая версия компонента · Уверенность: Средняя
> **Проверка аналитика (QSI review, 2026-11-24 and 2026-12-28): не применимо к этому коду.** The issues concern building a source package on macOS and installing an old-format wheel on Windows. The PIN server's image is built on Linux from files locked by their hashes (QSI review, 2026-12-28). _автоматическая серьёзность: Средняя._
- Затронутый актив: `dependency:PyPI/setuptools@82.0.1`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.61.0 · 2026-12-28 15:04 UTC
- Балл приоритета: 35.2 / 100
- CVSS v3.1: 6.1 (`CVSS:3.1/AV:L/AC:L/PR:N/UI:R/S:U/C:H/I:L/A:N`)

OSV.dev сообщает GHSA-h35f-9h28-mq5c (CVE-2026-59890, PYSEC-2026-3447) для пакета PyPI setuptools версии 82.0.1: setuptools: MANIFEST.in exclusion bypass in sdist via Unicode normalization collision (NFC/NFD) on macOS APFS/HFS+. Бюллетень не называет затронутых функций, поэтому достижимость не определена.

**Возможные последствия.** Зависит от достижимости уязвимого кода в вашем приложении.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/GHSA-h35f-9h28-mq5c
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev GHSA-h35f-9h28-mq5c](https://osv.dev/vulnerability/GHSA-h35f-9h28-mq5c) · line 353 · SHA-256 1166784dc7e5b42d06ff0612777d5403986f90db8c0f417fe00e4619e77bbcd0_

```
{"id": "GHSA-h35f-9h28-mq5c", "aliases": ["BIT-setuptools-2026-59890", "CVE-2026-59890", "PYSEC-2026-3447"], "modified": "2026-09-10T03:50:52.323347787Z", "summary": "setuptools: MANIFEST.in exclusion bypass in sdist via Unicode normalization collision (NFC/NFD) on macOS APFS/HFS+", "severity": [{"type": "CVSS_V3", "score": "CVSS:3.1/AV:L/AC:L/PR:N/UI:R/S:U/C:H/I:L/A:N"}], "declared_in_manifest": true}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Обновите до исправленной версии (83.0.0).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-77623 — setuptools 82.0.1 затронут GHSA-xmj3-9gf7-h52w

- Серьёзность: **Информационная** · Классификация: Известная уязвимая версия компонента · Уверенность: Средняя
> **Проверка аналитика (QSI review, 2026-11-24 and 2026-12-28): не применимо к этому коду.** The issues concern building a source package on macOS and installing an old-format wheel on Windows. The PIN server's image is built on Linux from files locked by their hashes (QSI review, 2026-12-28). _автоматическая серьёзность: Низкая._
- Затронутый актив: `dependency:PyPI/setuptools@82.0.1`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.61.0 · 2026-12-28 15:04 UTC
- Балл приоритета: 35.2 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает GHSA-xmj3-9gf7-h52w для пакета PyPI setuptools версии 82.0.1: setuptools: Windows path escape via namespace_packages.txt during legacy wheel installation  Description. Бюллетень не называет затронутых функций, поэтому достижимость не определена.

**Возможные последствия.** Зависит от достижимости уязвимого кода в вашем приложении.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/GHSA-xmj3-9gf7-h52w
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev GHSA-xmj3-9gf7-h52w](https://osv.dev/vulnerability/GHSA-xmj3-9gf7-h52w) · line 353 · SHA-256 44a6682e9f91141fddf72661e8dee5d4e7d036a4cef5a380ef28d84b2f40c18f_

```
{"id": "GHSA-xmj3-9gf7-h52w", "aliases": [], "modified": "2026-10-23T22:00:03.739009766Z", "summary": "setuptools: Windows path escape via namespace_packages.txt during legacy wheel installation  Description", "severity": [{"type": "CVSS_V4", "score": "CVSS:4.0/AV:L/AC:H/AT:P/PR:L/UI:A/VC:N/VI:L/VA:L/SC:N/SI:N/SA:N"}], "declared_in_manifest": true}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Обновите до исправленной версии (84.1.0).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-77624 — flask 3.1.0 затронут GHSA-4grg-w6v8-c28g (CVE-2025-47278, PYSEC-2026-1377)

- Серьёзность: **Информационная** · Классификация: Известная уязвимая версия компонента · Уверенность: Средняя
> **Проверка аналитика (QSI review, 2026-11-24 and 2026-12-28): не применимо к этому коду.** Both advisories are about Flask's signed session cookie. The reference PIN server does not use it: the sessions in pinserver/flaskserver.py are its own dictionary of key exchanges, and no secret key is set (QSI review, 2026-12-28). _автоматическая серьёзность: Низкая._
- Затронутый актив: `dependency:PyPI/flask@3.1.0`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.61.0 · 2026-12-28 15:04 UTC
- Балл приоритета: 35.2 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает GHSA-4grg-w6v8-c28g (CVE-2025-47278, PYSEC-2026-1377) для пакета PyPI flask версии 3.1.0: Flask uses fallback key instead of current signing key. Бюллетень не называет затронутых функций, поэтому достижимость не определена.

**Возможные последствия.** Зависит от достижимости уязвимого кода в вашем приложении.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/GHSA-4grg-w6v8-c28g
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev GHSA-4grg-w6v8-c28g](https://osv.dev/vulnerability/GHSA-4grg-w6v8-c28g) · line 361 · SHA-256 583a6338518022bf545644aeb8ab8d0787baf2c962e88ca215a9753b794ddaa8_

```
{"id": "GHSA-4grg-w6v8-c28g", "aliases": ["CVE-2025-47278", "PYSEC-2026-1377"], "modified": "2026-09-10T03:50:24.238504042Z", "summary": "Flask uses fallback key instead of current signing key", "severity": [{"type": "CVSS_V4", "score": "CVSS:4.0/AV:L/AC:L/AT:P/PR:H/UI:N/VC:N/VI:N/VA:L/SC:N/SI:N/SA:N"}], "declared_in_manifest": true}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Обновите до исправленной версии (3.1.1).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-77625 — flask 3.1.0 затронут GHSA-68rp-wp8r-4726 (CVE-2026-27205, PYSEC-2026-2151)

- Серьёзность: **Информационная** · Классификация: Известная уязвимая версия компонента · Уверенность: Средняя
> **Проверка аналитика (QSI review, 2026-11-24 and 2026-12-28): не применимо к этому коду.** Both advisories are about Flask's signed session cookie. The reference PIN server does not use it: the sessions in pinserver/flaskserver.py are its own dictionary of key exchanges, and no secret key is set (QSI review, 2026-12-28). _автоматическая серьёзность: Низкая._
- Затронутый актив: `dependency:PyPI/flask@3.1.0`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.61.0 · 2026-12-28 15:04 UTC
- Балл приоритета: 35.2 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает GHSA-68rp-wp8r-4726 (CVE-2026-27205, PYSEC-2026-2151) для пакета PyPI flask версии 3.1.0: Flask session does not add `Vary: Cookie` header when accessed in some ways. Бюллетень не называет затронутых функций, поэтому достижимость не определена.

**Возможные последствия.** Зависит от достижимости уязвимого кода в вашем приложении.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/GHSA-68rp-wp8r-4726
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev GHSA-68rp-wp8r-4726](https://osv.dev/vulnerability/GHSA-68rp-wp8r-4726) · line 361 · SHA-256 870e6d0c9a287658e7043c9171dfd4613f40bd5984d31cfbe7bda88451a04676_

```
{"id": "GHSA-68rp-wp8r-4726", "aliases": ["CVE-2026-27205", "PYSEC-2026-2151"], "modified": "2026-09-10T03:49:54.354981590Z", "summary": "Flask session does not add `Vary: Cookie` header when accessed in some ways", "severity": [{"type": "CVSS_V4", "score": "CVSS:4.0/AV:N/AC:L/AT:P/PR:N/UI:P/VC:L/VI:N/VA:N/SC:N/SI:N/SA:N"}], "declared_in_manifest": true}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Обновите до исправленной версии (3.1.3).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-77626 — python-dotenv 1.1.0 затронут GHSA-mf9w-mj56-hr94 (CVE-2026-28684, PYSEC-2026-2270)

- Серьёзность: **Информационная** · Классификация: Известная уязвимая версия компонента · Уверенность: Средняя
> **Проверка аналитика (QSI review, 2026-11-24 and 2026-12-28): не применимо к этому коду.** The affected function is set_key. pinserver/pindb.py and pinserver/flaskserver.py call only load_dotenv (QSI review, 2026-12-28). _автоматическая серьёзность: Средняя._
- Затронутый актив: `dependency:PyPI/python-dotenv@1.1.0`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch для точной объявленной версии.
- Анализатор: dependencies 1.61.0 · 2026-12-28 15:04 UTC
- Балл приоритета: 35.2 / 100
- CVSS v3.1: 6.6 (`CVSS:3.1/AV:L/AC:L/PR:L/UI:R/S:U/C:N/I:H/A:H`)

OSV.dev сообщает GHSA-mf9w-mj56-hr94 (CVE-2026-28684, PYSEC-2026-2270) для пакета PyPI python-dotenv версии 1.1.0: python-dotenv: Symlink following in set_key allows arbitrary file overwrite via cross-device rename fallback. Бюллетень не называет затронутых функций, поэтому достижимость не определена.

**Возможные последствия.** Зависит от достижимости уязвимого кода в вашем приложении.

**Шаги воспроизведения.**

```
curl -s https://api.osv.dev/v1/vulns/GHSA-mf9w-mj56-hr94
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev GHSA-mf9w-mj56-hr94](https://osv.dev/vulnerability/GHSA-mf9w-mj56-hr94) · line 413 · SHA-256 63a315f5f6f18ae2926e9dae49190ba63dc1764a02636449949bebbb39ca911b_

```
{"id": "GHSA-mf9w-mj56-hr94", "aliases": ["CVE-2026-28684", "PYSEC-2026-2270"], "modified": "2026-09-10T03:51:02.363430883Z", "summary": "python-dotenv: Symlink following in set_key allows arbitrary file overwrite via cross-device rename fallback", "severity": [{"type": "CVSS_V3", "score": "CVSS:3.1/AV:L/AC:L/PR:L/UI:R/S:U/C:N/I:H/A:H"}], "declared_in_manifest": true}
```

**Ограничения проверки.** Данные об уязвимости получены от OSV.dev в зафиксированное время. Достижимость оценивается по именам, а не по графу вызовов: импортирует ли проверенный код продукта пакет вообще (пути импорта Go, import и require в JavaScript, имена крейтов Rust), затронутые функции из бюллетеня — по идентификаторам этого кода, флаг Cargo, выключенный по умолчанию, — по проверенным манифестам, платформы — по объявленным целям сборки Rust. Косвенные вызовы (через трейты, макросы, другие зависимости) не прослеживаются.

**Рекомендация.** Обновите до исправленной версии (1.2.2).

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-77619 — Размеры подписей и ключей заданы без названия алгоритма: мест — 4

- Серьёзность: **Информационная** · Классификация: Рекомендация по улучшению · Уверенность: Средняя
- Затронутый актив: `source code`
- Источник данных: main/ui/update_pinserver.c
- Метод обнаружения: Классический размер рядом с именем подписи или открытого ключа: в сравнении, массиве, константе, столбце, схеме или списке параметров (v, r, s); размеры, при которых назван алгоритм, хеши, подписи HMAC и вебхуков, тесты, сгенерированный и сторонний код не учтены.
- Анализатор: size_limits 1.61.0 · 2026-12-28 15:04 UTC
- Балл приоритета: 30.4 / 100
- CVSS v3.1: неприменимо

Мест, где подпись или открытый ключ имеют постоянный классический размер (подпись — 64 или 65 байт, ключ — от 32 до 65), а алгоритм не назван: 4, файлов: 3. Уровни: код. Первое место — main/ui/update_pinserver.c:105.

**Возможные последствия.** Подпись ML-DSA-65 занимает 3 309 байт, её открытый ключ — 1 952 (FIPS 204), подпись SLH-DSA-128s — 7 856 байт (FIPS 205). Каждое из этих мест их отклонит, поэтому библиотека под ними может быть готова, а продукт — нет. Дольше всего меняются контракты, базы данных и интерфейсы: развёрнутый контракт новой длине не научить, а от остального зависят другие системы. Это работа для плана перехода, а не слабость сегодня.

**Шаги воспроизведения.**

```
Откройте main/ui/update_pinserver.c:105 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [main/ui/update_pinserver.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/main/ui/update_pinserver.c#L105) · line 105 · SHA-256 0e09c740809806fd185e881ff643e7af0324d85452c47a55da5c871c39c499da_

```
  105 |         JADE_ASSERT(strlen(pubkey_hex) == 66);
```

_file_excerpt · [libjade/libjade.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/libjade/libjade.c#L170) · line 170 · SHA-256 447efd1eef685158e6aef8b86e87021c8f064c7e86edfcfa5c58c610b659d0d4_

```
  170 | const uint8_t binary_pinserver_public_key_pub_start[33]
```

_file_excerpt · [bootloader_components/bootloader_support/include/esp_secure_boot.h](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/bootloader_components/bootloader_support/include/esp_secure_boot.h#L236) · line 236 · SHA-256 c2eae3f2d61042ca4acf58c528b5896e02a3394cf43b82578fdab29462a8a317_

```
  236 |     uint8_t signature[64];
```

**Ограничения проверки.** Размер, который вычисляется во время работы или хранится в настройках, не виден. Размеры, заданные протоколом самой сети, меняются вместе с протоколом, а не по решению проекта.

**Рекомендация.** В контрактах принимайте подпись одним значением bytes и оставляйте проверку счёту или зарегистрированному проверяющему контракту (ERC-1271, ERC-7913). В базах и интерфейсах храните рядом с каждой подписью и каждым ключом название алгоритма, а предел длины задайте под самую большую схему, которую готовы принять. В коде берите длину по идентификатору алгоритма. Того же просят цели Circle от декабря 2026 года: проверка, которая принимает любой одобренный алгоритм, ключи и подписи с указанием схемы.

**Повторная проверка.** Повторно просканируйте код и проверьте места вызова из доказательства.

### QSI-2026-77618 — В стороннем коде в дереве: Квантово-уязвимый Pedersen commitment: пороговая подпись и протоколы MPC (5 файл(ов))

- Серьёзность: **Информационная** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя · _предварительно — требует дополнительной проверки_
- Затронутый актив: `source-code:Pedersen commitment:threshold_mpc`
- Источник данных: components/libwally-core/upstream/src/elements.c
- Метод обнаружения: Сопоставление регулярных выражений с криптографическими API; роль определяется по словам в путях, именам охватывающих функций и строкам рядом с совпадениями.
- Анализатор: source_code 1.61.0 · 2026-12-28 15:04 UTC
- Балл приоритета: 27.9 / 100
- CVSS v3.1: неприменимо

36 упоминаний Pedersen commitment в 5 файл(ах), например components/libwally-core/upstream/src/elements.c:39. Роль по путям, именам функций и соседнему коду: пороговая подпись и протоколы MPC. Paillier, обязательства Педерсена и доказательства на дискретном логарифме внутри пороговых ECDSA и EdDSA ломаются алгоритмом Шора; постквантовая пороговая схема — это смена протокола, а не параметра.

**Возможные последствия.** Долгосрочный риск зависит от назначения: подписи (подлинность до миграции) или обмен ключами/шифрование (ретроспективная расшифровка записанных данных).

**Шаги воспроизведения.**

```
Откройте components/libwally-core/upstream/src/elements.c:39 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [components/libwally-core/upstream/src/elements.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/components/libwally-core/upstream/src/elements.c#L39) · line 39 · SHA-256 636ac95b2201e04f58253119cfd41d4bccf27a5cba6114198d1962e7bf3b9ef2_

```
   38 |                             const unsigned char *commitment, size_t commitment_len,
   39 |                             secp256k1_pedersen_commitment *dest)
   40 | {
```

_file_excerpt · [components/libwally-core/upstream/src/elements.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/components/libwally-core/upstream/src/elements.c#L42) · line 42 · SHA-256 e9c3b805dc040014b55fb9227417c606e5e514d7d38a602da857b3922d5365e1_

```
   41 |     if (!commitment || commitment_len != ASSET_COMMITMENT_LEN ||
   42 |         !secp256k1_pedersen_commitment_parse(ctx, dest, commitment))
   43 |         return WALLY_EINVAL;
```

_file_excerpt · [components/libwally-core/upstream/src/elements.c](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/components/libwally-core/upstream/src/elements.c#L206) · line 206 · SHA-256 bf392c6a7fdb0d227ae9111e707edd935def38fdbc70705cbc6411c450776dfd_

```
  205 |     secp256k1_generator gen;
  206 |     secp256k1_pedersen_commitment commit;
  207 |     bool ok;
```

_file_excerpt · [components/libwally-core/upstream/src/secp256k1/include/secp256k1_generator.h](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/components/libwally-core/upstream/src/secp256k1/include/secp256k1_generator.h#L103) · line 103 · SHA-256 d38875c44317c36c86be3fe394abba88e6ed386a5a4edbe7598f7fc909d38168_

```
  102 |  */
  103 | typedef struct secp256k1_pedersen_commitment {
  104 |     unsigned char data[64];
```

_file_excerpt · [components/libwally-core/upstream/src/secp256k1/include/secp256k1_generator.h](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/components/libwally-core/upstream/src/secp256k1/include/secp256k1_generator.h#L105) · line 105 · SHA-256 f48ff97d98c1deec93515ef2c86dc691bede10b8d64e38a9c481ac3d0553386a_

```
  104 |     unsigned char data[64];
  105 | } secp256k1_pedersen_commitment;
  106 | 
```

_file_excerpt · [components/libwally-core/upstream/src/secp256k1/include/secp256k1_generator.h](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/components/libwally-core/upstream/src/secp256k1/include/secp256k1_generator.h#L114) · line 114 · SHA-256 81c39a71929f3075a83e187552dbfbd2b239b5745e644f51060b2c734b2a3d48_

```
  113 |  */
  114 | SECP256K1_API SECP256K1_WARN_UNUSED_RESULT int secp256k1_pedersen_commitment_parse(
  115 |     const secp256k1_context *ctx,
```

_file_excerpt · [components/libwally-core/upstream/src/secp256k1/include/secp256k1_rangeproof.h](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/components/libwally-core/upstream/src/secp256k1/include/secp256k1_rangeproof.h#L74) · line 74 · SHA-256 e0ec2de7a8f6858673bc99a68296b288850dcb83508ad64c1603a8e9e91617ad_

```
   73 |   uint64_t *max_value,
   74 |   const secp256k1_pedersen_commitment *commit,
   75 |   const unsigned char *proof,
```

_file_excerpt · [components/libwally-core/upstream/src/secp256k1/include/secp256k1_rangeproof.h](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/components/libwally-core/upstream/src/secp256k1/include/secp256k1_rangeproof.h#L111) · line 111 · SHA-256 efbfa6cfe40d522157082e81a0fdb5dee12fed7ad6f97c816cc2f62679a1db59_

```
  110 |   uint64_t *max_value,
  111 |   const secp256k1_pedersen_commitment *commit,
  112 |   const unsigned char *proof,
```

_file_excerpt · [components/libwally-core/upstream/src/secp256k1/include/secp256k1_rangeproof.h](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/components/libwally-core/upstream/src/secp256k1/include/secp256k1_rangeproof.h#L159) · line 159 · SHA-256 ef2dd5a2c74c9eb7a75dfd692f78ae8f43aac89bd089056506c49b04bbbf3786_

```
  158 |   uint64_t min_value,
  159 |   const secp256k1_pedersen_commitment *commit,
  160 |   const unsigned char *blind,
```

_file_excerpt · [components/libwally-core/upstream/src/secp256k1/src/modules/generator/main_impl.h](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/components/libwally-core/upstream/src/secp256k1/src/modules/generator/main_impl.h#L269) · line 269 · SHA-256 a75c0187f9dccef3ac2558286189dbb4626a0cce5fe025720a48cf1a3c9d3b04_

```
  268 | 
  269 | static void secp256k1_pedersen_commitment_load(secp256k1_ge* ge, const secp256k1_pedersen_commitment* commit) {
  270 |     secp256k1_fe fe;
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня. Эвристическое сопоставление шаблонов в исходном тексте без анализа потоков данных. Контекст использования (влияет ли на безопасность) требует ручного подтверждения; находка предварительная.

**Рекомендация.** Отслеживайте постквантовые пороговые подписи (NIST IR 8214C) и держите слой протоколов готовым к замене схемы подписи; зафиксируйте, сколько должны жить ключи и доли.

**Повторная проверка.** Повторите инвентаризацию после рефакторинга.

### QSI-2026-77617 — В стороннем коде в дереве: Квантово-уязвимый Schnorr (BIP-340): роль не определена (2 файл(ов))

- Серьёзность: **Информационная** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя · _предварительно — требует дополнительной проверки_
- Затронутый актив: `source-code:Schnorr (BIP-340):general`
- Источник данных: components/libwally-core/upstream/include/wally_crypto.h
- Метод обнаружения: Сопоставление регулярных выражений с криптографическими API; роль определяется по словам в путях, именам охватывающих функций и строкам рядом с совпадениями.
- Анализатор: source_code 1.61.0 · 2026-12-28 15:04 UTC
- Балл приоритета: 26.6 / 100
- CVSS v3.1: неприменимо

2 упоминаний Schnorr (BIP-340) в 2 файл(ах), например components/libwally-core/upstream/include/wally_crypto.h:373. Роль по путям, именам функций и соседнему коду: роль не определена. По коду не видно, что защищают ключи; приоритет определит проверка.

**Возможные последствия.** Долгосрочный риск зависит от назначения: подписи (подлинность до миграции) или обмен ключами/шифрование (ретроспективная расшифровка записанных данных).

**Шаги воспроизведения.**

```
Откройте components/libwally-core/upstream/include/wally_crypto.h:373 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [components/libwally-core/upstream/include/wally_crypto.h](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/components/libwally-core/upstream/include/wally_crypto.h#L373) · line 373 · SHA-256 ed990a48ee2a02ca3b13510ed4146f720516befa7a9653731cb7b63d106127a4_

```
  372 | /** Indicates that a signature using EC-Schnorr-SHA256 is required */
  373 | #define EC_FLAG_SCHNORR 0x2
  374 | /** ECDSA only: indicates that the signature nonce should be incremented until the signature is low-R */
```

_file_excerpt · [components/libwally-core/upstream/src/wasm_package/src/const.js](https://github.com/Blockstream/Jade/blob/2e8bb010d9108b3b599317dbcd226300ee5c0557/components/libwally-core/upstream/src/wasm_package/src/const.js#L73) · line 73 · SHA-256 327e06b3faaf251b304004d03ea5a022af60fb08b4f663cc88a7b2b3aef53ac5_

```
   72 | export const EC_FLAG_RECOVERABLE = 0x8;
   73 | export const EC_FLAG_SCHNORR = 0x2;
   74 | export const EC_MESSAGE_HASH_LEN = 32;
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня. Эвристическое сопоставление шаблонов в исходном тексте без анализа потоков данных. Контекст использования (влияет ли на безопасность) требует ручного подтверждения; находка предварительная.

**Рекомендация.** Классифицируйте каждое использование, зафиксируйте сроки жизни данных и запланируйте миграцию на постквантовую схему подписи, которую примет сеть или протокол; введите уровень абстракции для криптогибкости.

**Повторная проверка.** Повторите инвентаризацию после рефакторинга.

### QSI-2026-77627 — 5 бюллетеней в 3 пакет(ах) npm, нужных только для разработки или сборки

- Серьёзность: **Информационная** · Классификация: Рекомендация по улучшению · Уверенность: Средняя · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependencies:npm:non-runtime`
- Источник данных: OSV.dev
- Метод обнаружения: Запрос OSV.dev querybatch по точным версиям; область применения — из devDependencies, подключений в собственном коде проекта, флагов dev в package-lock.json, графа pnpm-lock.yaml от его importers, графа Cargo.lock от таблиц Cargo.toml и — для yarn.lock, который область не записывает вовсе — графа файла блокировки, пройденного от package.json с учётом "resolutions". Если рабочее требование в файле блокировки разрешить не удалось, файл остаётся без классификации, чтобы пакет не был отложен в сторону по ошибке.
- Анализатор: dependencies 1.61.0 · 2026-12-28 15:04 UTC
- Балл приоритета: 15.5 / 100
- CVSS v3.1: неприменимо

OSV.dev сообщает 5 бюллетеней (3 с оценкой high или critical) для 3 пакет(ов) npm, которые подтягивают только инструменты разработки или сборки (components/libwally-core/upstream/src/wasm_package/package-lock.json): например, ajv@8.17.1 [dev]: GHSA-2g4f-4pwh-qvx6; cross-spawn@7.0.3 [dev]: GHSA-3xgq-45jj-v275, GHSA-ghv9-86vm-4v8m, GHSA-w3gc-668g-rf8f; terser@5.46.0 [dev]: GHSA-6jpm-p5cq-9q44. Манифесты помечают их так (devDependencies, "dev": true в package-lock.json, importers в pnpm-lock.yaml и [dev-dependencies]/[build-dependencies] через граф файла блокировки, а для yarn.lock, который область не записывает, — package.json через тот же граф), поэтому в поставляемый продукт они не входят. Сюда же отнесены пакеты, нужные только примерам и тестовым проектам рабочего пространства pnpm. Пакет из devDependencies, который подключает собственный код проекта и который сборщик (webpack, Vite, esbuild и подобные) включает в продукт, сюда не входит: он поставляется, и его бюллетени стоят в отчёте по одному.

**Возможные последствия.** Пользователей продукта они не затрагивают. Они могут влиять на машины разработчиков и CI (цепочка поставки): скомпрометированный или уязвимый инструмент способен изменить сборку.

**Шаги воспроизведения.**

```
Найдите пакеты из доказательства на https://osv.dev и проверьте их область применения в components/libwally-core/upstream/src/wasm_package/package-lock.json.
```

**Подтверждающие доказательства.**

_tool_output · [OSV.dev (npm)](https://osv.dev/) · components/libwally-core/upstream/src/wasm_package/package-lock.json · SHA-256 b2d82600e93790f406073196eb2ca0e89e595d86b3c15bce6fa47e902b20b3d0_

```
ajv@8.17.1 [dev]: GHSA-2g4f-4pwh-qvx6
cross-spawn@7.0.3 [dev]: GHSA-3xgq-45jj-v275, GHSA-ghv9-86vm-4v8m, GHSA-w3gc-668g-rf8f
terser@5.46.0 [dev]: GHSA-6jpm-p5cq-9q44
```

**Ограничения проверки.** Данные получены от OSV.dev в зафиксированное время. Области применения взяты из манифестов, а для npm ещё и из собственного кода проекта; собственные build-зависимости крейтов реестра в Cargo.lock не различимы, поэтому множество runtime может оказаться больше реального. Меньше оно бывает, только если сборка кладёт пакет разработки в продукт без подключения, которое QSI видит в коде, или без сборщика, названного в манифестах.

**Рекомендация.** Обновите инструменты в рамках планового обслуживания; в первую очередь пакеты, которые выполняются в CI с секретами или создают релизные артефакты.

**Повторная проверка.** Повторите сканирование зависимостей после обновления.

### QSI-2026-77620 — Не обнаружено криптобиблиотек с поддержкой PQC

- Серьёзность: **Информационная** · Классификация: Недостаточность данных · Уверенность: Средняя · _предварительно — требует дополнительной проверки_
- Затронутый актив: `dependencies`
- Источник данных: dependency manifests
- Метод обнаружения: Сопоставление названий зависимостей.
- Анализатор: dependencies 1.61.0 · 2026-12-28 15:04 UTC
- Балл приоритета: 13.3 / 100
- CVSS v3.1: неприменимо

В 7 манифестах зависимостей QSI нашёл криптобиблиотеки (pycryptodome), но ни одной из списка поддерживающих PQC.

**Возможные последствия.** Только индикатор готовности: поддержка PQC может обеспечиваться платформой (OpenSSL, ОС, облачный KMS), а не зависимостями приложения.

**Шаги воспроизведения.**

```
Изучите перечисленные в доказательстве манифесты.
```

**Подтверждающие доказательства.**

_dependency · requirements.txt, components/cUR/pyproject.toml, components/libwally-core/upstream/contrib/requirements.txt, components/libwally-core/upstream/pyproject.toml, components/libwally-core/upstream/src/wasm_package/package-lock.json, components/libwally-core/upstream/src/wasm_package/package.json, pinserver/requirements.txt · SHA-256 e280eb5fc6b8277dc9d1f6b790727ea384c6912da68dcabc0f3ec1f088cd3b41_

```
Crypto libraries: pycryptodome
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

- Только классика — обёртка ключей и шифрование данных: ECDH (3 файл(ов))
- Только классика — проверка прошивки и загрузки (корень доверия): ECDSA, RSA (3 файл(ов))
- Только классика — пороговая подпись и протоколы MPC: Pedersen commitment (5 файл(ов))

**Следующий шаг:** Проведите инвентаризацию: где классическая криптография с открытым ключом защищает долгоживущие данные и ключи, и выберите первую миграцию — обычно гибридный обмен ключами TLS и обёрнутые ключи.

_Уровни: 0 — нет; 1 — есть, но не подключено; 2 — используется вне критичных путей; 3 — гибрид в критичном пути; 4 — постквантовое по умолчанию в критичных путях (корень доверия, обёртка ключей, обмен ключами в канале). Оценка по коду и манифестам._

### Что делают квантово-уязвимые алгоритмы

| Роль | Алгоритмы (файлы) | ID | Первый шаг |
|---|---|---|---|
| **проверка прошивки и загрузки (корень доверия)** | ECDSA (2), RSA (1) | QSI-2026-77597, QSI-2026-77598 | Запланируйте гибридную подпись прошивки (классическая плюс ML-DSA или SLH-DSA, обе обязательны) и способ доставить новые ключи обновлением загрузчика |
| **обёртка ключей и шифрование данных** | ECDH (3) | QSI-2026-77603 | Шифруйте на ML-KEM или гибридный KEM (X25519 + ML-KEM-768) и переоберните хранимые ключи, если они есть; для данных, которые уже могли скопировать, нужна отдельная оценка |
| **подпись транзакций и сообщений** | ECDSA (40), Schnorr (BIP-340) (8) | QSI-2026-77605, QSI-2026-77606 | Следите за постквантовыми планами каждой сети, не используйте открытые ключи повторно и держите подписание готовым к постквантовым схемам по мере их принятия сетями |
| **аутентификация и идентификация (сертификаты, токены, аттестация устройств)** | RSA (2), ECDSA (1) | QSI-2026-77599, QSI-2026-77600 | Делайте учётные данные краткоживущими и планируйте сертификаты, токены и ключи ML-DSA по мере поддержки в экосистеме |
| **роль не определена** | ECDH (12), ECDSA (12), RSA (2) | QSI-2026-77601, QSI-2026-77602, QSI-2026-77604 | Классифицируйте каждое использование, зафиксируйте сроки жизни данных и запланируйте миграцию на гибридное установление ключей с ML-KEM (FIPS 203), например X25519MLKEM768 в TLS 1.3 или mlkem768x25519-sha256 в SSH; введите уровень абстракции для криптогибкости |

_Роль определяется по путям файлов, именам функций и коду вокруг совпадений; проверка её подтверждает. Сначала — ключи корня доверия и обёрнутые ключи: их трудно заменить или можно записать уже сегодня._
Анкета готовности для проекта не заполнялась.

### Квантовые алгоритмы, значимые для этой инвентаризации

| Квантовый алгоритм | Действие | Модель атаки | Алгоритмы из инвентаризации (строк) | Что это значит для аудита |
|---|---|---|---|---|
| Алгоритм Шора — факторизация | взламывает | Q1 | RSA (18) | Взламывает RSA при любой длине ключа: более длинный модуль лишь полиномиально повышает стоимость. Планируйте переход на ML-KEM (или гибрид) для установления ключей и ML-DSA / SLH-DSA для подписей; начинайте с ключей, защищающих данные, которые должны оставаться конфиденциальными годами («собери сейчас — расшифруй потом»), и с долгоживущих подписей. |
| Алгоритм Шора — дискретный логарифм на эллиптических кривых | взламывает | Q1 | ECDH (15), ECDSA (69), Pedersen commitment (5), Schnorr (BIP-340) (10) | Ключи на эллиптических кривых, по оценкам, падут раньше ключей RSA сопоставимой классической стойкости. В блокчейнах первыми под угрозой монеты, чей открытый ключ уже опубликован (повторно используемые адреса, выходы pay-to-public-key и Taproot); планируйте переход на постквантовые подписи и до этого избегайте повторного использования ключей. |
| Алгоритм Гровера — поиск ключа и прообразов | ослабляет (более длинные ключи восстанавливают запас) | Q1 | AES (size set by the key) (4), HMAC (12), PBKDF2 (1), RIPEMD-160 (2), SHA-2 (16), SHAKE (2), scrypt (5) | Не взлом. Ключи 256 бит (AES-256, ChaCha20) сохраняют хороший запас; AES-128 соответствует категории 1 NIST, но некоторые регуляторы требуют 256-битных ключей в квантово-устойчивых системах (см. запись AES-128). Для долгоживущих данных предпочитайте 256-битные ключи; 256-битные хеши для стойкости к прообразам менять не нужно. |
| Брассар–Хойер–Тапп — поиск коллизий | ослабляет (более длинные ключи восстанавливают запас) | Q1 | RIPEMD-160 (2), SHA-2 (16), SHAKE (2) | 256-битные хеши (SHA-256, SHA3-256) остаются достаточными по стойкости к коллизиям; 160-битные хеши слабы уже классически (коллизии SHA-1 практичны). Где нужны категории NIST 4–5, используйте хеши на 384/512 бит. |

_Действие: взламывает — алгоритм нужно заменить; ослабляет — более длинные ключи или выходы восстанавливают запас; учтено в стандартных параметрах — при стандартных наборах действий не требуется; только при суперпозиционных запросах — к обычному применению неприменимо._

### Сколько стоила бы атака на эти ключи

**По опубликованным оценкам на взлом одного ключа нужно: для 256-битной кривой — меньше 500 000 физических кубитов и 18–23 минуты; для RSA-3072 — не больше 38 млн физических кубитов и 13 часов. О машине такого размера публично не известно.**

| Ключи | В этом проекте | Логические кубиты и вентили | Сверхпроводниковый чип | Атомы или ионы |
|---|---|---|---|---|
| 256-битные кривые | secp256k1: ECDSA, Schnorr (BIP-340) (44 строки) | 835 кубитов, 2,0·10⁹ Тоффоли (Luo et al. 2026); 1 457 кубитов, 3,9·10⁷ Тоффоли (Häner et al. 2026) | < 500 000 кубитов, 18–23 минуты (Babbush et al. 2026) | 19 397 ионов, 41 день (Häner et al. 2026); 26 000 атомов, 10 дней (Cain et al. 2026) |
| RSA-3072 | RSA (7 строк) | 2 043 кубита, 1,9·10¹⁰ Тоффоли (Gidney 2025); 9 287 кубитов, 8,9·10⁹ Тоффоли (Gidney, Ekerå 2021) | 38 млн кубитов, 13 часов (Gidney, Ekerå 2021) | оценки нет |
| RSA-4096 | RSA (4 строки) | 2 692 кубита, 4,0·10¹⁰ Тоффоли (Gidney 2025); 12 386 кубитов, 2,1·10¹⁰ Тоффоли (Gidney, Ekerå 2021) | 55 млн кубитов, 23 часа (Gidney, Ekerå 2021) | оценки нет |

Размер или кривая в коде не названы: ECDSA (35 строк), ECDH (15 строк), RSA (7 строк), Pedersen commitment (5 строк). Какая строка подходит, решает ключ.

- Кривые уступают раньше RSA: им хватает меньшей машины, и счёт идёт на минуты, а не на дни.
- Более длинный ключ почти не помогает: RSA на 4096 бит вместо 2048 стоит в 1,9 раза больше логических кубитов и в 6,2 раза больше вентилей (Gidney 2025); кривая на 384 бита вместо 256 — в 1,5 раза больше логических кубитов и в 3,4 раза больше вентилей (Luo et al. 2026). Помогает только другой алгоритм.
- Машина вскрывает ключи по одному: 256-битная кривая занимает 18–23 минуты, а если первую половину вычислить заранее, 9–12 (Babbush et al. 2026), то есть примерно от 60 до 160 ключей в сутки; RSA-2048 — меньше 7 дней (Gidney 2025). Первыми того стоят ключи, которые открывают больше всего: корневые, ключи подписи, казначейские, ключи валидаторов, а также ключи шифрования, которые хранят годами: один прогон открывает всё, что когда-либо зашифровано на такой ключ. Записанный сеанс с собственным ключом требует отдельного прогона. В этом проекте таблица ролей выше начинается так: проверка прошивки и загрузки (корень доверия).
- Платёж уязвим, пока ждёт своего блока: заранее подготовленные машины (не больше 13, связанных квантовой сетью, или 37, связанных обычной) узнали бы закрытый ключ примерно через 21 секунду после появления открытого (Khattar et al. 2026). Адрес, который скрывает открытый ключ, защищает монеты в покое, но не платёж в пути.
- Оценки продолжают снижаться. RSA-2048: 1 млрд кубитов в 2012 году, 20 млн кубитов в 2021-м, < 1 млн кубитов в 2025-м при схожих допущениях. 256-битная кривая: 317 млн кубитов на час работы в 2022 году, < 500 000 кубитов примерно на 20 минут в 2026-м. Другим конструкциям нужно ещё меньше: 22 593 cat-кубита для RSA-2048 (3,1 дня), 19 397 ионов для secp256k1 (41 день).
- Симметричные ключи и хеши — не то, с чего начинать: на ключ AES-128 нужно около 2¹¹⁷ вентилей на 8·10²⁰ машинах, которые работают рядом примерно год (Jaques et al. 2020).

_Логические кубиты — с исправлением ошибок: на чипе каждый занимает несколько сотен физических, на атомах и ионах — десятки. У чипа связи между соседями, ошибка 10⁻³ и цикл 1 мкс. Вентили — это вентили Тоффоли, а с пометкой T — вентили T. Числа 2019 и 2021 годов опираются на старые схемы: по ним сравнивают размеры, это не сегодняшняя цена. Те же работы давали 256-битной кривой 67,7 млн кубитов, а RSA-2048 — 20 млн кубитов; новейшие дают < 500 000 кубитов и < 1 млн кубитов. Большинство работ 2025 и 2026 годов — препринты без рецензирования. QSI не называет год появления такой машины: год — это допущение Z на шкале сроков._


### CNSA 2.0 АНБ и эта инвентаризация

**Пока не CNSA 2.0. Строки инвентаризации: вне набора — 62; CNSA 1.0, подлежат замене — 11; нужно проверить набор параметров — 73.**

| Алгоритм (набор параметров) | Строк | Что требует CNSA 2.0 |
|---|---|---|
| **Входит в CNSA 2.0** | | |
| SHA-2 (SHA-512) | 2 | входит в набор |
| **Только CNSA 1.0: подлежит замене** | | |
| RSA (RSA-3072) | 7 | ML-DSA-87 там, где это подпись (для ПО и прошивок — LMS или XMSS), ML-KEM-1024 там, где это шифрование |
| RSA (RSA-4096) | 4 | ML-DSA-87 там, где это подпись (для ПО и прошивок — LMS или XMSS), ML-KEM-1024 там, где это шифрование |
| **Не входит в CNSA 2.0** | | |
| ECDSA (secp256k1) | 34 | ML-DSA-87 (для подписи ПО и прошивок — LMS или XMSS) |
| SHA-2 (SHA-256) | 14 | SHA-384 или SHA-512 |
| Schnorr (BIP-340) | 10 | ML-DSA-87 (для подписи ПО и прошивок — LMS или XMSS) |
| RIPEMD-160 | 2 | SHA-384 или SHA-512 |
| SHAKE (SHAKE256) | 2 | SHA-384 или SHA-512 |
| **Зависит от набора параметров** | | |
| ECDSA | 35 | P-384: только CNSA 1.0; CNSA 2.0: ML-DSA-87 (для подписи ПО и прошивок — LMS или XMSS) |
| ECDH | 15 | P-384: только CNSA 1.0; CNSA 2.0: ML-KEM-1024 |
| HMAC | 12 | HMAC на SHA-384 или SHA-512 |
| RSA | 5 | RSA-3072, RSA-4096, RSA-7680, RSA-15360: только CNSA 1.0; CNSA 2.0: ML-DSA-87 там, где это подпись (для ПО и прошивок — LMS или XMSS), ML-KEM-1024 там, где это шифрование |
| AES (size set by the key) | 4 | AES-256 |
| RSA | 2 | RSA-3072, RSA-4096, RSA-7680, RSA-15360: только CNSA 1.0; CNSA 2.0: ML-DSA-87 (для подписи ПО и прошивок — LMS или XMSS) |

_Не оценивались: строк видов, для которых в наборе нет алгоритма (режимы, хеширование паролей, протоколы, форматы, системы доказательств), — 11; строк библиотек — 1: CNSA 2.0 оценивает алгоритмы, а не пакеты; строк, не сопоставленных с реестром, — 0._

**Названо в рекомендации АНБ от 2 декабря 2026.** Рекомендация просит отметить в инвентаризации, в частности, DSA, эллиптические кривые, кроме P-384 и P-521, для ECDH и ECDSA, EdDSA, устаревшие группы Диффи — Хеллмана и криптографию на спариваниях. Строк инвентаризации этих видов: 34.

| Алгоритм (набор параметров) | Строк |
|---|---|
| ECDSA (secp256k1) — ECDH или ECDSA на кривой, кроме P-384 и P-521 | 34 |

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
| P1 | QSI-2026-77614 | Немедленно отзовите/замените ключ из tools/fakeprod_attest.pem и ограничьте доступ к файлу. | краткосрочное снижение риска | Старый ключ отозван, новый развёрнут. |
| P1 | QSI-2026-77615 | Немедленно отзовите/замените ключ из tools/fakeprod_v2.pem и ограничьте доступ к файлу. | краткосрочное снижение риска | Старый ключ отозван, новый развёрнут. |
| P2 | QSI-2026-77621 | Обновите werkzeug до исправленной версии (3.1.9). | устранение первопричины | Сканирование зависимостей больше не сообщает GHSA-g6x2-hccm-hh4m (CVE-2026-102598, PYSEC-2026-4312). |
| P2 | QSI-2026-77622 | Обновите setuptools до исправленной версии (83.0.0). | устранение первопричины | Сканирование зависимостей больше не сообщает GHSA-h35f-9h28-mq5c (CVE-2026-59890, PYSEC-2026-3447). |
| P2 | QSI-2026-77623 | Обновите setuptools до исправленной версии (84.1.0). | устранение первопричины | Сканирование зависимостей больше не сообщает GHSA-xmj3-9gf7-h52w. |
| P2 | QSI-2026-77624 | Обновите flask до исправленной версии (3.1.1). | устранение первопричины | Сканирование зависимостей больше не сообщает GHSA-4grg-w6v8-c28g (CVE-2025-47278, PYSEC-2026-1377). |
| P2 | QSI-2026-77625 | Обновите flask до исправленной версии (3.1.3). | устранение первопричины | Сканирование зависимостей больше не сообщает GHSA-68rp-wp8r-4726 (CVE-2026-27205, PYSEC-2026-2151). |
| P2 | QSI-2026-77626 | Обновите python-dotenv до исправленной версии (1.2.2). | устранение первопричины | Сканирование зависимостей больше не сообщает GHSA-mf9w-mj56-hr94 (CVE-2026-28684, PYSEC-2026-2270). |
### 60 дн.

| Приоритет | ID | Действие | Тип | Условие закрытия |
|---|---|---|---|---|
| P1 | QSI-2026-77614 | Перенесите хранение ключей в менеджер секретов или HSM; добавьте сканирование секретов в CI и pre-commit; очистите историю. | устранение первопричины | Сканирование секретов обязательно в CI; ключей в истории нет. |
| P1 | QSI-2026-77615 | Перенесите хранение ключей в менеджер секретов или HSM; добавьте сканирование секретов в CI и pre-commit; очистите историю. | устранение первопричины | Сканирование секретов обязательно в CI; ключей в истории нет. |
### 90 дн.

| Приоритет | ID | Действие | Тип | Условие закрытия |
|---|---|---|---|---|
| P3 | QSI-2026-77596 | Внесите RSA (file:SECURITY.md) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-77607 | Внесите RSA (file:release/scripts/dev_fw_pub_key_A.pub) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-77608 | Внесите RSA (file:release/scripts/dev_fw_pub_key_B.pub) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-77609 | Внесите RSA (file:release/scripts/dev_fw_pub_key_C.pub) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-77610 | Внесите RSA (file:release/scripts/v2pk1.pub) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-77611 | Внесите RSA (file:release/scripts/v2pk2.pub) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-77612 | Внесите RSA (file:release/scripts/v2pk3.pub) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-77613 | Внесите RSA (file:release/scripts/v2pkdev.pub) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-77597 | Внесите ECDSA (исходный код) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-77598 | Внесите RSA (исходный код) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-77603 | Внесите ECDH (исходный код) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-77605 | Внесите ECDSA (исходный код) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-77606 | Внесите Schnorr (BIP-340) (исходный код) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-77599 | Внесите RSA (исходный код) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-77600 | Внесите ECDSA (исходный код) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-77601 | Внесите ECDH (исходный код) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-77602 | Внесите ECDSA (исходный код) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-77604 | Внесите RSA (исходный код) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-77616 | Внесите RSA (file:components/libwally-core/upstream/SECURITY.md) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-77618 | Внесите Pedersen commitment (исходный код) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-77617 | Внесите Schnorr (BIP-340) (исходный код) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P4 | QSI-2026-77596 | Запланируйте переход с RSA на ML-DSA (FIPS 204) там, где это подпись, или ML-KEM (FIPS 203) там, где это шифрование, — в гибридной форме, где это поддерживает экосистема; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь RSA только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-77607 | Запланируйте переход с RSA на ML-DSA (FIPS 204) там, где это подпись, или ML-KEM (FIPS 203) там, где это шифрование, — в гибридной форме, где это поддерживает экосистема; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь RSA только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-77608 | Запланируйте переход с RSA на ML-DSA (FIPS 204) там, где это подпись, или ML-KEM (FIPS 203) там, где это шифрование, — в гибридной форме, где это поддерживает экосистема; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь RSA только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-77609 | Запланируйте переход с RSA на ML-DSA (FIPS 204) там, где это подпись, или ML-KEM (FIPS 203) там, где это шифрование, — в гибридной форме, где это поддерживает экосистема; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь RSA только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-77610 | Запланируйте переход с RSA на ML-DSA (FIPS 204) там, где это подпись, или ML-KEM (FIPS 203) там, где это шифрование, — в гибридной форме, где это поддерживает экосистема; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь RSA только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-77611 | Запланируйте переход с RSA на ML-DSA (FIPS 204) там, где это подпись, или ML-KEM (FIPS 203) там, где это шифрование, — в гибридной форме, где это поддерживает экосистема; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь RSA только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-77612 | Запланируйте переход с RSA на ML-DSA (FIPS 204) там, где это подпись, или ML-KEM (FIPS 203) там, где это шифрование, — в гибридной форме, где это поддерживает экосистема; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь RSA только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-77613 | Запланируйте переход с RSA на ML-DSA (FIPS 204) там, где это подпись, или ML-KEM (FIPS 203) там, где это шифрование, — в гибридной форме, где это поддерживает экосистема; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь RSA только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-77597 | Запланируйте переход с ECDSA на ML-DSA (FIPS 204) или SLH-DSA (FIPS 205), в гибридной/композитной форме, где это поддерживает экосистема; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь ECDSA только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-77598 | Запланируйте переход с RSA на ML-DSA (FIPS 204) или SLH-DSA (FIPS 205), в гибридной/композитной форме, где это поддерживает экосистема; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь RSA только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-77603 | Запланируйте переход с ECDH на гибридное установление ключей с ML-KEM (FIPS 203), например X25519MLKEM768 в TLS 1.3 или mlkem768x25519-sha256 в SSH; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь ECDH только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-77605 | Запланируйте переход с ECDSA на ML-DSA (FIPS 204) или SLH-DSA (FIPS 205), в гибридной/композитной форме, где это поддерживает экосистема; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь ECDSA только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-77606 | Запланируйте переход с Schnorr (BIP-340) на постквантовую схему подписи, которую примет сеть или протокол; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь Schnorr (BIP-340) только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-77599 | Запланируйте переход с RSA на ML-DSA (FIPS 204) или SLH-DSA (FIPS 205), в гибридной/композитной форме, где это поддерживает экосистема; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь RSA только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-77600 | Запланируйте переход с ECDSA на ML-DSA (FIPS 204) или SLH-DSA (FIPS 205), в гибридной/композитной форме, где это поддерживает экосистема; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь ECDSA только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-77601 | Запланируйте переход с ECDH на гибридное установление ключей с ML-KEM (FIPS 203), например X25519MLKEM768 в TLS 1.3 или mlkem768x25519-sha256 в SSH; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь ECDH только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-77602 | Запланируйте переход с ECDSA на ML-DSA (FIPS 204) или SLH-DSA (FIPS 205), в гибридной/композитной форме, где это поддерживает экосистема; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь ECDSA только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-77604 | Запланируйте переход с RSA на ML-DSA (FIPS 204) там, где это подпись, или ML-KEM (FIPS 203) там, где это шифрование, — в гибридной форме, где это поддерживает экосистема; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь RSA только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-77616 | Запланируйте переход с RSA на ML-DSA (FIPS 204) там, где это подпись, или ML-KEM (FIPS 203) там, где это шифрование, — в гибридной форме, где это поддерживает экосистема; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь RSA только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-77619 | В контрактах принимайте подпись одним значением bytes и оставляйте проверку счёту или зарегистрированному проверяющему контракту (ERC-1271, ERC-7913). В базах и интерфейсах храните рядом с каждой подписью и каждым ключом название алгоритма, а предел длины задайте под самую большую схему, которую готовы принять. В коде берите длину по идентификатору алгоритма. Того же просят цели Circle от декабря 2026 года: проверка, которая принимает любой одобренный алгоритм, ключи и подписи с указанием схемы. | устранение первопричины | Повторно просканируйте код и проверьте места вызова из доказательства. |
| P4 | QSI-2026-77618 | Запланируйте переход с Pedersen commitment на систему доказательств на хешах, когда её поддержит протокол; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь Pedersen commitment только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-77617 | Запланируйте переход с Schnorr (BIP-340) на постквантовую схему подписи, которую примет сеть или протокол; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь Schnorr (BIP-340) только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-77627 | Обновите зависимости разработки и сборки из доказательства. | устранение первопричины | Сканирование не сообщает бюллетеней для пакетов инструментов, либо оставшиеся зафиксированы. |

## 11. Использованные инструменты

- blockchain 1.0.1
- bn254 1.0.2
- certificates 1.5.0
- chain_map 1.2.5
- compiled_code 1.0.0
- configs 1.3.0
- crediting 1.5.2
- dependencies 1.9.1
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
- validator_keys 1.5.0
- wallet_login 1.0.0
- withdrawal_contracts 1.0.0
- zk_params 1.0.0
- qsi-engine 1.61.0
- OSV.dev API v1

## 12. Источники и нормативные документы

1. A. Becker et al. — Commercial National Security Algorithm (CNSA) Suite 2.0 Profile for SSH (draft-becker-cnsa2-ssh-profile-08) — IETF Internet-Draft by NSA's Center for Cybersecurity Standards. <https://datatracker.ietf.org/doc/draft-becker-cnsa2-ssh-profile/> (Informational draft, revision 08 of 2026-12-03; read 2026-12-04. Key exchange mlkem1024-sha384 (exchange hash SHA-384 or SHA-512), host and user keys ssh-mldsa-87, AEAD_AES_256_GCM or aes256-gcm@openssh.com, and no other algorithm negotiated; no trust on first use; no host-based, keyboard-interactive or 'none' authentication.)
2. A. Becker, M. Jenkins — Commercial National Security Algorithm (CNSA) Suite 2.0 Profile for TLS 1.3 (draft-becker-cnsa2-tls-profile-06) — IETF Internet-Draft by NSA's Center for Cybersecurity Standards. <https://datatracker.ietf.org/doc/draft-becker-cnsa2-tls-profile/> (Informational draft, revision 06 of 2026-10-30, not an IETF standard; read 2026-12-04. TLS 1.3 or DTLS 1.3 only; TLS_AES_256_GCM_SHA384 first; ML-KEM-1024 (0x0202) the only key exchange a CNSA-compliant server accepts; ML-DSA-87 (0x0906) the only signature, HashML-DSA not permitted; HKDF with SHA-384; no early data; external PSKs only alongside certificates. A connection at TLS 1.2 or lower cannot be CNSA 2.0 compliant.)
3. A. Chailloux, M. Naya-Plasencia, A. Schrottenloher — An Efficient Quantum Collision Search Algorithm and Implications on Symmetric Cryptography (ASIACRYPT 2017; IACR ePrint 2017/847) — IACR ePrint. <https://eprint.iacr.org/2017/847> (peer-reviewed article: Õ(2^{2n/5}) time, O(n) qubits, Õ(2^{n/5}) classical memory)
4. A. G. Fowler, M. Mariantoni, J. M. Martinis, A. N. Cleland — Surface codes: Towards practical large-scale quantum computation (Phys. Rev. A 86, 032324, 2012; arXiv:1208.0928) — American Physical Society / arXiv. <https://arxiv.org/abs/1208.0928> (peer-reviewed article: the surface-code architecture the published CRQC resource estimates assume; the logical error rate falls exponentially in the code distance d while the physical qubits per logical qubit grow as about 2d², which is where the factor of hundreds between logical and physical qubit counts comes from)
5. A. Pappalardo et al. — Shor's algorithm compiled on cat qubits: 22 593 qubits for RSA-2048 in 3.14 days (arXiv:2610.37839) — arXiv. <https://arxiv.org/abs/2610.37839> (preprint (2026-10-27, v2 2026-11-19): RSA-2048 with 22,593 cat qubits in 3.14 days, a 256-bit curve with 29,588 in about an hour, if bit flips are negligible)
6. C. Chevignard, P.-A. Fouque, A. Schrottenloher — Reducing the Number of Qubits in Quantum Discrete Logarithms on Elliptic Curves (IACR ePrint 2026/280) — IACR ePrint. <https://eprint.iacr.org/2026/280> (revision of a EUROCRYPT 2026 paper: 3.12n + o(n) qubits; for n = 256, 1193 qubits and 22 runs of 2^38.98 Toffoli gates)
7. C. Gidney — How to factor 2048 bit RSA integers with less than a million noisy qubits (arXiv:2505.15917) — arXiv. <https://arxiv.org/abs/2505.15917> (preprint (2025-05-21): < 1 million noisy qubits, < 1 week, 0.1% gate error, 1 µs surface-code cycle)
8. C. Gidney, M. Ekerå — How to factor 2048 bit RSA integers in 8 hours using 20 million noisy qubits (Quantum 5, 433) — Quantum. <https://doi.org/10.22331/q-2021-04-15-433> (peer-reviewed article (2021): 10^-3 gate error, 1 µs cycle, 10 µs reaction time)
9. C. Zalka — Grover's quantum searching algorithm is optimal (Phys. Rev. A 60, 2746, 1999; arXiv:quant-ph/9711070) — APS. <https://doi.org/10.1103/PhysRevA.60.2746> (peer-reviewed article: optimal for any success probability; parallel search gains no more than splitting the space)
10. CNSS Policy 15: Use of Public Standards for Secure Information Sharing (March 2025) — Committee on National Security Systems. <https://www.cnss.gov/CNSS/issuances/Policies.cfm> (national policy that makes CNSA binding on National Security Systems, released 2025-03-04 (date from nsa.gov's Post-Quantum Cybersecurity Resources page). As NSA's FAQ v2.2 and its advisory of 2026-12-02 restate it: CNSA 2.0 in new NSS acquisitions from 2027-01-01 unless otherwise noted, equipment that cannot support CNSA 2.0 phased out by 2030-12-31, CNSA 2.0 mandated by 2031-12-31; earlier waivers revoked. The policy text itself was not read by QSI.)
11. Circle — Post-Quantum Readiness Targets: 31 March 2027 for its most sensitive keys; verification that accepts any approved algorithm instead of a single hard-coded one, keys and signatures tagged with the scheme they use, a controlled way to add verifiers — Circle. <https://www.circle.com/blog/circles-post-quantum-readiness-targets> (published 2026-12-14; asks the ecosystem to aim for the same date)
12. Common Vulnerability Scoring System v3.1: Specification Document — FIRST. <https://www.first.org/cvss/v3.1/specification-document> (final)
13. D. J. Bernstein — Cost analysis of hash collisions: Will quantum computers make SHARCS obsolete? (2009) — cr.yp.to. <https://cr.yp.to/hash/collisioncost-20090823.pdf> (paper dated 2009-08-23)
14. D. Litinski — How to compute a 256-bit elliptic curve private key with only 50 million Toffoli gates (arXiv:2306.08585) — arXiv. <https://arxiv.org/abs/2306.08585> (preprint (2023-06-14): 6000 modules × 1152 physical qubits, one key per 10 minutes under its architecture assumptions)
15. ERC-1271 — Standard Signature Validation Method for Contracts — Ethereum Improvement Proposals. <https://eips.ethereum.org/EIPS/eip-1271> (Final)
16. ERC-7913 — Signature Verifiers (keys of any length without an address, verifier || key) — Ethereum Improvement Proposals. <https://eips.ethereum.org/EIPS/eip-7913> (Final)
17. F. Valsorda — What to Make of the NSA Advisory — words.filippo.io. <https://words.filippo.io/nsa-advisory/> (expert reading of 2026-12-02 (re-affirmed 2026-12-04) that quotes the advisory: 256-bit elliptic curves (P-256, Curve25519/X25519/Ed25519) are likely broken or much weaker than thought; RSA and P-384 an interim; ML-KEM and ML-DSA fine. An interpretation: NSA has not named the affected algorithms)
18. FIPS 203 — Module-Lattice-Based Key-Encapsulation Mechanism Standard (ML-KEM) — NIST. <https://csrc.nist.gov/pubs/fips/203/final> (final (August 2024))
19. FIPS 204 — Module-Lattice-Based Digital Signature Standard (ML-DSA) — NIST. <https://csrc.nist.gov/pubs/fips/204/final> (final (August 2024))
20. FIPS 205 — Stateless Hash-Based Digital Signature Standard (SLH-DSA) — NIST. <https://csrc.nist.gov/pubs/fips/205/final> (final (August 2024))
21. G. Brassard, P. Høyer, A. Tapp — Quantum Algorithm for the Collision Problem (LATIN '98; arXiv:quant-ph/9705002) — Springer / arXiv. <https://arxiv.org/abs/quant-ph/9705002> (peer-reviewed article: collisions of r-to-one functions in O((N/r)^{1/3}) expected evaluations)
22. H. Luo et al. — Quantum Algorithm for Elliptic Curve Discrete Logarithms with Space-Efficient Point Addition (arXiv:2607.13816) — arXiv. <https://arxiv.org/abs/2607.13816> (preprint (2026-07-15, v3 2026-09-05): 3n + 6 log2 n + O(1) logical qubits; 835 qubits and 2^30.88 Toffoli gates for a 256-bit curve, gate counts for fields of 64 to 512 bits)
23. J. Proos, C. Zalka — Shor's discrete logarithm quantum algorithm for elliptic curves (Quantum Inf. Comput. 3(4), 2003; arXiv:quant-ph/0301141) — Quantum Information & Computation. <https://doi.org/10.26421/QIC3.4-3> (peer-reviewed article)
24. L. K. Grover — A fast quantum mechanical algorithm for database search (STOC 1996) — ACM. <https://doi.org/10.1145/237814.237866> (peer-reviewed article)
25. M. Amy et al. — Estimating the cost of generic quantum pre-image attacks on SHA-2 and SHA-3 (SAC 2016; arXiv:1603.09383) — Springer / arXiv. <https://arxiv.org/abs/1603.09383> (peer-reviewed article: SHA-256 about 2^153.8 surface-code cycles on 2^12.6 logical qubits; SHA3-256 about 2^146.5 cycles on 2^20)
26. M. Cain et al. — Shor's algorithm is possible with as few as 10,000 reconfigurable atomic qubits (arXiv:2603.28627) — arXiv. <https://arxiv.org/abs/2603.28627> (preprint (2026-03-30): a 256-bit curve in about 10 days with 26,000 neutral-atom qubits, RSA-2048 in about 97 days with 102,000; preliminary by the authors' own words)
27. M. Jenkins, A. Becker — CNSA Suite 2.0 Profile for Certificates and Certificate Revocation Lists (draft-jenkins-cnsa2-pkix-profile-08) — IETF Internet-Draft by NSA's Center for Cybersecurity Standards. <https://datatracker.ietf.org/doc/draft-jenkins-cnsa2-pkix-profile/> (Informational draft, revision 08 of 2026-12-02; read 2026-12-04. NSA selected ML-DSA-87 and ML-KEM-1024 from NIST's post-quantum standards; with SHA-384 (preferred) or SHA-512, AES-256 and LMS/XMSS they make up CNSA 2.0. Certificates are signed with ML-DSA-87; HashML-DSA is not permitted.)
28. M. Mosca — Cybersecurity in an Era with Quantum Computers: Will We Be Ready? (IEEE Security & Privacy, 2018) — IEEE. <https://doi.org/10.1109/MSP.2018.3761723> (peer-reviewed article; source of the x + y > z migration inequality)
29. M. Roetteler, M. Naehrig, K. Svore, K. Lauter — Quantum resource estimates for computing elliptic curve discrete logarithms (ASIACRYPT 2017) — IACR / arXiv. <https://arxiv.org/abs/1706.06752> (peer-reviewed article: at most 9n + 2⌈log2 n⌉ + 10 qubits and 448 n^3 log2 n + 4090 n^3 Toffoli gates)
30. M. Webber, V. Elfving, S. Weidt, W. K. Hensinger — The Impact of Hardware Specifications on Reaching Quantum Advantage in the Fault Tolerant Regime (AVS Quantum Science, 2022; arXiv:2108.12371) — AVS / arXiv. <https://doi.org/10.1116/5.0073075> (peer-reviewed article: a 256-bit curve key in one hour with 317 million physical qubits, in one day with 13 million; 10^-3 error, 1 µs cycle, 10 µs reaction)
31. NIAP Policy Letter #33 — CNSA transition for Common Criteria evaluations — National Information Assurance Partnership (NIAP). <https://www.niap-ccevs.org/Policy/policy-ltr-33.pdf> (as summarised by atsec on 2026-09-04 (QSI could not fetch the letter): from 2027-01-01 NIAP accepts into evaluation only products at least CNSA 1.0 compliant (non-compliant ones not posted after 2027-07-01); from 2028-01-01 only products CNSA 2.0 compliant for every cryptographic function (non-compliant ones not posted after 2029-01-01))
32. NIST IR 8547 — Transition to Post-Quantum Cryptography Standards — NIST. <https://csrc.nist.gov/pubs/ir/8547/final> (final (2026-10-27; the initial public draft of November 2024 is obsoleted). Tables 2 and 4: ECDSA, EdDSA and RSA signatures, finite-field and elliptic-curve DH and MQV, and RSA key establishment are deprecated after 2030 and disallowed after 2035 at every key size — the draft deprecated only the 112-bit level. A composite (hybrid) key establishment stays FIPS 140-validatable while one input comes from an approved scheme. Repeats the federal deadlines of OMB M-26-15: post-quantum key establishment by 2030-12-31 and signatures by 2031-12-31 for high value assets and high impact systems)
33. NIST — Post-Quantum Cryptography Standardization: Evaluation Criteria, Security (Call for Proposals, Section 4.A.5) — NIST. <https://csrc.nist.gov/Projects/Post-Quantum-Cryptography/Post-Quantum-Cryptography-Standardization/Evaluation-Criteria/Security-(Evaluation-Criteria)> (security categories: AES-128 key search 2^170/MAXDEPTH quantum gates, AES-192 2^233/MAXDEPTH, AES-256 2^298/MAXDEPTH; MAXDEPTH 2^40–2^96)
34. NSA — Announcing the Commercial National Security Algorithm Suite 2.0 (U/OO/194427-22, PP-22-1338, Ver. 1.0) — NSA. <https://media.defense.gov/2025/May/30/2003728741/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS.PDF> (cybersecurity advisory for U.S. National Security Systems; the file at this 2025 address carries the September 2022 Ver. 1.0 text (PP-22-1338). Read in full on 2026-12-07 from a copy the owner saved (automated download is refused). Table IV: AES-256, CRYSTALS-Kyber and -Dilithium at Level V (now ML-KEM-1024 and ML-DSA-87), SHA-384 or SHA-512, and LMS and XMSS for signing firmware and software ('All parameters approved for all classification levels', LMS 'SHA256/192 recommended'; 'all NIST SP 800-208 algorithms are approved for this use case', with SP 800-208's state management and signing in hardware; the FAQ v2.2 of October 2026 narrows this: 'The multi-tree algorithms HSS and XMSSMT are not allowed'). Table V, CNSA 1.0: AES-256, ECDH and ECDSA over P-384, SHA-384, DH and RSA with a 3072-bit minimum modulus. Per-category transition dates (signing 2025/2030; browsers, servers and cloud 2025/2033; networking 2026/2030; operating systems 2027/2033; niche equipment 2030/2033; custom and legacy replaced by 2033; complete by 2035), which CNSS Policy 15 of 2025 overtakes: CNSA 2.0 mandated by 31 December 2031 (FAQ v2.2). Footnote 1: hybrid solutions 'may be allowed or required due to protocol standards, product availability, or interoperability requirements', but CNSA 2.0 algorithms become mandatory to select. 'Using any cryptographic algorithms the National Manager did not approve is generally not allowed, and requires a waiver.')
35. NSA — Immediate Actions to Push Toward Post-Quantum (Cybersecurity Advisory PP-26-4956) — NSA. <https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF> (cybersecurity advisory of 2026-12-02 for National Security Systems, the Department of War and the Defense Industrial Base, cleared for broad release. Six actions: inventory; TLS 1.3 with post-quantum settings ('If needing a hybrid key exchange, configure according to IETF RFC 10024'); CAs and roots for the new algorithms ('RSA 3K or P-384 as the base size for roots', 2K only for legacy support); re-issued certificates, PKI and code signing; vendor updates; isolation and traffic monitoring, with CNSA 1.0 as the interim where CNSA 2.0 cannot run yet. The inventory is to flag 'algorithms not approved in CNSA 2.0 or CNSA 1.0 (e.g., DSA, elliptic curves other than P-384 or P-521 for ECDH or ECDSA, EdDSA, deprecated Diffie-Hellman groups, pairing-based cryptography)', and weaker curves and 'deprecated DH options (e.g., IKE groups 22-24)' are to be removed from preferences. Names no affected algorithm. Its appendix repeats CNSS Policy 15's tables: CNSA 2.0 (ML-DSA-87 'in any use case, including signing firmware and software'; LMS and XMSS; SHA3-384 or SHA3-512 'for internal hardware functionality only') and CNSA 1.0 (ECDH and ECDSA over P-384 only). Read in full on 2026-12-07 from a copy the owner saved (automated download is refused).)
36. NSA — NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems — NSA. <https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/> (press release of 2026-12-02, read 2026-12-07: 'Frontier SI companies have engaged with the U.S. government to responsibly disclose recent discoveries that impact the security of some cryptographic systems currently in use'; firmware signatures and hardware roots of trust first; CNSA 2.0 in acquisitions; inventory, assess risk, triage and implement)
37. NSA — The Commercial National Security Algorithm Suite 2.0 and Quantum Computing FAQ (Ver. 2.2, U/OO/6072712-26, PP-26-3194) — NSA. <https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0__FAQ_v2.2.PDF> (October 2026 (PDF dated 2026-10-13), the version NSA's advisory of 2026-12-02 cites; read in full on 2026-12-07 from a copy the owner saved (automated download is refused). Only single-tree LMS and XMSS ('The multi-tree algorithms HSS and XMSSMT are not allowed'), LMS SHA-256/192 preferred, signers CMVP-validated, verifiers CAVP; SLH-DSA 'not approved for any use in NSS'; validated ML-DSA for all signing uses, HashML-DSA not allowed, external mu fine; SHA3-384/512 only for integrity checks inside hardware, SHA-3 and SHAKE not general-purpose; no FN-DSA, no Ascon; hybrids not required, and NSS PKI without composite certificates. CNSS Policy 15's dates: new acquisitions CNSA 2.0 from 1 January 2027, no new product with a non-quantum-resistant burned-in root of trust from 2027, NIAP archiving from late 2027, equipment that cannot support CNSA 2.0 phased out by 31 December 2030, CNSA 2.0 mandated by 31 December 2031. Cryptocurrencies are 'typically not considered NSS' and 'may choose whether to follow NSA public guidance'.)
38. OSV advisory GHSA-4grg-w6v8-c28g — OSV.dev. <https://osv.dev/vulnerability/GHSA-4grg-w6v8-c28g> (modified 2026-09-10T03:50:24.238504042Z)
39. OSV advisory GHSA-68rp-wp8r-4726 — OSV.dev. <https://osv.dev/vulnerability/GHSA-68rp-wp8r-4726> (modified 2026-09-10T03:49:54.354981590Z)
40. OSV advisory GHSA-g6x2-hccm-hh4m — OSV.dev. <https://osv.dev/vulnerability/GHSA-g6x2-hccm-hh4m> (modified 2026-10-15T14:56:11.020811348Z)
41. OSV advisory GHSA-h35f-9h28-mq5c — OSV.dev. <https://osv.dev/vulnerability/GHSA-h35f-9h28-mq5c> (modified 2026-09-10T03:50:52.323347787Z)
42. OSV advisory GHSA-mf9w-mj56-hr94 — OSV.dev. <https://osv.dev/vulnerability/GHSA-mf9w-mj56-hr94> (modified 2026-09-10T03:51:02.363430883Z)
43. OSV advisory GHSA-xmj3-9gf7-h52w — OSV.dev. <https://osv.dev/vulnerability/GHSA-xmj3-9gf7-h52w> (modified 2026-10-23T22:00:03.739009766Z)
44. OSV.dev — open-source vulnerability database and API — Open Source Security Foundation. <https://osv.dev/> (the database QSI queries for each exactly pinned version; every advisory id in a finding resolves at https://osv.dev/vulnerability/<id>)
45. OWASP Application Security Verification Standard — OWASP. <https://owasp.org/www-project-application-security-verification-standard/> (living standard — check the project page for the current version)
46. P. W. Shor — Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer (SIAM J. Comput., 1997) — SIAM. <https://doi.org/10.1137/S0097539795293172> (peer-reviewed article)
47. P. Webster et al. — The Pinnacle Architecture: Reducing the cost of breaking RSA-2048 to 100 000 physical qubits using quantum LDPC codes (arXiv:2602.11457) — arXiv. <https://arxiv.org/abs/2602.11457> (preprint (2026-02-12, v2 2026-05-05): RSA-2048 in a month with 94,000, a week with 135,000 or a day with 381,000 physical qubits; needs links beyond neighbours)
48. R. Babbush et al. — Securing Elliptic Curve Cryptocurrencies against Quantum Vulnerabilities: Resource Estimates and Mitigations (arXiv:2603.28846) — arXiv. <https://arxiv.org/abs/2603.28846> (preprint (2026-03-30, v2 2026-04-15): 256-bit ECDLP with < 1200 logical qubits and < 90 M Toffoli gates (or < 1450 and < 70 M); < 500,000 physical qubits at 10^-3 error, minutes)
49. S. Jaques, M. Naehrig, M. Roetteler, F. Virdia — Implementing Grover oracles for quantum key search on AES and LowMC (EUROCRYPT 2020; arXiv:1910.01700) — Springer / arXiv. <https://arxiv.org/abs/1910.01700> (peer-reviewed article: lower cost estimates for the AES key searches that define the NIST categories)
50. T. Häner et al. — Computing 256-bit elliptic curve discrete logarithms in 26 days on a fault-tolerant trapped-ion quantum computer with 20,000 qubits (arXiv:2609.05625) — arXiv. <https://arxiv.org/abs/2609.05625> (preprint (2026-09-04): secp256k1 with 19,397 physical ions, 25.7 days per attempt at a 63% chance of success; 1,457 logical qubits, 39 million Toffoli gates)
51. T. Khattar, A. Zalcman, M. Ekerå, R. Babbush, C. Gidney — Quantum attacks on elliptic curve cryptography within the block times of most cryptocurrencies (arXiv:2612.13694) — arXiv. <https://arxiv.org/abs/2612.13694> (preprint (2026-12-08): machines prepared in advance (at most 13 on a quantum network or 37 on an ordinary one) find a secp256k1 key about 21 seconds after the public key is known)
52. V. Gheorghiu, M. Mosca — Benchmarking the quantum cryptanalysis of symmetric, public-key and hash-based cryptographic schemes (arXiv:1902.02332) — arXiv. <https://arxiv.org/abs/1902.02332> (preprint (2019-02-07): physical qubits that finish in 24 hours at 10^-3 error and a 200 ns cycle, RSA of 1024 to 15360 bits and curves P-160 to P-521 on one yardstick)

## Приложения: Криптографическая инвентаризация

По происхождению: манифесты зависимостей 1 (0 уязвимы для алгоритма Шора) · ключи и сертификаты 7 (7 уязвимы для алгоритма Шора) · собственный код 40 (22 уязвимы для алгоритма Шора) · сторонний код в дереве 112 (88 уязвимы для алгоритма Шора).

| Алгоритм | Параметр | Библиотека | Квантовый статус | Классический статус | Количество | Мест | Примеры |
|---|---|---|---|---|---|---|---|
| RIPEMD-160 | RIPEMD-160 |  | слаб классически | устаревающий | 2 | 2 | components/libwally-core/upstream/src/ccan/ccan/crypto/ripemd160/ripemd160.c; components/libwally-core/upstream/src/ccan/ccan/crypto/ripemd160/ripemd160.h |
| AES (size set by the key) |  |  | сниженный запас (Гровер), одобрен | допустимо | 4 | 4 | components/libwally-core/upstream/src/aes.c; components/libwally-core/upstream/src/swig_python/contrib/aes.py; main/aes.c |
| HMAC |  |  | сниженный запас (Гровер), одобрен | допустимо | 12 | 12 | bootloader_components/bootloader_support/src/flash_encrypt.c:378; bootloader_components/bootloader_support/src/secure_boot.c:311; components/libwally-core/upstream/include/wally.hpp:146 |
| PBKDF2 |  |  | сниженный запас (Гровер), одобрен | допустимо | 1 | 1 | components/libwally-core/upstream/src/pbkdf2.c |
| SHA-2 | SHA-512 |  | сниженный запас (Гровер), одобрен | допустимо | 2 | 2 | components/libwally-core/upstream/src/ccan/ccan/crypto/sha512/sha512.c:169; components/libwally-core/upstream/src/ccan/ccan/crypto/sha512/sha512.h |
| SHAKE | SHAKE256 |  | сниженный запас (Гровер), одобрен | допустимо | 2 | 2 | main/utils/shake256.c; main/utils/shake256.h |
| scrypt |  |  | сниженный запас (Гровер), одобрен | допустимо | 5 | 5 | components/libwally-core/upstream/src/scrypt.c; components/libwally-core/upstream/src/scrypt/crypto_scrypt.c; components/libwally-core/upstream/src/scrypt/crypto_scrypt_smix.c |
| SHA-2 | SHA-256 |  | Гровер: допустимо по NIST, ниже рекомендаций ECCG/ANSSI | допустимо | 14 | 14 | components/cUR/src/sha256/sha256.c:33; components/cUR/src/sha256/sha256.h; components/cUR/src/sha256/sha256_compat.h |
| Crypto library | ==3.20.0 | pycryptodome (PyCryptodome) | н/п | допустимо | 1 | 1 | requirements.txt:101 |
| ECDH |  |  | уязвим (Шор) | допустимо | 15 | 15 | components/libwally-core/upstream/include/wally.hpp:420; components/libwally-core/upstream/include/wally_crypto.h:876; components/libwally-core/upstream/include/wally_elements.h:61 |
| ECDSA |  |  | уязвим (Шор) | допустимо | 35 | 35 | bootloader_components/bootloader_support/src/esp32c6/bootloader_ecdsa.c; bootloader_components/bootloader_support/src/secure_boot_v1/secure_boot_signatures_app.c:118; bootloader_components/bootloader_support/src/secure_boot_v2/secure_boot_ecdsa_signature.c:112 |
| ECDSA | secp256k1 |  | уязвим (Шор) | допустимо | 34 | 34 | components/libwally-core/upstream/setup.py:58; components/libwally-core/upstream/src/amalgamation/combined.c:34; components/libwally-core/upstream/src/internal.h:36 |
| Pedersen commitment |  |  | уязвим (Шор) | допустимо | 5 | 5 | components/libwally-core/upstream/src/elements.c:39; components/libwally-core/upstream/src/secp256k1/include/secp256k1_generator.h:103; components/libwally-core/upstream/src/secp256k1/include/secp256k1_rangeproof.h:74 |
| RSA | 4096-bit |  | уязвим (Шор) | допустимо | 4 | 4 | SECURITY.md (line 52); components/libwally-core/upstream/SECURITY.md (line 52) |
| RSA |  |  | уязвим (Шор) | допустимо | 7 | 7 | bootloader_components/bootloader_support/src/secure_boot_v2/secure_boot_rsa_signature.c:26; jade_attest.py:41; jade_bip85_rsa_sign.py |
| RSA | 3072-bit |  | уязвим (Шор) | допустимо | 7 | 7 | release/scripts/dev_fw_pub_key_A.pub (line 1); release/scripts/dev_fw_pub_key_B.pub (line 1); release/scripts/dev_fw_pub_key_C.pub (line 1) |
| Schnorr (BIP-340) |  |  | уязвим (Шор) | допустимо | 10 | 10 | components/libwally-core/upstream/include/wally_crypto.h:373; components/libwally-core/upstream/src/psbt.c:4915; components/libwally-core/upstream/src/secp256k1/include/secp256k1_schnorrsig.h:82 |

_Длинные списки здесь сгруппированы; полный список по файлам — в JSON-версии отчёта, подписанной тем же ключом._

## Приложения: Входные файлы

| Файл | Размер | SHA-256 | Маскирования |
|---|---|---|---|
| SECURITY.md | 5789 | `f7d968f6335f3b0d872a524a76330be093d8f99873f48b985dca9166fc91aed6` | 0 |
| bootloader_components/bootloader_support/bootloader_flash/include/bootloader_flash.h | 1877 | `bd9d6c7ad917e137f87dd8cacb8f97d7be23cb155aff14deade2a177cac558d1` | 0 |
| bootloader_components/bootloader_support/bootloader_flash/include/bootloader_flash_config.h | 2529 | `2b5aa5309c21e579f88598ba615518dabae5c0c81f2fbb8c5cb2c0d667082b9a` | 0 |
| bootloader_components/bootloader_support/bootloader_flash/include/bootloader_flash_override.h | 3437 | `3d31d401d3cf3424c42ee04a96ab82b3915573302bf66c241f0910e0b00d52e8` | 0 |
| bootloader_components/bootloader_support/bootloader_flash/include/bootloader_flash_priv.h | 6862 | `661a09bbfb98fab06dec78a6ada98c3a808549e65522a56fd2accdb172173f83` | 0 |
| bootloader_components/bootloader_support/bootloader_flash/include/esp_private/bootloader_flash_internal.h | 793 | `e866478c4005f9b10393137a765001b106d3741746e02879b18c50af0d104990` | 0 |
| bootloader_components/bootloader_support/bootloader_flash/include/flash_qio_mode.h | 647 | `af2a0d2013b6f76734af50f0dc2ae02a7463e3e8da97743842a435ab134ee992` | 0 |
| bootloader_components/bootloader_support/bootloader_flash/src/bootloader_flash.c | 37234 | `b3bbd14204d9efba1171a2983d9cd67adaf6b5a4eec60ba4dac2df2c50ccceea` | 0 |
| bootloader_components/bootloader_support/bootloader_flash/src/bootloader_flash_config_esp32.c | 18441 | `5bde7e0ae5ca6bc9fdd86e131da76414c02661719f49158c648a5aeb49817d2c` | 0 |
| bootloader_components/bootloader_support/bootloader_flash/src/bootloader_flash_config_esp32c2.c | 9795 | `ff34d059fa8549448bb4e12f87e77d3272d2050df19415246f4b5196bbb888e8` | 0 |
| bootloader_components/bootloader_support/bootloader_flash/src/bootloader_flash_config_esp32c3.c | 10590 | `306ca0bf2e96fafb397f3abda8f5f79e444548163fe1daf2fda247aeb771cc9a` | 0 |
| bootloader_components/bootloader_support/bootloader_flash/src/bootloader_flash_config_esp32c5.c | 9971 | `0c1a2152eb8dd507616b51b1b817d6b60bf91149784456523eee34be5ff3844e` | 0 |
| bootloader_components/bootloader_support/bootloader_flash/src/bootloader_flash_config_esp32c6.c | 9039 | `205ae07146acb70679aefe279585224c3799a2869ea4086cdd7ce629b8fbccfa` | 0 |
| bootloader_components/bootloader_support/bootloader_flash/src/bootloader_flash_config_esp32c61.c | 9534 | `177fffd894e80e474f4c000ccb4c91200b0b4d60475849bf33ec246c15b1ad80` | 0 |
| bootloader_components/bootloader_support/bootloader_flash/src/bootloader_flash_config_esp32h2.c | 9177 | `15d2c8829bbca2e9bcb320c20208b34cb90811a21e852e953b162ab000f7341c` | 0 |
| bootloader_components/bootloader_support/bootloader_flash/src/bootloader_flash_config_esp32h21.c | 8774 | `c46f8c522bd6c557bb13623400bafa4c18256acdd9ba095d2b44540c132f5cdc` | 0 |
| bootloader_components/bootloader_support/bootloader_flash/src/bootloader_flash_config_esp32h4.c | 8556 | `ba6ff81331eab3cf80f7a2a1daa466e63c70cac5bf743aea763673b3ac88d4e0` | 0 |
| bootloader_components/bootloader_support/bootloader_flash/src/bootloader_flash_config_esp32p4.c | 9354 | `691514e447048332bb6a433d309f4b554c2cc0df00b1ed457fd66acda8696d06` | 0 |
| bootloader_components/bootloader_support/bootloader_flash/src/bootloader_flash_config_esp32s2.c | 10611 | `623c7d69c262f9d4e1f355a2f9e325adfddfbd5e25e1c0f45136a8a69d66b9c6` | 0 |
| bootloader_components/bootloader_support/bootloader_flash/src/bootloader_flash_config_esp32s3.c | 12053 | `f968dd6b8f36c069ae9547627b11daff41d1fcfdcde21162b3563947f6697a79` | 0 |
| bootloader_components/bootloader_support/bootloader_flash/src/flash_qio_mode.c | 8730 | `4831aa6e28e42ebff84f9e68520594d1691b71f3739ac9c667a4a1842e42fcf9` | 0 |
| bootloader_components/bootloader_support/include/bootloader_clock.h | 490 | `4fa3b3ac268fa5998d2af27b7d9f0ccc9195969709afeaf00b7b5fafa5e66cbb` | 0 |
| bootloader_components/bootloader_support/include/bootloader_common.h | 11529 | `6f0d60cce67b00fe0516e63614df757b10f23938db884356b96ce230e02cf96f` | 0 |
| bootloader_components/bootloader_support/include/bootloader_mem.h | 237 | `1b36a71e1d49dd8f755d71f9d505d6690384a9768ecc51d38437abb3c61a598a` | 0 |
| bootloader_components/bootloader_support/include/bootloader_memory_utils.h | 7119 | `99f1f75fcf088b3ddea4849f9b6cc62134f6768d6b9dc029fb7ba05dfa1e6d9e` | 0 |
| bootloader_components/bootloader_support/include/bootloader_random.h | 1840 | `27168710f9bc067a988e4cda1b54d3347f2989d14864e0dcbc0d717f04956063` | 0 |
| bootloader_components/bootloader_support/include/bootloader_util.h | 772 | `53c7b4a241e3fa55b6e6d45fa56b90bbb4fab7168c20c3501690dc6c73af0d0b` | 0 |
| bootloader_components/bootloader_support/include/bootloader_utility_tee.h | 1510 | `90bb32d202f9ed02b48a560f253928f4e070a1e812d486893c296843ac49f396` | 0 |
| bootloader_components/bootloader_support/include/esp_app_format.h | 5861 | `34657b34c7408443186c2d4007edc0c6dc0ca1afc8f7b31e730266c56e249661` | 0 |
| bootloader_components/bootloader_support/include/esp_flash_data_types.h | 274 | `df4bffffeda5985df665000b9e76d29fb792c2741cc50871d2680d7b3234eef8` | 0 |
| bootloader_components/bootloader_support/include/esp_flash_encrypt.h | 7899 | `3ecc1f07550f55105d0227d7e833c4497c90913afe1b510f41479f06f05d59b0` | 0 |
| bootloader_components/bootloader_support/include/esp_flash_partitions.h | 5327 | `fb6c020402ae7793f1c3aeb14997ffed92bc5841a2fc930630008e6f83783a63` | 0 |
| bootloader_components/bootloader_support/include/esp_image_format.h | 9281 | `5c4f045b248d834fc64d6e3ba7bdc79381de1d1b45cb1c529ef104af7e3cefd9` | 0 |
| bootloader_components/bootloader_support/include/esp_secure_boot.h | 16403 | `85f65968af185648e5b8bb3c9e87f70f2c034bebef18be975c9f66d99ed096f7` | 0 |
| bootloader_components/bootloader_support/include/esp_tee_ota_utils.h | 1784 | `b08685e03d42cd2002abb6c3804efb36d8ec3951a019f5cd237f916fefdc17ef` | 0 |
| bootloader_components/bootloader_support/private_include/bootloader_config.h | 1060 | `480292bce0c7eac45fdbe075fecb8f0f54c7f74b4d45a7c04b56a08ed3211288` | 0 |
| bootloader_components/bootloader_support/private_include/bootloader_console.h | 586 | `d36d39783087a83a0f03e682e2c8edb770e443a07810c9716ba99385da84704f` | 0 |
| bootloader_components/bootloader_support/private_include/bootloader_init.h | 1299 | `fa62e01c5c2456603e03bed3157edcb2a0cb7641957d05b80b5de3dfabc5fcd3` | 0 |
| bootloader_components/bootloader_support/private_include/bootloader_sha.h | 1244 | `bf2312c1c6323087d4154883a98e6d232739579d11b8a9a1151a5c97b395e955` | 0 |
| bootloader_components/bootloader_support/private_include/bootloader_signature.h | 1227 | `56249ff0eda4f20ec3c32fd0d221b543de067f2bb7eab065b07d73d3b56640b6` | 0 |
| bootloader_components/bootloader_support/private_include/bootloader_soc.h | 740 | `10231f6b2ee9f69a31fbc1466cf6bbe9cc3d8539d5ea3e386041c940dc702417` | 0 |
| bootloader_components/bootloader_support/private_include/bootloader_utility.h | 5856 | `913ed73e9d1a9f94d38145dbc18977acc682f78746ad121be72359e11a22fc12` | 0 |
| bootloader_components/bootloader_support/src/bootloader_clock_init.c | 10360 | `0062d5f4531da61910c19bd9aabdeebaced2a1db776c66f8ab90ab4e0f051892` | 0 |
| bootloader_components/bootloader_support/src/bootloader_clock_loader.c | 264 | `9183380f9b86a9caba3a139cf2fe3539ac1aa4b133b3b98a8f4b4dc3cf74fec7` | 0 |
| bootloader_components/bootloader_support/src/bootloader_common.c | 7247 | `b0d06c886732d0ea814bf477d33c071f4dee8e8a8ffb3b8b7e2f58ea122533e4` | 0 |
| bootloader_components/bootloader_support/src/bootloader_common_loader.c | 10297 | `de0e6cbe7e1eea76af374fe867c11fcbf7e8cd17ab4fa2e123b10f7ce277ade5` | 0 |
| bootloader_components/bootloader_support/src/bootloader_console.c | 5639 | `3b735a187e3fc7bd92bfc0861a11a7d78159f259759e5af1c84bd7c85ede1830` | 0 |
| bootloader_components/bootloader_support/src/bootloader_console_loader.c | 2606 | `ece56669cd81253420ac9b35ee44e93f807e828790e7916e103d1d0036055a91` | 0 |
| bootloader_components/bootloader_support/src/bootloader_efuse.c | 1225 | `a5325c6a8ec259e41ad7b841f1d3b2453ceca57ed233061babed2fecf35bec50` | 0 |
| bootloader_components/bootloader_support/src/bootloader_init.c | 4540 | `52d84a4456b5472179a8cbc670f6cac46d8cf02f1a2c424f61c21bb45846aa13` | 0 |
| bootloader_components/bootloader_support/src/bootloader_mem.c | 1347 | `42e56744c33d9a17845f9446645e0a921ae18aeccdc5c25ed484f52d65ac025d` | 0 |
| bootloader_components/bootloader_support/src/bootloader_panic.c | 774 | `7d148cc10ee5e75aec9a90be974971356b4503d317e22d6abd446b318e298767` | 0 |
| bootloader_components/bootloader_support/src/bootloader_random.c | 3192 | `eb710fc31bcde2692061a81d76f4faf3b2358ad5c8ef70e9cc150f7ca7f67508` | 0 |
| bootloader_components/bootloader_support/src/bootloader_random_esp32.c | 5330 | `c0de56ab57b7061423dcc6e17059fa82cb3186bef7a60b7abc16ae33b5c13024` | 0 |
| bootloader_components/bootloader_support/src/bootloader_random_esp32c2.c | 3311 | `3024976ed49a6660efc332d0114e637d3e78efc830aa0e73b6cb71446d5f1071` | 0 |
| bootloader_components/bootloader_support/src/bootloader_random_esp32c3.c | 3300 | `50331fd993343aca54e7367cff2568a9a3ee88858384fa1b46bb497e4c472b0f` | 0 |
| bootloader_components/bootloader_support/src/bootloader_random_esp32c5.c | 2868 | `b4bb0ec047b12fcff66d6573566ea485b555c89c66c9af31fc7e07aa14f670ee` | 0 |
| bootloader_components/bootloader_support/src/bootloader_random_esp32c6.c | 2642 | `2c583c96196292f19fcd5d0f6b83f08e85120d6d075677dff5520661754fe0b2` | 0 |
| bootloader_components/bootloader_support/src/bootloader_random_esp32c61.c | 2712 | `8b6ad7f7d730bb2bbb3676761f3c952ee50a8688342e1e2f628723a08715c97d` | 0 |
| bootloader_components/bootloader_support/src/bootloader_random_esp32h2.c | 2581 | `0663fe2174dc1cf14db4b43d480ded66d189475a21f1a33f6856edbb359c5f0b` | 0 |
| bootloader_components/bootloader_support/src/bootloader_random_esp32p4.c | 2718 | `82ce1d65a90931bc469fa5c6284b148d2b0e1003b77279f003e1bb44936d57c1` | 0 |
| bootloader_components/bootloader_support/src/bootloader_random_esp32s2.c | 3893 | `b9538aa2d4df138e25150e68fae572ef259d05c3e6cabd0aa64c19742af3253f` | 0 |
| bootloader_components/bootloader_support/src/bootloader_random_esp32s3.c | 4670 | `8a0536dffbe5f7606fd3cde904ca2913472695aee723fc53b6490815b240eb4f` | 0 |
| bootloader_components/bootloader_support/src/bootloader_sha.c | 7384 | `6a484ea3293b06f37e8e18c9c53f877bd1cae94738c74a9b1c6eef71171e2199` | 0 |
| bootloader_components/bootloader_support/src/bootloader_utility.c | 53824 | `31a22de7e0b2f45f2407d47991217832e9b33848130ed938929335df265d216b` | 0 |
| bootloader_components/bootloader_support/src/bootloader_utility_tee.c | 10079 | `f054b7ec5633860a20579a9246ed275256c361a4aa5b07003117ce08c25019eb` | 0 |
| bootloader_components/bootloader_support/src/esp32/bootloader_esp32.c | 8936 | `da683a459ca260c114cbfa4c3aa3328e80270e50fd198eb8e3d9f43d3c4ad04d` | 0 |
| bootloader_components/bootloader_support/src/esp32/bootloader_soc.c | 295 | `f01312d10e48b053b70961f7bd596adc1d6517467f77ee8e356dbb742b29fef1` | 0 |
| bootloader_components/bootloader_support/src/esp32/flash_encryption_secure_features.c | 3474 | `c06887936b3f9a3bbc2d1d17de60490a322d0abdd004881dd706a5dab3a82d9d` | 0 |
| bootloader_components/bootloader_support/src/esp32/secure_boot_secure_features.c | 3303 | `10bb4c7298f91b02ce29cbf92cb892659a4e105f1fe96324f79493e8f1856ae8` | 0 |
| bootloader_components/bootloader_support/src/esp32c2/bootloader_esp32c2.c | 4484 | `7d98173f58402a5f3e4e9e5a673866c9805500ad20e796235fe26c4a2cb735ed` | 0 |
| bootloader_components/bootloader_support/src/esp32c2/bootloader_soc.c | 629 | `138fd6193c57a666f327814db33657468c9978ea8e49115d37c0e7241c51b9c8` | 0 |
| bootloader_components/bootloader_support/src/esp32c2/flash_encryption_secure_features.c | 1248 | `68e937a0550756fb6f41423ef210022d83c1b386de45e8f49309512471cec57f` | 0 |
| bootloader_components/bootloader_support/src/esp32c2/secure_boot_secure_features.c | 2157 | `c298219c1a452578e9dac3ff3510db064eb5e98948a22f23d98531da95e1f430` | 0 |
| bootloader_components/bootloader_support/src/esp32c3/bootloader_esp32c3.c | 6089 | `d0df10924a750ab447f7fb1d86d681eb1477937757e3bdfe1dfaa842029b29d7` | 0 |
| bootloader_components/bootloader_support/src/esp32c3/bootloader_soc.c | 800 | `814c099f8f8dd6be555e4693f27ac6f3e629bc349852f6e932fbaebdab79332a` | 0 |
| bootloader_components/bootloader_support/src/esp32c3/flash_encryption_secure_features.c | 2164 | `ef0e2f91a765cbbc378896e6d41ca78ca24274a7304526882dfe6aeffdc6d248` | 0 |
| bootloader_components/bootloader_support/src/esp32c3/secure_boot_secure_features.c | 2317 | `8446676eaac0de187f9dcad1191e09f270ee0365d5d60944f5417ee330162587` | 0 |
| bootloader_components/bootloader_support/src/esp32c5/bootloader_esp32c5.c | 5768 | `d548f2a75b168a53c637a447eb050568da28ef3ed65c0ab0de7fefb16c422b23` | 0 |
| bootloader_components/bootloader_support/src/esp32c5/bootloader_soc.c | 1217 | `9a0265b068a7e7db1fde9894083ab65c83b692d802629cd1dd043e60057bbf42` | 0 |
| bootloader_components/bootloader_support/src/esp32c5/flash_encryption_secure_features.c | 3064 | `de9e28104dd6e8f827d1f4490379dc251f4c196a028897abfbfd94ed26a999d2` | 0 |
| bootloader_components/bootloader_support/src/esp32c5/secure_boot_secure_features.c | 2430 | `38fa3483cd9709dca284363f85a1a077a58fd686f8297ef14323c5b05e5f503b` | 0 |
| bootloader_components/bootloader_support/src/esp32c6/bootloader_ecdsa.c | 1610 | `1df714de84d32fa0defbf02f6ee811d49a0715c3811d58fb1d14163eec4d5108` | 0 |
| bootloader_components/bootloader_support/src/esp32c6/bootloader_esp32c6.c | 5538 | `be435b9f08acbb79db3e525021d0ec62b0a37c0405b4f45bc311d5f1af07a363` | 0 |
| bootloader_components/bootloader_support/src/esp32c6/bootloader_soc.c | 596 | `93b874a7ed3db4d368658aa6b6fda3da13e88c6b4434807220a266c0b6a486a3` | 0 |
| bootloader_components/bootloader_support/src/esp32c6/flash_encryption_secure_features.c | 2190 | `e16a74bd1a9c69cf58b568c98cf0f5ce66663d3d3229cea73483f82cc44eb56b` | 0 |
| bootloader_components/bootloader_support/src/esp32c6/secure_boot_secure_features.c | 2312 | `da63e47fd766bceae0ce7dc9ac516c202381e9a4553ef7cf2aece2abf322b1a4` | 0 |
| bootloader_components/bootloader_support/src/esp32c61/bootloader_esp32c61.c | 5451 | `78af0b6774452a35f5d28223b26055106bd6d94f971d763801a0c632695d758a` | 0 |
| bootloader_components/bootloader_support/src/esp32c61/bootloader_soc.c | 1175 | `bf20f7202afd71054ceb89104402a0f99ffc920083ee4916c61e8e69888bc790` | 0 |
| bootloader_components/bootloader_support/src/esp32c61/flash_encryption_secure_features.c | 2509 | `8c3babb940d0478da3ddc5508b78dd6d3e7361db0a8bbe7afe5c84770c53537f` | 0 |
| bootloader_components/bootloader_support/src/esp32c61/secure_boot_secure_features.c | 2340 | `968eb3b1987baeb1392543ca549f4c5eb7359ec0d0624bf98c8e006820fdd74e` | 0 |
| bootloader_components/bootloader_support/src/esp32h2/bootloader_esp32h2.c | 5415 | `f6a1e1c9f8b908aeba50a24a5cf84da94a902f4ed1275ae96fa29813ebc4cebd` | 0 |
| bootloader_components/bootloader_support/src/esp32h2/bootloader_soc.c | 555 | `78dfd4ca357cbf959c8c78925d590f7cb924f67decc6857d9bd2864f855e4eba` | 0 |
| bootloader_components/bootloader_support/src/esp32h2/flash_encryption_secure_features.c | 2408 | `974d302a507578da69393fead6d293f5f85cf1f8a5498f424bed8a2e3be87160` | 0 |
| bootloader_components/bootloader_support/src/esp32h2/secure_boot_secure_features.c | 2343 | `f8fa157b3f6d79c7059dc830bc0b4d20c8034bfa0d2477f7ab31a358658a20bc` | 0 |
| bootloader_components/bootloader_support/src/esp32h21/bootloader_esp32h21.c | 5342 | `a37a8492bfee15e73ee6111179656b5b1c678ad5ab5ab6e2f171670c9e4d19e6` | 0 |
| bootloader_components/bootloader_support/src/esp32h21/bootloader_soc.c | 960 | `7825404aa0aee7c60fa9df9a0d4332e6b0e46fb0dd46317ee883bd55e9bd8db9` | 0 |
| bootloader_components/bootloader_support/src/esp32h21/flash_encryption_secure_features.c | 1909 | `eb9e5a99fbcc306c8225fe771c68489d9ef6341e2ac5418d3e6f42d34fa17bad` | 0 |
| bootloader_components/bootloader_support/src/esp32h21/secure_boot_secure_features.c | 2317 | `47518e3ad22609c5fe4488cb8e7e53e02cb0179e320763f6552a4127b8fb34a8` | 0 |
| bootloader_components/bootloader_support/src/esp32h4/bootloader_esp32h4.c | 6956 | `00f5c0bc4e63b06a7d11c8eeb3e0d927e8681a102bccc328bf2f4509765e364e` | 0 |
| bootloader_components/bootloader_support/src/esp32h4/bootloader_soc.c | 658 | `a14e943c3487a4fc0cb8d793352f9743a7e219229f452f73af117d4b19d97749` | 0 |
| bootloader_components/bootloader_support/src/esp32h4/flash_encryption_secure_features.c | 488 | `2a613eee66d13f23f98ada91117f8df343f107aab4c38c4f62af4efd2293bcf7` | 0 |
| bootloader_components/bootloader_support/src/esp32h4/secure_boot_secure_features.c | 481 | `e75c1d6866bc03b8a45eedf0d32d3b1d49ac2b738de0b1ec9fcdd70a869a2650` | 0 |
| bootloader_components/bootloader_support/src/esp32p4/bootloader_esp32p4.c | 6258 | `657d0f7ad0ee8db2dba9e9adf8990899ae8963e89eaae021bf80268b305a7224` | 0 |
| bootloader_components/bootloader_support/src/esp32p4/bootloader_soc.c | 346 | `7324a7b9522cb0de4aab719a906bbbecc7357d2089a751faac06aa216166d176` | 0 |
| bootloader_components/bootloader_support/src/esp32p4/flash_encryption_secure_features.c | 2155 | `19cbfbb2cbcfbfc9c5dc2020bde7079134a6712a1eaa463a4fdea9380a93f4e5` | 0 |
| bootloader_components/bootloader_support/src/esp32p4/secure_boot_secure_features.c | 2317 | `02e50a86a05fceac88ab8c3581f44ff5557824488e2d354ac2690e02c897f5ea` | 0 |
| bootloader_components/bootloader_support/src/esp32s2/bootloader_esp32s2.c | 6181 | `6f060cf302ccc4f5ae68093645602980d4eee732f836feee35b6dd512d9fc90d` | 0 |
| bootloader_components/bootloader_support/src/esp32s2/bootloader_soc.c | 295 | `f01312d10e48b053b70961f7bd596adc1d6517467f77ee8e356dbb742b29fef1` | 0 |
| bootloader_components/bootloader_support/src/esp32s2/flash_encryption_secure_features.c | 2301 | `4a44a73741c02defbaeddc704a90c49a30f64651f747c8a247e8a1918b60c730` | 0 |
| bootloader_components/bootloader_support/src/esp32s2/secure_boot_secure_features.c | 2285 | `efe39a4f037eb228d7823c9c8d4925c583d02017157d3b603506e97816dab372` | 0 |
| bootloader_components/bootloader_support/src/esp32s3/bootloader_esp32s3.c | 7486 | `93d3836dd096e50f991ce988b2bb445c3fd6074b0cad7256cc73ee9d8add5c5a` | 0 |
| bootloader_components/bootloader_support/src/esp32s3/bootloader_soc.c | 800 | `814c099f8f8dd6be555e4693f27ac6f3e629bc349852f6e932fbaebdab79332a` | 0 |
| bootloader_components/bootloader_support/src/esp32s3/flash_encryption_secure_features.c | 2344 | `ca7d7b7abdca10206a2e37ed29ecad83d33077faae5c0f0cb8f3f194c946d981` | 0 |
| bootloader_components/bootloader_support/src/esp32s3/secure_boot_secure_features.c | 2318 | `22a7a1d4cb696981a1b6a65482f9650c43f58ec16d3fdba91735e0ac72b1d8af` | 0 |
| bootloader_components/bootloader_support/src/esp_image_format.c | 50251 | `3136b6ab8af372c57257fb7abdf3e48b296cf2d59801b0dc47f8ae073d6ec4ca` | 0 |
| bootloader_components/bootloader_support/src/flash_encrypt.c | 19212 | `fda247159dc76fa92527b70422ef44fcd99ea7fd0e1bdfc92fe4e884a5cfdcdb` | 0 |
| bootloader_components/bootloader_support/src/flash_encryption/flash_encrypt.c | 18642 | `27aa2fa2301e240d6eb9109458d6e9eecd926191aef1779fc19b486b48990bd6` | 0 |
| bootloader_components/bootloader_support/src/flash_partitions.c | 3086 | `de300b5b829d0253a99d35bdcbf04cefdc63ed563507d9b1363d327c3756c1f8` | 0 |
| bootloader_components/bootloader_support/src/secure_boot.c | 17446 | `da8b3e104ab959368501531801369174aad4131e87b2a7399ecb99acb93b4e57` | 0 |
| bootloader_components/bootloader_support/src/secure_boot_v1/secure_boot.c | 5968 | `76f5dcabb5170935d68c9e07f9cb56bab88580336f4aea2384263a68b34384c5` | 0 |
| bootloader_components/bootloader_support/src/secure_boot_v1/secure_boot_signatures_app.c | 5058 | `c2c45fd448c84711bc9586204a35d2dce2fac8c248420d7e3be13da0c8989621` | 0 |
| bootloader_components/bootloader_support/src/secure_boot_v1/secure_boot_signatures_bootloader.c | 3310 | `eb8dbc0cf1303deaa7d3197452e36d82ee65e010decfeb21e18dd828bd2bc597` | 0 |
| bootloader_components/bootloader_support/src/secure_boot_v2/secure_boot.c | 16482 | `283581518e04a4675a56f0d3d04e1bd1817de1fbc24baefca14af0a05bfd4a5d` | 0 |
| bootloader_components/bootloader_support/src/secure_boot_v2/secure_boot_ecdsa_signature.c | 4072 | `8a3b5a2608c60aa05cfd246cc2986740fcc549697e69e0247c0abf2879bb8ce6` | 0 |
| bootloader_components/bootloader_support/src/secure_boot_v2/secure_boot_rsa_signature.c | 3244 | `eabf99e7619b45703280e69f18dd5cde39008c0f4c7e9620dfada0beea21a459` | 0 |
| bootloader_components/bootloader_support/src/secure_boot_v2/secure_boot_signature_priv.h | 510 | `800f8bb82560a91ddcf1d8245d0235e351c05d4d4cebd4f850cb75cc1ad60301` | 0 |
| bootloader_components/bootloader_support/src/secure_boot_v2/secure_boot_signatures_app.c | 16684 | `3639f30542c227e3cbbd0ae8312889b5140eb8485547272e24320fb16fa18f71` | 0 |
| bootloader_components/bootloader_support/src/secure_boot_v2/secure_boot_signatures_bootloader.c | 11828 | `1c61ca4656bc59a7ff51cf8fb82b822633309e5434af7503464bde7603f99d99` | 0 |
| bootloader_components/main/bootloader_start.c | 2044 | `d941a326b893c80c091f6fe819bbf627ae804df35c8043141548835ec28a5807` | 0 |
| components/assets/assets_snapshot.c | 2103 | `ec1f77a3fc4474a97c955a063a815513508aed16ae9de70f91ca06452845d113` | 0 |
| components/assets/assets_snapshot.h | 514 | `a680e722bb23d471e95bbc65a990620dd383a2b971322d2bcea4748319c42a8f` | 0 |
| components/assets/gen_assets.py | 2715 | `9d8beedc80645bb85c3892b0d2532e4bf39015d7a6940aa17654afdd19062dbe` | 0 |
| components/autogenlang/gen_locale.py | 3762 | `5d86c480623ba04ca88a4eb227fe52ac22acdb6632a525e9f14d64348e72e06d` | 0 |
| components/autogenlang/jlocale.c | 1083 | `a2867e2942a695dd8f91dab15cf6638339bd91e66e459d243c1f5164034fb4f2` | 0 |
| components/autogenlang/jlocale.h | 703 | `237a507c4e96730d74f1966ff903c984bcaf6d2282983cd673f3b991ae17a43b` | 0 |
| components/esp32-rotary-encoder/include/rotary_encoder.h | 7247 | `b3ac17bb6ec08b1170f5806c55db7789b62716459a2585cdd6500449abc278d0` | 0 |
| components/esp32-rotary-encoder/rotary_encoder.c | 11045 | `1de7b32b77f37f3023f67c4161873b8f1632c9d0b43a65cc786f85ed293e2b50` | 0 |
| components/google-otpauth-migrate/google-otpauth-migration.pb.c | 391 | `d75daa9efdf81db881563a904ca354d1c05c345d467b51b80182b780fff1643b` | 0 |
| components/google-otpauth-migrate/google-otpauth-migration.pb.h | 5866 | `0a37cbc704ef223415355e579f4077be77b2d2014bd1f21107ee372acf44741c` | 0 |
| components/google-otpauth-migrate/google-otpauth-migration.proto | 746 | `0661efbbeaf3b3d99ac84372a75ae45e0c60ef5949a9d9cf3db21b7c30cfa4bc` | 0 |
| components/google-otpauth-migrate/pb.h | 44863 | `8da6125d3b5e650781db012a97d3dd7d2586831b84eade542690f893337e87e4` | 0 |
| components/google-otpauth-migrate/pb_common.c | 12141 | `8d2ec28baaaf2b7a5e90e4cb2fa9700d21cef7f826f051a637c30b7a1e6a0516` | 0 |
| components/google-otpauth-migrate/pb_common.h | 1677 | `6495a691aca68d6973f2274b5dd54b74fbb57f6b019c45fff255a857fe1abcfd` | 0 |
| components/google-otpauth-migrate/pb_decode.c | 55680 | `3c3394300a93a152ac6280786a2d98ed57e0012ab9ee69af31176a6c549e51b5` | 0 |
| components/google-otpauth-migrate/pb_decode.h | 7870 | `1747746e5961de5789bcf0795588da0790cd18b2e4e706ad9c7099a0fa1cc83f` | 0 |
| components/libwally-core/config.h | 5305 | `ba770c0e09abb8fa74523560cc7e6b24fe6a7bcf15637501926595132080cdef` | 0 |
| docs/Makefile | 634 | `8b6587b859607f200f116e2cb043fc358e1c3a26c326b563bf348453cfc68307` | 0 |
| docs/conf.py | 1857 | `59b899837558dd12d66fdf4acddd5c29663aabdf1ad98e91969cc2e57933fb56` | 0 |
| jade-client-requirements.txt.asc | 1072 | `7c48e5a09a02ebaf3c7512aafaa4a5f8daa13345e6430751b0445cc67830e284` | 0 |
| jade_attest.py | 7610 | `7a3a20c3fba5b13eabd0f0871251c105aee6312818a31257bf478562a6fd423b` | 0 |
| jade_auth.py | 2529 | `d82e07ee067d41b62ba3328be20aa3a28b1dad5bc52dd4661f903256810fafcd` | 0 |
| jade_bip85_rsa_sign.py | 6672 | `e6a8f76040ff6f125e835d5c49144a5ab6bef98b4ca10cd5d2fd450413d63788` | 0 |
| jade_cli.py | 7040 | `b6577c77329c4c47e5b886d6a1db911bdf7b17b3ab55b9a4128ba4c3a435bad8` | 0 |
| jade_ota.py | 22514 | `e502388ba4f9802141ed0f1bf20a16bf9c7e7581b415e3d703335e6a3f5735ef` | 0 |
| jadepy/__init__.py | 84 | `4838284b5fa40a175c766b1e16a1ecc17dcd75d5e2374f88e41429c89c9542ed` | 0 |
| jadepy/jade.py | 93173 | `527f5c98662a4c34bb93dbf2e41c30b24561ffb8f7813d2afcdd3bf2c693ab7a` | 0 |
| jadepy/jade_ble.py | 8793 | `9aa03aa8f264fa4a25e234a4e5ab655a252afcc7aec2a2dceac2b5cddf0c33aa` | 0 |
| jadepy/jade_error.py | 613 | `68a216f856f87d017a6349e14d60230e03caf571da2ad5e45e83a35b451d02d3` | 0 |
| jadepy/jade_serial.py | 2689 | `3b5dc8b6c506179324001e4ed467b7434cbf1b21be976393910946c4ead2be6d` | 0 |
| jadepy/jade_sw.py | 3575 | `f80659229a4006a954c9996a2e54e8edd924a29a3607e743dda78832322911c7` | 0 |
| jadepy/jade_tcp.py | 2520 | `2d8450865c676a96c8f95e4d2bcfae0f03c8991f323c275de34bce2287ea3fc3` | 0 |
| libjade/daemon.c | 14964 | `2884ce08cd490489162f71f34eaa22083c210801b31bab8ad29f1e986abb9bbd` | 0 |
| libjade/esp_camera.c | 4097 | `2dd75df9a8ea04009e2292489933d9fcf3d34cb00319c9279ab88d58cde13524` | 0 |
| libjade/esp_event.c | 7180 | `232359c418327dc712fe37fec5925be3f4376903e7cd89af152193a8816db56e` | 0 |
| libjade/gui.py | 34928 | `d99e36ebfb9bb6cab8894a2f7875910666bc6885b707a92059e5a36e7322f13e` | 0 |
| libjade/include/arch/sys_arch.h | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | 0 |
| libjade/include/driver/gpio.h | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | 0 |
| libjade/include/driver/spi_master.h | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | 0 |
| libjade/include/esp_app_desc.h | 199 | `91d86dc8cff605493b74d674ebbc952013616e1014c4addf10c539f27efdb9bf` | 0 |
| libjade/include/esp_app_format.h | 110 | `bdbc9e3ed96e60b8ae18596b13293292637dc19774dcfaa4a5c89f9b77f9d155` | 0 |
| libjade/include/esp_camera.h | 2691 | `dec13aed2560745cced0c231bb50400c53cbf7d6d1c154cc3cbc02ab8e493d70` | 0 |
| libjade/include/esp_chip_info.h | 210 | `6a640247301af5c1544d439e9b4fcf26e8cc70ed71e6706a858145ae7f213174` | 0 |
| libjade/include/esp_crc.h | 223 | `bfd084c9d6b84484f924da49dd455483879154c6fb5e53fe366435ecabe3d664` | 0 |
| libjade/include/esp_efuse.h | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | 0 |
| libjade/include/esp_err.h | 345 | `42989c30b40bc2ce4dc91c1fb3a22d7ab528d762c6cafc98eb4243b7b7865aad` | 0 |
| libjade/include/esp_event.h | 1178 | `025b67230b51a1a2a82ca7203f0644fec01a368abfe1725e102e9787bee767f5` | 0 |
| libjade/include/esp_heap_caps.h | 1073 | `7b0a2298d9aac0b4f4aab1792c6c2f189e361b2bb83cb0f98cf0c75f7cdcf309` | 0 |
| libjade/include/esp_idf_version.h | 153 | `6853a6164c0590cfea0ccba19e580a18ca0c4d34ecc80e56ffd18daf88bcb679` | 0 |
| libjade/include/esp_log.h | 2829 | `536f591ec2787696398452c2ede62f0a325ed4a382762859a19398b28eb7573a` | 0 |
| libjade/include/esp_mac.h | 163 | `8b3ef41835b640d41502fcaf251b127737cdcfd3a8c1629cd53004d352f37c78` | 0 |
| libjade/include/esp_ota_ops.h | 1359 | `ac9147f3061e1552a023fb091f98a1fea94ef81ff5ea256127cfeff6051fcb59` | 0 |
| libjade/include/esp_partition.h | 603 | `ba52b5f0a106e4fe45c6a6d40b0a432e9bce9096999a3f1730b06045d9dddba1` | 0 |
| libjade/include/esp_sleep.h | 129 | `714e5d29e39de498e4e5fea7dfd7d48971c9628e8e8aaf2df01593639e54132f` | 0 |
| libjade/include/esp_system.h | 119 | `7433510b853e2aee76e094c0777431eefa692f7f10caed4379f51e8e931b1965` | 0 |
| libjade/include/freertos/FreeRTOS.h | 173 | `d396cdcc4f08e165f974bf7a7531e645e4099a998d46de2049edc7b23290a9c6` | 0 |
| libjade/include/freertos/idf_additions.h | 399 | `1421e9defdcbdeab90ae75a5930d5b8dc3ba00f9b8e039809903d7f08891f635` | 0 |
| libjade/include/freertos/projdefs.h | 260 | `39375a0187d7e96877292534c011376a07c938280ec1fc321f4e332a4b8fb28f` | 0 |
| libjade/include/freertos/ringbuf.h | 3484 | `5372dd67671bab23bede2abb75bd29ea496d018ccc83eefab785fbb54de649d7` | 0 |
| libjade/include/freertos/semphr.h | 3637 | `e4e90504e643d2a7ab1781a0a9968e02320ac1de854b422df0bb774bce5ff231` | 0 |
| libjade/include/freertos/semphr_darwin.h | 4571 | `63e6beea3c49daa4ad8d3ea36f710a4ae5e1480f78250e50a84d0635b42d07bb` | 0 |
| libjade/include/freertos/task.h | 1443 | `cfefd801a2183bf91518cb31c05c14a27f674e5ff6a07b1f371bc99b1d0bea6a` | 0 |
| libjade/include/freertos/timecvt.h | 1278 | `3ce86cfd1cf226da9a45b94a52eb287773ac2386dfd0ae4d3bac08c119305c16` | 0 |
| libjade/include/jlocale.h | 133 | `d082d6fc1f54bb2e4293df4c07bf2b913266c936b2250f02214103d97fab392f` | 0 |
| libjade/include/libjade_port.h | 1472 | `ec5e392b780f7842c48506bb308fc9e47acb36e4419e8a84caca8bdd0359a98d` | 0 |
| libjade/include/nvs.h | 92 | `fea28e5ca7d2fe5973f6e8cefdc982958f40ff5118192dec9ffe087807197f74` | 0 |
| libjade/include/nvs_flash.h | 2083 | `584f7433c821e9386c3c4c58089f4f0385f4eff8a113b2a101c835f056552342` | 0 |
| libjade/include/sdkconfig.h | 1133 | `44acd257bf5c3bd6c5237a85ab0c73b4b789c03ee094ff1daa9da8bce58c276f` | 0 |
| libjade/include/sodium/crypto_verify_32.h | 250 | `044b7a02852f333fdc1db96edb29747cf99f88ee60e21cfcad8887488cd53b9a` | 0 |
| libjade/include/sodium/crypto_verify_64.h | 250 | `a8d8acf4c3fe4df0d2bb8660fb8fa20be40ce0e12e06baa179f80114117a68a5` | 0 |
| libjade/include/sodium/utils.h | 375 | `c8f4b2161e25b814896f0173b6b8f399f2e8e05070de29386ece062d3d911ff3` | 0 |
| libjade/libjade.c | 16005 | `23e4817727e939116e52f71f29ff6cd34d429e8817ec351ab51e298f86d29c3c` | 0 |
| libjade/libjade.h | 1401 | `cebd1bc02d72cc810cb7e0f372006b1998120b2ea877148e4df5233fb3492f22` | 0 |
| libjade/make_icons.py | 440 | `3cfbc4d0df1e563be89fc43e1781e1340f6bb3d8eae7b2d47ac1cc5c576bddea` | 0 |
| libjade/miniz.c | 94568 | `9b6ea606485c1ce9e1155b11e3d86710a4fde42127f3069cec47403e1dd928b0` | 0 |
| libjade/miniz.h | 33110 | `2a2c531f30ae3d6611c8956135a6d6cb8150a1aa2ec9447e9d55f83bb9fbe2f5` | 0 |
| libjade/nvs_flash.c | 9187 | `8ec5e7bafdc0b94bbc7a5607d10ca4c37f1b4d18460032a703439ba00b39e742` | 0 |
| libjade/selfcheck/assets.c | 3680 | `b6d0fcf0640be91826ead9d811ab732f680c4a79ce3abd03365c2d8b37d19c8d` | 0 |
| libjade/selfcheck/bcur.c | 18169 | `529d4ddab4752ffec8a8a0f2ef22d632d69901c12183731f2d881ba7c3369940` | 0 |
| libjade/selfcheck/cbor.c | 2740 | `f9e6cc1b46f0669504c55bb2b84d0fda748048d36427a8ff195e9f33fc1e9e3b` | 0 |
| libjade/selfcheck/descriptor.c | 23631 | `fc61510add2d6640a31b3ef25b50d35478371131a99bda25b426050fd5f26927` | 1 |
| libjade/selfcheck/otpauth.c | 15702 | `bc082c3244c55fe9ef7ff38e40a86936eb13e787373e6ac4b24c4dbbce04baec` | 0 |
| libjade/selfcheck/selfcheck_utils.h | 588 | `7f320817e29c5aedf79c8ee1ce80b097d3a0ed5fc6f015671687a7af126ab8dd` | 0 |
| libjade/selfcheck/task.c | 3777 | `2cd922f9d11b3d1e35e4b1cd7086179fa30620673ee82e100810208549f9e0a5` | 0 |
| libjade/selfcheck/urldecode.c | 9130 | `1ad100a42256ca64f06e4704ade682ca3308939d6a9e2b3080fe42194b053e9d` | 0 |
| libjade/task.c | 14246 | `cffbe18f86ce557fe1fd87ad5c709ccbcbf98a87558c1350abfbadf2cf1e9909` | 0 |
| libjade/tcp_bridge.py | 3297 | `f53615430e1d62c23859662b383eaf4426dd1cc07f29c4225978104e40c5999f` | 0 |
| logo/bmp_to_compressed_bgr565_byteswapped.py | 1182 | `250eb5e990a869936207c5e3d82eb9bfe4493ccd3c299ea307209c1472345c87` | 0 |
| logo/compressed_bgr565_byteswapped_to_bmp.py | 1383 | `a46ef80050143b0fe440684cf1b44a2389a70c06c4fa7e9167f8db9280ff8b07` | 0 |
| main/aes.c | 2577 | `cc9a126c7be550237fbd6b27f715a486e96a301e432ae9d6d23a51e9a4f00942` | 0 |
| main/aes.h | 802 | `49bec702f79dbd7d5d4a0095b126c263144410e445ae1be71aad27e01e1a7d37` | 0 |
| main/amalgamated.c | 4966 | `40681c42a8eeddedc180be5409983d257131f9c232d8b5ac0c420df7c7c6a775` | 0 |
| main/assets.c | 10331 | `90e2e4e5a43377cc997c3c621e91c33999a83a37b37f91f4f41c2aabec704512` | 0 |
| main/assets.h | 1071 | `a80600f9c7f8fad97e9278a76eb507d70095e8b4550373292badd17090489c74` | 0 |
| main/attestation/attestation.c | 29559 | `109fb6032a9e94ab16af11fbdcaab65966f8bfa8504d3211d125816daa9586d0` | 0 |
| main/attestation/attestation.h | 1262 | `62b25a73c9ccfe3671d11c836620bbc9c1098adddd8b010a4ac78bffb0584ce0` | 0 |
| main/bcur.c | 36771 | `466ab2dfd912beb56159454e1362cc6fbb86a8079bb5afb2462de079225251b6` | 0 |
| main/bcur.h | 3759 | `62d66fc8cd342e511081628bfd9a6b659797267136df7f6170583192fd078f57` | 0 |
| main/ble/ble.c | 33371 | `3ae14d9885c0184d443b539135110c5a6c5e4782cc404c842493e95853f33503` | 0 |
| main/ble/ble.h | 846 | `57357773fe66db5f2e5cbc19a7f740238641820dae232cd96fcc107169398686` | 0 |
| main/button_events.h | 7038 | `cb3dd2494a2feb6a800852cd5406f704a67a9b4f0bca92eec0fc2b73187f374e` | 0 |
| main/camera.c | 27038 | `2d27a795cd9124cfd6c1b7887f954168a5fe1485e1a4b2620423cafd2b533ee2` | 0 |
| main/camera.h | 2229 | `5bd4c26b6cabf613409bcbf5928a1c60acf915df6b8642e1e0e6af47610333c8` | 0 |
| main/descriptor.c | 30611 | `24e6f3f179048bd9d3bbd4d87eb898ce8a36fec07a19f447199003772bf11d68` | 0 |
| main/descriptor.h | 4566 | `639e67c90b499e92f7f1f88f941953419f03d3ec1b3cb3511110467b4dd0dd50` | 0 |
| main/display.c | 30139 | `91243a0743eea08f95fa0bb6f56c465505215e2261b917e217d6a5d485de099a` | 0 |
| main/display.h | 3125 | `59bf7cdd993d5570a5999277a01dfc47f278d7360f863b56d2e68562ae98888c` | 0 |
| main/display_hw.c | 14900 | `208256db8356a502065fd95d846f3fd59b4ea6121ce7e774ad2407bd6a7857a8` | 0 |
| main/display_hw.h | 508 | `777d9b714ecc0057fa9e03a17d978dfc4a51f6103d022e13f488f8fe13a43852` | 0 |
| main/fonts/DefaultFont.c | 10068 | `4786af48b658f7e44359236665830c5e488489e2bda35d2eebf914c80a7c5099` | 0 |
| main/fonts/DejaVuSans18.c | 13737 | `9e1316d88900d168bef760941843e5e811b5e067263bf94d1e9f42ce1d6c4438` | 0 |
| main/fonts/DejaVuSans24.c | 20500 | `4151ea519d38c7f95214ec30558f579435d6057a0cac810a3a06b5de0763b39b` | 0 |
| main/fonts/Ubuntu16.c | 11651 | `c3c604f1beeb95251063b8c6c16233ae98e4b3a95ad23b57c3663183886556d0` | 0 |
| main/fonts/jade_symbols_16x16.c | 7691 | `c90585ea9df24bc4d562a85cf2ab6ec07a6930d18aad9ef786dde2e8d7ff9cff` | 0 |
| main/fonts/jade_symbols_16x32.c | 8452 | `44d914a4371de44e0e50e9435ac01093f86d755d4bd9d38577f0cda4102c46bc` | 0 |
| main/fonts/jade_symbols_24x24.c | 3381 | `803ae20ecbdeb75d86b4976abcf17a5412435caa8ebb44139ace646fbfbf56df` | 0 |
| main/fonts/various_symbols.c | 19771 | `e61f4091679fe50badcfd5f6e99652acd40044e9c4067cdcbe939cfd2f73c638` | 0 |
| main/gui.c | 109080 | `31897c3ef853775d1a47b49e87cb8d11956965a0a0912edcfee5eeed9404bb27` | 0 |
| main/gui.h | 16914 | `31c0755842f1d159f3c08e65ad1d54c1a7a66910de6116a3a8c2a79b4764f822` | 0 |
| main/identity.c | 19077 | `61059fdd5caf7e8236b18424591656cb56821b1349c1bc56d64570bd12229e10` | 0 |
| main/identity.h | 2296 | `cc5c1d0a6f9809e090fda870b683cc6ea0d55c49a87dd9cfa87b18c9f025e422` | 0 |
| main/idletimer.c | 9634 | `fd3090c7a71f9d4c396baf8b5bac86931969e35f68d944724347957c183d13c9` | 0 |
| main/idletimer.h | 249 | `dc55b5f0d24341f66247ad56f88a45e02eb91639df4fcd36df8526a9ac3bd250` | 0 |
| main/input.c | 595 | `abde01fe56c425c7f95cf6017eb870eafbf14f8897d727d2340e697125a49d28` | 0 |
| main/input.h | 81 | `25edf47c16e5569a9b7bcea838d2e4371d2d70292daee9cdcdb305e167719781` | 0 |
| main/jade_abort.c | 1545 | `e500f0952405f3443b8ca8d4ebae36137c99e14ba1f0907fd578c6f964f425ab` | 0 |
| main/jade_assert.h | 7244 | `8e2f6ec6b883ff3357d04381d912dc06ff4f0f6be1ffe6f6db87039e09d0089f` | 0 |
| main/jade_log.h | 430 | `031cfd4fe846aa37be2cfeb37ea9584fd93f3f9a69cc2eb5d4a9babd9bcf6cd9` | 0 |
| main/jade_tasks.h | 1193 | `2c2b6cbc8004fb5db54eca9a5f82265c228b460940c1081859db0f2824f72cc9` | 0 |
| main/jade_wally_verify.h | 693 | `aa4dc137a8a11fac416641f3d5525cba6c5ff0347d5d3f961870e35bedfbada5` | 0 |
| main/keychain.c | 26182 | `eb2918d4dd354683acfae29b5f8de92d974f62bd51283c7c45e2b78a26310273` | 0 |
| main/keychain.h | 3092 | `5283bcf2460992938c5e0bd25f88c0cd61b6d847fb867003fad92ab23abff768` | 0 |
| main/logging.c | 2831 | `7681052739d1b4ab49a26eddfba5daaec2e76324f69225fc97e02fec15ce4b46` | 0 |
| main/main.c | 10371 | `ffbeb1491192c7be16cf1ca3f12a1896ac01a434429f5d73ca3272523542f975` | 0 |
| main/multisig.c | 27403 | `ad3b2fe43a0a531aa916a69ae77b378256c2e61643653b8cb7221047dd73a93f` | 0 |
| main/multisig.h | 4197 | `f1d1cbe6dce6f1dac7c790e02fd272811ca3526af1b86cff790a0cd319433cf8` | 0 |
| main/otpauth.c | 31216 | `2581ecaca97575004f0cd0fb315b2890649be17ef7a22828d0aadd2cd99ac74e` | 0 |
| main/otpauth.h | 2645 | `91439ccc361134b245f33c57080e00039f4afe616516d5b5bd8fc1624c3172e6` | 0 |
| main/power.c | 1744 | `c1153c8adaa9dde69ca6206ab6fdb8aa55e3c66fd65a35522c4f62d9ac53aaf1` | 0 |
| main/power.h | 907 | `337a0674fa7a49698cdc64e2e6a035507fcad1e12225c8dfc579f328c34667a9` | 0 |
| main/process.c | 28711 | `a440a941467155ffab1cd09d164e1adc337f72cd44e6951b4c128dfe01411df9` | 0 |
| main/process.h | 5418 | `ef12aa9c175e299cd4c98ddffb5a91b2d15a52ea038e586be55a24d8cfeccedc` | 0 |
| main/process/auth_user.c | 21212 | `7d328398a9fa7afab8b42a2220c34aeacb19a7a82637a158f95eb517846ef596` | 0 |
| main/process/dashboard.c | 112997 | `1ecde19afd78c361b232cabb6e4d182134dae558a8a98cd227313233a281ddf0` | 0 |
| main/process/debug_clean.c | 2765 | `fbfc93f503c64502461f60e619f233f72422e1677d8f054c4c105f04c9df31bb` | 0 |
| main/process/debug_handshake.c | 5924 | `118f6d105d4b762a674d90b8cb31b09828dc129f5d3c437b4cc3fe3a64cf69ed` | 0 |
| main/process/debug_scan_qr.c | 6890 | `3a49e44f207a6462197cefc167789de00580e4105fe07844e1f19c431a7b8297` | 0 |
| main/process/debug_set_mnemonic.c | 5198 | `617984672ee4e7323d596062da494fd90c20a601663efa9e50dbd90566a6ec73` | 0 |
| main/process/get_bip85_entropy.c | 13579 | `a6fda19e47b899e0206e5262ea531970ed33c4aa520bb69d3a03cd4f8d762e46` | 0 |
| main/process/get_bip85_pubkey.c | 1316 | `9b919409523ec203f5b65df60a6bed904f4eb43a7aa1d7b5836823041c8fa2dd` | 0 |
| main/process/get_blinding_factor.c | 2825 | `67b1e5ce79c11dcbaf7a2d4965aaa026e3f461c11f1cdb93e4e0e4a73ae0779b` | 0 |
| main/process/get_blinding_key.c | 1831 | `3f1109641a7439c8d23fe6571e30269324364f81f16ddf213432c6f8d90d1cc6` | 0 |
| main/process/get_commitments.c | 5486 | `220d67c6e562634b7264d5dd4f1835d70ad3e8363eb21ef83c5bdf93877dbbad` | 0 |
| main/process/get_identity_pubkey.c | 2238 | `d687e7066ff605b7c37387632c747fd4a968dd0f287908dd36e3ae8d25bed2c1` | 0 |
| main/process/get_identity_shared_key.c | 3165 | `7bba9f58aaaa45295f3104690080061ed4219c9d81f7b9659015e49389c84aeb` | 0 |
| main/process/get_master_blinding_key.c | 2254 | `59a95842547b73bb6a559367f7c72b9f7f4f1f57f69cb58a5901ffe9e55d3593` | 0 |
| main/process/get_otp_code.c | 3725 | `27526eb95637148583a44992dbbff520fb1d0b98cff6d6586ebb42542ab71b94` | 0 |
| main/process/get_receive_address.c | 12926 | `50d3dad891aa0ab38c556902716358a4175218ca7fba017056bad037bc4820e5` | 0 |
| main/process/get_registered_descriptor.c | 4059 | `4afc6b5ed7a4c9efd4f9e6e7da8aca67ad916617d28930e16cc0a3242b56476d` | 0 |
| main/process/get_registered_descriptors.c | 3917 | `f533398692a49681212456ecc360b6ae1ae610c1ac857d048d87281bdef05e11` | 0 |
| main/process/get_registered_multisig.c | 7658 | `dd8d7a58913988701271dbe920106b7685c23cb102b0e3b13595b10432f4c239` | 0 |
| main/process/get_registered_multisigs.c | 5150 | `001f918539dbda9591cf710ebf25b5552ff385ab1205473b9a02fba14ac2dc41` | 0 |
| main/process/get_shared_nonce.c | 4626 | `d4280140163dc732d3a51566944e9e65d6d344fcf95f28f1f57710016db727c0` | 0 |
| main/process/get_xpubs.c | 1550 | `da4030c24a625538b79fbe02cf02f584bdecd58b519a824e34acb4625cf6973b` | 0 |
| main/process/mnemonic.c | 75538 | `bf7d55c35137fc67096e30196b2445f6775a0ea00abb4db1f90b6be77e485ca6` | 0 |
| main/process/ota.c | 3410 | `de6f4e915d4316a3569fe3288dae1d5e97a8a75c215a2464c43ea3f147d25059` | 0 |
| main/process/ota_defines.h | 2417 | `8e6f1399e10a7626e527b09dbb1f2cfb81de8fd6db7f253b88eaae90d840f18d` | 0 |
| main/process/ota_delta.c | 7711 | `193538cdbdb3a1d85577f534a8a59ba7e343ae4c818f9032cff593d9c2614f4a` | 0 |
| main/process/ota_util.c | 18876 | `9e1403d3e4dc9aa0296c3abfcf21938b4b02017323f73f3199765b53d0aaaa67` | 0 |
| main/process/ota_util.h | 2644 | `098bd34e48b2e6bc75fd90a5df8a26d7d657256999f1562e91448b50fb35fa1a` | 0 |
| main/process/pinclient.c | 24785 | `541c57ef78078aeb565636c58b6e00abf8f51bf1ca9b763916e0fb7772c863ae` | 0 |
| main/process/process_utils.c | 22504 | `71028ab9c16eca06604bf53d2fba1489f6b3c28b35adef12f65fec7b1ea84b2d` | 0 |
| main/process/process_utils.h | 8138 | `c355b3802d630841a46bc7c929e9e72f6709ca8e6163afeaa4722e3d1ffa56ce` | 0 |
| main/process/register_attestation.c | 3488 | `6e292d309d56a078aa7eff0a7ebfa013c554b31212a8c01af3041a8fd6457d71` | 0 |
| main/process/register_descriptor.c | 9695 | `9d83a4f3d94cc7b8c6230c5544f77b25ccc78164399806c6e1b7ae9ff3b4cdd5` | 0 |
| main/process/register_multisig.c | 28807 | `f4e9e420ce2ab781908b86b564d7fa654decea26b957ebafcfb4e90907355b7b` | 0 |
| main/process/register_otp.c | 17242 | `ff69316523d7f9310eb5c049190e43c5dc2d88b0ecd3f135623a488c11889164` | 0 |
| main/process/sign_attestation.c | 3898 | `b7e02234b2176ecd30479ea85d1961aa500fda94593235b30a42124aede8eac2` | 0 |
| main/process/sign_bip85_digest.c | 5513 | `40cf03361d9c783feefd3ce1293e99b27363dac34a9ee338ada2133fb6977fe3` | 0 |
| main/process/sign_identity.c | 4066 | `8ff046ff4494b8bc679778d3b00b9c4fd3f970a0dcf2ed2e3863d753a83bc0e6` | 0 |
| main/process/sign_message.c | 13712 | `41c8ce6ef74d1052d4895ebe83e8b6e1784958eccf89bb37302cbe479744cd33` | 0 |
| main/process/sign_psbt.c | 63995 | `20ae2421461b220e779ca6bdf36fd7dbd19c05729509a49eec11b52d4957e471` | 0 |
| main/process/sign_tx.c | 46322 | `e3297440161ee1b1990411882ba50f264f7a8e402642c6aa7b59a95b925a4607` | 0 |
| main/process/sign_utils.c | 34366 | `c6acec108e3a5151f6dfd3e00986285173207c3df9dff9afbb389e98342d9628` | 0 |
| main/process/sign_utils.h | 3626 | `fe0fe5f628b6e9297934be12e7f7c6d92622e212b3b59c118e68e63f31fe0e04` | 0 |
| main/process/update_pinserver.c | 11269 | `207629fe55e21ee8008689f6dff4b19e854f2a65d99c1eb40d2ce53adc3a7de9` | 0 |
| main/qemu/qemu_display.c | 9905 | `41be8d08db80de59b284c69a5f37f8638297a9d6a0795d7016d71bb669f8470c` | 0 |
| main/qemu/qemu_display.h | 279 | `2d18a4a60630d521c8f1f39084c9fa2b59ec8cc0aa30774726def8945764bc74` | 0 |
| main/qemu/qemu_tcp.c | 8461 | `467b0d175b584da39c4c53e862f0e4ee3601a1ba6269666cf9bf70190e19c177` | 0 |
| main/qemu/qemu_tcp.h | 190 | `fb748cc0decd96ffdbe5306ebbe6fd96f1fed8db292d26edc364b35244788586` | 0 |
| main/qrcode.c | 37506 | `ad8b8e9ca269cbb0af15a671b42a2ed355c090e504cbf70a695e260e1f436bca` | 0 |
| main/qrcode.h | 3061 | `8d050b24958572ee090ae3b5bc296d676f500435a005d6cc31d62577df515bec` | 0 |
| main/qrmode.c | 76060 | `b0b452fdc3bb4ddab186b9886e09e867fa75639268be78468eec640359163c6a` | 0 |
| main/qrmode.h | 1820 | `3400a52b8c0c3efc945340f2321be7885fcbec7283d2bfb5d53b846d211c7ee9` | 0 |
| main/qrscan.c | 7839 | `f9ec84bb085af93a8b113442df377242dc06a4f216b12c09a5296a7d52b1959b` | 0 |
| main/qrscan.h | 1679 | `f546dc38c26447bcda9629a526b2383c1075cb0c51020b77795e2a5937de0e77` | 0 |
| main/random.c | 11518 | `f6ba8919a0bd39348a8964c156aeb20fd9671143c147b1391e2a660afcecb099` | 0 |
| main/random.h | 606 | `da655b362510104a23d8406d7087c0cf4fb1074278e6eda4e3e3b830e7696e33` | 0 |
| main/rsa.c | 5370 | `44f71d31a8560a1d044784e8b04575fc406e850c3ff739b8498e661527687867` | 0 |
| main/rsa.h | 962 | `f395fe5d556a96cea8d327ed6e638a6aca38afbcf7b247d4534295637bad9dc1` | 0 |
| main/selfcheck.c | 17564 | `c4033235ad355ea686dfd7f14c1dc69c3a42f1d331811672f30749fee5bad162` | 0 |
| main/selfcheck.h | 959 | `7635d6d4a57f67a67c5c0f40724f5d263d5c0464b63ea3d07d401c468d887b35` | 0 |
| main/sensitive.c | 5212 | `3a765b45b6790fe7860ddaea4c88c02ee9fe6b186b3a78cf6a51078b0c3614b5` | 0 |
| main/sensitive.h | 2101 | `3a63596396c06650a3a12505730e64806245784f195408286ea734eb34a09045` | 0 |
| main/serial.c | 10904 | `152dcef58749bbee91eefeb6b533edee7f37b2e279600d9533cbf3b246592446` | 0 |
| main/serial.h | 309 | `73bc6fa520e77691571433554ed7fec5f321524966f1fa9f38cdd82f652d689c` | 0 |
| main/signer.c | 5248 | `05d3c93377dd0219a021b0dc4b99a55d8ad4c1c7c97cddd5e1b61093705b006b` | 0 |
| main/signer.h | 1452 | `75068372b5e1f0ec4e0f28591da5f056f11fae08a296b19f4aeb31a481adf9ff` | 0 |
| main/smoketest.c | 18884 | `bec571bafd568d90dbf1e75acfe38370774efbf787e5601e246180ca798c99d4` | 0 |
| main/smoketest.h | 120 | `ecd8e7374234f0dea70274d6353cf3a9b5dbd1770b40e0167d8b15bcabc1c2c5` | 0 |
| main/storage.c | 32553 | `61d8428135f33f3cd4e014bb9545be4a390960b431bed0fd33f8b015d2faa955` | 0 |
| main/storage.h | 4897 | `c768e8fd83e0e62186b4f22d77ad6847eed3649498df312f2b74a2cc05c76d31` | 0 |
| main/ui.h | 7837 | `f2a5526436add3772cd3afc50e062d95641fb905dfacbddaaf0b70d1a328aa1b` | 0 |
| main/ui/ble_confirm.c | 766 | `6c7f6038060d27cb9198593d597484620fe65ccf404814f316b7d76e6f28a76e` | 0 |
| main/ui/camera.c | 2741 | `da019d3f1f2f451de4d1eadeaa14222bb3358375518583d6637d938fc070cd72` | 0 |
| main/ui/confirm_address.c | 6257 | `4cd1c91d15e27dce32aeb4b3d4142be4b53dc54d4b6a11320c768cba28810693` | 0 |
| main/ui/dashboard.c | 38377 | `467214e13c102a6442edb86909c1aae99c527bff9ef3a5c6073fe6fc28baa6c4` | 0 |
| main/ui/descriptor.c | 15828 | `eb1b0346d3c8c542344e37514e12a9e6b3330e7cc4ec7451313c5c010dd6e45f` | 0 |
| main/ui/dialogs.c | 30011 | `50251b2002baa585763fc0374e3f048093917d56ff3d4b47f93526d398173653` | 0 |
| main/ui/digit_entry.c | 14903 | `75d3bd468463dd1771b8113f6f7cd801e28f36049552e5ec6e58dcb408fb8e87` | 0 |
| main/ui/keyboard.c | 10747 | `ba415a1f5741ba75a36f97d77d110ea8bb6710cd2531c81551bda44816c851e5` | 0 |
| main/ui/mnemonic.c | 22270 | `1b4b58645cf10ac3cdaa20778c89f9b32114f388ca3a3e7857696c84cfb86eee` | 0 |
| main/ui/multisig.c | 15919 | `478de0b242ddb53846da9309a4541dec4c1d7fe2eda52133de09e10f3175bb1b` | 0 |
| main/ui/ota.c | 5153 | `af44d015d6f08b73037bf8e8b2dd92c1df97aa0104b177bb643a41d03ae97d4b` | 0 |
| main/ui/otpauth.c | 13377 | `0c6fe581862a47c316b2ad8d6d1b64ca3011b6934a2b6190b7d0154b74c92aba` | 0 |
| main/ui/qrmode.c | 17928 | `dbd0b242f964aa6009b34b5191817ecf15f6b718b8ff3d78e63468a35821e0b7` | 0 |
| main/ui/select_registered_wallet.c | 3457 | `5d083eac87b93b8b92f893b573e09b4b20bd211c02063641cbf138fda4a2d1f7` | 0 |
| main/ui/sign_identity.c | 2408 | `83319e8311926c95451e83ab6887d65d9d8ac17f2deb2da42182f7e2eff6a50f` | 0 |
| main/ui/sign_message.c | 7103 | `1c44ed34d71f18a8ec8b555d15455cc0ec2366e67a9993648a52b8871b5e6826` | 0 |
| main/ui/sign_tx.c | 33452 | `fa69c8a0be2b03c8405c34f05a4c6ea9939f863ce86aceba0480385ba26914c2` | 0 |
| main/ui/sign_tx.h | 1104 | `2823e5ef8367601b0872d7a2ac28451aee6e799e1c109e4e89b8c1be127cb561` | 0 |
| main/ui/signer.c | 8232 | `2e59e02e306f4a61d16ef00ff97f3f86ae8a9f108ab10ed846a0c54d51c6f5e1` | 0 |
| main/ui/update_pinserver.c | 8359 | `04de1af452d4a8b6f038f3760887165ef47327a3c9c4f2af1dd2656b9ee9af96` | 0 |
| main/usbhmsc/usbhmsc.c | 11342 | `f751c399bd28431b90bcf28cd9f8faab6a6bae601d57ca07ee251aafef9f6b82` | 0 |
| main/usbhmsc/usbhmsc.h | 643 | `64e8a037749b423bf7a8c1cfff1a7d2cbfefef0be6457fa12570c8123bf11f9f` | 0 |
| main/usbhmsc/usbmode.c | 37140 | `b30b8dcd17304582376aeb1476205d92297ea3078a30e2f400315854507d06f3` | 0 |
| main/usbhmsc/usbmode.h | 377 | `47bf18c0bacf8d807a0efccbadabea74d63b4f3801665eaca8d9fff11ec57f24` | 0 |
| main/utils/address.c | 10283 | `678a7dd6f33487fd2464125cabe177ca3f7d6fe5215a1795e049bd963b560c0b` | 0 |
| main/utils/address.h | 1119 | `ff85133ff71681e53e70cd986cb5abf570abae8c44dd00e55b4528496b77798d` | 0 |
| main/utils/cbor_rpc.c | 22490 | `e035cfcbfea5e7bf44fea34bddaad0c20fc6682e25c635a23eb720540e6ff757` | 0 |
| main/utils/cbor_rpc.h | 4633 | `7d15116f466801dfaa00f038972ab5b43b43733607f56bf099fcb7e35ac7f299` | 0 |
| main/utils/event.c | 4978 | `a486786db4dbf40be24794b2beb072b716ff8c5911c1d639ff891b52bfc1c89f` | 0 |
| main/utils/event.h | 1455 | `3eb991ef183a40c8ee46564179061b020ecdac54e1a24a5e9a3e79ab5b720e6d` | 0 |
| main/utils/malloc_ext.h | 3630 | `f276221af422ef5c8e55f92d6f97f4ab5f04c1265ca5777a9e45f8879cf53f7d` | 0 |
| main/utils/network.c | 11202 | `a645709fe4bc725088719b3d3a3c02f9d4bdecb8c816b5877402a7fd8624c3ca` | 0 |
| main/utils/network.h | 1764 | `8f099fadd87d511a2075dc1baaf5ef0e635128388985996858239d32e12f3593` | 0 |
| main/utils/psbt.c | 9261 | `7e9e009a4aef8329efe88f6f1bc852d869a493e461744b14e49233564480ea6a` | 0 |
| main/utils/psbt.h | 2602 | `f4c081b54cd185597316182accdcf55913c1540b2770177cab3babc2d988036f` | 0 |
| main/utils/shake256.c | 3236 | `0f248acd752c2e4ac30b8a7746719b701bfa2831471787be5f1e7d4f47568a4e` | 0 |
| main/utils/shake256.h | 406 | `5d6531b00ecb44ee8d4787238a75d9681c769a39bcef7b062aabce92e49096f5` | 0 |
| main/utils/temporary_stack.c | 5094 | `e06a509d919ed112e8ad055140d7520eedfef0962280db0de1eaf3d21dd11b6e` | 0 |
| main/utils/temporary_stack.h | 580 | `e62674406208b0252fc665066c78f4e05b6713927eb6fdca8ff520ba210771c3` | 0 |
| main/utils/urldecode.c | 5461 | `6e20e43dc9a307520b855dcdb3707edec7062fca5007af6d942e436c7e150fa4` | 0 |
| main/utils/urldecode.h | 1694 | `77a573f188745a53f1ab544ca64adb32c2647e50d9c8ea480370905a554e3e8e` | 0 |
| main/utils/util.c | 6968 | `fb9002976cbe5b58c94041f0f9fb97cfc881f132ac75f0e6dde6895440c55dfd` | 0 |
| main/utils/util.h | 5791 | `0429330c5a0123297dddf5f12b92a8bd34276fdd4c99e69796441a56ef32735a` | 0 |
| main/utils/wally_ext.c | 5481 | `2ed6fa1f3967ba5751a8810051310096851fbf218a6082826e52b27a8ebb462a` | 0 |
| main/utils/wally_ext.h | 294 | `8e4ca78aecbb261fe4401e761aeb3b1365ebbd289026411cb76bf2c0f1e53d27` | 0 |
| main/versioninfo.c | 5919 | `41909dcaefe26c56eed50efcb91cebe615d81eb2f45218dc6d4b065bdbee19fd` | 0 |
| main/wallet.c | 60873 | `c194563ee824bd171121d519890fa4d8a222be5a8a72222442414035d86cd81e` | 0 |
| main/wallet.h | 9529 | `c799f842032ef8fec2d684ede034921c99d100c87f374d9dfb5fdd90c5fdaafc` | 0 |
| main/wifi.c | 20043 | `30820f634e4d57a7e4aa123a8f3e6dd7714711118125d29850177fed7a0fd0f6` | 0 |
| main/wifi.h | 460 | `8273dacaee29f457b4a5453c7ccbbf06b825416e8803b4588fa7ab9f3a619d2b` | 0 |
| main/wire.c | 7695 | `4882c06111d12bdbc69119ec394d623334fed2ccf3eba71b1181f236846d9bac` | 0 |
| main/wire.h | 746 | `c7dfa1c20463b7e99997545721fb2aacf08cf5474158466edf623eafc4f45436` | 0 |
| pinserver_public_key.pub | 33 | `4b15b0aa90bba10af30353a8aa616e6a2e1966cfc8e6ff05cb2c990c669a393e` | 0 |
| release/scripts/dev_fw_pub_key_A.pub | 625 | `b2dd4a86e1138b27dd1a13ad2cabcb4ea863f4f52d173341452e25a5f8afb4e4` | 0 |
| release/scripts/dev_fw_pub_key_B.pub | 625 | `25067329806235c82fa1f9cc386e7d1b8618f9d504c21e647a848d581c48b0ba` | 0 |
| release/scripts/dev_fw_pub_key_C.pub | 625 | `b18c59f82294b9f6746cfafac951283c6ea64b115ffaca651d8ef84e3b2b6d68` | 0 |
| release/scripts/dev_fw_signing_key_A.pem | 116 | `9ca1e4e0bdfd0bb7d73cffc1724a754a9d3f45542b0785bc5c7c6ee6cfe3db2c` | 1 |
| release/scripts/dev_fw_signing_key_B.pem | 116 | `3ca9a9dc698f8a9c4b8b32d005bac71a53d51ffdd0a0cfa6ab6cd2e5d326de3b` | 1 |
| release/scripts/dev_fw_signing_key_C.pem | 116 | `d8c6ab0ab97cd549426aead484cd260502a41a13c9439377a561d989f1911c3c` | 1 |
| release/scripts/v2pk1.pub | 625 | `8ac2f58e782977adb6b6ab4cf0916d730dea6b81ce3a1bbeb2eeb5e48b2bd646` | 0 |
| release/scripts/v2pk2.pub | 625 | `2c173c1c756fb2ef5c7580022edc860684d1047974ed935c128798fdb95bc3b0` | 0 |
| release/scripts/v2pk3.pub | 625 | `61e86e6c31a183c8a185e59397d9c9916f6e7017949bbaccb21e5591d16dedc9` | 0 |
| release/scripts/v2pkdev.pub | 625 | `9d478c5eb172967a5dd3035efc4885750e1ffb2ac037a848cd3427cc68bd387b` | 0 |
| requirements.txt | 31873 | `f7563f6e97c681d42930255cccaa42469ed7ffcbedaaabf09df707b675c11bab` | 0 |
| server_private_key.key | 32 | `0bd82b55a09f1e21cea19b9a7813b3355eec8018c832468b808196dcae180525` | 0 |
| server_public_key.pub | 33 | `b93b25d069f2c6d3a09caf81360acc373433181813951c119fcee664733ba8ab` | 0 |
| set_jade_pinserver.py | 4331 | `92001705bbd445e1193b38ff491b1b8d3b13b734f3a4b6e193cf50065ddc881f` | 0 |
| setup.py | 1515 | `7cd04c4a562df9a60fed3ab13cd5dbc66a94bcfca10e7a59a87c046f7fca367b` | 0 |
| tools/bip85_rsa_key_gen/main.c | 6342 | `77c1e4b8f3783371abb7e680c7c03e26b60b1d4b9a3412b0076aaa66ee7590e0` | 0 |
| tools/fakeprod_attest.pem | 128 | `20ee7256b70e0a02ed6f17ffad84591d111952f2fb55e16b480562487613e95e` | 1 |
| tools/fakeprod_v2.pem | 116 | `9c35cb5e47270a5e58d2bd72049708aa49d542d64e908ac9f52294c830c770b9` | 1 |
| tools/fix_compilation_db.py | 1532 | `067983fb5ea78dfdb2150c007667fe23d83c17fbf5751e3d4038ab74a42aa078` | 0 |
| tools/fwprep.py | 1760 | `ce21ba10ecb2e9b4162511636d1e56340c413b82e812b38117f50fb04f2847f3` | 0 |
| tools/fwtools.py | 4553 | `3f092ad0a5a85c904678590f776d77dc5e12444f24fd39462a3aaabae5724349` | 0 |
| tools/mkdefaults.py | 2710 | `33b6ea868ba3847b18d4dab9af822f41baa54fc3da37beb9f6d1ed811a901632` | 0 |
| tools/mkindex.py | 4708 | `782f109dad2af134071babd992127ed6958b88b3b07d245904149b26ba54f0ee` | 0 |
| tools/mkpatch.py | 4182 | `701edaf4d222c01592678cc0860d77ab299698d92b9f2ade55f890a5eda0a053` | 0 |
| update_jade_fw.py | 10834 | `2b215129a8696273d3016636c53c40451f77d1386cea7a6c7b06c1cadedbd2a6` | 0 |
| components/cUR/Makefile | 12272 | `c55175f5444ec03eb9de0ed9e5e3dd9451604ac189bbedfe83e93180b99e7ab3` | 0 |
| components/cUR/micropython.mk | 1085 | `bd5b4ce397fd7401674efddfe5696a4fc1ef0c61674f0565a8a5f58826bb4cb9` | 0 |
| components/cUR/pyproject.toml | 609 | `811695984647931ac11cfbc95d90b29117044f32e8d9921a80d88f954f690bb6` | 0 |
| components/cUR/python/uUR.c | 34020 | `02afa6827cd3d9c1bd2a5b1b3c96bee06ee059993e3e87eeb299ad8079980349` | 0 |
| components/cUR/setup.py | 2509 | `f3c61d213716060f402fade520433f2bcad4942913e24d2cb1749dd32007ddff` | 0 |
| components/cUR/src/bytewords.c | 9066 | `695f78a2f9401dd345549cd76d0e748ddf4f9911dbd6a4686f08a71ec9c54466` | 0 |
| components/cUR/src/bytewords.h | 1595 | `7ebfaad3c1e734bd30e246ab1d8f25bdfb52c4ffd8c1fbf71e1eb612494ac79f` | 0 |
| components/cUR/src/crc32.c | 2155 | `1dadc3ec75cdfe732062062ba0c36402e3c57aa732c4aecda5420d8d1dcffbf5` | 0 |
| components/cUR/src/crc32.h | 347 | `d368db98e41bfedb0265e5b48514c55b0dc204e50d4f79b4041bfbb8bc150c80` | 0 |
| components/cUR/src/crc32_slice_table.h | 28898 | `807e4881093041d668a8879160c577668e2e27f7f9e29d780291d33afe5ac85a` | 0 |
| components/cUR/src/fountain_decoder.c | 55091 | `c4ff319dbb1b9263b21f89b104e4622cc20b776efad87ccdeb731f7f951cfbdb` | 0 |
| components/cUR/src/fountain_decoder.h | 2535 | `85bcc8aaef3f9af7996b4a921c56365b22f2422f999bd5d5bc17bdca1cc98bcc` | 0 |
| components/cUR/src/fountain_encoder.c | 13435 | `f98618bc0bf54ffdc7aef0cdbcd8034650b128d4e281eac760de4aa80778e007` | 0 |
| components/cUR/src/fountain_encoder.h | 3297 | `036471cec131953d38157049b1925b81a3f471d8a2905b42324afb248f9340d7` | 0 |
| components/cUR/src/fountain_types.h | 1817 | `47232125cc455128aa58ae1e3501c3799a376d4c79b4bdad0d586e5b011de1b4` | 0 |
| components/cUR/src/fountain_utils.c | 13589 | `a2ec55ca9795373a617ce33486177cd7690238b49079e2b1dedc552f20de5945` | 0 |
| components/cUR/src/fountain_utils.h | 3693 | `9b0b7150a27a2ff8f25788b30279304e13a06a5410af84f0ab6f162d9e7aa393` | 0 |
| components/cUR/src/sha256/sha256.c | 5882 | `6884323b59ed49037f6c01358170dcb850fa2d655f02140ba6c5e0b06e9b9b8b` | 0 |
| components/cUR/src/sha256/sha256.h | 1482 | `bc42e49becd5834582980c6cc8f06d522713a32a8dd76e912a64f26866e584eb` | 0 |
| components/cUR/src/sha256/sha256_compat.h | 1341 | `52c646b7e1ad42b24d078e7ae5e9b572c21512d6f5ddc2618bf9fd555d819542` | 0 |
| components/cUR/src/types/bip39.c | 4122 | `1f645f44c65dc8d39f53a0dcda7543cce488d3bae0bc3c18eca0640bd7a8601b` | 0 |
| components/cUR/src/types/bip39.h | 1197 | `33e17c0ed66cbfeba2291a05feac3588eba0973e8ea5d0f313eeceee766c1425` | 0 |
| components/cUR/src/types/byte_buffer.c | 4651 | `ed10a26ba0a360e9f652956bc3eae6c8d36b56b1e6110aff88a5437567f9e936` | 0 |
| components/cUR/src/types/byte_buffer.h | 1298 | `c9b864c3d8c484005256bd12d1c8115d74943059f59969427e0296178ae44f0a` | 0 |
| components/cUR/src/types/bytes_type.c | 3869 | `17225abc55fd14c044cdc6fbbe26f50c32db275a44e4ec20ffe3cb61e1f9719d` | 0 |
| components/cUR/src/types/bytes_type.h | 1620 | `222a089dd03ecc061fb4d34e7376756cc80c07df7ea95acc9f2f139b1c06b5db` | 0 |
| components/cUR/src/types/cbor_data.c | 10574 | `f72ca61b31cc3849d09b6919e968cf9a1cbdb33e67c4df26f6a3f78582c6cd8d` | 0 |
| components/cUR/src/types/cbor_data.h | 3284 | `43aaf02783176d2cb0b8de20b59670362a685e55e9156ba05f1a70cbf2c9c623` | 0 |
| components/cUR/src/types/cbor_decoder.c | 10352 | `731f5969adfd5c9ab80e8e357b7d8016817bbe540429492cdae12a01cba7888a` | 0 |
| components/cUR/src/types/cbor_decoder.h | 1044 | `115bb5140822ec764532db7ea9a51f3fe7cb66c0dec2e16d42718a79aed4a8f9` | 0 |
| components/cUR/src/types/cbor_encoder.c | 5931 | `8144c4d9182e85eedd7eac7f890582e3aaed0778095f1e6afd5458221ca203f0` | 0 |
| components/cUR/src/types/cbor_encoder.h | 1577 | `27dfbb1328db387645011d565f4a7ee152b1a75253cf564c75acb08095f31edf` | 0 |
| components/cUR/src/types/hd_key.c | 15734 | `3cd3303f37379b1a0f6db33d0fd359673739f69ff2f0ec0cad2f5a3e3617dd1e` | 0 |
| components/cUR/src/types/hd_key.h | 2167 | `3e666c9f00a331735b8343e53bfdb73fee0073d33ac4ca4b3d070b46f1427731` | 0 |
| components/cUR/src/types/keypath.c | 9454 | `9f57b54e1633bd25d0ca955fa96e3417a8cb87d78979bf24ebaef3f8f9c193b3` | 0 |
| components/cUR/src/types/keypath.h | 1707 | `234fa06ca8db81b6bfddf13fa5136ecf7ea3551d3fe72298b73199866c3e4061` | 0 |
| components/cUR/src/types/multi_key.c | 5696 | `bd7d49fddb96d989279de4cbe612189dfc5fcfdafd9b011e92a368c50e2afa6e` | 0 |
| components/cUR/src/types/multi_key.h | 1034 | `d2e31363c8a3d5a298ea3d5ea991b75db96bc752e2dd5816d133e31bf92893d6` | 0 |
| components/cUR/src/types/output.c | 32557 | `9bbe4dd7c0dcf0a44563dcd4ddf8177b56298140a775cee58bab909f64760bf9` | 0 |
| components/cUR/src/types/output.h | 4295 | `fd2c1259bd2f9583765c2fd06f6ef8ef22a56dfbf645fa167fe4bebadcfb020d` | 0 |
| components/cUR/src/types/psbt.c | 3369 | `12c80cbb999efa04c730a92e4a74809b58a46e33cb6ae62ab2eefea43aa819bb` | 0 |
| components/cUR/src/types/psbt.h | 1181 | `f839cfb68a7ea1762a1fd5ed97bd71e0c2254b11157f97b1427206b68dc4fbe3` | 0 |
| components/cUR/src/types/registry.c | 2012 | `9f34211f03e4c15d26430fa608a0a15790f84c07653c830a0f874c306cfe5a02` | 0 |
| components/cUR/src/types/registry.h | 1992 | `5a6d28394b76e220d649cca057a921ca25d160a636c3159a1511f09919020453` | 0 |
| components/cUR/src/ur.c | 1487 | `72f61458cdffdc4bbea07772e9cb508b54efce94469c26317d349f87632d5be7` | 0 |
| components/cUR/src/ur.h | 847 | `ed38831f9dbbc0ecedb068bd391e9c94ffb3cf806d6cb9877fb32ed7c6ef95a9` | 0 |
| components/cUR/src/ur_attributes.h | 2346 | `02f2c899a374a369f832ed4cb826f5e926c1e6e9054670c64ad12217497423ae` | 0 |
| components/cUR/src/ur_decoder.c | 17200 | `7afe97ee1a38d8991173eeeae063e5ad5c89ce4b85344a9fc99579a8c3e370a6` | 0 |
| components/cUR/src/ur_decoder.h | 4398 | `e6fa21622afcd899bb23a6f20c767a648e99fe67a2c632016d90125c2a231b56` | 0 |
| components/cUR/src/ur_encoder.c | 6632 | `8ff21506c424f77d9b0f4468e843e5e59664dd004dccf7267d691122eda126c3` | 0 |
| components/cUR/src/ur_encoder.h | 2350 | `88f7a934f9957080961a7def3fc2d49b9cd2a996197a29c6c8648b5ed4227832` | 0 |
| components/cUR/src/utils.c | 15686 | `5b065685aa7b5d012eac052cbd6f51b118c2c05254073edfcb8a0e6eaebbb235` | 0 |
| components/cUR/src/utils.h | 3008 | `a6d03c8757247ee2263104c49e31cb564814bfb95ef84387a93331169d390a8e` | 0 |
| components/cUR/src/xor_internal.h | 524 | `4cc1ef3b814b8760d5932d6514d372d95535c5cbb68bcd84697a968cd8294ecc` | 0 |
| components/cUR/uUR.c | 41566 | `f39154e8d9fad3ce93f374290a6350f5ad8ae8da717b6e67f01d2d81ec8d15ad` | 0 |
| components/esp32_bsdiff/bsdiff.c | 9697 | `e03e27e1f289c7746bf3734245a77fbcc6bb615207feedf0239e9616a1519cc7` | 0 |
| components/esp32_bsdiff/bsdiff.h | 1738 | `0c62584472d7b1e97ee59221614b5270512fe335f44f9120b4aeb12693e92164` | 0 |
| components/esp32_bsdiff/bspatch.c | 6267 | `49727e4bcd81767180365c91f252bcb89b214afa3c116300de6376af64a59243` | 0 |
| components/esp32_bsdiff/bspatch.h | 1951 | `9f6d00b6b892e168f95c935eb4f98a74914c7a21afda3a6798d86b1f1c731067` | 0 |
| components/esp32_bsdiff/component.mk | 50 | `92a679aab60db9040aed4639caef765c71afda12c1c4fabb1a4eeac10424f28c` | 0 |
| components/esp32_deflate/deflate.c | 7375 | `83f4ce0e28fda75cdd5ba7ef3cdac5ba4f319149594a8b07cb89a379c1353893` | 0 |
| components/esp32_deflate/deflate.h | 3881 | `51e86c8beb6991d8e7aeaa81eabbc11a2df2be0d987aa33a64e11581ef6ef33e` | 0 |
| components/k_quirc/include/k_quirc.h | 8748 | `82aa8a11300e52c9f9438588491a0889917b5fdb8328b5039e037b25d5b7bfc5` | 0 |
| components/k_quirc/src/k_quirc.c | 11797 | `a604b22cbbda650f9a929790ae87a14a97d6fb15a1605466285f0118908009c8` | 0 |
| components/k_quirc/src/k_quirc_decode.c | 34282 | `c738135a634d2ebb888c7010875f2b3787d69a5c409be55c6e68f77cbc00d883` | 0 |
| components/k_quirc/src/k_quirc_identify.c | 88113 | `c6a16d4771616fdbe63149e47fe1802fcda8d101e75077eb835125b09a16d714` | 0 |
| components/k_quirc/src/k_quirc_internal.h | 10916 | `7d8dcaad8bd89df1777286e9eedec518b15aa6ad5187bd9130bbdc57f22ebf30` | 0 |
| components/k_quirc/src/k_quirc_version.c | 7149 | `96f2fbc889f9d62fadb7f82276ca8c6b41af82d1472f82d3df9d733cdf7c355d` | 0 |
| components/libwally-core/upstream/SECURITY.md | 5780 | `3ab230590b464090a9bd2d92a77fe84b7f6514328b8922e4b7bfd4f8a73b0e6b` | 0 |
| components/libwally-core/upstream/_cmake/utils.cmake | 2322 | `5e21149cb182ecdde17dcfa0f7051939a22c4f4b993a998e0c667e456a2bab56` | 0 |
| components/libwally-core/upstream/contrib/requirements.txt | 76 | `40039c059b565df34460f06ccbc2e54a86f758b1347259ef84389837264698a7` | 0 |
| components/libwally-core/upstream/docs/source/conf.py | 9400 | `0d0fb3e0070321a3c17dc6bbf7d9ff436eeae7787d1559ddd1d8a25e6b67b0dd` | 0 |
| components/libwally-core/upstream/include/wally.hpp | 178083 | `51a3768f7b31fc3b4bf3e77b4e9f1b766783039d31f9897bb6cf81727438bcb9` | 0 |
| components/libwally-core/upstream/include/wally_address.h | 14902 | `7f7c7746344d85a5d4c4dd294eacb28d93f80d7efc306ea47f83adf21d68b9f7` | 0 |
| components/libwally-core/upstream/include/wally_anti_exfil.h | 4298 | `3b5dc9737f3c2921ef1ef8f8b14254b705fe2df2d30202115ef5bbb85c347833` | 0 |
| components/libwally-core/upstream/include/wally_bip32.h | 19058 | `8f30c95cc9b27576cfa24770fdd6da62f99306b8cd42e4dcaad9940d85a2d21b` | 0 |
| components/libwally-core/upstream/include/wally_bip38.h | 4113 | `21b2a312a50b325c239960e44dbbfc71ed8c0c05db04ac6e4ac85c43f7f3ed6b` | 0 |
| components/libwally-core/upstream/include/wally_bip39.h | 4897 | `0ad85a31faaf17118bdf1ba558a943c5e106d963babf699fdb0f0636ff86399f` | 0 |
| components/libwally-core/upstream/include/wally_bip85.h | 2147 | `e905f637ff408e6e406f9b4ee292be6e4592770c69af6dfbcb46674c63cb88ac` | 0 |
| components/libwally-core/upstream/include/wally_coinselection.h | 1952 | `7e8ffb7f18e814876726e5dc7338b745b6924ed7318148b6708fa98f17b87193` | 0 |
| components/libwally-core/upstream/include/wally_core.h | 14325 | `c6f06d0699840b6fac187ded0c37719e825bc093a1eff9a74782a87c5a4659e6` | 0 |
| components/libwally-core/upstream/include/wally_crypto.h | 37282 | `83837d0adbf153ac99cd7628d3cabe4b20f16d48566d1b28643a865c11778864` | 0 |
| components/libwally-core/upstream/include/wally_descriptor.h | 26780 | `80697be69435ed9ffb6792b3283b996cca2bdf9fffd2cd50899c1632db58ab7a` | 0 |
| components/libwally-core/upstream/include/wally_elements.h | 30713 | `12520fe83d0d7a6985a8f89f3483465920a56c70ef8bfe2c5ccea238a7eea498` | 0 |
| components/libwally-core/upstream/include/wally_map.h | 23352 | `49e8504df27c0a3530f125fb11bf8b6476a9ec4abce40b1b5321121a85cd9e0e` | 0 |
| components/libwally-core/upstream/include/wally_psbt.h | 93014 | `08ae9b9b84f8ffab757cded1768a3742767bd32c84c4ec10a24d2f6a50042b93` | 0 |
| components/libwally-core/upstream/include/wally_psbt_members.h | 28550 | `02f5d3b6038d0ddc79830686dcfe05f92f5c0fdfd4e3d5974a586d82c1e570c7` | 0 |
| components/libwally-core/upstream/include/wally_script.h | 24967 | `97138071b54754f40068ab2ccbcdc20d0726b6440e2205c1ddbe9ee809a771cf` | 0 |
| components/libwally-core/upstream/include/wally_symmetric.h | 1403 | `c592f068170a611a0b4f45610f8af1901f25f7c835898ddf85cf48c02925cc31` | 0 |
| components/libwally-core/upstream/include/wally_transaction.h | 55172 | `5e77cd4e1ab748d05950c69a827f1e495d7a3d0bef544701f7bb42a3389b846a` | 0 |
| components/libwally-core/upstream/include/wally_transaction_members.h | 14668 | `4a1ccf6de52eff00269a56d9350e7511ec63058988385c7001b3ce1a06ef7ef4` | 0 |
| components/libwally-core/upstream/pyproject.toml | 91 | `81562b11a9a84cb5d47f66a78e7338546fddb7f5c62f4308b337e891f7d8a0d7` | 0 |
| components/libwally-core/upstream/setup.py | 7382 | `99c02cd2d632fa39d1dedfeb6473c74c5aceec8e1433520c0ef55057ab5eadc3` | 0 |
| components/libwally-core/upstream/src/address.c | 8349 | `943fe6de8aa8d4c626a16b4b9cf93ac060e93db12a7539d4c5975d13e52c57c3` | 0 |
| components/libwally-core/upstream/src/aes.c | 13065 | `9d656b2c26107aa28988236618e481aa07e00500a5f05414b082714db6892a9b` | 0 |
| components/libwally-core/upstream/src/amalgamation/combined.c | 3370 | `ea2c2393b4f2f218bed700c4d880fdff8f6491ab98c42de945a14f9c1e265749` | 0 |
| components/libwally-core/upstream/src/amalgamation/windows_config/config.h | 518 | `1b14c47566007e84ccf825e180841132f485fbfa7cca9157024dde4f4c4b559e` | 0 |
| components/libwally-core/upstream/src/anti_exfil.c | 4182 | `9a82b2e8a8fb25df7d59ee0108552079c29c7f5e522a9ba9700f4fa10983a612` | 0 |
| components/libwally-core/upstream/src/base58.h | 506 | `61a5eab70933cd1504badc9d81870319d6783b59a02e5635bbcd22bd53fa2e23` | 0 |
| components/libwally-core/upstream/src/base_58.c | 11317 | `89e0fe006065e5bcfa416981568afec877358dce3c22e2006ee40107635aec2c` | 0 |
| components/libwally-core/upstream/src/base_64.c | 2461 | `69650958bb19fb3683596e5bdeec2168474e448b6c42e7e8841f27c5a0fda0b4` | 0 |
| components/libwally-core/upstream/src/bech32.c | 10762 | `29f59b5306e19ca6592b10ac40ab40092970b644311bb19e4c81e1e0a1128fd5` | 0 |
| components/libwally-core/upstream/src/bip32.c | 45469 | `e455d014d2e04d25494976b25f6c5aa5558505f0487ec0b94287d98da0a11dff` | 0 |
| components/libwally-core/upstream/src/bip32_int.h | 1789 | `00614706452155f6adcc4699a3bee9537ccb793993ffcd02a69e5c8f16e9aa99` | 0 |
| components/libwally-core/upstream/src/bip38.c | 14600 | `560263baa93385203355b59592b4fd2dac773e1c0fa70e346e0a581354a3ed4a` | 0 |
| components/libwally-core/upstream/src/bip39.c | 8008 | `2f5ec3eb10c637935763e2f174f86896a7c4f08c84379e54ce2e141828ba7ebf` | 0 |
| components/libwally-core/upstream/src/bip85.c | 4885 | `4eeff959873565157d2c8696536bdbb3db402e709e79dfddd7c9b7cb49f01a4a` | 0 |
| components/libwally-core/upstream/src/blech32.c | 11491 | `0c0034652233b307899dd0e85f452eb24297a41b48c2b13a304656c38ae95503` | 0 |
| components/libwally-core/upstream/src/ccan/ccan/base64/base64.c | 7742 | `2660b9eeb6c66e0a8187f8b946471f1d9463bb601bf3780aaf4af901498bdf0f` | 0 |
| components/libwally-core/upstream/src/ccan/ccan/base64/base64.h | 8587 | `75e1376547570c23b5cb51a58b7eb06e00e22f117f45e3af5510970ea6934795` | 0 |
| components/libwally-core/upstream/src/ccan/ccan/build_assert/build_assert.h | 1228 | `eeebbbc75d152ab145fee9ea5fb3e914822047a67c487ad2f13d9c724fc9384d` | 0 |
| components/libwally-core/upstream/src/ccan/ccan/compiler/compiler.h | 6208 | `265ec2faa538935602f4d9527e027aff5d2201630a405c2194212e9e9282cc1a` | 0 |
| components/libwally-core/upstream/src/ccan/ccan/crypto/ripemd160/ripemd160.c | 14205 | `4d231f50f83073f1a4c0a79f9c3e755e9350b5d5577a2c0e22cf5670dc645a1d` | 0 |
| components/libwally-core/upstream/src/ccan/ccan/crypto/ripemd160/ripemd160.h | 4229 | `7f7d917d859e20b40c95e94b9a4862eda420dd9caed14b9619d1fcfc0e1d452b` | 0 |
| components/libwally-core/upstream/src/ccan/ccan/crypto/sha256/sha256.c | 15275 | `4572247d8ae36bccc9ff64e0e9e40438dbadab82e4c8f1e4ef5ba2d92fd238f6` | 0 |
| components/libwally-core/upstream/src/ccan/ccan/crypto/sha256/sha256.h | 6044 | `3da427aff46ed74e69b00a40a0045bbc994113cfd1c6ebf1521963ba41afd1b2` | 0 |
| components/libwally-core/upstream/src/ccan/ccan/crypto/sha256/sha256_sse4.c | 26723 | `97974a76fb8ae60ea7b3f10e1f885631b38bd741739bfc29b82f2a9a4a896f32` | 0 |
| components/libwally-core/upstream/src/ccan/ccan/crypto/sha512/sha512.c | 14648 | `f97844b649dd4c5e46bbfe65cf40ee16dcb8b4738cdcd9beb2b3d21afed59f4b` | 0 |
| components/libwally-core/upstream/src/ccan/ccan/crypto/sha512/sha512.h | 4949 | `030e47129ee6bd1ccca15c805d2851a3662b0d30e1d64cdbc99d33d6726ba2e1` | 0 |
| components/libwally-core/upstream/src/ccan/ccan/endian/endian.h | 9168 | `079dc923af35babc0a19d48920453eac806aa28757809e5e431fb66f3c0511d9` | 0 |
| components/libwally-core/upstream/src/ccan/ccan/str/hex/hex.c | 1240 | `f19e45cfcd6f9e1a57135d0ab0f7664467a500db35a3377d7efa306bdef0670a` | 0 |
| components/libwally-core/upstream/src/ccan/ccan/str/hex/hex.h | 1907 | `bb26783b82e632be5a7bc2af185655119124086dbed9ea441eb96d3e30f224dd` | 0 |
| components/libwally-core/upstream/src/ccan/ccan/tap/tap.c | 9251 | `44ac24b231f4a27d49e3a14bd025394911740291b3ccfa56b0549972a14cdf99` | 0 |
| components/libwally-core/upstream/src/ccan/ccan/tap/tap.h | 8136 | `0349b6db4d1699703fae8ad17f0d8cd3c585a9eb5f259598d2c1011770914153` | 0 |
| components/libwally-core/upstream/src/ccan_config.h | 2170 | `6889d3770937156aec1d801802693eca0f081cade7ea788f8ec9d0678763e7f2` | 0 |
| components/libwally-core/upstream/src/coins.c | 7481 | `32a65ff8892db2fa25f1ea43e4c5e4ae5dd2c853a369e771165cbd976ce98584` | 0 |
| components/libwally-core/upstream/src/cpufeatures/cpu-features.c | 40717 | `60b4e0194012595a58c88fcd4089bc72c4752f8fc829b022b1228a9c39afcc8b` | 0 |
| components/libwally-core/upstream/src/cpufeatures/cpu-features.h | 11746 | `4e85e43209f0ba184a4bc5d3353d99695d4b7543d436333cf465bd6c7ec0239f` | 0 |
| components/libwally-core/upstream/src/ctaes/ctaes.c | 18015 | `2f8a63e6a9a00da3fcc9c38d53dfbbb650376191689864ed211a36d8184c287b` | 0 |
| components/libwally-core/upstream/src/ctaes/ctaes.h | 1541 | `bf837cfa914ac30b11cea64d5267065614686d41586c886e84bd4e7e11112af2` | 0 |
| components/libwally-core/upstream/src/ctest/psbts.h | 97522 | `f26600123f2bdf85fdfcc31b951bde39310a557c7ca1a1a6681e8fb802b5419b` | 0 |
| components/libwally-core/upstream/src/data/wordlists/chinese_simplified.c | 58722 | `8406a4ef23794d053e98dbd528d19d196b6a3bb6321508ef6e5eeb8fbfa33f27` | 0 |
| components/libwally-core/upstream/src/data/wordlists/chinese_traditional.c | 58722 | `f72159c8ded9e9ce70938b3d8d7efe8d0d02baa310efb37a508ba38ae5df3658` | 0 |
| components/libwally-core/upstream/src/data/wordlists/english.c | 83945 | `7c34124c9196372a9c8e22544c01f813eaaabc521c2141ece0f821d950faea85` | 0 |
| components/libwally-core/upstream/src/data/wordlists/french.c | 102618 | `19573114d6fffdf10ca520af701ee73fe00ce7e4ab82e8296518420c7e652b12` | 0 |
| components/libwally-core/upstream/src/data/wordlists/italian.c | 98805 | `660818dadbc41b91df0c9b02607bd1e7a535fbf16cd98dda5dfc7bb62e4ea78a` | 0 |
| components/libwally-core/upstream/src/data/wordlists/japanese.c | 151354 | `160ebe53b0b6939a3983690c4130d61e57654ed215b061ba27ccf1e58c21182b` | 0 |
| components/libwally-core/upstream/src/data/wordlists/spanish.c | 88449 | `a7241231b28ad70c9a66c6b482e63a56b34c7684478d13b8aa414438c2e61141` | 0 |
| components/libwally-core/upstream/src/descriptor.c | 178285 | `3e2f83f8671b864d1a983e73eca07ddd81626bb8abed29d2afb038511e100301` | 0 |
| components/libwally-core/upstream/src/ecdh.c | 909 | `8ee530f4d9ae4d9bf59d56be587898902ef61da538b660f427dd222034bcb1f6` | 0 |
| components/libwally-core/upstream/src/elements.c | 47086 | `3aacc04dabcc286057126302f619b9a00898453df63d5bbf70ef49d1a854a416` | 0 |
| components/libwally-core/upstream/src/hex_.c | 1898 | `533ecded9f55c272fa05ccb7e62a5ad47b86bf2be8c40d27a8a8f6d47bd10cb5` | 0 |
| components/libwally-core/upstream/src/hmac.c | 720 | `5f968d66d9fd5e8640cc45cff3def26880009d396f7f566e4ff91f85e54efaac` | 0 |
| components/libwally-core/upstream/src/hmac.h | 1014 | `fcbafd514ef93c667eaba076e26f942b5f92e4ccb62044165bba3aebef529952` | 0 |
| components/libwally-core/upstream/src/internal.c | 21122 | `1febb0b8d0b1a113accd150a7a68c2ac89a7a6bf5d1fbcf8921f22500c7c498b` | 0 |
| components/libwally-core/upstream/src/internal.h | 8211 | `929cb30cae05e23a238705b9c1c5bf24b55d900c13fa19fcc71a97139a149d32` | 0 |
| components/libwally-core/upstream/src/map.c | 33326 | `8578777552ec3363f72315e63063ac85a08f9c088f84d8660f3ae2edaa5cfc16` | 0 |
| components/libwally-core/upstream/src/mnemonic.c | 3084 | `5698e1b3a25e9970558120db1b1ea49fe02bc4d647798e1a1aa0123ebca8805d` | 0 |
| components/libwally-core/upstream/src/mnemonic.h | 975 | `74f5df50a738b55423f5920b0d3d4441c1ceabc680aaac4a63e2454c6004cb13` | 0 |
| components/libwally-core/upstream/src/pbkdf2.c | 889 | `105f023951c03024c125a18b0f5862fe766f58fd0f4c64c5f389804f2a5bddf6` | 0 |
| components/libwally-core/upstream/src/psbt.c | 254615 | `78e2da6665a81f338d67342d1a1b05ed05bcc6866066380f4875e47ea7a62a18` | 0 |
| components/libwally-core/upstream/src/psbt_io.h | 13779 | `851894fd3136feb0c911152c290491b5a858cbc454731fb1cebc347a5d8d4b0a` | 0 |
| components/libwally-core/upstream/src/pullpush.c | 7444 | `777d7edd1d1b649a2dcf32a7db0da3eab02548c4682355420db452bd2d60b6da` | 0 |
| components/libwally-core/upstream/src/pullpush.h | 4514 | `b1d4ce8e2abed2de4edb1917f4822517e235cfefc31ff238a57e5964f08fb121` | 0 |
| components/libwally-core/upstream/src/pyexample/anti-exfil.py | 660 | `1a667aaadb838d6e397bb99d1bf6b1cb5a4635c0c03174ef495db6644841b428` | 0 |
| components/libwally-core/upstream/src/pyexample/liquid/receive-send.py | 22276 | `bc90191a9307600954861a8368f2c4b5a3599a64d10068be4a4064a5a4130a71` | 0 |
| components/libwally-core/upstream/src/script.c | 48281 | `1f96be0b329be7784c2366a9e63f4ad8a44920b57e34d6dfe56ebe76695d2565` | 0 |
| components/libwally-core/upstream/src/script.h | 1287 | `91ccc2b6751458e915d93fb5ac2c75f75f4e64d2265b4213a31509144d98e97a` | 0 |
| components/libwally-core/upstream/src/script_int.h | 3882 | `7adbfe7215536ac68fd9ec9818cdbb30177699eecf2fc109b772f5227028cafd` | 0 |
| components/libwally-core/upstream/src/scrypt.c | 2572 | `001266a9537d9d6ee99b7e35cef15d709d513a6f7cb31180e95e2d207e70f630` | 0 |
| components/libwally-core/upstream/src/scrypt/crypto_scrypt.c | 7499 | `48bba47a4aa6608b6ab33857bbaf475697b547c5ca13e9a4271c672259d245ce` | 0 |
| components/libwally-core/upstream/src/scrypt/crypto_scrypt_smix.c | 6241 | `87c79624c9a5b5d1375dd332734f14758fb87781e5ab4dc3638dabfcb09b0f6b` | 0 |
| components/libwally-core/upstream/src/scrypt/crypto_scrypt_smix_neon.c | 9554 | `a92a7abf7fcd2cd406acd8a3fa37a16fddf05f05581305d5900daf65a70ecdcd` | 0 |
| components/libwally-core/upstream/src/scrypt/crypto_scrypt_smix_sse2.c | 7101 | `5a0b698f710cdc38e951d574804fde85b74e67d014da2207a08441de17c616da` | 0 |
| components/libwally-core/upstream/src/secp256k1/cmake/CheckArm32Assembly.cmake | 180 | `54e0fe566784cdc81303bb946d6adf670c0c7e64fb3abb46888c11382b9d5b49` | 0 |
| components/libwally-core/upstream/src/secp256k1/cmake/CheckMemorySanitizer.cmake | 502 | `3bc84f6a89f4eaf5c8f3a9f53860f3c8011722354764ec8773e8f5d840293816` | 0 |
| components/libwally-core/upstream/src/secp256k1/cmake/CheckStringOptionValue.cmake | 441 | `be1cf5216a1e2295eb59dd451f67929579fe8dcecf24ea075779788515901444` | 0 |
| components/libwally-core/upstream/src/secp256k1/cmake/CheckX86_64Assembly.cmake | 395 | `14932027547282b6c1d4fd179155783695e8f1c967b6fc14558c5822544768ae` | 0 |
| components/libwally-core/upstream/src/secp256k1/cmake/DiscoverTests.cmake | 2931 | `3d2a6bb791765eda5ab665c4e22961d26c0edf60a0fd8273be956b309c767083` | 0 |
| components/libwally-core/upstream/src/secp256k1/cmake/FindValgrind.cmake | 913 | `1903c71941b5c2542cb3bd05289daede00d95a37baa28c636f4813bdc0cdd605` | 0 |
| components/libwally-core/upstream/src/secp256k1/cmake/GeneratePkgConfigFile.cmake | 332 | `b94ae8deffc543863e4be000944b581fc83a28b382b9cf4b23c7d3a6c5042994` | 0 |
| components/libwally-core/upstream/src/secp256k1/cmake/SetLibtoolAbiVersion.cmake | 2112 | `44aa94ab874b6c63e5bec0f97f9067508f973acd067cfde91ae7e5b3b240ae3a` | 0 |
| components/libwally-core/upstream/src/secp256k1/cmake/TryAppendCFlags.cmake | 685 | `896470e31b7f4662fd865132644ad67300318ad854fbe4f5ecdaf009c7bba11e` | 0 |
| components/libwally-core/upstream/src/secp256k1/cmake/arm-linux-gnueabihf.toolchain.cmake | 107 | `f676673885cc05509b1ca2d564f8b2ef378dae26bf3696f0bc1d2297f97db0d9` | 0 |
| components/libwally-core/upstream/src/secp256k1/cmake/x86_64-w64-mingw32.toolchain.cmake | 111 | `fe3095d7f8daa7f0c63e0bf510b8a701289612f183e03477c42a4d9f7dc90ffc` | 0 |
| components/libwally-core/upstream/src/secp256k1/contrib/lax_der_parsing.c | 3595 | `4da2ecdc0a3b9dbb9029d188bb0243764a3c2f2324613a688f1ac4d3fc878851` | 0 |
| components/libwally-core/upstream/src/secp256k1/contrib/lax_der_parsing.h | 4230 | `7f3e8ba009f19a5f2759c9065af02cc8e62351100d69f8ae7e762fa4b65ea675` | 0 |
| components/libwally-core/upstream/src/secp256k1/contrib/lax_der_privatekey_parsing.c | 5112 | `48352c75520eecd141936c0011601925510cdf60afd3e46e79f0a0547cbc78da` | 0 |
| components/libwally-core/upstream/src/secp256k1/contrib/lax_der_privatekey_parsing.h | 4016 | `3420812d623c0f2f86debe0535f98eab9b929036bb2fee2de8e3b1adc3e1a0b9` | 0 |
| components/libwally-core/upstream/src/secp256k1/include/secp256k1.h | 44567 | `b20af3448985fa64e61b07cc9937f23f873e40e38a6cde169ad4ee4af55cd830` | 0 |
| components/libwally-core/upstream/src/secp256k1/include/secp256k1_bppp.h | 2761 | `bbd36b1d30ba8d181a84a234a29b91e1af6a6610cb24b7bc61326d12279d0feb` | 0 |
| components/libwally-core/upstream/src/secp256k1/include/secp256k1_ecdh.h | 2560 | `ad314d14cb79a79d4113862f21e0deccf37962db7811c801dab2899f91dd8222` | 0 |
| components/libwally-core/upstream/src/secp256k1/include/secp256k1_ecdsa_adaptor.h | 7476 | `5bb2f1c0e958c2380ff3dcc15e5f70d5ecf24517349d25efdedf493882405015` | 0 |
| components/libwally-core/upstream/src/secp256k1/include/secp256k1_ecdsa_s2c.h | 12237 | `ffcb82928ed6e09cd0e95e15cb3c67d95b1914286cc1fe1408ade0ddf459294e` | 0 |
| components/libwally-core/upstream/src/secp256k1/include/secp256k1_ellswift.h | 9148 | `620db468b1c13968946e9f404ceb59a3f11c895603bf1dcd3399567d7bf10e99` | 0 |
| components/libwally-core/upstream/src/secp256k1/include/secp256k1_extrakeys.h | 10870 | `7c3468c9fd192ad152c5cf042cb44938961d752fcf19966123ce6a5e3fd31637` | 0 |
| components/libwally-core/upstream/src/secp256k1/include/secp256k1_generator.h | 10816 | `1c08ef2a929eb52bff724c2d3d6e8d5a355382d76f9d510c2c4b769e5902ea6d` | 0 |
| components/libwally-core/upstream/src/secp256k1/include/secp256k1_musig.h | 32175 | `e6e2595005881a64bce69a05cba3e2715e56a7a06398c029f736cc52bcfedc38` | 0 |
| components/libwally-core/upstream/src/secp256k1/include/secp256k1_preallocated.h | 5966 | `b7283d4cc9c13bb2572dc92e69cea76f3270403baf5748ea4d91a1064b951b85` | 0 |
| components/libwally-core/upstream/src/secp256k1/include/secp256k1_rangeproof.h | 12175 | `0b816f0b669a240ec5f0e90d724f43c21b03cd000926cb6dbf9ef8791e8e8ddc` | 0 |
| components/libwally-core/upstream/src/secp256k1/include/secp256k1_recovery.h | 5225 | `3b2efb3ccf53e9f1bce93a4afae31946585958d5cba3b38fdfb1eea4c6ce2622` | 0 |
| components/libwally-core/upstream/src/secp256k1/include/secp256k1_schnorrsig.h | 7698 | `9b72c2199046d815df533d61a0287c1f4ca73cdef2195666c0c57d284e0c84cc` | 0 |
| components/libwally-core/upstream/src/secp256k1/include/secp256k1_schnorrsig_halfagg.h | 4908 | `89669a3ad2c904072c1177e7b783996af5d72635bb7590e02284e776cc4e085f` | 0 |
| components/libwally-core/upstream/src/secp256k1/include/secp256k1_silentpayments.h | 20601 | `70b073de4d41c4ce33b723bd10ed46453d23ea5c41b0a4a034c0d0988a56da8c` | 0 |
| components/libwally-core/upstream/src/secp256k1/include/secp256k1_surjectionproof.h | 12407 | `f6b245fe8234309715225fb6a3fdf3a4d20a4f5a7f395c1686debae189af07a0` | 0 |
| components/libwally-core/upstream/src/secp256k1/include/secp256k1_whitelist.h | 6944 | `12fba29620f0b7624ba1fd54bd4c7bfd8d73c259c725213d28d3a32518287efb` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/assumptions.h | 4667 | `cc875f356cc8f7f272def71f7d7261e44cc27a18a5b668cd8192c84d238e4e68` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/checkmem.h | 5355 | `f367089bffa53b8998047de2f718f75d627dad549a1e5dc2a9ce9ab9f581ffe8` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/eccommit.h | 2198 | `3b04b7fdae817984c26ce995fad4f3f6d72d5c05b9d3f78d5991c531a5e99eed` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/eccommit_impl.h | 3165 | `6c71a9cba341b7782302741603db3ae2179b699ce2e7670cb03a749b94d114ca` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/ecdsa.h | 1175 | `3795a37c5ee8c53aea0dc69adabf8ac29ec2b1ab10e613ebfd2816cdc8285d41` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/ecdsa_impl.h | 10499 | `c7bbc57c1558b3073afbdd9410fc73c0fbac6b544677dff84632cedbe4a97934` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/eckey.h | 945 | `3ca0eac1cadf9ef6ab1d5c2d0bdb27538577bda3fe8edde68f0e8d94351e9146` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/eckey_impl.h | 1652 | `44cc9d08f952ea973cc7c23834f2c36b2198e74008dc21d9d6734bcc00193b52` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/ecmult.h | 2768 | `1e87f35efb7e7e5b6ea1d6ec22bbaeab33ccd4eacc41a9092ee518ece9237ced` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/ecmult_compute_table.h | 1073 | `5a8ce69b18d777c3ad608ef173fd6a47c75b9c37bc6801f19ca4c44eb4b9f8f6` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/ecmult_compute_table_impl.h | 1916 | `6082339f616cd5a628300df24e66353c1374a117e24ddd474fe6151dbc620d60` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/ecmult_const.h | 1354 | `4705e7baabcbf8fd1853f8cef45a7f6a3075b98925d91cc209afda2c956942ba` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/ecmult_const_impl.h | 19584 | `07238bcf17c3292bb8198f7f37baf068bdc9a6a57f843c439e220eb08f400607` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/ecmult_gen.h | 5639 | `b59f002fe1f686db7c852d637040f573d8b36dc76905ad7d293c1a2f8f43e645` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/ecmult_gen_compute_table.h | 672 | `51eb54b0cb7b49b25cf751efb2799322d73c97bc9bdd2a263feff2d2d6eeff9f` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/ecmult_gen_compute_table_impl.h | 4705 | `9ae524743bb5871bff7e41e48b61218336b1919769132aafa944283ef1bb88f2` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/ecmult_gen_impl.h | 17232 | `c03ba593db67e430f000d7d7b0305be9c020cdb91a407b9dc4dfbe40ce674332` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/ecmult_impl.h | 34325 | `ce70d26cb987c9bb2a2477389459437fc2831546c9c14404b58cf7ed07f32cc1` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/field.h | 15462 | `327585fdf056f1c87fd3ae68181b8eb06a36a5f1f6ce839082ded5fce861437f` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/field_10x26.h | 2338 | `ba9a43b62e7e70e6e18af2787bd01dfc3a57fea527cf8ad0333194211ac7d7de` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/field_10x26_impl.h | 51376 | `eee15d91fa24be60104c2e24e9744340a1b55db40986fcc8e5ea8eaa27e9ea7a` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/field_5x52.h | 2380 | `cbaa91c253ba84d99efcd334c7a39906c164d5edf3cde81200a44a606205cdce` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/field_5x52_impl.h | 18483 | `87acd72100f54b8087a8ecc77ac726689ceef0bf20d0f5c62b0b2797881572e4` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/field_5x52_int128_impl.h | 11353 | `9f3071c7da547b94e0e6eabe0dbedc42535ea7c470f1dc891d0a24aa5d19dcf7` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/field_impl.h | 14082 | `8ffb63295d21910c3db8d8c1f3154620b25bb8df963d0f2234442e7bf96c19d5` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/group.h | 13248 | `22610302a64feb3307644dd383231da642ab1817976d1a7b1d72ab8a0c891d48` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/group_impl.h | 37547 | `0c7254cdb61f6b1f1a7048c0b7ca74fa41b856df4d3423e276084e9c3465a3ec` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/hash.h | 2660 | `4a30c765a9bd49b57bba6a0879fdea66f915f606e6f9f4c92abf580668d50999` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/hash_impl.h | 18679 | `e7d20d64807cda921dbb816fdc80085287272a718cc5f97c15720449317196d2` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/hsort.h | 1685 | `220cb669835d34c252598ecff860c93edda337a9f8c2fc07b2b6cead7d48b284` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/hsort_impl.h | 4798 | `2861489c01b927b27d99efe173799a812434748b4addd30d102187ce4f3b66a9` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/int128.h | 3622 | `89ac5d91d64f857038d063dd70eec4b29b4f32aa218c790fe049137c347186cb` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/int128_impl.h | 376 | `5683c02dfc495639da259d80624711c1c449bbaee6186729e399e713a28b4719` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/int128_native.h | 581 | `b4c52c7ff091083f5eca9879b98641c7a38356a3c5321cbcc22ae1573e7711e1` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/int128_native_impl.h | 2881 | `ecaafefadbde3db034d4f44678096833d2d113fd21b4ff7044095b6153ec03a8` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/int128_struct.h | 229 | `0733b3a65719a1e9a8fb3564c71a38f2f31ca3522f40087d536dba90361b66e7` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/int128_struct_impl.h | 7884 | `0b4e2200327f5357078ba43b0e0514c58c2b1eb217b87ebc14d95efb913b5be2` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/modinv32.h | 1865 | `774887ccd462b145434d1d6b9ae9455aa3618e791544a2b61267e18931d5010d` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/modinv32_impl.h | 33492 | `befe02af7099a871677c7b05a81302dff5a4dc1d59f19b20bcb58cc28e096112` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/modinv64.h | 1969 | `b71cf177d768beac28fcb4f0ef545aafaad16ad0f275c70ee4c60b5f7549ac41` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/modinv64_impl.h | 37653 | `1254dc7ea941fc4d4ef0a85eed80db58d9e2647a8b8d19238d6afc048d63764d` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/modules/bppp/bppp_norm_product_impl.h | 20344 | `90b639f5bd43278118dd180ed4b28d5ca5c95741198c8e8f5ec3ebcf08935f02` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/modules/bppp/bppp_transcript_impl.h | 1552 | `bc8b8afcf3e985bdb355e715c2f56f109e2fb5a109f393fb0359db17b8aafbe4` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/modules/bppp/bppp_util.h | 2784 | `fba4c390b5a7d037baa461588951af5e532c6f56dcd9e4377a28a81b806204f5` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/modules/bppp/main.h | 403 | `20d3c6914baf5513f17d02787e51a97ecaa1670202ea5ca15bf7b09a35b0aa80` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/modules/bppp/main_impl.h | 3715 | `b2243432f907f1042a9ddcd9a1ad9908d3fc6d480e33e323f3f29d8ed6e51387` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/modules/ecdh/main_impl.h | 2918 | `8db7aa22fe103035c1460742b51b662f0908819ec3e8b53b4e197b898e067436` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/modules/ecdsa_adaptor/dleq_impl.h | 6740 | `daa9c6e43317cf6947feec2dfcfb703dc137c4f4d70ec15b18807326d2f94d38` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/modules/ecdsa_adaptor/main_impl.h | 15013 | `608473a4234953a25bd549be1269badaabc354e54e6c3dcb290ab15b42b1fb70` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/modules/ecdsa_s2c/main_impl.h | 8684 | `c2e269272582fdbfb087aba05d2eeeb997c0147d832c6446029435c2c401b286` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/modules/ellswift/main_impl.h | 27492 | `5cafe952c236510ba2352ed59f6cca808037bed210bd76cbf3610aa7e2d3aaa3` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/modules/extrakeys/main_impl.h | 10195 | `6c002046bda20ffb8767cac1c6800dd3b8e9be9e648772a1498539159a4b4937` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/modules/generator/main_impl.h | 17430 | `95603f75aa0fe72889cb6959051213539a693c20ce2e5ebd260ec4c017e29f13` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/modules/generator/pedersen.h | 904 | `6529271ae3f7e786df540f650164e66cae35478157b5bba6fc885cde61d3e81f` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/modules/generator/pedersen_impl.h | 1733 | `ad22e7826eb983f0a629b20c7bb7d4caa452d09647248a9ea54be2c9f7bfdf6b` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/modules/musig/adaptor_impl.h | 3359 | `e22baaaa040a80c84f0cd72a8aef3b6ba4c260a926d4039bebb2618d54b78010` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/modules/musig/keyagg.h | 1324 | `5349443b84525a85434ff8f92a1e7542c0982b1b783a682613026203de4148dd` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/modules/musig/keyagg_impl.h | 11110 | `8a00bc5296e360cce8a94ffe889e61fbfb87448fdc4c25220218c35aeab11cf9` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/modules/musig/main_impl.h | 452 | `ea8d83ca27ceafc2d119c82d62975840302871978dd7a0309f8e3bcc132ed48e` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/modules/musig/session.h | 861 | `c256c3742a68849520569845640f152a22a4a8c21a96040cf0c1054516983980` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/modules/musig/session_impl.h | 30442 | `19653a9d4471b6a3eff4b001cde050a3908c615fd9000125b450d63576ee7786` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/modules/rangeproof/borromean.h | 1167 | `204588b38d00b1db3765ab4b2c25e01f5afb5f5920a380cfeca381ace064377f` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/modules/rangeproof/borromean_impl.h | 7894 | `d1b5ee7207d31e01221bdd79193355bcbbe5df3a9c493ce6f5a3592ccf638423` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/modules/rangeproof/main_impl.h | 5000 | `79c3e3867cfe8957dcff6427311f129afeb3efeb18fb603e69bcefe3c14f2b86` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/modules/rangeproof/rangeproof.h | 956 | `a8d6285ada07204cc46dab26087b3c61b732c3b37cbcbbbcb793a8705f0ff80f` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/modules/rangeproof/rangeproof_impl.h | 26864 | `a691750d411ed06b4d15f1f566db992e77f7bb075f6ec52069038979dcfaa42d` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/modules/recovery/main_impl.h | 6153 | `93fb7455adaa364a3c1f8acef82ba409b88a49f688dfe23ab8555510fc614c96` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/modules/schnorrsig/main_impl.h | 10555 | `06b4bce1f64657f9a21b78de77e8215e2d0b5f9da128fe4fa5f8dfe27f5dfe8e` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/modules/schnorrsig_halfagg/main_impl.h | 7961 | `4749dcabcff59eb0159aa9fd62b45382ab7ee56bfe3860fbc3cacf3672043410` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/modules/silentpayments/main_impl.h | 38809 | `698bcffb58c455a2c79077e6088da6a00fa4bbc30ea6b114deaca2d9001b26a5` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/modules/surjection/main_impl.h | 17923 | `4e8bfd8d70e3bb3994c9f9b8b1811571079a1f857a37fe35e4a829f231b5965f` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/modules/surjection/surjection.h | 1246 | `1a3179eb1793a56f224ac54942c07c5defad4d904382854090e5807877d76a34` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/modules/surjection/surjection_impl.h | 5058 | `62b41c3676ac78bfc7258a9513676fdaeec6bef7ef90b3980ac098f08ff42b27` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/modules/whitelist/main_impl.h | 6860 | `7acdfec78352c5c3c6ccd8a7bb25f4c8b2f88a13bd8a322bf7a9e84a4356fea5` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/modules/whitelist/whitelist_impl.h | 4709 | `3fc9f1bf2fecbf202de8d3d97ec6cb8f847383848eaaf0aae8f98c8a10997e75` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/precompute_ecmult.c | 4017 | `8085ea86390eab2afeeec8b4f952036492fb81606dcd7bb038f940924b1b8400` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/precompute_ecmult_gen.c | 3864 | `23d1dadb40296d2752d024678e405b18d5c904fbd61d74598df3c8005ba64d2c` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/precomputed_ecmult.c | 2409168 | `1fba19c482de09f566ed9e7bf6a526e4edb59a1cf38218e3ab413000a0e0deda` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/precomputed_ecmult.h | 1585 | `d792b8a49759deff5f1e4092558fa9ae11d24e02695e44bee63a8f0ba8e18503` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/precomputed_ecmult_gen.c | 259715 | `c0a7af0884b7b07962be67e9da674e0d75a8d412d116153b8eae2a9e5527d401` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/precomputed_ecmult_gen.h | 973 | `8f514bed441bccf7e34ff05ff49d3a44e9395519a8fdcf176e6aeab7b5dbd5fc` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/scalar.h | 5732 | `fca33c29790cc58c71be8c8918a9f15a86b170e648e3770b08914dcfc2834017` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/scalar_4x64.h | 801 | `42aed583b28bda7982c54a6f63e50c0ae5f9c27d5f66d92ec6bf6c90e765735a` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/scalar_4x64_impl.h | 38397 | `1526b4710019a16d5ed719ad3559427366c662fa585206b1c0cf20d4e1d8f12c` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/scalar_8x32.h | 725 | `0614cea113aea88a47ef3b2ba8167722e850d7b2a696a4f16b03ec9a320ef1d6` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/scalar_8x32_impl.h | 32567 | `e1e3b7acc395ec440778e3ce99d139ffc9fd981981fe60976f3c042d7388c91b` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/scalar_impl.h | 12113 | `6ba654bd4edc0349d1d7f1dfc25ba2d73dd9f2ecdca8078e384bf7b7837d663f` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/scalar_low.h | 1135 | `3cab20db10224ff85ee7c6d975d2968c1370ed8e96ea26b94650f6e2bac31ac4` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/scalar_low_impl.h | 6503 | `0f47343a7d632e1aa983348c25be2fa011775208d66c6c6ddc1dba2d58172de0` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/scratch.h | 2224 | `4af5e1ff665c0418bcc5b1c2de954e7b377f9bdfdd4309e0296938918fac11ef` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/scratch_impl.h | 3837 | `6a9e8b22fc4b17a0d90e71db7e32584c3aafefc1a4a18ec037a859c6c0ee19b0` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/secp256k1.c | 33882 | `7496b79359962b0e62831ba578c94794370608809a0684a9908e5105ef503692` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/selftest.h | 1659 | `2eda8afb246812b36e9761977c93ed75a95e1ccfbdab1c31ffba4986b937335e` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/util.h | 16777 | `5ae2bad32b1a8e2aaf7cabc0136863e388d5b1a2b33b58ea9bb22b9977569aaf` | 0 |
| components/libwally-core/upstream/src/secp256k1/src/util_local_visibility.h | 402 | `d47d4a58f40157ab2a298151f366c5ebec8f7a1e7aaba88e36b530b1c01584ca` | 0 |
| components/libwally-core/upstream/src/secp256k1/tools/symbol-check.py | 2416 | `1706069df728c1a2ac1d2578897076713c16eed73315be6c83ad9690007bca70` | 0 |
| components/libwally-core/upstream/src/secp256k1/tools/wycheproof_utils.py | 427 | `9f2c2368953eeb3c9b7c3b31a807cde76b3106df93fbb975993638d5eb1a1e8a` | 0 |
| components/libwally-core/upstream/src/sign.c | 29467 | `4a96aef52cd0678eea9f5001593b55c330a6963a8142a5e2af5ed74313cc5515` | 0 |
| components/libwally-core/upstream/src/swig_python/contrib/aes.py | 2010 | `a908a69ec88322237a640666b30549f7ffbcfbb6f1161fc27b7910e81718f28f` | 2 |
| components/libwally-core/upstream/src/swig_python/contrib/bip32.py | 2642 | `3f656b4c9cf631614cc98b3bd4fb86e83d25ec396af121a26da6f76715b1e888` | 0 |
| components/libwally-core/upstream/src/swig_python/contrib/coinselection.py | 865 | `e984a050ea05ed45367d0b9beeb21b25a039575b88fb56cfe9dda90cf30ded75` | 0 |
| components/libwally-core/upstream/src/swig_python/contrib/descriptor.py | 1238 | `293f13173b5700a5670f3fa59c09320769473ea577340fa1cbf4cc5f2a31b1d1` | 0 |
| components/libwally-core/upstream/src/swig_python/contrib/elements_tx.py | 8121 | `f7ed910ed53a4ba8f0cbc4cf65f2f998b8753d29f3b732716a2561432e4c0d4e` | 0 |
| components/libwally-core/upstream/src/swig_python/contrib/mnemonic.py | 1913 | `0affbe17869a1d77bc388af7b61d71b7eadde358f9804fb485c40ace73390f95` | 0 |
| components/libwally-core/upstream/src/swig_python/contrib/psbt.py | 42984 | `de4eede31606e8bf3e7bf885648765a1214fc951bc83ad5e42f8732e7827e41d` | 0 |
| components/libwally-core/upstream/src/swig_python/contrib/reconcile_sigs.py | 2854 | `0160b8f879594d0c33c9e08e0e0699e3d65a797d504383c3d2b42238d503b087` | 0 |
| components/libwally-core/upstream/src/swig_python/contrib/sha.py | 2019 | `3a36b14987e4051ba544d89424b76f37bede9b87791f33b27bbb046dd10f813e` | 0 |
| components/libwally-core/upstream/src/swig_python/contrib/signmessage.py | 1589 | `62c57fe76135de42dcd48c08bd33a0165ec566ad5610e58e9fe636723ecc3414` | 0 |
| components/libwally-core/upstream/src/swig_python/contrib/tx.py | 4916 | `23ea1bea593ab10be4a4ade0c979ddf184b577016f802a49aded92238c0f8ead` | 0 |
| components/libwally-core/upstream/src/symmetric.c | 1767 | `746f5c8d602544e0db731e54a287703536d6b462747001dff5122c2b10cd458f` | 0 |
| components/libwally-core/upstream/src/transaction.c | 126834 | `9e5a18d0f7c3a7d4a301b62ea2404c504bce985e760983fb62d88a2e36794a39` | 0 |
| components/libwally-core/upstream/src/tx_io.c | 44101 | `7bc9ebaf8e0f06b80435b1cc7f29c22a3a715bed77546a01469a98e20edd8c31` | 0 |
| components/libwally-core/upstream/src/tx_io.h | 1500 | `01706c0969a7251662ac8d19c8913e73c6c8eb9834b2461db5a68480833cfdd7` | 0 |
| components/libwally-core/upstream/src/wasm_package/package-lock.json | 127254 | `6d738ce8fe3dff95eb786a59b6f54761979d5f27d0acccdcffbfaff826bd2e51` | 0 |
| components/libwally-core/upstream/src/wasm_package/package.json | 608 | `3532ad98d017272b5279db8f433c0519ef6923348a8bf603a564a4f44072b407` | 0 |
| components/libwally-core/upstream/src/wasm_package/src/browser/assert.js | 321 | `67e799d7b585943af24ff3d31d5d25b556d3f94812d2219d3eb703a472f4b82c` | 0 |
| components/libwally-core/upstream/src/wasm_package/src/browser/crypto.js | 114 | `1a0550b75fc50491d16e6564434529adaa5e77b60cc8abae1dade004b0d71e2d` | 0 |
| components/libwally-core/upstream/src/wasm_package/src/const.js | 19022 | `643dff5bc3b813df45d5c191304461f25c1a0befbfb26758f6dcfbe6679cfebd` | 0 |
| components/libwally-core/upstream/src/wasm_package/src/core.js | 11103 | `cdd31896d2aff07dfa172e62b63c0d6c7d68f6fe69eaead859a1fa13297eb3ad` | 0 |
| components/libwally-core/upstream/src/wasm_package/src/exports.js | 110 | `95b7045e0888c44564dbdad98a4a97d10162767c28ace45a58a31a5b3f1fbf8e` | 0 |
| components/libwally-core/upstream/src/wasm_package/src/functions.js | 120222 | `aa5288714e283fd6cbf35d5e6640ac15b00870b943390fc75ba4874ed21a32bf` | 0 |
| components/libwally-core/upstream/src/wasm_package/src/index.d.ts | 96507 | `f0b52693f65fe02c6673f10148d42c26615d2399894b5eff27da58f89fd90229` | 0 |
| components/libwally-core/upstream/src/wasm_package/src/index.js | 644 | `e604bf7297be553a02b5a716288bb479d6b39571d3302aaf7c4da52c3a034acc` | 0 |
| components/libwally-core/upstream/src/wasm_package/src/util.js | 1217 | `34e03d693697456630eb3a9db4d8f253271b6536e0fbb7d6deb725081d715ffd` | 0 |
| components/libwally-core/upstream/src/wasm_package/webpack.config.js | 458 | `9a861d818ed3d7e3b9cae555eb82409c4acc722153ca7d8a0f1089e389e61304` | 0 |
| components/libwally-core/upstream/src/wif.c | 5481 | `27f09c2698fb10dedb7a7515e7c03297fd0e5b85d37753df6c9f146c5a6c2b79` | 0 |
| components/libwally-core/upstream/src/wordlist.c | 3405 | `cf43653994784c93176ea59a5f862321326dcf802bf6e7023b0caeb793194366` | 0 |
| components/libwally-core/upstream/src/wordlist.h | 1709 | `74e0e32209f14465f8878c10b165d7946e2c0bf7c2db932e6c01e0473f3e2f29` | 0 |
| components/libwally-core/upstream/tools/build_psbt_ctests.py | 854 | `ecc8332fc3ea0a904897ba05598608e174a64d02fdd77be821920a983c249419` | 0 |
| components/libwally-core/upstream/tools/build_wrappers.py | 26927 | `b59803b7ca9b045961bf6f446dc6c1d24b8c7b8c82fb9cf007299ccdad9c6f35` | 0 |
| components/libwally-core/upstream/tools/wordlist_cc.py | 1670 | `dc579fd847b301a488e72b4b1b46416e8fd6175f1585683e8a30f3ddd5a81a53` | 0 |
| pinserver/__init__.py | 2 | `32c4858e22cc2c967b42150fa550562a2c839c2cebcaab91cabdf6f4da020022` | 0 |
| pinserver/client.py | 2854 | `f4a978b1cd26fb93515532cb07bcb3d227bb86d75f11d4a2fde745a71092a375` | 0 |
| pinserver/flaskserver.py | 5063 | `27d3deeb8577c9d8c361261573a6dc4ef6339737fd17466181754414fea55e2a` | 0 |
| pinserver/generateserverkey.py | 107 | `1d64e15240a45dc3680dcb099c8c226add60461bd61e3f53d1cf20356a72f9cb` | 0 |
| pinserver/lib.py | 2237 | `50e7b79f87908c805b499141142d64678bc3c3c2c652dd6ab03da1c62122a9a1` | 0 |
| pinserver/nginx.conf | 446 | `98913f6a3df630550bc9588610b4e07f284da936d53f9c8a2bf3018d46352c27` | 0 |
| pinserver/nginx.runit | 62 | `3de74324e835a1de23a2b06e42f7f24a928f5781e7c0ff1b793da4ff710a6c5a` | 0 |
| pinserver/pindb.py | 12187 | `deedb614030e8b547cc04c4d648d82ab92930f52a5627d992169ad631b67f497` | 0 |
| pinserver/requirements.txt | 33192 | `ee4434c65c06cdd9d55dacacaedd60ed619b897276bdd6e8c7053a763e347140` | 0 |
| pinserver/server.py | 5751 | `3f1caf0c69c7b1f196105d7338a698dd6fea04c92eec6c3203a853ffd5d981ba` | 0 |
| pinserver/wsgi.py | 175 | `b640feb24168d41c3dea1626f12994b7818ea18021f5ba6e02bbc0e6ab242632` | 0 |
