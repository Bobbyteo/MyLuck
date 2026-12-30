# MyLuck — Master Project Manifest

Last checkpoint: 2026-12-29
Repository: https://github.com/Bobbyteo/MyLuck
Checkpoint branch: `checkpoint/handoff-2026-12-29`
Checkpoint purpose: portable continuation across ChatGPT conversations.

## Source-of-truth rules
- GitHub is the durable source of truth for code, project decisions, tests, data, status and handoff notes.
- Do not claim a change is saved until GitHub confirms the commit.
- Preserve production/research branch separation. Do not merge research work into `main` without the user's explicit approval.
- Update this manifest, `PROJECT-STATUS.md` and a dated checkpoint file at meaningful milestones and before a chat handoff.
- Keep the original Checkpoint 42 archive unchanged.

## Current navigation
- [Project status](PROJECT-STATUS.md)
- [Latest Windows-first handoff checkpoint](CHECKPOINT-TRANSFER-2026-12-29-WINDOWS-FOCUS.md)
- [Earlier handoff checkpoint](CHECKPOINT-TRANSFER-2026-12-29.md)
- [Historical checkpoint / detailed research log](CHECKPOINT-TRANSFER-2026-12-24.md)
- [PR #5 — research-only Tong Shu prototype (merged to research branch)](https://github.com/Bobbyteo/MyLuck/pull/5)
- [PR #28 — local SQLite migration API foundation (merged)](https://github.com/Bobbyteo/MyLuck/pull/28)
- [PR #31 — SQLite UI migration (closed; superseded by PR #35)](https://github.com/Bobbyteo/MyLuck/pull/31)
- [Repository Actions](https://github.com/Bobbyteo/MyLuck/actions)

## Current release scope
- Phase 1: BaZi + Tong Shu only.
- Windows standalone application/installer first; iOS Phase 1 follows when Windows is usable.
- Phase 2 and Phase 3 are later releases. Zi Wei Dou Shu remains Phase 3.
- Fixed BaZi Zi hour: continuous 23:00–01:00; effective BaZi date rolls at 23:00.
- Keep Tong Shu civil almanac date distinct from BaZi effective date.
- Approved Option A for Volume 9 selector date is an application convention in the research helper; it is not proof of historical source practice. Keep historical basis unresolved until primary-source evidence and independent verification are complete.

## Branch and PR policy
- `main` is the production/release baseline.
- Research branches and PRs remain isolated unless explicitly approved for merge.
- PR #5 was squash-merged into `research/zi-hour-selector-date-convention` as `54a1e8983a710fbc7f39de5ccc4e090a2a1d3beb`; it remains research-only and no production selector values were added.
- PR #4 was merged into the research branch, not the production `main` branch.
- PR #17 (hourly diagnostic UI) was merged into `main` as part of the verified #208 build; issue #15 is closed.
- PR #27 was closed without merge as redundant; birth-time accuracy/birthplace disclosure already exists on `main` via PR #20 and issue #14 is closed.
- PR #28 was squash-merged to `main` as `a8026817ed223540e44cf3541ee52db47ce05eb0`; main Build #274 passed the complete Windows pipeline.
- PR #30 was closed as superseded because its branch had an add/add mergeability problem; no code was merged from it. PR #31 is the single active draft production-code PR, based on current main, adding the one-time UI migration and switching profile/journal/backup operations to SQLite. Keep it draft until its latest fail-fast Windows run passes and review is complete.
- Check live GitHub state before relying on any branch head or PR status.

## Checkpoint maintenance
At every meaningful milestone, record:
1. branch and exact commit SHA;
2. files changed and purpose;
3. tests/CI run IDs and exact outcomes;
4. known failures, blockers and unverified assumptions;
5. current task and next task;
6. updated progress estimate, clearly labelled as estimate where not measured.

Never overwrite historical checkpoint notes; append dated updates or create a new dated checkpoint.

- [Windows Phase 1 manual acceptance test plan](WINDOWS-MANUAL-ACCEPTANCE.md)

- [Windows Phase 1 dependency-ordered release backlog](WINDOWS-PHASE1-RELEASE-BACKLOG.md)

- [Verified Windows source-level audit](WINDOWS-SOURCE-AUDIT-2026-12-29.md)

- [Windows local data migration plan](WINDOWS-DATA-MIGRATION-PLAN.md)

- [Phase 1 forecast signal and aggregation policy (draft)](PHASE1-FORECAST-SIGNAL-POLICY-DRAFT.md)
- [Tong Shu primary-source transcription ledger](TONGSHU-TRANSCRIPTION-LEDGER.md)

- [BaZi validation coverage matrix](BAZI-VALIDATION-COVERAGE-MATRIX.md)
- [BaZi validation baseline and source/licensing notes](BAZI-VALIDATION-BASELINE.md)


## Verified baseline and current work — 2026-12-29

- Production `main` HEAD: `4a0e51a714e95f8c6a69ea8252489949e8e433c5` (documentation-only commit after the verified build commit).
- Latest verified main Windows build: run #216 on `204b8694de189593cab7cdfee26a00b7e1b098f3`; 313 application tests/284 subtests and 25 repository tests/6 subtests passed; frontend, compile, EXE, installer and install/launch/uninstall checks passed. Artifact #18070935275 SHA-256 `a67201c955136bf8a6a19262da1937476fb88c2e546dedb17f82f5bb29d78dbd`, expires 2027-01-11. No app code has changed on main since this run; the later main commit is docs only.
- [BaZi validation baseline](BAZI-VALIDATION-BASELINE.md) now records HKO Gan-Zhi/shichen and solar-term references plus the Swiss Ephemeris AGPL/Professional licensing gate.
- [Tong Shu transcription ledger](TONGSHU-TRANSCRIPTION-LEDGER.md) corrects the NDL source identity: PID 2574123 is fascicle [5], 111-page mirror, and its exact Volume 9 page mapping remains unverified. No cell values are approved.
- [Forecast signal policy](PHASE1-FORECAST-SIGNAL-POLICY-DRAFT.md) remains a draft; all category and overall scores stay disabled.
- [PR #28](https://github.com/Bobbyteo/MyLuck/pull/28) is the only active production-code PR currently under review. It is backend-only and not yet accepted; UI migration, read-back verification, backup/restore and manual Windows acceptance remain outstanding.

Checkpoint branch HEAD at the time of this update: `2bb53019178ef12ff8e55f278861d5159669a7f0`.


## Latest Windows baseline — 2026-12-29

- Current production main HEAD: 38f6e7308301e9fd9bf6bbf023c46ed755186b31. The two SQLite UI migration source/test files are present but not activated in the main workflow yet; PR #30 carries the workflow step and updated versions.
- Main Build #274 after PR #28 merge: run ID 52346146177 on a8026817ed223540e44cf3541ee52db47ce05eb0; 320 application tests/284 subtests and 25 repository tests/6 subtests passed; EXE, installer and install/launch/uninstall passed. Artifact #18070054186 SHA-256 6582be4703d351449389221274ca0b72c2adc7e12d0e4fe690c5ab7eb7324da5, expires 2027-01-11.
- Main Build #276: run ID 52346888368 on 38f6e7308301e9fd9bf6bbf023c46ed755186b31; same 320/284 and 25/6 test totals; packaging/install smoke passed. Artifact #18071077962 SHA-256 f0f171f9f9dbe4a2f03ac6f1618950afbd001bc20fefe2045f1ea1fcf18a13f8, expires 2027-01-11.
- PR #30 latest head: 7220a0217aded004ed663dec34c8eccce5970333. Its new migration startup/conflict/recovery tests are included in the latest Windows run, currently in progress. Earlier PR run #281 passed the full 320/284 and 25/6 test totals and packaging/install smoke before these extra flow tests were added.
- The backend SQLite API is therefore locked as complete; the UI migration and manual Windows data acceptance remain open.


## PR branch consolidation — 2026-12-29

- Closed PR #30 without merging; it had a branch-base conflict because the migration script/test files had already been added to main before its branch synchronized.
- PR #31 is the clean replacement based on main HEAD 38f6e7308301e9fd9bf6bbf023c46ed755186b31. It contains the same SQLite UI migration, raw browser recovery export, and expanded startup/conflict/read-back/API-outage tests.
- PR #31 head 28dbba5cf240e399af70e573e8f38dea0369212b; Windows workflow run ID 52348578737 is in progress. Do not merge until it completes successfully.


## Verified checkpoint update — 2026-12-30

### Locked and verified
- PR #28 backend SQLite API foundation is merged to main (a8026817ed223540e44cf3541ee52db47ce05eb0).
- Main Windows Build #276 passed on main 38f6e7308301e9fd9bf6bbf023c46ed755186b31: 320 application tests / 284 subtests; 25 repository tests / 6 subtests; Python compile; frozen EXE smoke; Inno Setup installer; install, launch and uninstall smoke. Artifact #18071077962 SHA-256 f0f171f9f9dbe4a2f03ac6f1618950afbd001bc20fefe2045f1ea1fcf18a13f8, expires 2027-01-11.
- PR #31 is the only active SQLite UI migration PR. PR #30 was closed without merge; no code from it entered main.
- PR #31 latest head 06f62494a0067ef8faa22ca6390bebe72e96b8ca, base 38f6e7308301e9fd9bf6bbf023c46ed755186b31, open, draft, mergeable.
- PR #31 Windows run #52349137254 passed end-to-end: 320 application tests / 284 subtests; 25 repository tests / 6 subtests; migration patch application; frontend syntax; Python compilation; EXE, installer and install/launch/uninstall smoke. Artifact #18073570800 (my-luck-forecast-windows-dev) SHA-256 4f7018ab2baba167a22dcf7504f394401e1e8b2d04c0feb0a0a6cdc1a525c0be, expires 2027-01-11.
- PR #31 includes one-time browser-to-SQLite migration, conflict selection, exact read-back verification, read-only recovery on mismatch/API outage, SQLite profile/journal CRUD and backup/restore, and service-worker cache versioning based on app asset digest. It preserves legacy localStorage; no automatic deletion.

### Still open — do not call release-ready
1. PR #31 needs final source/diff review and merge decision. CI passing is necessary but does not prove user data migration is safe in real Windows WebView2 profiles.
2. Manual Windows acceptance remains: existing-profile upgrade migration, repeated-launch idempotence, SQLite/browser conflict choices, profile/journal create-edit-delete-restart, both backup/restore paths, offline/local API recovery, uninstall/data retention.
3. BaZi evidence still needs broader independent validation, solar-term boundary fixtures, historical timezone/DST/birthplace checks, independent ephemeris comparison and an explicit production ephemeris licensing decision.
4. Tong Shu Volumes 9–11 still need exact primary scan page mapping, rights clearance, diplomatic transcription, second-reader review and selector fixtures. No selector cell values are approved; hourly recommendations remain disabled.
5. Forecast signal/category/weighting/aggregation policy remains unapproved; unsupported scores/recommendations stay disabled.

Completion reporting: no overall percentage or ETA is defensible until the above evidence and manual acceptance gates are closed. Build/installer pipeline and SQLite backend API are verified; Windows product release is not yet accepted. iOS remains on hold until Windows Phase 1 is usable.

No active code PR. Latest merged change: https://github.com/Bobbyteo/MyLuck/pull/35
Main: e4fe28aa7ea1e4e38abed2a91ff061f2124811cc
Checkpoint branch: checkpoint/handoff-2026-12-29 (updated separately; verify its latest commit after this write).

- [BaZi ephemeris candidate evaluation](BAZI-EPHEMERIS-CANDIDATE-EVALUATION.md)

- [PR #32 — HKO 2026 daily Day Pillar fixtures (merged)](https://github.com/Bobbyteo/MyLuck/pull/32)
- [PR #33 — Ephetron solar-term research spike (closed; superseded by PR #34)](https://github.com/Bobbyteo/MyLuck/pull/33)


## 30 December 2026 — WebView2 private-mode persistence defect found and patched in PR #35

Review of the actual packaged desktop source found that open_embedded_window called webview.start(gui="edgechromium", debug=False) without overriding pywebview's default private_mode=True. pywebview documents that private mode deletes cookies, localStorage and other web storage when the application closes. It also documents that persistent storage requires private_mode=False and supports an explicit storage_path; the Windows default is a shared %APPDATA%\pywebview directory.

This undermines the prior promise that the original browser localStorage copy remains available as a recovery copy after app exit. It also means older embedded-window localStorage may not survive a prior session. The SQLite data itself is stored separately under the stable MLF_DATA_DIR / ~/.my-luck-forecast folder.

PR #35 now patches the embedded window to:
- call webview.start(gui="edgechromium", debug=False, private_mode=False, storage_path=str(data_dir / "webview"));
- create that app-specific profile directory before starting WebView2;
- keep SQLite in the sibling application data directory, separate from the installer folder;
- add a desktop runtime regression test asserting private_mode=False and the explicit stable path.

The patch applied successfully in Windows CI run #52780772356. The full test suite and packaging stages are still running. This fix is not yet merged.

Important migration caveat: the system-browser fallback and the embedded WebView2 use different browser profiles. A migration can only see the localStorage belonging to the renderer/profile currently opened. Test embedded and fallback modes separately; do not claim that browser-profile data automatically moves between them. After migration, SQLite is authoritative and the old browser copy is retained only as a recovery source.

Sources: pywebview architecture docs say private mode is on by default and localStorage is deleted at app close; pywebview API docs specify private_mode and storage_path. See https://github.com/r0x0r/pywebview/blob/master/docs/guide/architecture.md and https://pywebview.flowrl.com/api/.

- [PR #34 — Ephetron solar-term validation and offline packaging (merged)](https://github.com/Bobbyteo/MyLuck/pull/34)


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


## Post-merge main build verified — 30 December 2026

Main commit 1a6aa81a1ed8aff8d1530fc658a13ae45605b92a completed Windows Build #52781428002 successfully after PR #35 merged:
- 320 application tests / 284 subtests passed.
- 26 repository tests / 18 subtests passed.
- Frontend syntax, Python compilation, frozen EXE smoke, Inno Setup installer and install/launch/uninstall smoke all passed.
- Artifact #18254057461 (my-luck-forecast-windows-dev), SHA-256 427994f698067c6d84b77697d0e547edf4a8d43497d5bd9b02fc745ad332429f, expires 2027-01-13.
- The artifact contains MyLuckForecast.exe and MyLuckForecast-Setup-0.8.8-dev.exe. It is a development build, not release acceptance.

The persistent WebView2 profile patch is therefore verified on main by both the PR run and the post-merge main run. Actual user-profile migration/relaunch/fallback/backup/uninstall acceptance remains outstanding.

- [PR #36 — HKO 2027 Day Pillar sample expansion (merged)](https://github.com/Bobbyteo/MyLuck/pull/36)


## HKO 2027 fixture expansion — 30 December 2026

- PR #36 merged to main as a679c8a842a3a32db4dc9003f99b595380f94a20. It adds 3 daily Gan-Zhi observations from the HKO 2027 Almanac: 1 September 癸未, 1 October 癸丑 and 1 December 甲寅.
- PR #36 Windows CI passed 320 application tests/284 subtests and 27 repository tests/21 subtests, plus EXE/installer and install/launch/uninstall smoke.
- HKO daily Day Pillar reference inventory is now 93 observations across six years: 2022 15, 2023 15, 2024 20, 2025 13, 2026 12, 2027 18. Still sampled, not full-year certification.
- Post-merge main Windows run #52782346513 is in progress.

- [PR #37 — HKO-backed fixed Zi-hour boundary test (merged)](https://github.com/Bobbyteo/MyLuck/pull/37)


## Fixed Zi-hour convention independently cross-checked — 30 December 2026

- PR #37 merged to main as ff321cb56bb722b541e336f83f4ce11a272a0dbc.
- HKO 2026 December daily labels 23 December 辛未 and 24 December 壬申 are now used to test 22:59, 23:00, 23:59, 00:00, 00:59 and 01:00.
- The test confirms the day changes at 23:00; 23:00–23:59 and 00:00–00:59 share the same effective BaZi day, and 01:00 remains on that effective date.
- PR #37 Windows CI passed 320 application tests/284 subtests and 28 repository tests/27 subtests, plus installer smoke. Post-merge main run #52783280683 is in progress.
- HKO day-pillar sample count is now 95 across 2022–2027; 2026 has 14 observations. Still sampled, not full-year certification.

- [PR #39 — 365-day HKO-anchored 2026 sequence checks (merged)](https://github.com/Bobbyteo/MyLuck/pull/39)


## Full-year 2026 Day Pillar sequence test merged — 30 December 2026

- PR #39 merged to main as e4fe28aa7ea1e4e38abed2a91ff061f2124811cc.
- Adds 365 day-pillar assertions across all dates in 2026. Expected values are generated from the standard 60-day sexagenary cycle, anchored by the 12 independent HKO first-of-month labels; expected values are not generated by MyLuck's own day_pillar function.
- The external HKO sample remains 95 observations across six years; 2026 includes 14 unique HKO dates (12 month starts plus 23/24 December). The 365 checks are derived cycle-consistency assertions, not 365 independent HKO transcriptions.
- PR #39 Windows CI passed 320 application tests/284 subtests and 29 repository tests/392 subtests, plus EXE/installer smoke. Post-merge main run pending.
