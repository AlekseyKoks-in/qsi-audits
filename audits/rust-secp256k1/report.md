# Отчёт об аудите безопасности и постквантовой готовности

**Проект:** rust-secp256k1 @ fe8b3bec962f · rust-secp256k1 — публичный репозиторий (пассивная проверка)
| | |
|---|---|
| Организация | QSI |
| Дата отчёта | 2026-12-24 20:10 UTC |
| Версия отчёта | 1 |
| Запуск аудита | 85ec9127-bee6-45d8-962d-f94606536b7f (Документальный аудит) |
| Версия анализатора | qsi-engine 1.57.0 |
| Профиль риска | Криптобиржа, кастодиан или кошелёк |
| SHA-256 содержимого | `d1521e7d9860003c172ad34f9337c2739577ffdfc34ff7d85a13513bf6ee3e2f` |
| Ключ подписи (отпечаток SHA-256 ключа Ed25519, затем ML-DSA-65, если он подписывает вместе с ним; подпись — отдельный файл report.sig.json) | `5b3cf9c9bd0fa54447e2b5dfa7a6bab569bd0c666fa46949599e5c348d17083e · ML-DSA-65 dbd4e297b3213d1d7577a565e76de14cc5ad0e409f1dc68291c67266fc95066a · SLH-DSA-SHA2-256s 6d1e94f1a2f2c7ceed060a843da4796a70d77a620ca38ecb63595b344dbfdbe5` |
> Отчёт содержит результаты автоматизированного и документального анализа в указанных границах. Он не является юридическим заключением, сертификацией или подтверждением соответствия какому-либо стандарту.

## 1. Резюме для руководства

- Критическая: **0**
- Высокая: **0**
- Средняя: **5**
- Низкая: **0**
- Информационная: **1**

- Подтверждённая техническая уязвимость: 0
- Известная уязвимая версия компонента: 0
- Подтверждённая ошибка конфигурации: 0
- Потенциальный криптографический риск: 0
- Долгосрочный постквантовый риск: 5
- Рекомендация по улучшению: 1
- Недостаточность данных: 0

Неравенство Моски (x + y > z): x = 10, y = 5, z = 8 → при этом сценарии миграция завершится слишком поздно. _z — плановое допущение профиля риска, а не прогноз. Публично известного криптографически значимого квантового компьютера сегодня не существует._

**Постквантовая зрелость: Уровень 0 из 4 — постквантовой криптографии нет.** Следующий шаг: Проведите инвентаризацию: где классическая криптография с открытым ключом защищает долгоживущие данные и ключи, и выберите первую миграцию — обычно гибридный обмен ключами TLS и обёрнутые ключи.

## 2. Область и границы проверки

Режим: Документальный аудит

Репозиторий: <https://github.com/rust-bitcoin/rust-secp256k1> @ `fe8b3bec962fc2c7052501de397fde58ef7142d1` — ссылки в доказательствах открывают строки на этом коммите.

124 файлов, всего 3973039 байт, редактирований: 38; список SHA-256 по файлам — в приложении C.

## 3. Методология

| Область | Статус | Количество | Примеры |
|---|---|---|---|
| dependencies | проверено | 2 | Cargo.toml: 11 dependencies parsed (0 pinned); secp256k1-sys/Cargo.toml: 2 dependencies parsed (0 pinned) |
| source_code | проверено | 112 | secp256k1-sys/build.rs: 68 lines scanned with 34 rule patterns and 547 registry patterns; secp256k1-sys/depend/check_uint128_t.c: 16 lines scanned with 34 rule patterns and 547 registry patterns; secp256k1-sys/depend/secp256k1/contrib/lax_der_parsing.c: 150 lines scanned with 34 rule patterns and 547 registry patterns |
| secrets | проверено | 7 | src/ellswift.rs: 2 redacted value(s) not reported (comments, test modules, fixture declarations, placeholders, values the source annotates as published, or hex values not bound to a secret name); src/key/mod.rs: value(s) at line(s) 2162 (test_keypair_deserialize_serde) are declared inside a fixture and treated as test data, although the file itself is not test code; src/key/mod.rs: 2 redacted value(s) not reported (comments, test modules, fixture declarations, placeholders, values the source annotates as published, or hex values not bound to a secret name) |
| entropy | проверено | 1 | random-number generation: 112 code files read with 143 macro definitions from the tree and 10 build file(s); 0 ineffective guard(s), 0 weak random-bytes provider(s), 0 weak key-generation site(s) |
| mpc | проверено | 1 | Paillier in 1 file(s), 0 in a multi-party context; modulus proofs absent |
| key_storage | проверено | 1 | key settings with a fallback in the code: 0; decryption fallbacks: 0; derived nonces: 0; key columns: 0 (no KMS, HSM or vault service found); author warnings: 0 |
| size_limits | проверено | 1 | 3 place(s) in 1 of 14 file(s) fix the size of a signature or public key without naming its algorithm |
| osv_advisories | не проверено | 1 | no exactly pinned versions to query |
| bn254 | не проверено | 1 | the map of what rests on the BN254 curve is not part of a public report, whether or not the project uses the curve; it is made for the project itself and given to it on request |

_Длинные списки здесь сгруппированы; полный список по файлам — в JSON-версии отчёта, подписанной тем же ключом._

## 4. Проверенные и непроверенные активы

- osv_advisories — не проверено: no exactly pinned versions to query
- bn254 — не проверено: the map of what rests on the BN254 curve is not part of a public report, whether or not the project uses the curve; it is made for the project itself and given to it on request

## 5. Краткое описание архитектуры

Static review of the source tree rust-secp256k1 at fe8b3bec962fc2c7052501de397fde58ef7142d1. 124 files analysed; of 248 files, 50 are test, fuzzing, benchmark or example code and were left out, 74 are not read by any analyzer, 0 exceed the per-file limit and 0 did not fit the total limit. Files no analyzer reads include: clippy.toml, nightly-version, .gitignore, secp256k1-sys/depend/secp256k1/autogen.sh, Cross.toml. 30 files in build-output or dependency-cache directories (.git, .hg, .venv, __pycache__, build, dist, node_modules, target, vendor, venv) were not read. No requests were sent to the owner's systems.

## 6. Общая оценка состояния безопасности

- Ориентировочный индекс состояния: **100** / 100 — _Рассчитан по находкам в области проверки (подтверждённые и потенциальные проблемы, взвешенные по серьёзности). Ориентировочный; не сравним между аудитами с разной областью._
- Доля квантово-уязвимых элементов инвентаризации: 98.0%

## 7. Подробное описание находок

### QSI-2026-71873 — Квантово-уязвимый ECDSA: подпись транзакций и сообщений (23 файл(ов))

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя · _предварительно — требует дополнительной проверки_
- Затронутый актив: `source-code:ECDSA:transaction_signing`
- Источник данных: secp256k1-sys/build.rs
- Метод обнаружения: Сопоставление регулярных выражений с криптографическими API; роль определяется по словам в путях, именам охватывающих функций и строкам рядом с совпадениями.
- Анализатор: source_code 1.57.0 · 2026-12-24 20:10 UTC
- Балл приоритета: 35.6 / 100
- CVSS v3.1: неприменимо

55 упоминаний ECDSA в 23 файл(ах), например secp256k1-sys/build.rs:20. Роль по путям, именам функций и соседнему коду: подпись транзакций и сообщений. CRQC восстанавливает закрытый ключ по уже известному открытому (в блокчейне после первой траты, при повторном использовании адреса): средствам и подтверждениям под этими ключами нужен путь миграции.

**Возможные последствия.** Долгосрочный риск зависит от назначения: подписи (подлинность до миграции) или обмен ключами/шифрование (ретроспективная расшифровка записанных данных).

**Шаги воспроизведения.**

```
Откройте secp256k1-sys/build.rs:20 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [secp256k1-sys/build.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/secp256k1-sys/build.rs#L20) · line 20 · SHA-256 a5f2d41826e68b84e6cc0e9f6c66bb2d8df138b21870fab304ea5baa3f0cf9c8_

```
   19 |     base_config
   20 |         .include("depend/secp256k1/")
   21 |         .include("depend/secp256k1/include")
```

_file_excerpt · [secp256k1-sys/build.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/secp256k1-sys/build.rs#L21) · line 21 · SHA-256 4199c21bcb627930afb8759ea12971929ddaeea49d540dec5f3120dd9275a26f_

```
   20 |         .include("depend/secp256k1/")
   21 |         .include("depend/secp256k1/include")
   22 |         .include("depend/secp256k1/src")
```

_file_excerpt · [secp256k1-sys/build.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/secp256k1-sys/build.rs#L22) · line 22 · SHA-256 92465db9e22b0cd0df7d8585a8505b1318dcb874a3c6015e59d2af2c13a254f7_

```
   21 |         .include("depend/secp256k1/include")
   22 |         .include("depend/secp256k1/src")
   23 |         .flag_if_supported("-Wno-unused-function") // some ecmult stuff is defined but not used upstream
```

_file_excerpt · [secp256k1-sys/src/lib.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/secp256k1-sys/src/lib.rs#L271) · line 271 · SHA-256 037b33dfcf630bbe5c6f6897575b017b5b89e1876d46d4947bd7a5051a5a1d8e_

```
  270 |         unsafe {
  271 |             let ret = secp256k1_ecdsa_signature_serialize_compact(
  272 |                 secp256k1_context_no_precomp,
```

_file_excerpt · [secp256k1-sys/src/lib.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/secp256k1-sys/src/lib.rs#L587) · line 587 · SHA-256 7f26e22027d8575b741d6598e0ffc890c11100266b3030fdd5cbe6944e368503_

```
  586 |     )]
  587 |     pub fn secp256k1_ecdsa_signature_parse_der(
  588 |         cx: *const Context,
```

_file_excerpt · [secp256k1-sys/src/lib.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/secp256k1-sys/src/lib.rs#L598) · line 598 · SHA-256 8fbd3a3818a9e362e894042eac654200f5ac39968aff95c5bd1fead4cd271c2f_

```
  597 |     )]
  598 |     pub fn secp256k1_ecdsa_signature_parse_compact(
  599 |         cx: *const Context,
```

_file_excerpt · [secp256k1-sys/src/recovery.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/secp256k1-sys/src/recovery.rs#L141) · line 141 · SHA-256 a1dbc77a37e7b80b427c54cae8c5a60cc7fba2abed62a81e939494ddba691e1d_

```
  140 |     )]
  141 |     pub fn secp256k1_ecdsa_sign_recoverable(
  142 |         cx: *const Context,
```

_file_excerpt · [secp256k1-sys/src/recovery.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/secp256k1-sys/src/recovery.rs#L170) · line 170 · SHA-256 5913c2d185cf756584f87ebef33fdf3326c10c322024db4964d415089c524360_

```
  169 |     /// Sets sig to msg32||full pk
  170 |     pub unsafe fn secp256k1_ecdsa_sign_recoverable(
  171 |         cx: *const Context,
```

_file_excerpt · [src/ecdsa/mod.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/src/ecdsa/mod.rs#L57) · line 57 · SHA-256 b2ada6edce2fd618b5c3ab76cea1110993b0d8fb83acc023dc6fb843f3dd8ef0_

```
   56 |             let mut ret = ffi::Signature::new();
   57 |             if ffi::secp256k1_ecdsa_signature_parse_der(
   58 |                 ffi::secp256k1_context_no_precomp,
```

_file_excerpt · [src/ecdsa/mod.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/src/ecdsa/mod.rs#L79) · line 79 · SHA-256 c091ae0d5c3dafe30b4237d4241f3d03cb2b679ac83e3c7e4a35aeba7c05f02a_

```
   78 |             let mut ret = ffi::Signature::new();
   79 |             if ffi::secp256k1_ecdsa_signature_parse_compact(
   80 |                 ffi::secp256k1_context_no_precomp,
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня. Эвристическое сопоставление шаблонов в исходном тексте без анализа потоков данных. Контекст использования (влияет ли на безопасность) требует ручного подтверждения; находка предварительная.

**Рекомендация.** Следите за постквантовыми планами каждой сети, не используйте открытые ключи повторно и держите подписание готовым к постквантовым схемам по мере их принятия сетями.

**Повторная проверка.** Повторите инвентаризацию после рефакторинга.

### QSI-2026-71875 — Квантово-уязвимый Schnorr (BIP-340): подпись транзакций и сообщений (3 файл(ов))

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя · _предварительно — требует дополнительной проверки_
- Затронутый актив: `source-code:Schnorr (BIP-340):transaction_signing`
- Источник данных: secp256k1-sys/src/lib.rs
- Метод обнаружения: Сопоставление регулярных выражений с криптографическими API; роль определяется по словам в путях, именам охватывающих функций и строкам рядом с совпадениями.
- Анализатор: source_code 1.57.0 · 2026-12-24 20:10 UTC
- Балл приоритета: 35.6 / 100
- CVSS v3.1: неприменимо

60 упоминаний Schnorr (BIP-340) в 3 файл(ах), например secp256k1-sys/src/lib.rs:317. Роль по путям, именам функций и соседнему коду: подпись транзакций и сообщений. CRQC восстанавливает закрытый ключ по уже известному открытому (в блокчейне после первой траты, при повторном использовании адреса): средствам и подтверждениям под этими ключами нужен путь миграции.

**Возможные последствия.** Долгосрочный риск зависит от назначения: подписи (подлинность до миграции) или обмен ключами/шифрование (ретроспективная расшифровка записанных данных).

**Шаги воспроизведения.**

```
Откройте secp256k1-sys/src/lib.rs:317 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [secp256k1-sys/src/lib.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/secp256k1-sys/src/lib.rs#L317) · line 317 · SHA-256 d13b5cfda891d55bca8ab5391a7ad28af4e48f2c5202172385c04a7a1d8664be_

```
  316 | #[cfg_attr(secp256k1_fuzz, derive(PartialEq, Eq, PartialOrd, Ord, Hash))]
  317 | pub struct XOnlyPublicKey([c_uchar; 64]);
  318 | impl_array_newtype!(XOnlyPublicKey, c_uchar, 64);
```

_file_excerpt · [secp256k1-sys/src/lib.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/secp256k1-sys/src/lib.rs#L318) · line 318 · SHA-256 7c99a2d66dd9053313f941bd2cb8e22987e700a387c3ec366b1dbb7bb43b3bc1_

```
  317 | pub struct XOnlyPublicKey([c_uchar; 64]);
  318 | impl_array_newtype!(XOnlyPublicKey, c_uchar, 64);
  319 | impl_raw_debug!(XOnlyPublicKey);
```

_file_excerpt · [secp256k1-sys/src/lib.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/secp256k1-sys/src/lib.rs#L319) · line 319 · SHA-256 bf7f117989626f07dce7281aa2f79198e106af57b4f86785a21eefa48edb9e51_

```
  318 | impl_array_newtype!(XOnlyPublicKey, c_uchar, 64);
  319 | impl_raw_debug!(XOnlyPublicKey);
  320 | 
```

_file_excerpt · [src/musig.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/src/musig.rs#L18) · line 18 · SHA-256 bdfb2b8f8aeaf4e8c59bc9a28a92e80233c45117f57a55574993f1cd519608a5_

```
   17 | use crate::{
   18 |     from_hex, schnorr, Error, Keypair, PublicKey, Scalar, Secp256k1, SecretKey, XOnlyPublicKey,
   19 | };
```

_file_excerpt · [src/musig.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/src/musig.rs#L109) · line 109 · SHA-256 eb5a054185a10d2b191e5f760af93a1b773d38f725aa7590b9a76a1e20f7a308_

```
  108 |     data: ffi::MusigKeyAggCache,
  109 |     aggregated_xonly_public_key: XOnlyPublicKey,
  110 | }
```

_file_excerpt · [src/musig.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/src/musig.rs#L413) · line 413 · SHA-256 a202ffe9a5444c45fe739e3d823361fe7d599f330ced9bff9a53d61b0014b204_

```
  412 |         let mut key_agg_cache = MaybeUninit::<ffi::MusigKeyAggCache>::uninit();
  413 |         let mut agg_pk = MaybeUninit::<ffi::XOnlyPublicKey>::uninit();
  414 | 
```

_file_excerpt · [src/schnorr.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/src/schnorr.rs#L13) · line 13 · SHA-256 c86d8dd8515e2a82aad72b3bdcb408f22a1f28596cec77d822f953be5e3075a7_

```
   12 | use crate::ffi::{self, CPtr};
   13 | use crate::key::{Keypair, XOnlyPublicKey};
   14 | use crate::{constants, from_hex, Error, Secp256k1, Signing, Verification};
```

_file_excerpt · [src/schnorr.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/src/schnorr.rs#L107) · line 107 · SHA-256 c1eff3b2d664272c647efcb734238ff435096f4cd5e39fb5f90bc80a7d69eb6b_

```
  106 |     #[cfg(feature = "global-context")]
  107 |     pub fn verify(&self, msg: &[u8], pk: &XOnlyPublicKey) -> Result<(), Error> {
  108 |         verify(self, msg, pk)
```

_file_excerpt · [src/schnorr.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/src/schnorr.rs#L119) · line 119 · SHA-256 b0ac4aa5cec5e41d8282163f25ae8852222c94224505fe06a05e79b8e0e43c6f_

```
  118 |             |secp: &Secp256k1<crate::AllPreallocated>| {
  119 |                 ffi::secp256k1_schnorrsig_sign_custom(
  120 |                     secp.ctx.as_ptr(),
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня. Эвристическое сопоставление шаблонов в исходном тексте без анализа потоков данных. Контекст использования (влияет ли на безопасность) требует ручного подтверждения; находка предварительная.

**Рекомендация.** Следите за постквантовыми планами каждой сети, не используйте открытые ключи повторно и держите подписание готовым к постквантовым схемам по мере их принятия сетями.

**Повторная проверка.** Повторите инвентаризацию после рефакторинга.

### QSI-2026-71874 — Квантово-уязвимый ECDH: роль не определена (5 файл(ов))

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя · _предварительно — требует дополнительной проверки_
- Затронутый актив: `source-code:ECDH:general`
- Источник данных: secp256k1-sys/depend/secp256k1/src/modules/ecdh/main_impl.h
- Метод обнаружения: Сопоставление регулярных выражений с криптографическими API; роль определяется по словам в путях, именам охватывающих функций и строкам рядом с совпадениями.
- Анализатор: source_code 1.57.0 · 2026-12-24 20:10 UTC
- Балл приоритета: 34.2 / 100
- CVSS v3.1: неприменимо

10 упоминаний ECDH в 5 файл(ах), например secp256k1-sys/depend/secp256k1/src/modules/ecdh/main_impl.h:10. Роль по путям, именам функций и соседнему коду: роль не определена. По коду не видно, что защищают ключи; приоритет определит проверка.

**Возможные последствия.** Долгосрочный риск зависит от назначения: подписи (подлинность до миграции) или обмен ключами/шифрование (ретроспективная расшифровка записанных данных).

**Шаги воспроизведения.**

```
Откройте secp256k1-sys/depend/secp256k1/src/modules/ecdh/main_impl.h:10 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [secp256k1-sys/src/lib.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/secp256k1-sys/src/lib.rs#L722) · line 722 · SHA-256 e0a014b9c105dc8471d91a923ee1d9b0ddf9318d5c20ff1ed9d5f43fa20d1bbf_

```
  721 |     #[cfg_attr(not(rust_secp_no_symbol_renaming), link_name = "rustsecp256k1_v0_13_ellswift_xdh")]
  722 |     pub fn secp256k1_ellswift_xdh(
  723 |         ctx: *const Context,
```

_file_excerpt · [secp256k1-sys/src/lib.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/secp256k1-sys/src/lib.rs#L1040) · line 1040 · SHA-256 64e0270f95ec39d78b97329cc4943195fdc2ae9e1b3252d088aede99479d7053_

```
 1039 |     #[cfg_attr(not(rust_secp_no_symbol_renaming), link_name = "rustsecp256k1_v0_13_ecdh")]
 1040 |     pub fn secp256k1_ecdh(
 1041 |         cx: *const Context,
```

_file_excerpt · [secp256k1-sys/src/lib.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/secp256k1-sys/src/lib.rs#L1796) · line 1796 · SHA-256 f71582bb7fb903311264e499339b28cd71361503d0f115fbe0be168913cabfad_

```
 1795 |     /// Sets out to point^scalar^1s
 1796 |     pub unsafe fn secp256k1_ecdh(
 1797 |         cx: *const Context,
```

_file_excerpt · [src/ecdh.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/src/ecdh.rs#L43) · line 43 · SHA-256 d6b1e73ec65561e3cb50257949257115c7f1f1807d4dc81539bade17b35a600f_

```
   42 |         let res = unsafe {
   43 |             ffi::secp256k1_ecdh(
   44 |                 ffi::secp256k1_context_no_precomp,
```

_file_excerpt · [src/ecdh.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/src/ecdh.rs#L129) · line 129 · SHA-256 08476e289b4492ec9bd012fd90ed0d7bc2c077c65950d880fc8e8ab6a6da9843_

```
  128 | /// ```
  129 | pub fn shared_secret_point(point: &PublicKey, scalar: &SecretKey) -> [u8; 64] {
  130 |     let mut xy = [0u8; 64];
```

_file_excerpt · [src/ecdh.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/src/ecdh.rs#L133) · line 133 · SHA-256 f0788523cc37eebcb5c2a2f11804bbb3a177fbb4e9fda55c50bff3992398d220_

```
  132 |     let res = unsafe {
  133 |         ffi::secp256k1_ecdh(
  134 |             ffi::secp256k1_context_no_precomp,
```

_file_excerpt · [src/ellswift.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/src/ellswift.rs#L198) · line 198 · SHA-256 1f32d27839f0c4569293f89f0ce7195aceec8356046ae82fb8d4a40957c6e275_

```
  197 |         unsafe {
  198 |             let ret = ffi::secp256k1_ellswift_xdh(
  199 |                 ffi::secp256k1_context_no_precomp,
```

_file_excerpt · [src/ellswift.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/src/ellswift.rs#L232) · line 232 · SHA-256 e7f6d9c7c9badacbedf05b822c74eda984c04548d5fedfb1f545df65152e78e1_

```
  231 |         unsafe {
  232 |             let ret = ffi::secp256k1_ellswift_xdh(
  233 |                 ffi::secp256k1_context_no_precomp,
```

_file_excerpt · [src/secret.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/src/secret.rs#L8) · line 8 · SHA-256 285ee8c64fa6d77d43d5c0042c5008cb2b089f93c9cbd80e46a1e5f27feaac70_

```
    7 | use crate::constants::SECRET_KEY_SIZE;
    8 | use crate::ecdh::SharedSecret;
    9 | use crate::key::{Keypair, SecretKey};
```

_file_excerpt · [secp256k1-sys/depend/secp256k1/src/modules/ecdh/main_impl.h](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/secp256k1-sys/depend/secp256k1/src/modules/ecdh/main_impl.h#L10) · line 10 · SHA-256 65d8983e01c7b44d6401a1272abfba2e129f3af0eaaa88497c0a871435e4b134_

```
    9 | 
   10 | #include "../../../include/secp256k1_ecdh.h"
   11 | #include "../../ecmult_const_impl.h"
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня. Эвристическое сопоставление шаблонов в исходном тексте без анализа потоков данных. Контекст использования (влияет ли на безопасность) требует ручного подтверждения; находка предварительная.

**Рекомендация.** Классифицируйте каждое использование, зафиксируйте сроки жизни данных и запланируйте миграцию на гибридное установление ключей с ML-KEM (FIPS 203), например X25519MLKEM768 в TLS 1.3 или mlkem768x25519-sha256 в SSH; введите уровень абстракции для криптогибкости.

**Повторная проверка.** Повторите инвентаризацию после рефакторинга.

### QSI-2026-71876 — Квантово-уязвимый ECDSA: роль не определена (4 файл(ов))

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя · _предварительно — требует дополнительной проверки_
- Затронутый актив: `source-code:ECDSA:general`
- Источник данных: src/key/mod.rs
- Метод обнаружения: Сопоставление регулярных выражений с криптографическими API; роль определяется по словам в путях, именам охватывающих функций и строкам рядом с совпадениями.
- Анализатор: source_code 1.57.0 · 2026-12-24 20:10 UTC
- Балл приоритета: 34.2 / 100
- CVSS v3.1: неприменимо

7 упоминаний ECDSA в 4 файл(ах), например src/key/mod.rs:401. Роль по путям, именам функций и соседнему коду: роль не определена. По коду не видно, что защищают ключи; приоритет определит проверка.

**Возможные последствия.** Долгосрочный риск зависит от назначения: подписи (подлинность до миграции) или обмен ключами/шифрование (ретроспективная расшифровка записанных данных).

**Шаги воспроизведения.**

```
Откройте src/key/mod.rs:401 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [src/key/mod.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/src/key/mod.rs#L401) · line 401 · SHA-256 5cacf3b584ab70f62ff9b94757a82d28a308f351de05d669feeb1c72c706025d_

```
  400 |     /// Checks that `sig` is a valid ECDSA signature for `msg` using this public key.
  401 |     pub fn verify(&self, msg: impl Into<Message>, sig: &ecdsa::Signature) -> Result<(), Error> {
  402 |         ecdsa::verify(sig, msg, self)
```

_file_excerpt · [src/key/mod.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/src/key/mod.rs#L402) · line 402 · SHA-256 911be2dedc0212b458ed814a1423f013330551dd18b1966cf19d4d7c6912f76b_

```
  401 |     pub fn verify(&self, msg: impl Into<Message>, sig: &ecdsa::Signature) -> Result<(), Error> {
  402 |         ecdsa::verify(sig, msg, self)
  403 |     }
```

_file_excerpt · [src/key/secret.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/src/key/secret.rs#L277) · line 277 · SHA-256 402868456f283f055f16da0d57aa7e5d41d14adfc3b39560dc19216ef86c208c_

```
  276 |     #[inline]
  277 |     pub fn sign_ecdsa(&self, msg: impl Into<Message>) -> ecdsa::Signature { ecdsa::sign(msg, self) }
  278 | 
```

_file_excerpt · [src/lib.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/src/lib.rs#L362) · line 362 · SHA-256 ffad46a775c24c96bcfcbea7698aa07d993b31975376d7e818d1f3c45d00c042_

```
  361 |     fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
  362 |         write!(f, "<secp256k1 context {:?}, {}>", self.ctx, C::DESCRIPTION)
  363 |     }
```

_file_excerpt · [src/lib.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/src/lib.rs#L416) · line 416 · SHA-256 f7ed24bd3aef909915629692e58bc72335aab84d369d315f1446ff5438803c34_

```
  415 |     #[cfg(feature = "rand")]
  416 |     #[deprecated(since = "0.32.0", note = "use secp256k1::generate_keypair instead")]
  417 |     pub fn generate_keypair<R: rand::Rng + ?Sized>(
```

_file_excerpt · [src/lib.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/src/lib.rs#L1041) · line 1041 · SHA-256 4d4282cfb0db50080ca39ab63eca0fb554033f65e26fdd973a68659b5699011b_

```
 1040 |         bh.iter(|| {
 1041 |             let res = ecdsa::verify(&sig, msg, &pk).unwrap();
 1042 |             black_box(res);
```

_file_excerpt · [src/scalar.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/src/scalar.rs#L151) · line 151 · SHA-256 d1c2f06aed006e6ebf628ab453e342b3fd91780c66badcc37598269148d8a562_

```
  150 |     fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
  151 |         fmt::Display::fmt("the value is not a member of secp256k1 field", f)
  152 |     }
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня. Эвристическое сопоставление шаблонов в исходном тексте без анализа потоков данных. Контекст использования (влияет ли на безопасность) требует ручного подтверждения; находка предварительная.

**Рекомендация.** Классифицируйте каждое использование, зафиксируйте сроки жизни данных и запланируйте миграцию на ML-DSA (FIPS 204) или SLH-DSA (FIPS 205), в гибридной/композитной форме, где это поддерживает экосистема; введите уровень абстракции для криптогибкости.

**Повторная проверка.** Повторите инвентаризацию после рефакторинга.

### QSI-2026-71877 — Квантово-уязвимый Schnorr (BIP-340): роль не определена (3 файл(ов))

- Серьёзность: **Средняя** · Классификация: Долгосрочный постквантовый риск · Уверенность: Средняя · _предварительно — требует дополнительной проверки_
- Затронутый актив: `source-code:Schnorr (BIP-340):general`
- Источник данных: src/key/mod.rs
- Метод обнаружения: Сопоставление регулярных выражений с криптографическими API; роль определяется по словам в путях, именам охватывающих функций и строкам рядом с совпадениями.
- Анализатор: source_code 1.57.0 · 2026-12-24 20:10 UTC
- Балл приоритета: 34.2 / 100
- CVSS v3.1: неприменимо

44 упоминаний Schnorr (BIP-340) в 3 файл(ах), например src/key/mod.rs:207. Роль по путям, именам функций и соседнему коду: роль не определена. По коду не видно, что защищают ключи; приоритет определит проверка.

**Возможные последствия.** Долгосрочный риск зависит от назначения: подписи (подлинность до миграции) или обмен ключами/шифрование (ретроспективная расшифровка записанных данных).

**Шаги воспроизведения.**

```
Откройте src/key/mod.rs:207 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [src/key/mod.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/src/key/mod.rs#L207) · line 207 · SHA-256 c3146f780d86380b5e058767afdd24296d4466e0cf1cecfaf3758be9fc13e9ff_

```
  206 |     /// Creates a [`PublicKey`] using the key material from `pk` combined with the `parity`.
  207 |     pub fn from_x_only_public_key(pk: XOnlyPublicKey, parity: Parity) -> PublicKey {
  208 |         let mut buf = [0u8; 33];
```

_file_excerpt · [src/key/mod.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/src/key/mod.rs#L382) · line 382 · SHA-256 9d97d51a9f53397efe27fabbe8470f6c14dd7ef4b4a32b3f7ba28fcf4d136fd5_

```
  381 |     #[inline]
  382 |     pub fn x_only_public_key(&self) -> (XOnlyPublicKey, Parity) {
  383 |         let mut pk_parity = 0;
```

_file_excerpt · [src/key/mod.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/src/key/mod.rs#L385) · line 385 · SHA-256 8c94c44a86b95d223321e8a81dc5c86ec1829fcf1531c8901bc5cfb1a5d095f8_

```
  384 |         unsafe {
  385 |             let mut xonly_pk = ffi::XOnlyPublicKey::new();
  386 |             let ret = ffi::secp256k1_xonly_pubkey_from_pubkey(
```

_file_excerpt · [src/key/secret.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/src/key/secret.rs#L12) · line 12 · SHA-256 3dbd331669d688d1497c9951dd57e4a4339d3f1551af2f7c738ced7e29ee0f71_

```
   11 |     constants, ecdsa, ffi, from_hex, Error, Keypair, Message, Parity, PublicKey, Scalar,
   12 |     XOnlyPublicKey,
   13 | };
```

_file_excerpt · [src/key/secret.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/src/key/secret.rs#L295) · line 295 · SHA-256 e294a903fe5363ec5a8e1d5907c70c485ca7032055c0b131575fe3eae6255846_

```
  294 |     #[inline]
  295 |     pub fn x_only_public_key(&self) -> (XOnlyPublicKey, Parity) {
  296 |         let kp = self.keypair();
```

_file_excerpt · [src/key/secret.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/src/key/secret.rs#L297) · line 297 · SHA-256 7b50075f9c54c7a65aa70c755b7b30026cf0efaab47c0c17b171b66519f53b4a_

```
  296 |         let kp = self.keypair();
  297 |         XOnlyPublicKey::from_keypair(&kp)
  298 |     }
```

_file_excerpt · [src/lib.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/src/lib.rs#L204) · line 204 · SHA-256 51e36cd16b3d765b86a58df7a9067e5facc973e09da16afc747e302e5d61982b_

```
  203 |     key::{
  204 |         sort_pubkeys, InvalidParityValue, Keypair, Parity, PublicKey, SecretKey, XOnlyPublicKey,
  205 |     },
```

**Ограничения проверки.** Это прогнозный риск, зависящий от появления криптографически значимого квантового компьютера (CRQC). Публично известных CRQC сегодня нет; сроки неопределённы. Это не уязвимость, эксплуатируемая сегодня. Эвристическое сопоставление шаблонов в исходном тексте без анализа потоков данных. Контекст использования (влияет ли на безопасность) требует ручного подтверждения; находка предварительная.

**Рекомендация.** Классифицируйте каждое использование, зафиксируйте сроки жизни данных и запланируйте миграцию на постквантовую схему подписи, которую примет сеть или протокол; введите уровень абстракции для криптогибкости.

**Повторная проверка.** Повторите инвентаризацию после рефакторинга.

### QSI-2026-71878 — Размеры подписей и ключей заданы без названия алгоритма: мест — 3

- Серьёзность: **Информационная** · Классификация: Рекомендация по улучшению · Уверенность: Средняя
- Затронутый актив: `source code`
- Источник данных: src/constants.rs
- Метод обнаружения: Классический размер рядом с именем подписи или открытого ключа: в сравнении, массиве, константе, столбце, схеме или списке параметров (v, r, s); размеры, при которых назван алгоритм, хеши, подписи HMAC и вебхуков, тесты, сгенерированный и сторонний код не учтены.
- Анализатор: size_limits 1.57.0 · 2026-12-24 20:10 UTC
- Балл приоритета: 30.4 / 100
- CVSS v3.1: неприменимо

Мест, где подпись или открытый ключ имеют постоянный классический размер (подпись — 64 или 65 байт, ключ — от 32 до 65), а алгоритм не назван: 3, файлов: 1. Уровни: код. Первое место — src/constants.rs:13.

**Возможные последствия.** Подпись ML-DSA-65 занимает 3 309 байт, её открытый ключ — 1 952 (FIPS 204), подпись SLH-DSA-128s — 7 856 байт (FIPS 205). Каждое из этих мест их отклонит, поэтому библиотека под ними может быть готова, а продукт — нет. Дольше всего меняются контракты, базы данных и интерфейсы: развёрнутый контракт новой длине не научить, а от остального зависят другие системы. Это работа для плана перехода, а не слабость сегодня.

**Шаги воспроизведения.**

```
Откройте src/constants.rs:13 и проверьте приведённые строки; остальные файлы перечислены в доказательствах.
```

**Подтверждающие доказательства.**

_file_excerpt · [src/constants.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/src/constants.rs#L13) · line 13 · SHA-256 e15ac1187e3bfe044565a4f3320540f6e830e02a42f1dd42cea3b21520f79c63_

```
   13 | pub const PUBLIC_KEY_SIZE: usize = 33;
```

_file_excerpt · [src/constants.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/src/constants.rs#L16) · line 16 · SHA-256 c2928aacf63c11ecb3de90adc127f60b2ff9c367a09bfbcdef3a4d4b173d3811_

```
   16 | pub const UNCOMPRESSED_PUBLIC_KEY_SIZE: usize = 65;
```

_file_excerpt · [src/constants.rs](https://github.com/rust-bitcoin/rust-secp256k1/blob/fe8b3bec962fc2c7052501de397fde58ef7142d1/src/constants.rs#L22) · line 22 · SHA-256 ce08fa7fd93d0c7632b9f2977806b456e8039c968338116dbc9298b770ad4745_

```
   22 | pub const COMPACT_SIGNATURE_SIZE: usize = 64;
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
| **подпись транзакций и сообщений** | ECDSA (23), Schnorr (BIP-340) (3) | QSI-2026-71873, QSI-2026-71875 | Следите за постквантовыми планами каждой сети, не используйте открытые ключи повторно и держите подписание готовым к постквантовым схемам по мере их принятия сетями |
| **роль не определена** | ECDH (5), ECDSA (4), Schnorr (BIP-340) (3) | QSI-2026-71874, QSI-2026-71876, QSI-2026-71877 | Классифицируйте каждое использование, зафиксируйте сроки жизни данных и запланируйте миграцию на гибридное установление ключей с ML-KEM (FIPS 203), например X25519MLKEM768 в TLS 1.3 или mlkem768x25519-sha256 в SSH; введите уровень абстракции для криптогибкости |

_Роль определяется по путям файлов, именам функций и коду вокруг совпадений; проверка её подтверждает. Сначала — ключи корня доверия и обёрнутые ключи: их трудно заменить или можно записать уже сегодня._
Анкета готовности для проекта не заполнялась.

### Квантовые алгоритмы, значимые для этой инвентаризации

| Квантовый алгоритм | Действие | Модель атаки | Алгоритмы из инвентаризации (строк) | Что это значит для аудита |
|---|---|---|---|---|
| Алгоритм Шора — дискретный логарифм на эллиптических кривых | взламывает | Q1 | ECDH (6), ECDSA (35), Schnorr (BIP-340) (7) | Ключи на эллиптических кривых, по оценкам, падут раньше ключей RSA сопоставимой классической стойкости. В блокчейнах первыми под угрозой монеты, чей открытый ключ уже опубликован (повторно используемые адреса, выходы pay-to-public-key и Taproot); планируйте переход на постквантовые подписи и до этого избегайте повторного использования ключей. |
| Алгоритм Гровера — поиск ключа и прообразов | ослабляет (более длинные ключи восстанавливают запас) | Q1 | SHA-2 (1) | Не взлом. Ключи 256 бит (AES-256, ChaCha20) сохраняют хороший запас; AES-128 соответствует категории 1 NIST, но некоторые регуляторы требуют 256-битных ключей в квантово-устойчивых системах (см. запись AES-128). Для долгоживущих данных предпочитайте 256-битные ключи; 256-битные хеши для стойкости к прообразам менять не нужно. |
| Брассар–Хойер–Тапп — поиск коллизий | ослабляет (более длинные ключи восстанавливают запас) | Q1 | SHA-2 (1) | 256-битные хеши (SHA-256, SHA3-256) остаются достаточными по стойкости к коллизиям; 160-битные хеши слабы уже классически (коллизии SHA-1 практичны). Где нужны категории NIST 4–5, используйте хеши на 384/512 бит. |

_Действие: взламывает — алгоритм нужно заменить; ослабляет — более длинные ключи или выходы восстанавливают запас; учтено в стандартных параметрах — при стандартных наборах действий не требуется; только при суперпозиционных запросах — к обычному применению неприменимо._


### CNSA 2.0 АНБ и эта инвентаризация

**Пока не CNSA 2.0. Строки инвентаризации: вне набора — 29; нужно проверить набор параметров — 20.**

| Алгоритм (набор параметров) | Строк | Что требует CNSA 2.0 |
|---|---|---|
| **Не входит в CNSA 2.0** | | |
| ECDSA (secp256k1) | 21 | ML-DSA-87 (для подписи ПО и прошивок — LMS или XMSS) |
| Schnorr (BIP-340) | 7 | ML-DSA-87 (для подписи ПО и прошивок — LMS или XMSS) |
| SHA-2 (SHA-256) | 1 | SHA-384 или SHA-512 |
| **Зависит от набора параметров** | | |
| ECDSA | 14 | P-384: только CNSA 1.0; CNSA 2.0: ML-DSA-87 (для подписи ПО и прошивок — LMS или XMSS) |
| ECDH | 6 | P-384: только CNSA 1.0; CNSA 2.0: ML-KEM-1024 |

**Названо в рекомендации АНБ от 2 декабря 2026.** Рекомендация просит отметить в инвентаризации, в частности, DSA, эллиптические кривые, кроме P-384 и P-521, для ECDH и ECDSA, EdDSA, устаревшие группы Диффи — Хеллмана и криптографию на спариваниях. Строк инвентаризации этих видов: 21.

| Алгоритм (набор параметров) | Строк |
|---|---|
| ECDSA (secp256k1) — ECDH или ECDSA на кривой, кроме P-384 и P-521 | 21 |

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
- osv_advisories: no exactly pinned versions to query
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
| P3 | QSI-2026-71873 | Внесите ECDSA (исходный код) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-71875 | Внесите Schnorr (BIP-340) (исходный код) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-71874 | Внесите ECDH (исходный код) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-71876 | Внесите ECDSA (исходный код) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P3 | QSI-2026-71877 | Внесите Schnorr (BIP-340) (исходный код) в криптографическую инвентаризацию с владельцем и оценкой срока жизни данных; обеспечьте криптографическую гибкость (идентификаторы алгоритмов, конфигурируемые провайдеры). | краткосрочное снижение риска | Существует запись инвентаризации с владельцем, сроком жизни и целевым алгоритмом. |
| P4 | QSI-2026-71873 | Запланируйте переход с ECDSA на ML-DSA (FIPS 204) или SLH-DSA (FIPS 205), в гибридной/композитной форме, где это поддерживает экосистема; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь ECDSA только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-71875 | Запланируйте переход с Schnorr (BIP-340) на постквантовую схему подписи, которую примет сеть или протокол; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь Schnorr (BIP-340) только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-71874 | Запланируйте переход с ECDH на гибридное установление ключей с ML-KEM (FIPS 203), например X25519MLKEM768 в TLS 1.3 или mlkem768x25519-sha256 в SSH; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь ECDH только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-71876 | Запланируйте переход с ECDSA на ML-DSA (FIPS 204) или SLH-DSA (FIPS 205), в гибридной/композитной форме, где это поддерживает экосистема; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь ECDSA только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-71877 | Запланируйте переход с Schnorr (BIP-340) на постквантовую схему подписи, которую примет сеть или протокол; срок зависит от поддержки в ваших библиотеках, протоколах и у контрагентов. | устранение первопричины | Повторный аудит находит здесь Schnorr (BIP-340) только вместе с постквантовым алгоритмом или не находит вовсе. |
| P4 | QSI-2026-71878 | В контрактах принимайте подпись одним значением bytes и оставляйте проверку счёту или зарегистрированному проверяющему контракту (ERC-1271, ERC-7913). В базах и интерфейсах храните рядом с каждой подписью и каждым ключом название алгоритма, а предел длины задайте под самую большую схему, которую готовы принять. В коде берите длину по идентификатору алгоритма. Того же просят цели Circle от декабря 2026 года: проверка, которая принимает любой одобренный алгоритм, ключи и подписи с указанием схемы. | устранение первопричины | Повторно просканируйте код и проверьте места вызова из доказательства. |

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

По происхождению: собственный код 21 (21 уязвимы для алгоритма Шора) · сторонний код в дереве 28 (27 уязвимы для алгоритма Шора).

| Алгоритм | Параметр | Библиотека | Квантовый статус | Классический статус | Количество | Мест | Примеры |
|---|---|---|---|---|---|---|---|
| SHA-2 | SHA-256 |  | Гровер: допустимо по NIST, ниже рекомендаций ECCG/ANSSI | допустимо | 1 | 1 | secp256k1-sys/depend/secp256k1/src/hash_impl.h:48 |
| ECDH |  |  | уязвим (Шор) | допустимо | 6 | 6 | secp256k1-sys/depend/secp256k1/include/secp256k1_ecdh.h; secp256k1-sys/depend/secp256k1/src/modules/ecdh/main_impl.h:10; secp256k1-sys/src/lib.rs:722 |
| ECDSA | secp256k1 |  | уязвим (Шор) | допустимо | 21 | 21 | secp256k1-sys/build.rs:20; secp256k1-sys/depend/secp256k1/contrib/lax_der_parsing.h:57; secp256k1-sys/depend/secp256k1/contrib/lax_der_privatekey_parsing.h:34 |
| ECDSA |  |  | уязвим (Шор) | допустимо | 14 | 14 | secp256k1-sys/depend/secp256k1/contrib/lax_der_privatekey_parsing.c:69; secp256k1-sys/depend/secp256k1/src/ecdsa.h; secp256k1-sys/depend/secp256k1/src/ecdsa_impl.h:20 |
| Schnorr (BIP-340) |  |  | уязвим (Шор) | допустимо | 7 | 7 | secp256k1-sys/depend/secp256k1/include/secp256k1_schnorrsig.h; secp256k1-sys/src/lib.rs:317; src/key/mod.rs:207 |

_Длинные списки здесь сгруппированы; полный список по файлам — в JSON-версии отчёта, подписанной тем же ключом._

## Приложения: Входные файлы

| Файл | Размер | SHA-256 | Маскирования |
|---|---|---|---|
| Cargo.toml | 3184 | `f1840f6dfb58f6ca1bc442f730c97893c96648fbc84ca860cf4d31fb0c8e386e` | 0 |
| justfile | 1158 | `12cbedc62a2903641fd82e78704cdc4a1d19288854f406ec624f61278fe84e89` | 0 |
| secp256k1-sys/Cargo.toml | 1619 | `ff4c6efd6aeaf4f76348f7b2f3ad7477f62657998825eb07dc13745e6c4348ee` | 0 |
| secp256k1-sys/build.rs | 2705 | `f28218d715a210ccf4a02a72a8b10ba1bc32e55aab62de87c620c071616e15c4` | 0 |
| secp256k1-sys/depend/check_uint128_t.c | 248 | `c20d2a8c6f6991595840a78f0e72eb0b32cce41209e62d30599c238fd21d5f47` | 0 |
| secp256k1-sys/depend/secp256k1/cmake/CheckArm32Assembly.cmake | 180 | `54e0fe566784cdc81303bb946d6adf670c0c7e64fb3abb46888c11382b9d5b49` | 0 |
| secp256k1-sys/depend/secp256k1/cmake/CheckMemorySanitizer.cmake | 502 | `3bc84f6a89f4eaf5c8f3a9f53860f3c8011722354764ec8773e8f5d840293816` | 0 |
| secp256k1-sys/depend/secp256k1/cmake/CheckStringOptionValue.cmake | 441 | `be1cf5216a1e2295eb59dd451f67929579fe8dcecf24ea075779788515901444` | 0 |
| secp256k1-sys/depend/secp256k1/cmake/CheckX86_64Assembly.cmake | 371 | `d6591cb83dd717a9f3e7cad53e176dc5abcbd433b7e0f12d11e9d3ac8832b4e7` | 0 |
| secp256k1-sys/depend/secp256k1/cmake/FindValgrind.cmake | 913 | `1903c71941b5c2542cb3bd05289daede00d95a37baa28c636f4813bdc0cdd605` | 0 |
| secp256k1-sys/depend/secp256k1/cmake/GeneratePkgConfigFile.cmake | 332 | `b94ae8deffc543863e4be000944b581fc83a28b382b9cf4b23c7d3a6c5042994` | 0 |
| secp256k1-sys/depend/secp256k1/cmake/TryAppendCFlags.cmake | 705 | `d862941d6153d8bc50920ac6126506651ac9d65b935061f94c47b39cb4798eda` | 0 |
| secp256k1-sys/depend/secp256k1/cmake/arm-linux-gnueabihf.toolchain.cmake | 107 | `f676673885cc05509b1ca2d564f8b2ef378dae26bf3696f0bc1d2297f97db0d9` | 0 |
| secp256k1-sys/depend/secp256k1/cmake/x86_64-w64-mingw32.toolchain.cmake | 111 | `fe3095d7f8daa7f0c63e0bf510b8a701289612f183e03477c42a4d9f7dc90ffc` | 0 |
| secp256k1-sys/depend/secp256k1/contrib/lax_der_parsing.c | 3855 | `d59c736417fbed06df5db4f476caf5643b55ecc5c950596ee3b80462dfb52859` | 0 |
| secp256k1-sys/depend/secp256k1/contrib/lax_der_parsing.h | 4290 | `9e3f5c6282938e3e141e911381ec6aebb321ad5a6d03b1e9e7a921548b6b51cc` | 0 |
| secp256k1-sys/depend/secp256k1/contrib/lax_der_privatekey_parsing.c | 5182 | `c729549dd004b2631c72ddd9083b370886de6bfde0f06fad01eddafdc8da27bb` | 0 |
| secp256k1-sys/depend/secp256k1/contrib/lax_der_privatekey_parsing.h | 4056 | `270578950fc61f0875a252f809a718a9a414754e17fc070846d577113e11e3e6` | 0 |
| secp256k1-sys/depend/secp256k1/include/secp256k1.h | 43026 | `d39c553b7903dfaec2c0947e33ed33eafbdfa09b3ef4a59fd4eb32ac959f370f` | 0 |
| secp256k1-sys/depend/secp256k1/include/secp256k1_ecdh.h | 2710 | `24a629250a48ff976ddff7c56f0b4e3ce47ea49b97105accc2e41a4b5eaa017a` | 0 |
| secp256k1-sys/depend/secp256k1/include/secp256k1_ellswift.h | 9397 | `05e4a55ae2d4610f8f832472824bc7c6dd9a96e347e9f956a5320b39b6f7a24a` | 0 |
| secp256k1-sys/depend/secp256k1/include/secp256k1_extrakeys.h | 11490 | `6d168046d730b7a69f50e7793bf4254f6cb56c22002a3249836b41c6ea907a30` | 0 |
| secp256k1-sys/depend/secp256k1/include/secp256k1_musig.h | 29265 | `4fc94ae766ba1edb13003431948183fece6328ba682a3bea9496998184b219c6` | 0 |
| secp256k1-sys/depend/secp256k1/include/secp256k1_preallocated.h | 6306 | `6ca991814860e7448cc67d8501a39b9327fba65a5501bf79951d3ac861e79a4a` | 0 |
| secp256k1-sys/depend/secp256k1/include/secp256k1_recovery.h | 4922 | `f87789710c856ee08d6f04fa0809343cbdb508a9045580cf91ffe4aaf717be82` | 0 |
| secp256k1-sys/depend/secp256k1/include/secp256k1_schnorrsig.h | 8487 | `d76fff4bac7c0214df645179031dfe75d56df83c17bcdf646d0aa189251f20d7` | 0 |
| secp256k1-sys/depend/secp256k1/src/assumptions.h | 4677 | `cbad7817c315f29783e2fa21f6477888b20a262672f674bc94c5858d3309806e` | 0 |
| secp256k1-sys/depend/secp256k1/src/checkmem.h | 4640 | `338d267031b23e83133614ed1ad23e68480ba9f837c497155c326d08322d3c16` | 0 |
| secp256k1-sys/depend/secp256k1/src/ecdsa.h | 1344 | `011f5744a12548a5c333e6ea3a3d0e43b7f90a698955f7452e948b552abb19c1` | 0 |
| secp256k1-sys/depend/secp256k1/src/ecdsa_impl.h | 11302 | `c6f44808c93278a1bd42aea9c6cc66bafc2df90ad4b09bf25ace1efa0965b112` | 0 |
| secp256k1-sys/depend/secp256k1/src/eckey.h | 1323 | `b1f23329bb6abe30e52f335975ba7617564ad10dccd580a894ffd0bef965e461` | 0 |
| secp256k1-sys/depend/secp256k1/src/eckey_impl.h | 3843 | `5f73e180882c209f28352612dd996136abdb102e93d9e3f8e2478888db20e46e` | 0 |
| secp256k1-sys/depend/secp256k1/src/ecmult.h | 2819 | `1aedbc9abb1bce054768b366f886c40e0ac0cf535b4deb0859cf858c692419bf` | 0 |
| secp256k1-sys/depend/secp256k1/src/ecmult_compute_table.h | 1153 | `7f8b7cb544b64c46f2d9744c5fdecf5115a0ee898f3be86c1ab666567e6661a9` | 0 |
| secp256k1-sys/depend/secp256k1/src/ecmult_compute_table_impl.h | 2143 | `a3427b408943cfc6c1a4edefb9e9ee565f8cffe3728fe9e2396e7ff4163b2eca` | 0 |
| secp256k1-sys/depend/secp256k1/src/ecmult_const.h | 1454 | `6b4c471e779bc5c6eeb6014250bfb582e4713437208c1d8d8024cef6dce148e0` | 0 |
| secp256k1-sys/depend/secp256k1/src/ecmult_const_impl.h | 20379 | `8838775cdd25cf65e253dc226e9ef0573a8c8cf58efb0c1e8a8fda4fbb9f9434` | 0 |
| secp256k1-sys/depend/secp256k1/src/ecmult_gen.h | 5528 | `02b5f57bbcd49da5dd3cb385e326ceef3eebdca190dfe6ec5d439417691501dc` | 0 |
| secp256k1-sys/depend/secp256k1/src/ecmult_gen_compute_table.h | 702 | `7dbc14514dbc0228998a73078865ce5bb1913c56f9ae1ec28be25511d41f018d` | 0 |
| secp256k1-sys/depend/secp256k1/src/ecmult_gen_compute_table_impl.h | 5015 | `08fe63e5adbb6e67a55fb66fc2d14554c8643db49c60e9d279eea57708551c90` | 0 |
| secp256k1-sys/depend/secp256k1/src/ecmult_gen_impl.h | 17227 | `77fc665701acc1aaae6b61a73c4a05431be6a673f93c31d77bd77e9c9bcb8918` | 0 |
| secp256k1-sys/depend/secp256k1/src/ecmult_impl.h | 36899 | `aabc88f8acaaf07b5e931e58535a5e15af86f30cc128c18b6c49714f548010f8` | 0 |
| secp256k1-sys/depend/secp256k1/src/field.h | 16635 | `1a4ad5e0a6047cea3d54d573093756e4484d24e5d62e70a6a4bf941c529125ac` | 0 |
| secp256k1-sys/depend/secp256k1/src/field_10x26.h | 2358 | `47f9d068809137d2ffb9119bf1cfea3280e0aeb11978feea0ac7802be37a0107` | 0 |
| secp256k1-sys/depend/secp256k1/src/field_10x26_impl.h | 53112 | `02550b9ca48ded198f3aa8db9d8c6eee0bb6be585d82caa93f1413e382582c21` | 0 |
| secp256k1-sys/depend/secp256k1/src/field_5x52.h | 2400 | `9b6ab1a6c79b776d4b082ee127ce471f355e255bf5108effb599a96b9029ff70` | 0 |
| secp256k1-sys/depend/secp256k1/src/field_5x52_impl.h | 20326 | `2e3d35fcffced09bb6ac898760af75fcf26c6cb4260e1a89c2340fc516788fc5` | 0 |
| secp256k1-sys/depend/secp256k1/src/field_5x52_int128_impl.h | 12391 | `59ed9576d6deb63c100b26019a33d24c230a7d136b956f67133e6877208530eb` | 0 |
| secp256k1-sys/depend/secp256k1/src/field_impl.h | 16223 | `0afd349a2cbe8f9846c4c9651f09c982fb16334eea6ff8cca1971a87cf810ae1` | 0 |
| secp256k1-sys/depend/secp256k1/src/group.h | 13118 | `ba3b2da5ab27366dd92b636e7d8dca9249c2db923c4239d7189dd958c6734761` | 0 |
| secp256k1-sys/depend/secp256k1/src/group_impl.h | 38781 | `8aefc6d6eeab3d16aa83ab3355596b2dcf04c921ede1f4e2b09f825dd2cb6d32` | 0 |
| secp256k1-sys/depend/secp256k1/src/hash.h | 2196 | `2a78cc73f4ecf25179f859c7778e0c9eb2d7a4ac03e2c13d8fd3480fa0bebd00` | 0 |
| secp256k1-sys/depend/secp256k1/src/hash_impl.h | 14582 | `d152eb1b1578edab2ecf3ada77aa185ea52020c1bdcbc9eb4c393fdd8295a77e` | 0 |
| secp256k1-sys/depend/secp256k1/src/hsort.h | 1705 | `bd108b51741b926781cb0a3ff2a054b61db2296f09857dfb2150fd661ace6cf1` | 0 |
| secp256k1-sys/depend/secp256k1/src/hsort_impl.h | 5038 | `6a794299c0fa53600b8bce5c4c463586cdbd204fe2eaad469e3eb9c12a9c4d67` | 0 |
| secp256k1-sys/depend/secp256k1/src/int128.h | 4012 | `8435767d08876d419b3b743dd5ae31b07e0b74218df1be45462ea487015d84d2` | 0 |
| secp256k1-sys/depend/secp256k1/src/int128_impl.h | 376 | `5683c02dfc495639da259d80624711c1c449bbaee6186729e399e713a28b4719` | 0 |
| secp256k1-sys/depend/secp256k1/src/int128_native.h | 601 | `c28a470a02e1fd799f2cf8228ffe1731b3e0d2be191978355697a235e26a6805` | 0 |
| secp256k1-sys/depend/secp256k1/src/int128_native_impl.h | 3271 | `3c1cbd5272d9b62783acd262d5807aee79d6d386f4aba888eaf906512c82d4e4` | 0 |
| secp256k1-sys/depend/secp256k1/src/int128_struct.h | 259 | `b8eed83cae0de920af460eefdb26d796862a8dd36759869db76a72db262c2984` | 0 |
| secp256k1-sys/depend/secp256k1/src/int128_struct_impl.h | 8434 | `1c09fafe1861c7ce5e524a92e561afd6f1525dec86b154d7abb39d09d033431c` | 0 |
| secp256k1-sys/depend/secp256k1/src/modinv32.h | 1995 | `cc7da45d20d976a9753a7926a04fb694a151b35329d8d1ebbd008febddf9ad8c` | 0 |
| secp256k1-sys/depend/secp256k1/src/modinv32_impl.h | 34692 | `248a5c185fdd1b34c22e8d0f12d1c3d80211aa37bb83178fde22abef062c988d` | 0 |
| secp256k1-sys/depend/secp256k1/src/modinv64.h | 2099 | `db15aae18793d2bd401f9e9de5d8b22c513787f85aec694e8b367b9e0cb69efc` | 0 |
| secp256k1-sys/depend/secp256k1/src/modinv64_impl.h | 40233 | `8cbe489cf14cbbd8fe916ad91d02ac99d37bb442f9f29b9efeff737821909707` | 0 |
| secp256k1-sys/depend/secp256k1/src/modules/ecdh/main_impl.h | 2822 | `53241d7caec889c4f41c4ee71cda197214ff31caf20459425a6af86d48c07b40` | 0 |
| secp256k1-sys/depend/secp256k1/src/modules/ellswift/main_impl.h | 28694 | `bed144aea3f7559f294e57d9e3062386d1c12de7ebf48a5d0ccebde9aece2736` | 0 |
| secp256k1-sys/depend/secp256k1/src/modules/extrakeys/main_impl.h | 11241 | `27b18e35f1200c70329123c9dc6bc2ae54de2ea15f7f7671a80fb1cdb2a02b30` | 0 |
| secp256k1-sys/depend/secp256k1/src/modules/musig/keyagg.h | 1408 | `079c5b03c77422b29a33294aea99b9c26c22fb53e89a1d7152afe0d05a68eed3` | 0 |
| secp256k1-sys/depend/secp256k1/src/modules/musig/keyagg_impl.h | 12327 | `05b8ee77127f75455ab1e169579a9e86f43fcaafc0cb7182b60b44449695be5e` | 0 |
| secp256k1-sys/depend/secp256k1/src/modules/musig/main_impl.h | 426 | `9ec7e6082aa496353466769bb9f7705c32caf8d060b0c92815cb37f6c4265654` | 0 |
| secp256k1-sys/depend/secp256k1/src/modules/musig/session.h | 941 | `c12f5ec3df77df5ad3f4fcdfe99c8545c574825680c333c12e086238696ce0e2` | 0 |
| secp256k1-sys/depend/secp256k1/src/modules/musig/session_impl.h | 34842 | `168e7cc3ac954ef9927711879f1cc44c788521057402695c723c14509047bb46` | 0 |
| secp256k1-sys/depend/secp256k1/src/modules/recovery/main_impl.h | 6985 | `197bdb189d471cfb9123cab1b1beb5118e89985e4688d00781fd554aa6fa3c09` | 0 |
| secp256k1-sys/depend/secp256k1/src/modules/schnorrsig/main_impl.h | 11292 | `b55b1d634b9bcac79c10278b2d1407cc0bcad13c813bc65ff0deccd6f117adb1` | 0 |
| secp256k1-sys/depend/secp256k1/src/precompute_ecmult.c | 4134 | `eab942df74b984eb0cb55b924344391a399bb07472886501b19776e955478950` | 0 |
| secp256k1-sys/depend/secp256k1/src/precompute_ecmult_gen.c | 3939 | `77e375055b057465e20bb0bc703f46203c16cb41b98ce76856b53b88a6116fc1` | 0 |
| secp256k1-sys/depend/secp256k1/src/precomputed_ecmult.c | 2409228 | `44c8513c966cd6f49ecc57a5a623dbb2e9f17d70fa09039fce0738d2de515c79` | 0 |
| secp256k1-sys/depend/secp256k1/src/precomputed_ecmult.h | 1665 | `cee6422b15bd9fe22fd5306613cf2cabd690490bebe3afd794bc8961e92191e5` | 0 |
| secp256k1-sys/depend/secp256k1/src/precomputed_ecmult_gen.c | 259735 | `feefab4d4c735d9fd3e76271eeeda476e9859022e5c845bd8a3f83947cf38385` | 0 |
| secp256k1-sys/depend/secp256k1/src/precomputed_ecmult_gen.h | 1013 | `c045bde13bd99de253b19351959d1c0411f0398a53c15e5c2e20a5a0f05f1e9f` | 0 |
| secp256k1-sys/depend/secp256k1/src/scalar.h | 6075 | `d3561ecba79556e0d7d2a3f0cf93398bd1f2353441cb0abdd9f8fc49ad67c04b` | 0 |
| secp256k1-sys/depend/secp256k1/src/scalar_4x64.h | 811 | `1f7e75c03494ed55e6466b84507e3f240ad5616bc85a8e1f9f46daaa3150fd35` | 0 |
| secp256k1-sys/depend/secp256k1/src/scalar_4x64_impl.h | 35169 | `183eaa00def71b4b240eda3354968de160b8908b4a891399d75622e593969924` | 0 |
| secp256k1-sys/depend/secp256k1/src/scalar_8x32.h | 735 | `9f77522d7fd95caf61693492fc2883800722f2978f64fcf04420a3daec0d13e2` | 0 |
| secp256k1-sys/depend/secp256k1/src/scalar_8x32_impl.h | 30216 | `4ef4a71103799cf6192dbcd6e49da527ec022abb5380147cda44761e66d906f7` | 0 |
| secp256k1-sys/depend/secp256k1/src/scalar_impl.h | 12744 | `c4c79e9d73303c958128906625a1c96fe35e06fcd7a2c0dea282c827088bc4c3` | 0 |
| secp256k1-sys/depend/secp256k1/src/scalar_low.h | 1145 | `4138194717181b6227fc03529f1e5fe54789515f0d3ee83b5c258b28fdb2fd92` | 0 |
| secp256k1-sys/depend/secp256k1/src/scalar_low_impl.h | 6411 | `570e203ca151e15563312a753715780b01d23a5a1f171c5511f71af38b818ab8` | 0 |
| secp256k1-sys/depend/secp256k1/src/scratch.h | 2182 | `aa9c7b6d2e1e68d17dd2e70d282bd0227302bae7aa7396062da205429009c967` | 0 |
| secp256k1-sys/depend/secp256k1/src/scratch_impl.h | 2867 | `02c34bdf19ebcaf23d24b0b6d4b9aae31809d3edec285386bddbef3cf7b2ea7d` | 0 |
| secp256k1-sys/depend/secp256k1/src/secp256k1.c | 30671 | `39e452b52a252c9389ae99ecd26489f34122018ad053b566ebf213ad874af476` | 0 |
| secp256k1-sys/depend/secp256k1/src/selftest.h | 1351 | `cca836fd26cb12b60a66ad808c9e89bd42a45c3220626def81437f7fbae6f97f` | 0 |
| secp256k1-sys/depend/secp256k1/src/util.h | 14727 | `224fda59fc8ed42d1b259dfef2ecdf130a3e4c126cced79d0d1362521518153d` | 0 |
| secp256k1-sys/depend/secp256k1/src/util_local_visibility.h | 402 | `d47d4a58f40157ab2a298151f366c5ebec8f7a1e7aaba88e36b530b1c01584ca` | 0 |
| secp256k1-sys/depend/secp256k1/tools/symbol-check.py | 2426 | `fc152ef1c87a7c0c1d6487fe3f451068f42efe3c1a7205571404226c2a364f2b` | 0 |
| secp256k1-sys/depend/secp256k1/tools/wycheproof_utils.py | 427 | `9f2c2368953eeb3c9b7c3b31a807cde76b3106df93fbb975993638d5eb1a1e8a` | 0 |
| secp256k1-sys/src/lib.rs | 70718 | `415aae64b2c5f2f51644db0273decde6dedf092e159d583810f1bd439f759d73` | 0 |
| secp256k1-sys/src/macros.rs | 3221 | `5cc2d18ba578ab1bd5f24cda2e5d04bec238e0ac5d615845b5f49f13aed86719` | 0 |
| secp256k1-sys/src/recovery.rs | 7321 | `0b3128bbdb9d7b6896d23fa70a495644627b22fbcbcea2013bfc12d5cab49882` | 0 |
| secp256k1-sys/src/types.rs | 3312 | `5d51de698119d62dae9f7402b415080a4bb3efcf3105cf1d11881fa48474e2d7` | 0 |
| secp256k1-sys/wasm/wasm-sysroot/stdio.h | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | 0 |
| secp256k1-sys/wasm/wasm-sysroot/stdlib.h | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | 0 |
| secp256k1-sys/wasm/wasm-sysroot/string.h | 236 | `fbfdac6ad0b66450c634081c5270b724179fd2b5dd615275489b3c22d275268f` | 0 |
| secp256k1-sys/wasm/wasm.c | 710 | `804c35ac2746282ad01c6bf1bf331ff4bb17843f14750308580575215caaeb6e` | 0 |
| src/constants.rs | 2446 | `b731982fed3921dd7b391c5185cfb80a9bac3519147fe760fe9af10d012e3b56` | 0 |
| src/context/internal_nostd.rs | 6529 | `6a41454cde81eb9f37b40f7f35977575766c89d3a275ad616f689178424045d7` | 0 |
| src/context/internal_std.rs | 3291 | `ace7fc791d4ecab0d3e171ae20f3e377f23b6eb0a5ea8cf700bd99382db15a57` | 0 |
| src/context/mod.rs | 16342 | `8c2ad10e9f9a1a23a9ea56ebabaa4e7c5a12c41bf739addff45a1b394ae3b1b2` | 0 |
| src/context/spinlock.rs | 7872 | `0f63af558b09bcc4a563853efa343628c3de044e86a6aa1fe9f412904f1f0d39` | 0 |
| src/ecdh.rs | 8625 | `b7a382d0fbefc1944aecab86e5fa62e1fcb07d16ab97b89a1c5352357428009c` | 0 |
| src/ecdsa/mod.rs | 19911 | `c2501fabd9e06440ba379326e1179f0a1501d86b6c8025278e081bfc7e703599` | 0 |
| src/ecdsa/recovery.rs | 16666 | `acec0d5ab6859c999ddcf8b441a6e5014022e9e91b310443f4be9d7f0654fe01` | 0 |
| src/ecdsa/serialized_signature.rs | 9043 | `f7083c232563eed68b246c14d7b4329152b41a1ab5cad21053cf7d80a19cfd5e` | 0 |
| src/ellswift.rs | 46614 | `0f8263f7a08819e9cee525235766c818379d5005ff04a7e7b9be3e48b88b7518` | 2 |
| src/key/mod.rs | 75844 | `811fd2982f101aa42c8157f37db01cb4b4e13850686cdb596319e20b761c8e15` | 2 |
| src/key/secret.rs | 11958 | `df49878912b209974289c9d479c12ab2b19c1a6d0638539ad5dd62d1401936ed` | 0 |
| src/lib.rs | 42297 | `41069109679af98f2c060205d76170ecba86ad5f26ad30c4894d1b751b09d6a9` | 3 |
| src/macros.rs | 4164 | `31ece8ad2fa96786df7cc5498e455f454dee353c6a0383c2a282f87a034d0b7b` | 0 |
| src/musig.rs | 69169 | `a22fd3466a745b4fad5e685c04a0cda15648102fc580db8b29eb1be41414cf60` | 0 |
| src/scalar.rs | 5109 | `59603163ac5b2947abbbe913d83a8950713a87afaad29aa929c821e5fc0d21ec` | 0 |
| src/schnorr.rs | 31606 | `259030c32d226d4f1ef6ccbe7426f0f86874ec494aed531855f743140af02a25` | 28 |
| src/secret.rs | 7120 | `b9f4f2ee7314d6ba80e8ecc1d50b3a9050671acc2e2649109e7831db5977f8ab` | 3 |
| src/serde_util.rs | 3017 | `a3c07e7486b54c50e5fbd1c47391cd84f3debfbad051036ee5e42de920620d9e` | 0 |
