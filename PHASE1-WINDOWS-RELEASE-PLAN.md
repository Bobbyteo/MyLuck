# Phase 1 Windows Release — Scope Lock and Acceptance Plan

## Release order

1. Phase 1 Windows desktop release is the immediate delivery target.
2. Phase 1 iOS release remains in the Phase 1 roadmap but is deferred until the Windows product is functionally complete and accepted.
3. Phase 2 and Phase 3 are separate future roadmaps. No Phase 2 or Phase 3 functionality is part of this release.

## Included product capabilities

- BaZi (八字) personal birth-chart calculations and clearly explained traditional interpretation.
- Tong Shu (通胜 / 黄历) date and hour assessment, using a documented, rights-cleared ruleset.
- Personalised daily and hourly guidance combining BaZi and Tong Shu only.
- Five assessment categories: career/work; wealth/financial opportunities; relationships/social interactions; health/energy (non-medical); travel/important activities.
- Individual BaZi and Tong Shu results, combined overall assessment, explanations, and a separate calculation-confidence indicator.
- Birth-profile management, local forecast history, and local backup/restore.
- Windows desktop installer, first-run experience, offline/local operation, and uninstaller.

## Explicit exclusions

Do not expose or include Tarot, Numerology, Western astrology, Zi Wei Dou Shu, I Ching, Feng Shui, or other Phase 2/3 methodologies in the Phase 1 user-facing application or consolidated forecast. Existing prototype modules may be retained in the repository for later roadmap work, but must not be invoked by the Phase 1 product.

## Methodology and data release gates

### BaZi

- Freeze and document the Phase 1 school/convention profile.
- Validate year pillar at Li Chun, month pillar at Jie boundaries, day-pillar reference, Zi-hour day-boundary convention, and traditional double-hour boundaries.
- Fixed, non-configurable Zi-hour convention: 子时 is 23:00–01:00 and always starts at 23:00 on the previous civil date; no midnight-boundary option may be exposed or accepted by the Phase 1 engine, API, or UI.
- At 23:00, derive the Hour Pillar stem from the newly effective BaZi Day Pillar; verify that 23:00–00:59 remains one continuous Zi hour across midnight.
- Validate timezone, historical DST, birthplace/location handling, and any solar-time correction used. Retain civil birth time and disclose the selected convention.
- Independently compare a representative fixture set covering boundary dates, leap years, timezones, and Zi-hour cases. The current low-order solar-term provider is provisional; its default 20-minute Jie-boundary manual-verification guard must remain active until broader multi-year independent validation justifies a change.
- Do not present provisional strength/useful-element judgements as authoritative. Any interpretation not supported by the selected and validated ruleset must remain explicitly limited.

### Tong Shu

- Select and document one reproducible Phase 1 ruleset.
- Verify rights/permission and attribution for every bundled calendar/activity dataset.
- Validate lunar-calendar facts, Day Officer mapping, activity 宜忌 and auspicious-hour rules against independent references.
- Record edition, source, coverage, timezone/calendar convention, licence, retrieval date, and known limitations.
- Do not infer auspiciousness from a zodiac clash or branch opposition alone.

### Forecast aggregation

- Generate category signals only from verified BaZi/Tong Shu rules.
- Explain every material signal and its source/method.
- Keep favourability separate from calculation confidence; neither is a probability of success.
- Do not silently convert missing evidence into a neutral or zero score.
- Use a documented aggregation method and regression fixtures before enabling overall scores.

## Windows product acceptance

- Install on a clean supported Windows environment using the produced installer.
- Launch successfully after installation and on subsequent launches.
- Complete profile creation/editing and persist data locally across restarts.
- Generate daily and hourly BaZi + Tong Shu assessments for dates within validated coverage.
- Display all five categories, individual system outputs, combined assessment, explanations, and confidence/limitations.
- Handle missing/incomplete profile inputs and dates outside validated coverage safely.
- Backup and restore profile/history successfully.
- Verify uninstall behaviour and confirm user data handling is clearly disclosed.
- Run automated tests, packaged executable smoke tests, installer install/launch/uninstall tests, and manual UI acceptance checks.

## iOS follow-on acceptance

After Windows Phase 1 functional acceptance, package the same Phase 1 calculation/data contract for iOS. Keep device-local storage independent initially; no cloud synchronisation is required. iOS signing, installation, and device testing are separate release gates.

## Current baseline assessment (checkpoint 42)

The checkpoint is a development prototype, not a Phase 1 release. Its 212 automated tests pass, but the current daily diagnostic deliberately returns no luck scores; Tong Shu activity suitability and auspicious-hour data are absent; BaZi astronomical and interpretive validation gates remain open. The Windows packaging pipeline has since passed an install/launch-smoke-test/uninstall run, but this validates packaging mechanics only, not the completeness or correctness of Phase 1 forecasts.

## Release status

**NOT RELEASE READY.** Release status changes only when the functional and methodology gates above have objective test evidence.


### Forecast aggregation input integrity — added 23 December 2026

The evidence aggregator now rejects malformed signal objects, blank source/category/correlation/explanation identifiers, booleans masquerading as numeric evidence, non-finite values (NaN or infinity), and values outside the documented bounds. This prevents invalid or incomplete rule data from silently entering a category score. Correlated restatements remain grouped so repeated descriptions of one underlying fact cannot multiply its influence.

Regression tests cover valid signals, null output when evidence is absent, numeric bounds, finite-number enforcement, required metadata, correlation grouping and zero-weight evidence. These are software-integrity tests only; they do not validate the traditional rules or justify enabling production scores. The Tong Shu licensing, methodology and independent-review gates remain unchanged.


### Scoring policy safety refinement — 23 December 2026

The first scoring scaffold exposed a provisional 0–100 mapping and equal-weight overall average. These are useful only as test mechanics; they are not yet justified by an approved BaZi/Tong Shu school or validated interpretive policy. The implementation has therefore been tightened:

- Score emission defaults to **disabled** unless an explicit policy-approval flag is supplied.
- In normal/default operation, the engine may return a favourability indicator but keeps the numeric score null.
- Opposing signals inside the same correlation group are preserved as a conflict and excluded from silently determining the group result.
- The combined overall score also defaults to disabled and validates every supplied category score before combining.
- Regression tests cover this fail-closed behaviour.

This does not approve any weights, score scale, category mapping or interpretation. Production score release still requires documented school-specific rules, independent fixtures and an approved aggregation policy. The explicit flag exists for controlled tests; the application must not enable it in production until the release gate is formally met.


### Local backup/restore integrity — 23 December 2026

The local SQLite storage layer has been hardened for the Phase 1 device-local data model:

- Backup export now includes the full journal (up to the explicit 100,000-entry safety limit), not only the most recent 1,000 entries.
- Restore validates the profile, journal list, entry types, object payloads, JSON-compatible finite values, timestamps and entry-count bound before writing.
- Restore is transactional and replaces the existing profile/history rather than appending duplicate entries; importing the same backup twice does not duplicate the journal.
- Original timezone-aware journal timestamps are preserved.
- The loopback API permits a bounded 16 MiB restore request while ordinary API requests retain the smaller 64 KiB limit.
- Regression tests cover repeated restore, replacement semantics, more than 1,000 exported entries, malformed input rollback, and timestamp validation.

This improves local data integrity but does not yet constitute manual user acceptance of the backup/restore screens or a verified end-to-end Windows user workflow.


### Browser-local backup import hardening — 23 December 2026

The current PWA and embedded Windows UI store the birth profile and reflection journal in browser `localStorage`. The UI's JSON import path has been updated to:

- enforce a 16 MiB file limit and a 10,000-entry journal limit;
- validate the backup version, profile fields, birth date/time, journal IDs, dates, note lengths, categories and timezone-aware timestamps before writing;
- reject duplicate journal IDs and unsupported profile fields;
- prepare both replacement values before changing storage; and
- attempt to roll back the previous profile and journal if either localStorage write fails.

The separate SQLite `LocalStore` module is currently exposed by local API endpoints but is not the profile/journal persistence path used by the current browser UI. Its backup/restore safeguards are covered by API/storage tests, but the product still needs a deliberate decision on whether to retain that secondary store or consolidate it. No claim is made that manual user acceptance of backup/restore has been completed.


The browser backup export path now applies the same schema validation as import before creating a file. If locally stored profile or journal data is malformed, export reports a clear error instead of generating a backup that the app itself cannot restore.


### Tong Shu primary-source research update — 23 December 2026

The leading daily-methodology candidate is now 《钦定协纪辨方书》 (Siku Quanshu edition). Its volume 10 contains the 宜忌 framework and precedence rules; volume 11 defines historical activity vocabularies; volumes 20–31 contain the twelve monthly tables and 60-day classifications. This is a more traceable route than adopting opaque embedded tables from a software library.

It is not yet production data. The daily activity tables and precedence rules must be independently transcribed from a rights-cleared original-edition scan, proofread, and tested against named reference examples. The modern five product categories must be explicitly mapped from historical activities and not attributed to the source itself. A complete twelve-double-hour activity ruleset has not yet been identified; hourly auspiciousness remains a separate open gate. See TONGSHU-RULESET-IMPORT-CONTRACT.md for the source and rights assessment.


The backup restore storage-write operation has also been separated into a small testable helper. Frontend tests now exercise successful profile/journal replacement, clearing a profile when the backup has none, and rollback to the prior profile and journal when a simulated storage write/quota failure occurs. Rollback remains best-effort because browser localStorage does not provide a multi-key transaction; this is not equivalent to database-level atomicity.


### Windows development build #40 — 23 December 2026

- GitHub Actions run: https://github.com/Bobbyteo/MyLuck/actions/runs/51376253339
- Result: all workflow stages passed, including frontend JavaScript syntax checks, browser backup validator tests, Python tests, executable freeze/smoke test, installer build, install/launch/uninstall and artifact upload.
- Python suite: **264 passed, 161 subtests passed**.
- Browser backup validator: Node.js unit tests passed.
- Artifact: `my-luck-forecast-windows-dev`, artifact ID `17679269141`, 37,894,749 bytes.
- SHA-256: `4ce017921d5b3b4532a33ed4cf18c0b7deda9f3e92f4c3de1861c74ad5b4df91`.
- Artifact expires 6 January 2027.

This remains a **development artifact**, not a Phase 1 release. The automated installer tests do not replace manual acceptance of birth-profile entry, forecast screens, local persistence and restore behaviour on a user's clean Windows machine. The product still lacks production-approved daily/hourly Tong Shu rules and validated personalised forecast signals.


### Tong Shu source route strengthened — 23 December 2026

A specific public-domain scan has been identified: the 1741 Wuyingdian edition of 《钦定协纪辨方书》, Wikimedia Commons file NLC892-GBZX0301011955-284829 (volume 6, containing volumes 8–9). The source's volume 9 includes explicit time-god tables for day-stem and day-branch rules, four great auspicious times, and 贵登天门时; volume 10 contains activity 宜忌 and precedence rules. This narrows the hourly blocker from “no identified method” to “complete source-table transcription, formula review and fixture validation still required.” See TONGSHU-RULESET-IMPORT-CONTRACT.md for the scan metadata and exact source file.

The same 1741 scan collection's corresponding volumes for volumes 10, 11 and 20–31 still need to be identified and checked. No Tong Shu signals are enabled until all required tables and exceptions are transcribed and independently reviewed.


### Windows development build #44 — 23 December 2026

- GitHub Actions run: https://github.com/Bobbyteo/MyLuck/actions/runs/51376968670
- Result: all workflow stages passed, including frontend syntax, browser backup validator/restore tests, Python suite, executable smoke test, installer build, installation, launch and uninstall.
- Python suite: **264 passed, 161 subtests passed**.
- Browser backup tests: validation, export rejection for invalid local data, successful restore, profile clearing, and rollback after simulated storage-write failure all passed.
- Artifact: `my-luck-forecast-windows-dev`, artifact ID `17682070455`, 37,894,091 bytes.
- SHA-256: `e602bc9ef43e9cc2c3c00a5d0c4c061047df1e14b7d43dbcbd8a6f0e7e2f7837`.
- Artifact expires 6 January 2027.

This remains a development artifact. Automated backup tests do not replace manual user acceptance or resolve the outstanding daily/hourly forecast-methodology gates.


### Current profile/journal persistence boundary — 24 December 2026

A code-path review confirmed that the active browser/Windows UI reads and writes the birth profile and reflection journal directly through the browser `localStorage` keys `myLuckForecast.profile.v1` and `myLuckForecast.journal.v1`. The SQLite `LocalStore` implementation and its loopback API routes exist, but the current UI does not call those profile, journal, backup or restore routes. The SQLite store is therefore not the active source of truth for user-visible profile/journal data.

**Phase 1 decision:** retain browser-local storage as the active UI persistence path for the current shared PWA/Windows UI, with explicit JSON export/import. Do not represent the separate SQLite prototype as an active backup or migration path. Keep its API coverage clearly identified as backend tests only. Before public release, either remove the unused SQLite profile/journal routes and module, or undertake a separately tested migration that makes SQLite the Windows UI's sole source of truth; do not operate both as competing stores.

This decision preserves the existing shared UI path and avoids an untested migration that could strand locally saved birth profiles. It does not provide encryption or automatic synchronisation. Browser data clearing can erase the local profile/journal, so users must keep their own exported backup.


### Windows development build #46 — 24 December 2026

- GitHub Actions run: https://github.com/Bobbyteo/MyLuck/actions/runs/51377849802
- Result: all workflow stages passed, including frontend syntax checks, browser backup/journal tests, Python test suite, executable build, frozen executable smoke test, Inno Setup installer, installation, launch and uninstallation.
- Python suite: **264 passed, 161 subtests passed**.
- Browser test output: **“Browser backup validation and restore tests passed.”**
- Artifact: `my-luck-forecast-windows-dev`, artifact ID `17681282480`, 37,893,926 bytes.
- SHA-256: `a353c6fa26319c6f3fd145e10dfeba13360cfb46ae5120a5067cab5037e80426`.
- Artifact expires 6 January 2027.

This remains a development artifact. The successful automated install/launch/uninstall workflow is not a substitute for end-user acceptance testing and does not close the outstanding BaZi validation, Tong Shu data/methodology, forecast implementation or product release gates.


### Additional BaZi solar-month validation — HKO 2024 — 24 December 2026

A third independent year has been added to the solar-term boundary validation. The HKO 2024 Almanac publishes exact HKT timestamps for all twelve month-changing Jie terms. The new test compares all twelve instants within a 10-minute tolerance and checks the resolver's month-branch assignment 15 minutes before and after each published boundary. Local execution passed both test cases (all twelve instant comparisons and all twelve transition pairs).

The measured maximum residual in this 2024 sample is approximately 8 minutes 02 seconds. The existing 20-minute manual-review guard remains unchanged. This sample does not prove accuracy outside the sampled years or justify production approval of the current estimated ephemeris provider. Source and fixture details are recorded in `BAZI-VALIDATION-BASELINE.md`.


### Windows development build #48 — HKO 2024 Jie tests — 24 December 2026

- GitHub Actions run: https://github.com/Bobbyteo/MyLuck/actions/runs/51380407306
- Result: all workflow stages passed, including automated tests, Python compilation, executable build, frozen executable smoke test, installer build, installation, launch and uninstallation.
- Automated tests: **266 passed, 185 subtests passed**.
- The run includes the HKO 2024 all-12-Jie timestamp comparison and the twelve before/after month-branch transition checks.
- Browser backup validation and restore tests passed.
- Artifact: `my-luck-forecast-windows-dev`, artifact ID `17683191491`, 37,894,114 bytes.
- SHA-256: `e71f08dcca01d43e7963cd5904713edbdf0efe3735d7470827f4cdf1c6e19aa7`.
- Artifact expires 6 January 2027.

This remains a development artifact. Successful CI packaging does not close the outstanding forecast-methodology, Tong Shu transcription/independent review, BaZi historical coverage, or end-user acceptance gates.


### HKO 2022 Day Pillar fixture extension

Added 15 consecutive official HKO daily Ganzhi observations for 17–31 December 2022. The fixture is generated into the Windows CI test suite by `patches/apply_ci_fixes.py`; the next workflow run will determine whether the engine matches all 15 labels. This is an independent reference comparison, not a claim of full-year or production accuracy.


### Windows CI Build #49 — 24 December 2026

Commit `17be96eb5f0e5781c720a1c0484ae6803ef7946a` passed the complete Windows workflow:
- Frontend JavaScript syntax check.
- Automated suite: **267 tests passed; 200 additional subtests passed**.
- Python compilation.
- Standalone executable build and frozen executable smoke test.
- Inno Setup installer build.
- Install, launch smoke test and uninstall.
- Artifact upload.

Development artifact:
- Name: `my-luck-forecast-windows-dev`
- Artifact ID: `17683962855`
- Size: 37,891,569 bytes.
- SHA-256: `4ff17ca8ebadff18ced70892f994aeef3d30a0240dad30b2eedf225e3405efdd`
- Run: https://github.com/Bobbyteo/MyLuck/actions/runs/51384390015
- Expires: 6 January 2027.

This is a development build and packaging verification only. It does not mean Phase 1 is release-ready: the BaZi methodology still needs broader independent validation, and the Tong Shu ruleset still lacks an approved, rights-cleared activity/hour data set and validated forecast rules.


### Full 24-hour BaZi pillar consistency regression — 24 December 2026

Added a generated test in `tests/test_forecast_pillars.py` (via `patches/apply_ci_fixes.py`) that checks every hourly slot from 00:00 through 23:00. For each slot, it independently obtains the effective BaZi Day Pillar from the fixed 23:00 convention and verifies that the forecast's reported Day Pillar and Hour Pillar match the expected derivation. This complements the dedicated 00:00 and 23:00 edge tests. The next CI run must pass before this new regression is counted as verified.


### Windows CI Build #50 — 24 December 2026

Commit `23f9bf4b2412bfba03142838cf1a2f7d405243a2` passed the complete Windows workflow.

- Automated tests: **268 passed; 224 subtests passed**.
- Frontend JavaScript syntax and Python compilation passed.
- Standalone executable build and frozen executable smoke test passed.
- Inno Setup installer build passed.
- Install, launch smoke test and uninstall passed.
- Artifact upload passed.

Development artifact:
- Name: `my-luck-forecast-windows-dev`
- Artifact ID: `17684868405`
- Size: 37,894,618 bytes.
- SHA-256: `d38046e7aeddb421df29a893afaee9baaa4ccee13708b7bb262d9af0e604b556`
- Run: https://github.com/Bobbyteo/MyLuck/actions/runs/51385427579
- Expires: 6 January 2027.

The 24-hour hourly-pillar consistency regression is included in this passing run. This remains a development build and does not close BaZi methodology validation, Tong Shu data licensing/methodology, or end-user acceptance gates.


### HKO 2023 all-12-Jie validation extension

Added generated test file `tests/test_hko_2023_jie_times.py` via `patches/apply_ci_fixes.py`. It checks all twelve HKO-published 2023 Jie timestamps against the solar-term provider (20-minute threshold) and verifies each of the twelve month-branch transitions at 15 minutes before/after the published timestamp. Results are pending CI. Source and timestamp list are recorded in `BAZI-VALIDATION-BASELINE.md`.


### External Tong Shu reference-site audit and Build #51 — 24 December 2026

Reviewed the public methodology, validation and legal-policy pages of MyTongShu and TongShuToday. Both are recorded in `TONGSHU-RULESET-IMPORT-CONTRACT.md` as methodology comparison references only, not as approved import sources. Both sites restrict bulk copying/scraping and systematic extraction or imitation of their proprietary readings/methods. TongShuToday publishes a fixed ordered activity-verdict process and a source hierarchy led by the 1741 imperial almanac; MyTongShu publishes its broad Dong Gong/Day Officer approach and validation scope but does not publish its internal rules/source code. Written permission would be required before using proprietary compiled data or content.

Windows CI Build #51, commit `46c8d62c4fd27f9b569f01f9f9919e22faf04fa6`, completed successfully:
- **270 tests passed; 248 additional subtests passed**.
- All 12 HKO 2023 Jie timestamp comparisons and month-branch transition checks passed.
- Executable, frozen smoke test, installer, install/launch/uninstall and artifact upload passed.

Development artifact:
- Artifact ID: `17687242544`
- Name: `my-luck-forecast-windows-dev`
- Size: 37,891,464 bytes.
- SHA-256: `095ff4931d7e97f1b855c4da78a62bc72ac0dff69044a714df945d299c9b4887`
- Run: https://github.com/Bobbyteo/MyLuck/actions/runs/51390172398
- Expires: 6 January 2027.

This remains a development artifact. The new 2023 solar-term tests are validated; broader BaZi historical/timezone validation, licensed Tong Shu rule data, forecast aggregation, and end-user acceptance remain open.


### Tong Shu activity precedence policy — 24 December 2026

Added `TONGSHU-ACTIVITY-PRECEDENCE-POLICY.md`, based on the published text of 《钦定协纪辨方书》卷十《宜忌》 and 卷十一《用事》. The policy records that the source does not support a simplistic additive score or a blanket "any bad indicator cancels every good indicator" rule. It requires activity-specific evaluation, relative-strength/combination handling, 吉凶相抵 outcomes, 德犹忌 exceptions, 专忌 exceptions, and explicit cross-activity suppression or output substitution. Each clause is to be transcribed from the selected 1741 Wuyingdian scan and independently reviewed before it becomes executable. No Tong Shu forecast signals have been enabled.

Source discovery references:
- Volume 10 and its 《铺注条例》: https://zh.wikisource.org/zh-hans/欽定協紀辨方書_(四庫全書本)/卷10
- Volume 11 activity vocabulary and 宜/忌 selectors: https://zh.wikisource.org/zh-hans/欽定協紀辨方書_(四庫全書本)/卷11
- Transcription discovery copy of 《铺注条例》: https://www.shidianguji.com/book/SK1619/chapter/1l9llrodhvktk

Repository commits:
- `bb3ab5a` — add source-derived activity precedence policy.
- `c570545` — link policy from implementation plan.

These online transcriptions are research aids, not substitutes for original-scan verification.


### Tong Shu activity precedence evaluator added — 24 December 2026

Added `engine/tongshu_precedence.py` through the CI patch script, with 11 synthetic contract tests in `tests/test_tongshu_precedence.py`. The evaluator supports exact activity scoping, explicit equality selectors, compound ALL/ANY conditions, YI/JI outcomes, exact-rule suppression, substitutions as a separately preserved trace, and unresolved conflict reporting. Missing evidence returns UNCLASSIFIED. It does not calculate a score and includes no historical almanac data.

Important limitation: these are synthetic software-contract tests only. They do not validate any traditional rule or transcribed clause. The evaluator is not connected to forecast generation. The original 1741 scan transcription and independent review remain required before production data can be loaded.


### Original scan inventory refinement — 24 December 2026

The Wikimedia Commons record confirms fascicle 7 is the 1741 Wuyingdian scan from Tianjin Library, 95 PDF pages, file identifier `NLC892-GBZX0301011955-284830`, SHA-1 `ef8b27f1d96399e21909b259fe659d0b7c25887c`. The Commons collection index also confirms the surrounding fascicles in the same 24-fascicle edition. PDF page 23 remains only a candidate for the Volume 11 《用事》 opening; pages 23–25 are still **not visually verified**. The concordance and page-observation CSVs now preserve that candidate explicitly without upgrading it to a confirmed page.

The public-domain scan file page: https://commons.wikimedia.org/wiki/File:NLC892-GBZX0301011955-284830_欽定協紀辨方書_三十六卷_第7冊.pdf


### Tong Shu evaluator CI checkpoint — 24 December 2026

The first evaluator implementation in commit `e22193e` passed Windows CI Build #52:
- **281 tests passed; 248 subtests passed**.
- Full Windows executable, installer, installation/launch/uninstall checks passed.
- Development artifact ID `17687098724`, size 37,904,824 bytes, SHA-256 `870e13d9381b63cc8454bde95c36765682458dda9a4f947b9afafaf143ece3ca`.
- Run: https://github.com/Bobbyteo/MyLuck/actions/runs/51392686602

A subsequent hardening change introduced explicit cross-activity suppression targets. Build #53 exposed two older synthetic fixtures that had not been updated with the newly required `target_activity_id`; **2 tests failed and 281 passed (248 subtests passed)**. This was a test-fixture compatibility issue found by CI. The fixtures have been corrected in commit `4ef50d7`; Build #54 is queued to re-run the full suite and packaging. No Build #53 artifact is treated as valid.

The evaluator is a software contract only; no traditional Tong Shu rule data is included or forecast-enabled.


### Build #54 interim checkpoint — 24 December 2026

Windows CI Build #54 (commit `4ef50d787e114d841d013f9a3dc244270dc5b625`) has completed source extraction, compatibility patching, frontend syntax validation, build-tool setup, the full automated test step, optional dependency removal and Python compilation successfully. The standalone executable build is still running at the time of this note. Do not count the build as fully successful or publish an artifact until the executable smoke test, installer, install/launch/uninstall and artifact upload steps pass.

The run includes the corrected synthetic fixtures for explicitly scoped cross-activity suppression. Final test counts and artifact details remain pending.


### Build #54 final result — 24 December 2026

Build #54 completed successfully after the interim checkpoint above:
- **283 tests passed; 248 subtests passed**.
- The corrected cross-activity suppression tests passed.
- Executable build and frozen smoke test passed.
- Installer build passed.
- Install, launch smoke test and uninstall passed.
- Artifact upload passed.

Development artifact:
- Artifact ID: `17686749554`
- Name: `my-luck-forecast-windows-dev`
- Size: 37,902,973 bytes.
- SHA-256: `8475347caf1cc1030d7d0918ae9ed984ea3e066b8ad274b18ad182cf5933cec8`
- Run: https://github.com/Bobbyteo/MyLuck/actions/runs/51393225410
- Expires: 6 January 2027.

This verifies the development build and software-contract tests only. It does not validate historical Tong Shu rule data or make Phase 1 release-ready.


### Alternate Tong Shu scan witness and corrected page ledger — 24 December 2026

Located CADAL06067687, a 112-page Siku Quanshu scan witness covering 卷十一 and 卷十二, digitised by Zhejiang University and available as a public-domain scan via Wikimedia Commons. It is recorded in `data/tongshu/alternate_witnesses.csv` as a comparison witness only. It is not the selected 1741 Wuyingdian edition.

The Source Library record distinguishes the public-domain underlying work from its OCR/transcription, which it licenses CC BY-NC-SA 4.0 and says requires authorisation for AI training. The project will not import that OCR/transcription into product data. The scan images may be used to compare historical readings, with edition identity preserved.

Corrected `data/tongshu/source_scan_concordance.csv`: the earlier PDF page 23 / printed folio 22 candidate in the 1741 fascicle 7 is now explicitly marked Volume 10/11 unresolved, not a confirmed Volume 11 opening. This matches the observation ledger. No primary-source page boundary has been marked verified.

Repository commits:
- `0808366` — register CADAL Volume 11–12 as alternate witness.
- `12e721f` — correct 1741 page 23 candidate to unresolved Volume 10/11.
- `d26805b` — document edition and OCR licensing boundaries.


### Volume 11 opening cross-reference — 24 December 2026

A searchable chapter record for 欽定協紀辨方書卷十一 identifies the section heading `用事` and its introductory method statement: almanac annotation is organised by activities, while selecting auspicious dates is organised by the spirits/signals. The text then states that Volume 11 combines the activity lists recorded in the 大清會典 with the 通書 selection list and places 宜忌 under each activity. This is useful evidence for the chapter's intended structure, but the page is a digital transcription of a Siku Quanshu witness, not a visually verified leaf from the selected 1741 Wuyingdian scan.

Source: https://www.shidianguji.com/zh/book/SK1619/chapter/1l9llrr4rdde7
Source Library catalogue confirms the CADAL copy is 卷十一~卷十二, 112 scans, Zhejiang University digitisation, and labels its transcription CC BY-NC-SA 4.0 with AI training requiring authorisation: https://sourcelibrary.org/zh/book/vol-10-32

Corrected the scan observation ledger by removing a duplicate row that had prematurely labelled PDF page 23 as Volume 11. The primary 1741 scan now retains page 23 as unresolved; pages 20–22 remain recorded as Volume 10 continuations. No Volume 11 primary-scan leaf has yet been confirmed.


### External Tong Shu reference and volume-sequence audit — 24 December 2026

Added `TONGSHU-EXTERNAL-REFERENCE-AUDIT.md` and `data/tongshu/volume_structure_evidence.csv`.

MyTongShu's public pages were reviewed as a product/methodology reference only. The useful design distinction is that overall day verdict, Day Officer and activity-specific 宜/忌/Neutral are separate signals; general almanac facts are also distinguished from personal BaZi comparison. Its public timezone is MYT, so My Luck Forecast must not silently copy that timezone convention for Singapore users. The reviewed public method page does not disclose the full underlying rule table. No permission to reuse its calendar data, code or paid calculations is inferred.

The NII bibliographic record BA81953529 independently identifies Volume 10 as 《宜忌》 and Volume 11 as 《用事》. This supports the chapter sequence, but it does not identify an exact page in the 1741 scan. The page-23 boundary remains unresolved pending direct visual inspection.


### Tong Shu method-family distinction and additional primary scan candidate — 24 December 2026

MyTongShu's public `Our method` page now explicitly identifies its overall day verdict as Dong Gong (董公), based on solar month and the 60-day cycle, and separately identifies the Twelve Day Officers and eight activity-specific verdicts. This is not evidence that its method is identical to the Qing imperial 《欽定協紀辨方書》. Phase 1 must not combine Dong Gong and Qing imperial Xie Ji merely because both appear in a modern almanac interface. The selected method family and precedence between overall verdict, Day Officer, activity rules and hourly references remain a formal release gate.

A further 1741 Wuyingdian/Tianjin Library scan is identified: NLC892-GBZX0301011955-284899, physical fascicle 第11冊, 53 pages. It is a primary scan candidate from the same edition, but physical fascicle number 11 is not the same as 卷十一. Its juan/page mapping remains unresolved pending visual inspection.


### Volume 11 selector audit and first Phase 1 activity crosswalk — 24 December 2026

Added:
- `TONGSHU-VOLUME11-RULE-SELECTOR-AUDIT.md`
- `data/tongshu/activity_category_crosswalk.csv`
- `data/tongshu/selector_computation_inventory.csv`

The Siku Quanshu Volume 11 transcription confirms three historical activity catalogues: 67 imperial-use, 37 civilian-use and 60 Tong Shu selection entries (164 entries before deduplication). The chapter then provides activity-specific 宜/忌 selectors. These selectors require the engine to calculate named day/month influences and stem/branch exceptions; they are not direct daily verdicts.

The first 11 activity-to-Phase-1-category mappings are explicitly marked provisional and not forecast-eligible. This separates the historical activity vocabulary from the five modern product categories.

The chapter's closing note also establishes a critical evaluator requirement: some activities have no positive 宜 list and only specify avoidance conditions. No positive 宜 evidence must not be fabricated from the absence of a 忌 match. The existing unclassified/fail-closed behaviour remains the default until explicit absence semantics are independently verified.

Volume 11 does not supply a complete hourly auspicious-time table. Hourly forecasting remains a separate source and method gate. No daily rules have been enabled.


### Explicit no-positive-宜 activity semantics — 24 December 2026

Added evaluator support for a source-reviewed activity policy `SOURCE_HAS_NO_POSITIVE_YI_LIST`. This produces `NOT_LISTED_AS_AVOIDANCE` only when the selected source explicitly states that the activity has no positive 宜 list and no 忌 rule matches. It is not an affirmative 宜 result. Missing/unreviewed evidence remains `UNCLASSIFIED`, and a matching 忌 remains `JI`.

Four regression tests were added: default missing-evidence behaviour, explicit no-宜 policy, 忌 still taking precedence, and invalid policy rejection. The change is in commit `064fbdd`; Windows CI has been triggered and must pass before this evaluator change is treated as verified.


### Bounded Phase 1 Tong Shu method candidate — 24 December 2026

Added `TONGSHU-METHOD-SELECTION-RECORD.md`. For the daily activity-specific 宜/忌 layer only, the Qing imperial 《欽定協紀辨方書》 Volume 11 《用事》 is selected as the primary historical method candidate. It is not a complete overall-day or hourly method. Dong Gong, Twelve Day Officer, hourly selection and BaZi comparison remain separate layers; no silent blending is permitted.

The Siku Quanshu transcription is recorded as a secondary research witness, not product data. Its CC BY-SA transcription text will not be copied into the proprietary dataset. The 1741 Wuyingdian scan remains the intended primary edition, and source-page collation is still a release gate.


### Windows Build #55 — explicit no-positive-宜 evaluator verified — 24 December 2026

Build #55 completed successfully for commit `064fbdd`:
- 287 tests passed; 248 additional subtests passed.
- Windows executable and installer built.
- Frozen executable smoke test passed.
- Install, launch smoke test and uninstall passed.
- Artifact uploaded.

Artifact:
- ID: `17733216507`
- Name: `my-luck-forecast-windows-dev`
- Size: 37,904,606 bytes.
- SHA-256: `2e604ff56b809dd440b95c7647c1f6f80d1137ca229351378b7a3b0c79beeb16`
- Run: https://github.com/Bobbyteo/MyLuck/actions/runs/51499125040
- Expiry: 7 January 2027.

This verifies the evaluator's explicit `SOURCE_HAS_NO_POSITIVE_YI_LIST` behaviour and its regression tests in the Windows build. It does not certify any historical activity rules or make Tong Shu forecasts release-eligible.


### Volume 9 hourly selector source identified — 24 December 2026

The Siku Quanshu transcription of Volume 9 《立成》 identifies a dedicated hourly-selector layer, grouped by calculation basis:
- From day stem: 日祿、天乙貴人、喜神、天官貴人、福星貴人、五不遇時、路空.
- From day branch: 日建、日合、日馬、日破、日害、日刑 and the twelve-hour sequence of 青龍、明堂、天刑、朱雀、金匱、寶光、白虎、玉堂、天牢、元武、司命、勾陳.
- From 月將: 四大吉時.
- From 月將 plus day stem/branch: 貴登天門時 and 九醜.
- A further 時神隨日六旬者 section is identified; its full table remains to be transcribed.

Added `TONGSHU-VOLUME9-HOURLY-SIGNAL-AUDIT.md` and `data/tongshu/hourly_selector_inventory.csv`. This establishes a historical source candidate for general hourly selectors, not activity-specific hourly recommendations. The 1741 scan still needs page/folio collation and all selector calculations need independent fixtures.

Important: keep BaZi's fixed 23:00 Zi-hour effective-day rule unchanged, but do not automatically apply that BaZi day-boundary convention to Tong Shu hourly selector date context without source evidence. Keep the BaZi effective day and Tong Shu almanac date as separate calculation inputs.


### Qing Xie Ji candidate source family expanded to Volumes 9–11 — 24 December 2026

The bounded Phase 1 candidate is now documented as a coherent three-volume source family:
- Volume 9 《立成》: calculation tables for time/day/month/year selectors, including dedicated hourly selectors.
- Volume 10 《宜忌》: selector meanings, relative strength, interactions, exceptions and 《铺注条例》 precedence.
- Volume 11 《用事》: activity vocabulary and activity-specific 宜/忌 selector relationships.

This improves the historical basis for both daily activity and general hourly selector layers. It does not yet prove activity-specific hour recommendations. The candidate remains blocked on 1741 Wuyingdian page/folio collation, independent selector calculations and reference fixtures.

The fixed BaZi Zi-hour convention remains 23:00–01:00 with the BaZi day changing at 23:00. Do not automatically apply this BaZi effective-day convention to Tong Shu almanac date/hour-selector context without source evidence.


### Windows Build #60 — activity policy metadata and no-positive-宜 semantics verified — 24 December 2026

Build #60 completed successfully for commit `360bcf0`:
- **290 tests passed; 248 additional subtests passed.**
- Windows standalone executable built and smoke-tested.
- Installer built.
- Install, launch smoke test and uninstall passed.
- Development artifact uploaded.

Artifact:
- ID: `17733401282`
- Name: `my-luck-forecast-windows-dev`
- Size: 37,904,554 bytes.
- SHA-256: `734fcaead9be713b47272d5d137d66200f0d427f58c936bf82df8199cf12b9f5`
- Run: https://github.com/Bobbyteo/MyLuck/actions/runs/51499931451
- Expiry: 7 January 2027.

This verifies the ruleset's explicit activity-level positive-evidence policy metadata, the fail-closed default, and the evaluator's `NOT_LISTED_AS_AVOIDANCE` behaviour. It does not validate any historical date-selector calculations or activity rules, and it is still a development build rather than a release-ready application.


### Six external Tong Shu references reviewed — 24 December 2026

Added `TONGSHU-EXTERNAL-REFERENCE-COMPARISON.md`. The comparison distinguishes Kaucim's Yi/Ji and Yellow Path hours, MyTongShu's Dong Gong day verdict, Cellarius's source-cited classical core, SHAstrology's still-undocumented public tool method, CrystalStones' stated 1739 source lineage and TongShuToday's published deterministic rule order and editorial policy.

No third-party activity tables, translations or API results have been imported. Kaucim's documented default late-Zi convention keeps the old date's Day Pillar and is incompatible; exclude its default output. Cellarius's documented default is midnight rollover and is also incompatible; exclude its default BaZi output. MyTongShu documents the 23:00–00:59 interval but its effective-day mapping is unverified. Other providers remain excluded from Zi-hour validation until their date assignment is demonstrated. TongShuToday's neutral and precedence policy is treated as its own implementation, not a universal source rule.

The bounded Volume 11 activity-rule candidate remains in place, subject to primary-scan collation. All hourly auspicious-time methods remain disabled pending separate source validation.


### External same-date descriptor regression fixture — 24 December 2026

Added `tests/test_tongshu_external_reference_fixtures.py` through the CI patch script. It uses the public comparison date 24 December 2026 (UTC+8), where Kaucim, Cellarius and TongShuToday show the 壬申 day, 子 month branch, 成 (Success) Day Officer and Tiger clash. The tests validate only the existing day-officer and clash descriptors and explicitly assert that activity suitability and auspicious hours remain unassessed without verified rule datasets.

The fixture does not treat the websites as authoritative or import their Yi/Ji lists or hour-god outputs. CI run #61 is required to verify the new tests and Windows packaging.


### External reference Zi-hour continuity regression and Windows Build #63 — 24 December 2026

Correction: Kaucim's explicit default late-Zi rule retains the old date's Day Pillar and conflicts with the fixed 23:00 rollover. Its default outputs are excluded. Cellarius also defaults to midnight rollover and its default outputs are excluded. The earlier interpretation that Kaucim's split display alone proved compatibility was incorrect and is withdrawn.

Added a regression to `tests/test_tongshu_external_reference_fixtures.py` asserting that 23:00 on 23 December 2026 and 00:00 on 24 December 2026 resolve to the same effective BaZi date, 24 December 2026.

Windows CI Build #63 passed all steps:
- 294 automated tests passed; 248 additional subtests passed.
- Standalone executable build and frozen executable smoke test passed.
- Inno Setup installer build passed.
- Install, launch smoke test and uninstall passed.
- Development artifact uploaded: ID `17734430221`, 37,902,336 bytes, SHA-256 `2ff0dd9422df11fabdbb61ef7d2a6469430f828c50c415b4709376195f97efeb`.
- Run: https://github.com/Bobbyteo/MyLuck/actions/runs/51501802736

This is still a development build. It does not validate the pending Volume 11 activity rules, hourly almanac method, complete forecast aggregation or final user acceptance.


### Volume 7 hourly method research — 24 December 2026

Added `TONGSHU-VOLUME7-HOURLY-METHOD-AUDIT.md`. Volume 7 《義例五》 covers Yellow/Black Path spirits, Four Great Auspicious Times, Nobleman Enters the Heavenly Gate and several time exclusions. The source contains multiple explanations for assigning the twelve spirits to dates and hours, including a later 天罡加建 rule; the exact selected formula must be collated against the 1741 primary scan before implementation.

The same chapter identifies 天德黃道 as also known as 天對明星 / 寶光, resolving the apparent 巳-hour naming difference between Kaucim and TongShuToday / Chinese Metasoft as a likely alias difference rather than a calculation conflict.

The Yellow/Black Path hour spirit, 四大吉時 and 貴登天門時 are separate outputs and must not be collapsed into one generic lucky-hour flag. No hourly method is enabled by this research note.


### Volume 7 hourly source candidate — 24 December 2026

Volume 7 《義例五》 is now registered as a separate primary-source candidate for the hourly layer. It covers Yellow/Black Path spirits, Four Great Auspicious Times, Nobleman Enters the Heavenly Gate and several time exclusions. It records multiple formula explanations; the selected 1741 scan must be collated before choosing the rule. The hour spirit, 四大吉時 and 貴登天門時 remain separate result fields. Volume 11 remains the source candidate for activity-specific daily 宜/忌 only.


### Mandatory Zi-hour source-screening rule — 24 December 2026

Added a source gate to the external reference comparison. Kaucim's disclosed default late-Zi convention retains the old date's Day Pillar and is now excluded from My Luck Forecast validation; its optional next_day setting is not presumed active. MyTongShu explicitly defines the clock interval 23:00–00:59 and is retained only as an interval reference; its effective-day assignment remains unverified. Cellarius has no hourly method on its current public page. TongShuToday, Chinese Metasoft and CrystalStones are excluded from Zi-hour/hour-pillar validation until their effective-day treatment is explicitly demonstrated. Unknown sources are excluded, not assumed compatible.


### Tong Shu hourly matcher enforces fixed Zi-hour effective date

Added a resolver and wrapper in `engine/tongshu_ruleset.py` so hourly rules are matched against the fixed effective BaZi date. 23:00 on civil date D and 00:00 on D+1 resolve to the same effective date D+1 and 子 branch; 01:00 resolves to 丑. New tests cover the interval edges and verify that the hourly ruleset coverage check uses the effective date rather than the civil date. CI Build #65 will verify this integration and Windows packaging.


### Fixed Zi-hour Tong Shu matcher and Windows Build #67 — 24 December 2026

Added `resolve_tongshu_hour_context` and `matching_hour_rules_for_local_time` to the ruleset engine. The matcher resolves the fixed effective date before checking source coverage or selecting hour rules. Regression tests verify:
- 23:00 on civil date D and 00:59 on D+1 both map to effective date D+1 and 子.
- 01:00 begins 丑; 22:59 remains 亥 on the current effective day.
- The late-Zi and early-Zi hourly rule lookups return the same source-backed rule and use the same effective date.

Windows Build #67 passed:
- 296 tests passed; 248 additional subtests passed.
- Standalone executable, frozen smoke test and installer build passed.
- Install, launch smoke test and uninstall passed.
- Development artifact ID `17734837658`, 37,907,755 bytes, SHA-256 `d9cde1050c78ed3fe6a96a0addbc24f2abbc46c35cc5f31a46e6957a94348633`.
- Run: https://github.com/Bobbyteo/MyLuck/actions/runs/51505739712

This verifies the new matcher integration and Windows packaging mechanics, not the correctness of any pending historical Tong Shu rule table.


### Volume 7 source edition identity correction — 24 December 2026

The Volume 7 audit now distinguishes the Siku Quanshu full-text witness, the later CADAL/Zhejiang University scan explicitly labelled 卷七, and the 1741 Wuyingdian physical fascicle 第7冊. The latter is not automatically textual 卷七. Although the 1741 edition is bibliographically confirmed, the specific 1741 卷七 leaves have not yet been positively identified. All Volume 7 formulas remain preliminary and cannot be implemented until collated against the correct 1741 pages.


### Latest Windows Build #68 — final verification of fixed Zi-hour matcher

After correcting the CI patch insertion anchor, Build #68 completed successfully with the same fixed Zi-hour ruleset matcher:
- 296 tests passed; 248 additional subtests passed.
- Frontend syntax validation and Python compilation passed.
- Standalone executable and frozen smoke test passed.
- Inno Setup installer build passed.
- Install, launch smoke test and uninstall passed.
- Development artifact ID `17735696429`, 37,907,299 bytes, SHA-256 `ec6a6ee5914a5529c7aaa56d60a18ead73788c95b082269d0453a5546f0664e6`.
- Run: https://github.com/Bobbyteo/MyLuck/actions/runs/51505889583

The CI patch now applies cleanly. This remains a development artifact and does not imply that the Tong Shu historical rule sets or forecast recommendations are release-ready.


### Enforced hourly-source Zi convention and effective-date matching — 24 December 2026

The Tong Shu ruleset importer now requires an exact declaration of the fixed continuous Zi-hour convention. Incompatible or unspecified hour datasets are rejected. Optional date-specific hour selectors are validated against ruleset coverage and matched using the effective date resolved at 23:00, not the raw civil date. The caller remains responsible for timezone conversion before matching. The metadata declaration is not treated as independent proof; source evidence and review remain mandatory.


### Windows Build #74 — Zi-hour import gate and effective-date matching verified

Windows Actions run #74 (commit `60ffc644e370c9c088a19e1c6c7e2548446205b2`) completed successfully on 24 December 2026. It verified the stricter hourly ruleset convention metadata, the effective-date filter for date-specific hourly rules, and the regression tests for Zi continuity and the 01:00 Chou transition.

- 298 automated tests passed.
- 248 additional subtests passed.
- Frontend syntax validation and Python compilation passed.
- Standalone executable build and frozen executable smoke test passed.
- Inno Setup installer build passed.
- Install, launch smoke test and uninstall passed.
- Development artifact ID: `17736692717`, 37,909,193 bytes.
- SHA-256: `3935cdcd09506f448c6e16dbd52005c8deb39d0fb1311cd9370e0f2b46a6b4f9`.
- Workflow: https://github.com/Bobbyteo/MyLuck/actions/runs/51507883491

This is a development build and does not establish that any external Tong Shu ruleset is historically correct or licensed. The source evidence, commercial reuse rights, independent review and user acceptance gates remain open.


### Windows Build #75 — expanded exact Zi-hour edge tests

Windows Actions run #75 completed successfully on 24 December 2026 after expanding the effective-date matcher regression to cover 22:59, 23:00, 23:59, 00:00, 00:59 and 01:00.

- 22:59 remains Hai and does not match a Zi-only rule.
- 23:00 and 23:59 resolve to the next effective date and 子.
- 00:00 and 00:59 on the following civil date remain on that same effective date and 子.
- 01:00 starts 丑 on that effective date.
- 298 automated tests and 248 additional subtests passed.
- Frontend syntax, Python compilation, standalone executable, frozen smoke test, installer, install/launch/uninstall and artifact upload all passed.
- Development artifact ID: `17738626244`, 37,909,048 bytes.
- SHA-256: `46f1742e7234608bddd29b929f8d4fc291b9f897f37e69b1b001f6c65def0572`.
- Workflow: https://github.com/Bobbyteo/MyLuck/actions/runs/51511968073

This validates the software boundary logic and packaging path. It does not validate the historical correctness or licensing of any external Tong Shu hourly dataset.


### Windows Build #76 — full twelve-branch boundary regression

Windows Actions run #76 completed successfully on 24 December 2026 (commit `c38cf46774d8c687dfcd68655979b2dc253c7ecd`).

The new regression iterates over all twelve traditional two-hour branch starting boundaries and verifies the expected branch and effective date. It also checks that 00:00 and 00:59 remain Zi and that 23:00 rolls to the next effective date.

- 299 automated tests passed.
- 260 additional subtests passed.
- Frontend JavaScript syntax validation and Python compilation passed.
- Standalone executable build and frozen executable smoke test passed.
- Inno Setup installer build passed.
- Install, launch smoke test, uninstall and artifact upload passed.
- Development artifact ID: `17738976022`, 37,906,820 bytes.
- SHA-256: `2179e1ad272f6864d20fc7108d6d79c3b54c81c3b6761f41a814922e3acb71b0`.
- Workflow: https://github.com/Bobbyteo/MyLuck/actions/runs/51514087626

This verifies the twelve-branch clock mapping and packaging path. It does not validate Tong Shu source content or establish release readiness.


## 24 December 2026 — NDL research tooling

A research-only NDL OCR probe is generated by the Windows build patch script at `research/ndl_ocr_probe.py`. It retrieves metadata/OCR for candidate NDL PIDs and exports a review CSV. OCR is only a discovery aid; visual scan verification, source-edition collation, rights review and independent fixtures remain mandatory. No real Tong Shu rule data has been imported or enabled.


### Continuous Zi double-hour grouping correction — 24 December 2026

Code review found that the daily diagnostic grouped 23:00 and 00:00 rows from the same civil date into one displayed 子 period. Those rows do not belong to the same continuous Zi interval under the fixed 23:00 effective-day convention.

The build-time source patch now distinguishes the two date bases:
- `hourly_descriptors` remain the 24 clock hours of the selected civil date, and each row exposes both its civil date and effective BaZi date.
- `traditional_double_hours` represent the 24-hour span of the selected effective BaZi day: 23:00 on the previous civil date through, but not including, 23:00 on the selected date.
- The 子 period combines previous-date 23:00 with selected-date 00:00. Both now share the same effective BaZi date, Day Pillar and Hour Pillar.
- The selected civil date's 23:00 row is explicitly assigned to the following effective BaZi day and is not incorrectly grouped with that date's 00:00 row.
- Two regression tests cover the date-spanning Zi period and the selected-date 23:00 rollover.

Windows CI Build #93, commit `4c8d0e91f8eda77aa81ef98894388bcc3b825d9f`, passed:
- **301 tests passed; 260 additional subtests passed**.
- Five research-helper tests passed.
- Frontend syntax validation and Python compilation passed.
- Standalone executable build and frozen self-test passed.
- Inno Setup installer build, install, launch self-test and uninstall passed.
- Development artifact: `my-luck-forecast-windows-dev`, artifact ID `17770022729`, 37,910,161 bytes.
- SHA-256: `e8a7c5a597447c98aaf02f07e8a56aa12764c639fba7318b27e32ee97cd5c521`.
- Run: https://github.com/Bobbyteo/MyLuck/actions/runs/51589954978
- Artifact expires 7 January 2027.

This is a correction to date grouping and metadata only. It does not add any Tong Shu activity rules, auspicious-hour rules, forecast scores or new traditional-method claims. The Phase 1 methodology and Zi-hour convention remain unchanged.


### Tong Shu hourly selector-date separation — 24 December 2026

A source/code consistency audit found that the earlier Tong Shu hourly matcher automatically reused the BaZi effective date for all historical hourly selectors. That contradicted the Volume 9 source audit, which explicitly leaves the historical 日干/日支 selector date basis unresolved.

The ruleset contract now keeps these concepts separate:
- The continuous Zi clock interval remains 23:00–01:00.
- The resolver exposes both the Tong Shu civil almanac date and the BaZi effective date, plus the hour branch; it does not choose a selector date.
- A candidate ruleset must explicitly declare hour_selector_date_basis as unresolved, civil_almanac_date or bazi_effective_date.
- A known basis requires a source reference and independent verification. Until then, hourly matching returns no rules with UNRESOLVED_SOURCE_DATE_BASIS.
- Date-specific hourly rules use selector_date rather than the ambiguous effective_date field.
- The current Volume 9 selector-date basis remains unresolved. No historical hourly rule is enabled and no auspicious-hour signal is generated.

Windows CI Build #96, commit `dd4bc7227bed7151c2c87dd00beedd04fb2117a7`, passed:
- **304 tests passed; 260 additional subtests passed**.
- Five research-helper tests passed.
- Frontend syntax validation and Python compilation passed.
- Standalone executable build and frozen self-test passed.
- Inno Setup installer build, install, launch self-test and uninstall passed.
- Development artifact: `my-luck-forecast-windows-dev`, artifact ID `17769837096`, 37,911,231 bytes.
- SHA-256: `9ad76597307f8e798b9b9c3901947d1c9e59f2e8d7d4774f944874551915ab3b`.
- Run: https://github.com/Bobbyteo/MyLuck/actions/runs/51591035135
- Artifact expires 7 January 2027.

This is a fail-closed source-date-context safeguard, not a decision that the historical Tong Shu selector uses either the civil almanac date or the BaZi effective date. The primary scan/textual method must establish that before hourly rules can be enabled.
