# Windows Phase 1 Source-Level Audit — 2026-12-29

Scope: exact application tree used by the Windows CI build, after Checkpoint 42 archive extraction and the current CI compatibility patch. This is an engineering audit, not release acceptance.

## Source snapshot provenance

- Temporary audit PR: [#12](https://github.com/Bobbyteo/MyLuck/pull/12), now closed after retrieval.
- Windows workflow run: [#129](https://github.com/Bobbyteo/MyLuck/actions/runs/52336726369), completed successfully.
- Source artifact: `my-luck-forecast-windows-source-audit`, artifact ID `18066238484`.
- Artifact SHA-256: `6d5eacd3dcf93483f687d9f5011a7773e298a207373ec9c9cc1b13b03fa01676`.
- Artifact size: 404,420 bytes; 3-day retention, expires 2026-12-31.
- Snapshot contains the exact patched application tree, but not the repository's `.github/workflows` directory. That omission explains why one repository-level installer-config test cannot pass when the snapshot is tested in isolation; the full Windows CI run includes the repository root and passed.
- The downloaded artifact was extracted and inspected in the audit environment. No production source was changed by this audit.

## Test evidence

### Full Windows CI (run #129)
All workflow steps passed:
- source extraction and compatibility patch;
- frontend JavaScript syntax validation;
- Python test suite;
- Python compilation;
- PyInstaller standalone executable build and frozen smoke test;
- Inno Setup installer build;
- install, launch smoke test and uninstall.

Development build artifact:
- ID `18066583303`
- SHA-256 `848dfb911076c6233cb6b1c436528b607140d8964e6e54a732ef38bdde651c2e`
- expires 2027-01-11.

This remains a development build, not an accepted release.

### Independent audit-environment checks
- `python -m pytest -q --ignore=tests/test_windows_installer_config.py`: 301 passed, 260 subtests passed.
- `node --check app.js`: passed.
- `node --check service-worker.js`: passed.
- `node tests/test_frontend_backup.js`: passed.
- Running the entire extracted snapshot's pytest suite without the ignore produced 303 passes, 260 subtests passed and one failure because `.github/workflows/windows-build.yml` is outside the source-only artifact. The failed test reads repository CI configuration, not application code.

## Findings — release blockers

### 1. Two competing local data stores (high priority)

The browser UI stores profile and journal records in Web Storage:
- `myLuckForecast.profile.v1`
- `myLuckForecast.journal.v1`

The Python desktop runtime separately creates a SQLite database under `Path.home() / ".my-luck-forecast"` and exposes `/api/profile`, `/api/journal`, `/api/backup` and `/api/restore`.

The inspected `app.js` does not call those profile/journal/backup/restore API endpoints. The UI's backup is a browser-localStorage JSON format (`backupVersion: 1`); the backend's SQLite backup uses a different `format: my-luck-forecast-backup-v1` schema. Thus, the SQLite storage and its robust API backup tests do not currently protect the records actually created by the UI. This is a split-brain architecture and a release blocker for persistence/backup acceptance.

The desktop shell does not configure an explicit WebView2 storage profile path. Therefore the actual Web Storage location and its relationship to app uninstall/reinstall must be tested on a clean Windows account. The app currently describes profile/journal as browser-local data, which is consistent with the UI but not with the existence of a second backend store.

**Recommended direction:** make SQLite the single authoritative local store for profile and journal, configure a deliberate per-user data location, connect the UI to the existing API, migrate existing localStorage records once with verification and rollback, and make the UI backup/restore use the same versioned backend format. Keep data local; no cloud sync is required. Do not delete legacy browser data until migration is verified.

### 2. Birth-time accuracy and birthplace fields are not part of calculation requests

The UI collects `timeAccuracy`, `birthPlace` and `residence`, and saves them to the browser profile. The BaZi request currently sends only the converted birth instant, manually entered IANA timezone and selected Da Yun gender convention. It does not send the recorded time-accuracy classification, birthplace, residence, longitude or solar-time mode.

The calculation endpoint defaults to civil time. This is transparent in the engine's limitations, but approximate/unknown birth times are not currently reflected in the report. The UI also does not resolve birthplace into historical IANA timezone/coordinates.

**Required:** carry time-accuracy metadata into the report and prominently qualify or suppress boundary-sensitive outputs when the birth time is approximate/unknown. Preserve civil-time as the current declared default until the project's solar-time convention and lineage implications are independently decided. Add birthplace/timezone/longitude resolution only with verified historical data and clear user review.

### 3. Solar-term provider is explicitly provisional

The production chart builder uses the low-order Meeus-style solar-longitude implementation in `engine/solar_terms.py`. The optional Swiss Ephemeris adapter is separate and is not the default provider. The workflow installs `pyswisseph` for tests, then removes it before packaging; the current executable therefore must not be described as using the Swiss provider.

Comparison against HKO published Jie timestamps in the existing 2023–2026 fixtures shows a largest sampled 2026 residual of approximately 13m53s. Existing 20-minute manual-review guard tests use the model's own computed boundary, not the published HKO timestamp. This does not establish that a birth within 15 minutes of a true published boundary is always flagged.

[PR #13](https://github.com/Bobbyteo/MyLuck/pull/13) now proposes a 30-minute conservative manual-review guard, tests at ±15 minutes from every published HKO 2026 Jie time, and an independently fixed 2022 Li Chun reference timestamp. PR #13 is still under Windows CI validation; do not treat it as merged or released. Even if passed, the guard does not make the low-order provider authoritative. A higher-precision, rights-cleared provider and broader independent validation remain release gates.

The optional Swiss adapter's previous 2022 regression test derived the expected date from the actual result, so it did not independently verify the date. PR #13 pins it to HKO Almanac 2022's 4 February 04:51 HKT (3 February 20:51 UTC), allowing 30 seconds for HKO's minute-level publication. HKO source: https://www.weather.gov.hk/en/gts/astron2022/files/HKO_almanac_2022.pdf#page=7

### 4. Fixed Zi-hour day/hour pillars are implemented, but one branch descriptor was stale

The engine applies the fixed continuous 23:00–01:00 convention to effective day and hour pillars. However, the 23:00 row's `opposes_day_branch` descriptor was calculated against the selected civil day's noon Day Branch instead of the next effective day's branch.

Reproduction: 2026-01-08 is 壬午; its 23:00 row belongs to the next effective day 癸未. The old code compared 子 against 午 and reported an opposition, although the effective day branch is 未. The previous civil date's 23:00 Zi segment correctly belongs to the selected effective date and should retain the selected day's branch.

PR #13 corrects the descriptor to use the hour's effective Day Pillar branch and adds a regression for both Zi segments. The patch is pending CI; the issue is not yet fixed on main.

### 5. Tong Shu is still a descriptor-only partial implementation

The current production `engine/tongshu.py` calculates the 12 Day Officers and simple branch-opposition descriptors. It explicitly does not include activity 宜忌, daily stars, 28 mansions, sanctions, verified auspicious-hour rules or complete date-selection data. The activity finder reports unavailable data. The research rule-set/prototype is not connected to the production daily-report path, and no historical selector values are approved for use.

This is consistent with fail-closed behaviour, but it is not yet the complete Phase 1 Tong Shu capability. Continue primary-source transcription, rights clearance and independent second-reader validation. Keep hourly recommendations disabled.

### 6. Scoring is correctly disabled

The daily diagnostic returns null category scores and a null overall score when verified production rule data is absent. The UI describes the report as diagnostic/provisional rather than a fortune prediction. Preserve this fail-closed behaviour until BaZi and Tong Shu rule evidence and aggregation policy are approved.

### 7. Additional product/QA observations

- The local API and static UI servers bind to `127.0.0.1`; the API rejects non-local hosts and non-approved browser origins. This is a positive baseline, but the local API still has no per-install secret/token and should remain loopback-only.
- The Windows installer is per-user under `%LOCALAPPDATA%\Programs\My Luck Forecast` and does not require administrator privileges. The SQLite data directory is outside the install folder and is not removed by uninstall; document retention and provide an explicit data deletion/export path.
- The app's hourly diagnostic UI renders generic status strings because it looks for `branch`/label fields while the API returns `hour_branch`. It currently does not present the intended useful branch descriptor. This is a UI integration defect to address with the hourly screen.
- Extra engine modules (I Ching, Tarot, Flying Stars, Zi Wei, numerology and moon phase) are present in the workbench facade/catalog but are not active in the current visible Phase 1 flow and remain score-disabled. Keep them clearly gated and out of Phase 1 release scope.

## Prioritised remediation sequence

1. **P0 — Correct data authority:** choose SQLite as the single local source of truth, connect UI CRUD and backup/restore, migrate existing browser records safely, configure a dedicated per-user WebView2 data profile and document uninstall retention.
2. **P0 — BaZi timing reliability:** complete PR #13 CI and review; add birth-time accuracy warnings; continue independent HKO/ephemeris fixtures and choose a rights-cleared high-precision provider before production chart claims.
3. **P0 — Complete Tong Shu evidence:** rights-cleared Volume 9/10/11 source transcription, second-reader sign-off, explicit date semantics, selector fixtures and only then integrate supported activity/hour rules.
4. **P1 — UI correctness:** render actual hourly branch/time and effective-day descriptors; ensure UI explicitly communicates unsupported/partial states.
5. **P1 — Windows acceptance:** clean Windows install/restart/upgrade, data persistence, migration, backup/restore, offline, local API, uninstall retention and privacy verification.
6. **P1 — Release source structure:** reduce reliance on a large build-time patch script and establish a normal reviewable application source tree. Keep the original checkpoint archive immutable until migration is fully verified.

## Status

The source-level audit is now possible and has identified concrete, testable blockers. The previous assumption that persistence was merely an unresolved design question is superseded: the current UI and backend demonstrably use separate stores. No app source changes have been merged as a result of this audit. PR #13 contains the first targeted calculation fix/test improvements and is awaiting CI.


## PR #13 remediation outcome — 2026-12-29

PR #13 merged into main as `19c3d64d385ed6a728037457694383eb6648fe9c`. The 23:00 branch-opposition descriptor now uses the effective BaZi Day Branch. The estimated Jie manual-review guard is 30 minutes, with tests at ±15 minutes from all 12 published HKO 2026 Jie timestamps. The optional Swiss adapter's 2022 Li Chun regression is pinned to HKO Almanac's published 4 February 04:51 HKT (3 February 20:51 UTC).

Windows PR run #140 and main push run #141 passed 306 tests, 284 subtests and 5 research-helper tests, plus EXE/installer/install/launch/uninstall checks. Main development artifact #18068246806 SHA-256 `31b56d7f759242946aefcae1141bb678769f4704c57060c18f7afca17a54ae32` expires 2027-01-11.

These changes improve conservative boundary handling and remove a stale branch descriptor; the default Meeus-style solar-term provider remains provisional and is not independently certified as an authoritative ephemeris.

New follow-ups: issue #14 covers birth-time accuracy and birthplace metadata; issue #15 covers the hourly UI field mismatch; PR #16 is validating the Tong Shu research prototype in the Windows CI repository-level test suite.


## Follow-up status — 2026-12-29

- PR #16 merged as `9fc8bfceb6ce3ed237305d8410d14f6447b69a2c`: research-only Tong Shu evaluator/importer/date helper and 25 tests/6 subtests. PR run #150 and main run #156 passed the 306 application tests/284 subtests, prototype suite, and full Windows build/install smoke pipeline. No historical selector values or production integration.
- PR #18 is correcting the daily diagnostic UI renderer to use the actual API fields, display all 24 clock-hour rows and all 12 traditional periods, and make the effective BaZi date visible. Initial CI failure was fixed; latest run #164 has passed patch application, Node syntax and Python tests and is progressing through packaging.
- The P0 storage migration plan is in [WINDOWS-DATA-MIGRATION-PLAN.md](WINDOWS-DATA-MIGRATION-PLAN.md). No storage migration source code has yet been merged.


## Hourly UI remediation outcome — 2026-12-29

PR #18 merged as `40b8ef4796b1deb2dc1c690f57e78cc5f4971055`. The daily diagnostic now renders all 24 civil-clock descriptors and all 12 traditional double-hour periods from the correct API fields, including effective BaZi dates. Branch opposition is explicitly described as a calendar relationship only. The synthetic Node renderer test and full Windows PR CI passed 306 app tests/284 subtests, 25 research tests/6 subtests and EXE/installer/install/uninstall checks. Main push verification is pending.


## Additional remediations and CI reliability — 2026-12-29

### Birth-time accuracy and birthplace context — merged PR #20
The earlier finding that birth-time metadata was not used is now partly resolved. PR #20 merged as `9baa8e3a42aa709b522351680136b04d8ee19f66`. The UI sends the profile's accuracy level and reported birthplace to the report. The report labels Day/Hour Pillar reliability for Exact, ±15–30 minutes, ±1–2 hours and Unknown; flags possible Day Pillar changes near the fixed 23:00 rollover; records the birthplace but explicitly does not infer timezone/longitude; and the UI defaults to Unknown. The calculation still uses the entered best estimate, and historical timezone/coordinate resolution remains manual/unimplemented.

### Hourly diagnostic renderer — merged PR #18
The earlier hourly UI field mismatch is resolved by PR #18 (`40b8ef4796b1deb2dc1c690f57e78cc5f4971055`). The UI now renders 24 civil-clock descriptors and 12 traditional double-hour periods with effective BaZi dates, with branch opposition described only as a structural relationship.

### CI false-green defect — merged PR #26
The Windows workflow previously ran two pytest commands in one PowerShell step without checking the first command's exit code. A successful second suite could mask a failure in the first. PR #26 merged as `204b8694de189593cab7cdfee26a00b7e1b098f3` and now exits immediately after either non-zero pytest result. The fail-fast branch run #210 passed 313 app tests/284 subtests and 25 repository tests/6 subtests, plus EXE/installer/install/uninstall. Main push run #216 is pending final verification.

The initial PR #20 test run exposed five old report-fixture failures because the new context assumed `local_birth_time` always existed. A timezone-based fallback was added; the subsequent PR run #201 logs confirmed both test suites passed. The previous main run #174's Node test failure was also corrected by excluding the async loader declaration from the formatter VM test slice.

**Still unresolved:** LocalStorage/SQLite split-brain persistence and migration, provisional low-order solar-term provider, and incomplete production Tong Shu source/rules. These remain blockers for Phase 1 release acceptance.


## Default-branch CI verification and storage migration work — 2026-12-29

The fail-fast CI correction is now verified on main. Workflow run #216 on commit `204b8694de189593cab7cdfee26a00b7e1b098f3` passed 313 application tests/284 subtests and 25 repository tests/6 subtests, plus frontend checks, compile, frozen executable, installer and install/launch/uninstall. Artifact #18070935275 SHA-256 `a67201c955136bf8a6a19262da1937476fb88c2e546dedb17f82f5bb29d78dbd`.

PR #28 is implementing the backend foundation for safe localStorage-to-SQLite migration: transactional/idempotent migration, conflict refusal if SQLite is populated, status and delete endpoints. It is under Windows CI and is not yet merged or connected to the UI.


## Audit corrections and latest evidence — 2026-12-29

- The default-branch fail-fast run #216 is complete and successful (not pending): 313 application tests/284 subtests and 25 repository tests/6 subtests passed; frontend syntax/regression, Python compile, frozen EXE, installer and install/launch/uninstall all passed. It ran on `204b8694de189593cab7cdfee26a00b7e1b098f3`. Current main HEAD `4a0e51a714e95f8c6a69ea8252489949e8e433c5` is documentation-only after that build.
- PR #27 is closed unmerged. Its new tests expected fields that do not exist in the production report; the required birth-time accuracy and birthplace/timezone disclosure is already on main from PR #20, verified by run #201. Do not retry PR #27.
- PR #28 is the current backend-only storage migration foundation. Its latest Windows workflow is run ID `52345185503` (PR run #269), commit `5e5f5c4d10626a64042eb6c1d907730c5c99d8bf`; CI is in progress. It is not merged and does not yet switch the UI from localStorage to SQLite.
- The NDL source ledger was corrected: PID `2574123` is fascicle [5] of the 1741 `欽定協紀辨方書36卷`, mirrored as a 111-page scan; it is not itself a standalone catalogued Volume 9 item. The exact Volume 9 page mapping remains to be verified. See `TONGSHU-TRANSCRIPTION-LEDGER.md`.
- HKO reference material supports the 60-cycle, 23:00–01:00 Zi-hour clock mapping and hour-stem table. It does not settle every BaZi school's effective-day rollover; MyLuck keeps the user's fixed 23:00 rule and tests.
- Astrodienst's current Swiss Ephemeris 3 license is dual AGPL/Professional; the project must decide before bundling/distribution. This remains a release gate, not a completed license clearance.

The main unresolved product blockers remain: SQLite UI integration/read-back verification, BaZi multi-year/second-ephemeris/timezone validation, rights-cleared and independently checked Tong Shu Volumes 9–11, forecast methodology approval, and manual Windows acceptance.


## Storage follow-up update — 2026-12-29

- PR #28 has been merged to main as a8026817ed223540e44cf3541ee52db47ce05eb0; main Build #274 passed the complete Windows pipeline and installer smoke tests. Artifact #18070054186 SHA-256 6582be4703d351449389221274ca0b72c2adc7e12d0e4fe690c5ab7eb7324da5.
- PR #30 is now the active draft UI migration PR. It applies the SQLite UI adapter and tests for data mapping/read-back. The first run exposed test harness issues (existing backup test helper scope and cross-realm array comparison); those have been corrected. Frontend syntax and migration mapping tests pass; the full Windows run is still pending.
- The UI change leaves legacy browser storage intact, asks before choosing between conflicting stores, and uses read-only recovery if migration cannot be verified. Do not merge until the latest full PR run passes.
- After merge, clean Windows upgrade tests using existing WebView2 data, conflict recovery and backup/restore remain required.


## Superseding status correction — 30 December 2026

Earlier sections in this source-audit report describe PR #28 as pending and PR #30 as active. Those statements are historical and superseded:

- PR #28 was merged to main as a8026817ed223540e44cf3541ee52db47ce05eb0; its backend-only SQLite migration API milestone is complete.
- PR #30 was closed without merge because of branch-base/add-add conflicts.
- PR #31 is the active draft UI migration PR: https://github.com/Bobbyteo/MyLuck/pull/31. Its latest head 06f62494a0067ef8faa22ca6390bebe72e96b8ca has a successful Windows workflow run #52349137254. The workflow passed 320 application tests/284 subtests, 25 repository tests/6 subtests, frontend syntax, Python compilation, executable/installer build and install/launch/uninstall smoke.
- PR #31 is still not merged. Real Windows WebView2 migration, repeated launch, backup/restore and uninstall/data-retention acceptance remain outstanding. The P0 split-brain persistence defect is addressed in the PR branch but is not considered closed until review, merge and manual acceptance.

All other source-audit observations remain subject to their original evidence and release gates.


## Verified main checkpoint — 30 December 2026 (latest)

### Merged and verified
- PR #28 backend SQLite API merged.
- PR #32 HKO 2026 day-pillar fixtures merged as 732fe6cce0a6947b5195ace4cf32132541ecf809; 12 new monthly observations; tracked HKO day-pillar sample now 90 observations across 2022–2027.
- PR #34 Ephetron research workflow merged. Research run #52778987444 passed 15 HKO Jie comparisons across 2025–2026 (maximum absolute residual 28.53 seconds against minute-rounded HKO times), plus a Sun-only DE440s kernel for 1900–2100 (8,920,064 bytes; SHA-256 355f26037306b570bce8d204cae24192eb3bbc35bd22426d2589e274ec8891ad) and a PyInstaller offline Windows smoke executable. Artifact #18252677205, 37,900,580 bytes, expires 2027-01-29. Research only; no production provider change.
- PR #35 SQLite UI migration merged as 1a6aa81a1ed8aff8d1530fc658a13ae45605b92a. It includes one-time browser-to-SQLite migration, exact read-back verification, conflict/recovery behaviour, SQLite profile/journal/backup operations, and a persistent app-specific WebView2 profile (private_mode=False, storage_path=data_dir/webview).
- PR #35 Windows run #52780772356 passed 320 application tests / 284 subtests and 26 repository tests / 18 subtests; frontend syntax, Python compilation, frozen EXE, Inno Setup installer, install/launch/uninstall smoke. Artifact #18253442176 SHA-256 a68273a17d14b9e1a0a1e622a1e3f835bcc413976cc394952a0da3eac51af5f0, expires 2027-01-13.
- PR #30, #31 and #33 were closed without merge; replacement PRs #32, #34 and #35 were merged. PR #33 itself was not merged; two helper files landed directly on main as research-only commits e489e64 and 1d7a8.

### Current main and immediate follow-up
- Main HEAD: 1a6aa81a1ed8aff8d1530fc658a13ae45605b92a.
- Post-merge main Windows run #52781428002 is in progress; PR #35's complete Windows run already passed on the exact merged source head before merge.
- No active code PR is open. The next Windows work is actual user-profile acceptance: embedded WebView2 persistent storage, legacy migration, idempotent relaunch, system-browser fallback profile separation, conflict recovery, SQLite CRUD, backup/restore, offline/API failure and uninstall/data-retention.
- The app remains **not release-accepted** until manual Windows acceptance and BaZi/Tong Shu evidence gates are complete. iOS remains on hold.

### Remaining research blockers
1. BaZi: 90 HKO day-pillar reference observations are still sampled, not a full-year/continuous-range certification. Ephetron is a promising independent code implementation, but its 15 Jie comparisons are minute-reference checks and its offline kernel proof is a prototype. Production provider adoption still needs historical ΔT/timezone tests, pinned source/kernel provenance, licence notices and full app installer integration.
2. Tong Shu: NDL Volume 9 dedicated scan PID 2574127 and its PD-Japan/PD-scan metadata are identified. Internal PDF page/frame mapping remains blocked by access to the 273 MB scan; the old PID 2574123 exploratory crops must not be relabelled. No selector cell values are approved; hourly signals remain disabled.
3. Forecast policy: the draft policy is still unapproved. No category score, overall score, probability or activity recommendation is enabled.
