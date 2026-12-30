# MyLuck — Project Status

Status date: 2026-12-29
Repository: https://github.com/Bobbyteo/MyLuck
Current checkpoint branch: `checkpoint/handoff-2026-12-29`

## Release scope and sequence
- Phase 1 includes BaZi + Tong Shu only.
- Windows installable release is the first priority.
- iOS Phase 1 follows after Windows is usable.
- Zi Wei Dou Shu is Phase 3, not Phase 1.
- Do not add Phase 2/3 systems to the current Phase 1 scope.

## Verified project decisions
- BaZi Zi hour is one continuous 23:00–01:00 interval.
- BaZi effective date rolls over at 23:00.
- 23:00–23:59 and 00:00–00:59 belong to the same effective BaZi day.
- Civil almanac date and BaZi effective date must remain separately represented.
- Approved Volume 9 selector-date Option A uses BaZi effective date in the research helper; historical Volume 9 selector-date practice remains unproven and unresolved.
- No unverified historical hourly selector values or production hourly signals may be enabled.

## Current verified GitHub work
- PR #1: merged (Windows CI test-trigger path filter).
- PR #2: merged (Tong Shu reference-admission audit).
- PR #3: merged (Zi-hour grouping and Tong Shu selector-date separation).
- PR #4: merged into the research branch (source-neutral Tong Shu evaluator prototype; eight synthetic tests reported passing in its PR validation).
- PR #5: OPEN; adds strict JSON rule import, effective BaZi date helper and synthetic tests. PR description explicitly says its new test file has not yet been executed.
- PR #5 head SHA: `a985f9040f0f8f435835fd116dff86da3b9196aa`.
- PR #5 base branch: `research/zi-hour-selector-date-convention`.
- PR #5 source branch: `feature/tongshu-rule-import-and-zi-tests`.

## Latest verified development build evidence
Historical checkpoint records Windows Build #98 as successful on 2026-12-25:
- 304 application tests passed; 260 additional subtests passed.
- 5 NDL research-helper tests passed.
- Browser backup/restore tests passed.
- Executable build and frozen self-test passed.
- Installer build, install, launch self-test and uninstall passed.
- Run: https://github.com/Bobbyteo/MyLuck/actions/runs/51594034583
- Development artifact only; not final release acceptance.
No newer successful Windows production validation was established in this checkpoint.

## Current research state
- NDL PID 2574123 was identified as the printed Volume 9 scan.
- Original frames 35–39 retrieved at 3000 × 2813 px in research workflow #16.
- T01/T02 headings and layouts have preliminary visual transcription.
- No T01/T02 selector mapping cell values are approved.
- T02 frame-37 司命／勾陳 row-key linkage remains provisional across the binding gutter.
- Independent second-person verification remains outstanding.
- Siku witness collation remains outstanding.
- Historical Volume 9 selector-date basis at Zi remains unresolved.
- All hourly production rules/signals remain disabled.
- Latest linked evidence package is a research-runtime-only aid, not committed production data; latest noted SHA-256: `bdc233bcc15fe5ffc6fcc1394bbfb1df00648614ad8f6e304b0c606749348ade`.

## Current work
1. Validate PR #5's importer/date tests in the correct repository runtime.
2. Review edge cases and confirm no test or helper changes production behaviour.
3. Inspect current production architecture and map Phase 1 integration points.
4. Continue Volume 9 source transcription, witness collation and independent review.
5. Keep Windows CI and final release acceptance separate from research validation.

## Progress and estimates
- Do not reuse an old percentage as current. Overall Phase 1 completion percentage and time remaining have not been recalculated against the current production tree.
- Recalculate after inspecting the current source tree, release plan and CI state.
- Clearly distinguish verified completed work, estimates, blockers and untested work.

## Handoff rule
Before ending a development chat, update this file and the dated checkpoint with exact GitHub branch/commit, work completed, current work, next steps, blockers and validation evidence. Verify the commit after writing.


## Windows-first focus reconfirmed — 2026-12-29

The user has reconfirmed that the installable Windows Phase 1 application is the sole active delivery priority. iOS development is on hold until the Windows application is functionally complete and accepted. Phase 1 remains BaZi + Tong Shu only; Zi Wei Dou Shu and other Phase 2/3 systems are excluded.

### Fresh GitHub verification
- Production branch: `main`; latest observed head at this checkpoint: `efca510e555ee9621626a6192d43152e2d67c604` (research documentation clarification only).
- Windows Build #98: run [51594034583](https://github.com/Bobbyteo/MyLuck/actions/runs/51594034583), tested merge commit `3e610056de0b928215240863c4acb7b78d0d74f8`.
- Re-fetched workflow job and logs: job completed successfully; 304 application tests and 260 subtests passed; 5 research-helper tests passed; executable build/frozen smoke test, Inno Setup installer build, install/launch smoke test and uninstall all passed.
- Development artifact ID `17770453372`, SHA-256 `4b50d10d2557c9cb89d1bd4986ee1e2e06506933e7741942259c56942c7db647`, expiry 2027-01-07. This is a development artifact and does not establish functional or methodology release readiness.
- PR #5 remains open on research branches. Its head `a985f9040f0f8f435835fd116dff86da3b9196aa` has no associated `pull_request` workflow run. It is research-only and is not a Windows product integration; leave it parked while Windows release work is prioritised.

### Release blockers that remain
1. No real, rights-cleared Tong Shu activity/hour dataset has been imported. Primary-source transcription, rights clearance, independent review and reference fixtures remain outstanding; no historical hourly signals are enabled.
2. BaZi validation remains provisional: broader independent day-pillar and solar-term checks, timezone/DST and birthplace handling, solar-time convention, and ephemeris redistribution/licensing still require closure.
3. Forecast signals and consolidated scoring must remain fail-closed until the selected BaZi/Tong Shu rules and aggregation policy are validated and approved.
4. Windows manual acceptance remains outstanding: clean-machine install and first run, profile creation/editing, daily/hourly forecast usability, persistence across restarts, backup/restore, coverage-limit handling and user-data/uninstall behaviour. CI packaging tests are not a substitute.
5. The current production source tree and its actual runtime integration points still need a focused architecture audit before implementation estimates can be recalculated.

### Immediate Windows-only work sequence
1. Audit the current production tree, Windows build workflow and actual user-facing app paths.
2. Convert the open methodology/licensing and product gaps into a dependency-ordered release backlog; distinguish features that can be completed safely from those blocked by missing verified data.
3. Implement and test the highest-priority Windows product gaps without enabling unsupported Tong Shu signals or changing the fixed 23:00 Zi-hour convention.
4. Run fresh Windows CI, then perform documented clean-machine manual acceptance.
5. Only after Windows Phase 1 is functionally complete and accepted, resume iOS Phase 1.

No overall completion percentage or remaining-time estimate is asserted in this checkpoint; both must be recalculated after the production-tree audit.



## Windows build architecture audit — 2026-12-29

Inspected `.github/workflows/windows-build.yml` and the opening section of `patches/apply_ci_fixes.py`.

Verified build flow:
1. GitHub Actions checks out the repository.
2. It extracts `my-luck-forecast-checkpoint-42.zip` into `my-luck-forecast-v0.8.2/`.
3. It applies `patches/apply_ci_fixes.py` to the extracted application source.
4. It runs frontend checks, the application test suite and repository research tests.
5. It packages the extracted app with PyInstaller, builds the Inno Setup installer, then install/launch-smoke-tests/uninstalls it.

Important architecture implication: the Windows build is currently assembled from a baseline ZIP plus a large build-time patch script, rather than from a directly maintained application source tree at the repository root. This is verified from the workflow and patch script; it is a maintainability/reproducibility risk to review, not proof that the current build is broken. Do not modify the original Checkpoint 42 archive casually. The architecture audit should determine whether to keep this mechanism temporarily or migrate to a normal version-controlled source tree while preserving reproducible builds and the original archive.

No application source or code was changed during this audit. Only project documentation/checkpoint files were updated.


## Parallel Windows release workstreams — 2026-12-29

The user instructed that all independent tasks should proceed concurrently. Windows Phase 1 remains the sole active product target; iOS is paused.

### Workstreams being advanced in parallel
1. **Build/source architecture:** existing workflow extracts Checkpoint 42 ZIP, applies a patch script, tests and packages. A temporary draft PR #6 adds a short-lived artifact containing the exact patched source tree for review. The PR commit exists, but no workflow run has been returned for its head commit; the source artifact is therefore not yet available. Do not claim source audit completed.
2. **BaZi validation:** the validation baseline documents 78 independent HKO day-pillar observations across sampled dates in 2022, 2023, 2024, 2025 and 2027, plus 2023/2024 Jie-time work. This is partial/sparse validation, not continuous-year proof. Timezone/DST, solar-time convention, second ephemeris and ephemeris licensing remain open.
3. **Tong Shu source/data:** the selected Qing Xie Ji Volume 9/10/11 family remains a research candidate pending primary scan collation, rights clearance, exact transcription, second-reader verification and selector fixtures. No historical hourly values are production-enabled. PR #5 remains research-only and its tests are not yet executed in the repository runtime.
4. **Windows manual QA:** added `WINDOWS-MANUAL-ACCEPTANCE.md` with installer, profile, Zi-hour, forecast fail-closed, local data, backup/restore, offline/local API, display and uninstall tests. Execution requires a clean Windows environment and a release-candidate installer.
5. **Persistence architecture:** release plan records browser UI profile/history in localStorage while a separate SQLite LocalStore is also exposed via API. Confirm authoritative store and eliminate split-brain risk before release.

### Evidence and constraints
- Build #98 proves the development executable/installer build, install/launch smoke test and uninstall path worked in GitHub Actions. It is not product acceptance.
- The Windows CI workflow was inspected. No application code has been changed in this parallel workstream yet; the current changes are release planning/checkpoint documentation and a temporary audit-only workflow branch.
- Do not merge PR #6; it is a temporary draft to obtain source snapshot evidence. Close it after review or if CI cannot produce the artifact.
- Do not merge PR #5 into `main`; it has no production app wiring or historical selector values.


## Concurrent work tracking — GitHub issue backlog opened 2026-12-29

Independent workstreams are now tracked separately:
- [#7 BaZi independent validation](https://github.com/Bobbyteo/MyLuck/issues/7): day-pillar/Jie/Li Chun/timezone/solar-time validation and ephemeris licensing.
- [#8 Tong Shu source transcription and validation](https://github.com/Bobbyteo/MyLuck/issues/8): primary scan collation, rights, transcription, second-reader review and selector fixtures.
- [#9 Windows persistence and manual acceptance](https://github.com/Bobbyteo/MyLuck/issues/9): localStorage versus SQLite authority, local API/privacy, backup/restore and clean-Windows acceptance.
- [#10 Forecast signal and aggregation policy](https://github.com/Bobbyteo/MyLuck/issues/10): five-category mapping, evidence provenance, conflict/missing-data semantics and disabled scoring gate.

## Artifact integrity cross-check

Downloaded the existing Build #98 development artifact and verified its ZIP SHA-256 locally against GitHub Actions metadata:
`4b50d10d2557c9cb89d1bd4986ee1e2e06506933e7741942259c56942c7db647`.
The archive contains only the standalone executable and Inno Setup installer; it does not contain the source tree. The temporary PR #6 source-snapshot workflow has not produced a run/artifact yet, so the actual source-level audit is still blocked on obtaining that snapshot.


### CI trigger finding — 2026-12-29

The existing Windows workflow declares only `workflow_dispatch` and path-filtered `push` triggers; it has no `pull_request` trigger. Therefore opening draft PR #6 does not itself start this workflow. The commit also has no associated push run in the connector's run lookup. The source-snapshot artifact step is present on PR #6's branch, but the artifact has not been produced. This is a CI workflow capability gap, not a build failure.

A safe permanent fix should be reviewed separately: add a pull-request validation trigger for relevant source/workflow changes, while keeping bulky source snapshots opt-in or short-retention rather than uploading them on every PR. Do not merge the temporary PR #6 merely to obtain the artifact.


## Windows Phase 1 release backlog and source audit — 2026-12-29

Added [WINDOWS-PHASE1-RELEASE-BACKLOG.md](WINDOWS-PHASE1-RELEASE-BACKLOG.md), ordering the release gates and parallel work packages for source/build reproducibility, BaZi validation, Tong Shu primary-source work, forecast policy, persistence and Windows acceptance.

### Additional verified implementation/build findings
- The Windows workflow extracts the immutable Checkpoint 42 archive into a working app directory, applies the repository patch script, runs tests, then packages the extracted tree. The exact app source is therefore not directly reviewable as a normal source directory in the default repository tree.
- The workflow installs `pyswisseph` for the test stage and uninstalls it before PyInstaller packaging. This is not yet proof of a runtime defect, but the packaged ephemeris provider/fallback and licensing must be explicitly verified.
- The workflow has `workflow_dispatch` and path-filtered `push` triggers, but no `pull_request` trigger. PRs do not automatically run this Windows workflow.
- The patch script adds HKO 2025 day-pillar and Jie fixtures, HKO 2026 Jie timestamp checks, and DST-safe standard-meridian logic. These strengthen regression coverage but do not replace broad independent validation or a second ephemeris.

### Current evidence limits
- Source snapshot PR #6 remains draft/open and has not produced its source artifact. No source-level persistence/runtime audit is claimed complete.
- The selected Tong Shu Volume 9/10/11 method family remains unapproved for production; no selector cell values are approved and hourly signals remain disabled.
- No application code changed in this update. The new work is release planning and checkpoint documentation only.
- Overall Phase 1 percentage and remaining time remain unestimated until the exact source tree and user-facing feature inventory can be audited.


## Research PR #5 isolated test review — 2026-12-29

Fetched the exact prototype files from PR #5 and ran the eight import/date tests in an isolated Python 3 runtime assembled from those files: **8/8 passed**. This is reviewer-run isolated test evidence, not a GitHub Actions run and not a run inside the full Windows application environment. PR #5 remains open and research-only; it is not merged into `main` and does not contain historical selector values or production app wiring.

Review notes recorded on PR #5: strengthen tests for malformed input types and boundary cases; strengthen provenance/rights validation because a non-empty source locator does not prove edition identity, independent transcription review, commercial redistribution rights or historical selector semantics. The date helper uses the supplied local wall-clock datetime; timezone conversion and birthplace/history remain upstream responsibilities.


## Swiss Ephemeris licensing review — 2026-12-29

The official Astrodienst licensing page says Swiss Ephemeris users must select AGPL or the Professional License before distribution; the AGPL route requires the whole project to be AGPL or compatible, while the listed Professional License is CHF 700 for six years. The current `pyswisseph` repository LICENSE.txt is AGPL-3.0. This creates a real distribution gate: do not assume the core Swiss Ephemeris dual license automatically covers the third-party Python binding's own terms. Confirm the exact package/version and actual app usage, obtain rights-holder/qualified legal clarification, and verify the packaged app's fallback because the current workflow uninstalls pyswisseph before packaging. No license choice or purchase has been made.

Sources: https://www.astro.com/swisseph/swephinfo_e.htm ; https://github.com/astrorigin/pyswisseph/blob/master/LICENSE.txt


## Pull-request CI repair and Tong Shu evaluator tests — 2026-12-29

Opened [PR #11](https://github.com/Bobbyteo/MyLuck/pull/11) to add a `pull_request` trigger using the same path filters as the existing `push` trigger. This is a CI configuration change only; it leaves existing permissions and build steps unchanged. A Windows workflow run was observed for PR #11 (run ID 52336277978); at the time of this update, source extraction, patch application, Node setup/frontend syntax checks and build-tool installation had passed, while the full Python test suite was still running. Do not merge until the complete workflow succeeds and the diff is reviewed.

Expanded research-only PR #5 with `test_tongshu_rule_engine.py`, covering fail-closed missing matches, provisional/disabled rule gating, priority, conflict review, duplicate IDs, required/forbidden signals, NEITHER and source-locator validation. These new tests are not yet executed; PR #5 remains unmerged and no historical almanac data or production wiring has been added.


## Exact Windows source tree obtained and audited — 2026-12-29

The temporary audit PR #12 produced the exact post-extraction/post-patch source artifact. It was downloaded and SHA-256 verified; see [WINDOWS-SOURCE-AUDIT-2026-12-29.md](WINDOWS-SOURCE-AUDIT-2026-12-29.md) for provenance, findings and remediation order.

### Source artifact and validation evidence
- Workflow run #129 succeeded end-to-end, including source extraction, patch application, frontend syntax, all Python tests, compilation, PyInstaller EXE smoke test, Inno Setup build, and install/launch/uninstall smoke test.
- Source artifact #18066238484 SHA-256: `6d5eacd3dcf93483f687d9f5011a7773e298a207373ec9c9cc1b13b03fa01676`; expires 2026-12-31. The temporary PR #12 is now closed after retrieval.
- Independent local audit checks: 301 Python tests passed with 260 subtests (the repository-level installer-config test was excluded because the source-only artifact omits `.github/workflows`); Node syntax checks and frontend backup tests passed. The full Windows CI run included the repository workflow file and passed all 304 tests and 260 subtests.

### Confirmed P0 product blockers
1. **Split-brain persistence:** UI profile/journal/backup use browser localStorage; backend separately creates SQLite and exposes profile/journal/backup APIs, but the UI does not call them. Their backup formats differ. SQLite backup tests therefore do not cover records created in the UI. Make SQLite the single local source of truth, connect the UI, configure a deliberate per-user WebView2 storage path, and migrate existing localStorage records safely.
2. **BaZi timing:** production uses low-order Meeus-style solar-term calculations, not the optional Swiss adapter. The largest sampled 2026 HKO Jie residual is ~13m53s; the 20-minute guard tests use the model's own boundary rather than HKO's published timestamp. PR #13 proposes a 30-minute guard, HKO-boundary ±15-minute tests, a fixed 2022 HKO timestamp and a 23:00 branch-descriptor correction. PR #13 remains under CI; no fix is merged yet.
3. **Birth-time metadata:** UI collects time accuracy, birthplace and residence, but the BaZi request omits them. The calculation uses manually entered IANA timezone and defaults to civil time; approximate/unknown birth-time uncertainty is not reflected in the report.
4. **Tong Shu coverage:** production uses only 12 Day Officers and branch descriptors. No activity 宜忌, daily stars, 28 mansions or verified auspicious-hour data are integrated; research ruleset is not connected to the production daily path.

Other audit notes: scoring correctly remains disabled; local API and UI bind to loopback; uninstall/data retention and WebView2 profile location need explicit acceptance; the home diagnostic UI reads the wrong hourly field name and displays generic status text instead of the branch descriptor.

### Active follow-up
- PR #13: [correct Zi rollover branch descriptor, widen conservative Jie review guard, and pin HKO reference test](https://github.com/Bobbyteo/MyLuck/pull/13). One earlier push run failed due a patch-script syntax error; that was corrected. The latest run #140 has passed source extraction, patch application and frontend checks and is progressing through build-tool installation/tests. Do not merge until the latest complete run succeeds.
- PR #11 has been merged after Windows CI run #123 passed; PR CI now runs automatically for relevant changes.
- Temporary source snapshot PRs #6 and #12 are closed; no temporary source artifact upload step was merged to main.

No app source change has been merged as a result of the audit. See the source audit report for the complete findings and prioritised remediation plan.


## PR #13 merged; main Windows build revalidated — 2026-12-29

Merged [PR #13](https://github.com/Bobbyteo/MyLuck/pull/13) as `19c3d64d385ed6a728037457694383eb6648fe9c`. It fixes the 23:00 branch-opposition descriptor to use that hour's effective BaZi Day Branch, increases the provisional Jie manual-review guard to 30 minutes, adds tests at ±15 minutes from all 12 published HKO 2026 Jie times, and pins the optional Swiss adapter's 2022 Li Chun test to the HKO published timestamp.

- PR workflow run #140: **306 tests, 284 subtests, 5 research-helper tests passed**; frontend syntax, Python compilation, frozen EXE smoke test, Inno Setup installer build and install/launch/uninstall smoke test all passed.
- Main push workflow run #141 on the merged commit: same **306 tests, 284 subtests, 5 research-helper tests passed** and all build/install steps passed.
- Main development artifact #18068246806 SHA-256: `31b56d7f759242946aefcae1141bb678769f4704c57060c18f7afca17a54ae32`, expires 2027-01-11.

The solar-term provider remains the low-order Meeus-style estimated provider; a 30-minute review guard is a conservative warning, not an authoritative ephemeris or a release-quality accuracy sign-off.

### New parallel work items
- [Issue #14: integrate birth-time accuracy and birthplace context](https://github.com/Bobbyteo/MyLuck/issues/14).
- [Issue #15: correct hourly diagnostic UI mapping and effective-day display](https://github.com/Bobbyteo/MyLuck/issues/15).
- [PR #16: port research-only Tong Shu prototype to a clean mainline branch and validate it in Windows CI](https://github.com/Bobbyteo/MyLuck/pull/16). It is in progress; it does not activate historical rules or production recommendations.


## Local data architecture remediation plan — 2026-12-29

Created [WINDOWS-DATA-MIGRATION-PLAN.md](WINDOWS-DATA-MIGRATION-PLAN.md). Proposed direction: SQLite as the single authoritative local profile/journal store, with one-time loss-safe/idempotent migration from the current browser localStorage keys, one backup format, explicit per-user data path, and clear uninstall retention. This is a plan only; no storage source code has been changed yet. The migration must not overwrite either store when both contain data and must leave legacy browser records intact until SQLite read-back verification succeeds.


## Parallel methodology and source work — 2026-12-29

- Added [PHASE1-FORECAST-SIGNAL-POLICY-DRAFT.md](PHASE1-FORECAST-SIGNAL-POLICY-DRAFT.md), a non-approved draft defining the five category taxonomy, source/provenance requirements, missing/conflict behaviour and the conditions that must be met before any combined assessment can be enabled. It explicitly preserves null scores and does not approve any signal or weighting.
- Added [TONGSHU-TRANSCRIPTION-LEDGER.md](TONGSHU-TRANSCRIPTION-LEDGER.md) with NDL PID/frame identifiers, the missing `天官貴人` OCR-column issue, cell-level transcription schema, second-reader and rights gates. It contains no historical selector values and keeps production hourly recommendations disabled.
- Research-only PR #5 has passed Windows workflow run #132 and has been squash-merged into the research base branch `research/zi-hour-selector-date-convention` (merge commit `54a1e8983a710fbc7f39de5ccc4e090a2a1d3beb`). It remains isolated from `main`; no real almanac values or production integration were added.
- PR #17 addresses the hourly diagnostic UI field mapping. Its first run #155 failed: the regex matcher was too broad and the patch emitted a literal backslash-n into JavaScript, removing the formatter before the test. Both defects were corrected in the latest branch commit `5b6be206dbfed56839460c5b8283d551f50f63c7`; the new Windows push workflow is running. Do not merge until the corrected source passes syntax, frontend regression, full test suite and installer checks.


## Tong Shu prototype tests merged; hourly UI correction in CI — 2026-12-29

Merged [PR #16](https://github.com/Bobbyteo/MyLuck/pull/16) as `9fc8bfceb6ce3ed237305d8410d14f6447b69a2c`. The research-only rule engine, strict importer and fixed-Zi selector-date helper are now in `research/prototypes`; their tests run in the repository-level Windows test suite. PR #16 Windows run #150 passed 306 app tests/284 subtests and 25 prototype tests/6 subtests, plus all EXE/installer/install/uninstall checks. Main push run #156 also passed 306 app tests/284 subtests and 25 prototype tests/6 subtests. Artifact #18068237120 SHA-256: `2ea934e38264b87fe5274ee825d137f62a0ddeecdfdde7f1a355541bca55bc51`, expires 2027-01-11. Original PR #5 is closed as superseded. The prototype remains disconnected from production and contains no historical selector values.

[PR #18](https://github.com/Bobbyteo/MyLuck/pull/18) addresses the hourly diagnostic UI field mismatch. It now renders all 24 civil-clock descriptors and 12 traditional double-hour periods with effective BaZi dates and explicitly non-judgemental branch-opposition wording. The first PR run failed because the patch removed the async modifier from the daily loader and the Node test newline was over-escaped; both were corrected. The latest run #164 has passed patch application, frontend syntax and the Python test suite and is progressing through EXE/installer validation. Do not merge until the complete run succeeds.

Local data architecture remains P0: the migration plan is recorded in [WINDOWS-DATA-MIGRATION-PLAN.md](WINDOWS-DATA-MIGRATION-PLAN.md); no migration code has been implemented yet.


## Hourly diagnostic UI correction merged — 2026-12-29

Merged [PR #18](https://github.com/Bobbyteo/MyLuck/pull/18) as `40b8ef4796b1deb2dc1c690f57e78cc5f4971055`. The Home-screen daily diagnostic now uses the actual API response fields, displays all 24 civil-clock hour descriptors and all 12 traditional double-hour periods, shows each segment's effective BaZi date, and explicitly says branch opposition is a descriptive calendar relationship rather than an auspicious/inauspicious judgement. The synthetic Node renderer test passed. PR workflow run #164 passed 306 application tests/284 subtests, 25 research tests/6 subtests, and all EXE/installer/install/uninstall checks. Main push verification is pending.


## Main-branch build and latest UI/BaZi work — 2026-12-29

### Main build verification
- Main commit `19c3d64d385ed6a728037457694383eb6648fe9c` (PR #13 merge) passed Windows workflow run #141: 306 tests, 284 subtests, 5 research-helper tests, frontend syntax, Python compilation, frozen EXE smoke test, Inno Setup installer build and install/launch/uninstall smoke test. Development artifact #18068246806 SHA-256 `31b56d7f759242946aefcae1141bb678769f4704c57060c18f7afca17a54ae32`, expires 2027-01-11. This is a dev build, not release acceptance.
- Main has since advanced to `977f4634bb0ff9cdcdca2808cfd6d11e5be0953f` with the local-data migration plan documentation.

### Hourly diagnostic UI correction
- The renderer was added to main in commit `40b8ef4796b1deb2dc1c690f57e78cc5f4971055`: all 24 civil-clock descriptors and 12 traditional double-hour groupings, correct API fields, effective BaZi dates and explicit non-judgemental branch-opposition wording.
- Main push run #174 exposed a frontend test harness extraction-boundary bug: the VM slice included the `async ` prefix from the next function and raised `ReferenceError: async is not defined`. The UI renderer itself passed Node syntax check; the failing test harness is tracked in [PR #25](https://github.com/Bobbyteo/MyLuck/pull/25), changing the terminator to the full `async function` declaration. PR #25 Windows workflow run #203 is progressing through the Python suite after source patch and frontend syntax passed.
- Duplicate UI PRs #17, #21 and #23 were closed to avoid duplicate renderer patches. The main code is already present; PR #25 is only the test harness correction.

### Birth-time accuracy report
- [PR #22](https://github.com/Bobbyteo/MyLuck/pull/22) adds the profile's `exact/approx15/approx2/unknown` accuracy classification to BaZi reports, compares both endpoints for approximate intervals, flags unknown Hour Pillar as not established, and preserves birthplace/residence text without geocoding or inferred timezone/coordinates. Civil time remains default.
- First run failed because the pre-existing hourly test harness bug blocked the suite. Latest branch commit `a3810541586ec4f4b19cd75eb73db030b609e00d` includes the same harness boundary correction. Windows run #204 is now progressing through build-tool installation; full tests and installer steps remain pending.
- Earlier PR #19 was closed as superseded by #22.

### Research-only Tong Shu prototype
- PR #5 passed Windows workflow #132 and was squash-merged into `research/zi-hour-selector-date-convention` as `54a1e8983a710fbc7f39de5ccc4e090a2a1d3beb`. It remains isolated from main; no historical selector values or production wiring were added.

### Documentation added
- `PHASE1-FORECAST-SIGNAL-POLICY-DRAFT.md` — draft only; no scoring approval.
- `TONGSHU-TRANSCRIPTION-LEDGER.md` — NDL source-frame and second-reader/rights ledger; no cell values approved.
- `WINDOWS-LOCAL-DATA-MIGRATION-PLAN.md` — proposed SQLite single-store migration; no migration code implemented.


## Main build #208 — full success after hourly UI test fix

- Main commit: `e137ebae8024d7be51a827d76a5f050781ebe06b` (PR #25 merged).
- Windows workflow run #208 completed successfully end-to-end.
- Automated suites: 306 tests + 284 subtests; 25 research-helper tests + 6 subtests.
- Frontend syntax and browser backup/hourly rendering regression tests passed.
- Python compilation, PyInstaller EXE build, frozen executable smoke test, Inno Setup installer build, install/launch smoke test and uninstall all passed.
- Development artifact #18070251104, SHA-256 `516310c0f3b01904a2c41f162c3d410c2fa88137d22be35a0c35ae85c59a9d16`, expires 2027-01-11. This is a development artifact, not a signed/release-approved installer.
- Issue #15 (hourly diagnostic UI field mapping) is closed as completed. Its scope is UI presentation only; no historical Tong Shu auspicious-hour rules were added.

## Birth-time accuracy follow-up

- PR #27 is the refreshed branch against the latest main. It carries the stored time accuracy into BaZi reports, compares both endpoints for approximate intervals, flags unknown Hour Pillar as unestablished, retains birthplace/residence as plain text without geocoding, and includes exact/approx15/approx2/unknown/location tests.
- PR #27 Windows workflow run #213 is in progress. Earlier base PR #22 was closed as superseded; do not merge until #27's latest complete Windows CI run succeeds.


## BaZi birth-time context and CI fail-fast merged — 2026-12-29

Merged [PR #20](https://github.com/Bobbyteo/MyLuck/pull/20) as `9baa8e3a42aa709b522351680136b04d8ee19f66`. The profile's birth-time accuracy and reported birthplace now flow through the local API into the BaZi report. Day/Hour Pillar reliability is qualified for exact, ±15–30 minute, ±1–2 hour and unknown inputs; the report flags possible 23:00 Zi rollover uncertainty and explicitly states that birthplace is recorded but not used to infer historical timezone/longitude. The selector now defaults to **Unknown**, not Exact. PR run #201 passed **313 application tests/284 subtests and 25 repository tests/6 subtests**, plus frontend, EXE, installer and install/uninstall checks.

Merged [PR #26](https://github.com/Bobbyteo/MyLuck/pull/26) as `204b8694de189593cab7cdfee26a00b7e1b098f3`. The Windows workflow now checks `$LASTEXITCODE` immediately after each Python test suite, so a failure in the application suite cannot be masked by a later successful repository-level suite. Branch push run #210 passed **313 application tests/284 subtests and 25 repository tests/6 subtests**, plus full packaging/install checks. Main push run #216 is the final default-branch verification and is in progress.

The earlier main run #174 failed in the hourly-renderer test harness; the test extraction boundary was corrected in PR #20. The earlier PR #20 run that reported success while five tests failed was not accepted as evidence; the subsequent run #201 logs were inspected and confirmed both suites passed. CI is now fail-fast.

### Remaining P0
- LocalStorage/SQLite split-brain persistence and loss-safe migration remain unresolved; see [WINDOWS-DATA-MIGRATION-PLAN.md](WINDOWS-DATA-MIGRATION-PLAN.md).
- Production solar-term provider remains low-order/provisional; 30-minute guard is conservative only.
- Production Tong Shu remains Day Officers/basic descriptors only; source transcription, rights and verified selector data remain outstanding.


## Default-branch fail-fast build verified; local migration API in progress — 2026-12-29

Main push workflow run #216 on commit `204b8694de189593cab7cdfee26a00b7e1b098f3` completed successfully with fail-fast enabled. Logs confirm **313 application tests/284 subtests and 25 repository tests/6 subtests passed**. Frontend checks, Python compilation, frozen EXE smoke test, Inno Setup installer build, and install/launch/uninstall checks all passed. Main development artifact #18070935275 SHA-256: `a67201c955136bf8a6a19262da1937476fb88c2e546dedb17f82f5bb29d78dbd`, expires 2027-01-11.

[PR #28](https://github.com/Bobbyteo/MyLuck/pull/28) is the first backend step for the P0 local data issue: transactional/idempotent migration from legacy browser profile/journal data, migration status, conflict refusal when SQLite already contains data, and profile/journal DELETE routes. It is in Windows CI; this is backend groundwork only, not yet connected to the UI.


## Locked completion record and current remaining work — 2026-12-29

### Locked as completed (do not repeat or describe as pending)
- Windows Build #98 established the first complete EXE/installer pipeline and passed install/launch/uninstall smoke tests.
- Main Build #208 passed end-to-end after the hourly diagnostic UI field-mapping fix. Its frontend regression test verifies all 24 civil-clock rows and the 12 double-hours, including the continuous Zi-hour effective-date display. Issue #15 is closed.
- Main Build #216 passed with fail-fast CI: 313 application tests/284 subtests and 25 repository tests/6 subtests, frontend checks, Python compilation, frozen EXE, Inno Setup installer, and install/launch/uninstall. Artifact #18070935275 SHA-256 `a67201c955136bf8a6a19262da1937476fb88c2e546dedb17f82f5bb29d78dbd`, expires 2027-01-11. This is a development artifact, not a signed or release-approved installer.
- PR #20 merged birth-time accuracy/birthplace disclosure and safe Unknown default; PR run #201 passed. Issue #14 is closed. PR #27 was closed without merge because it redundantly targeted the already-implemented report and its new tests expected fields not present in the production report. Do not retry PR #27.
- PR #26 merged fail-fast handling; main run #216 verified it.
- Research-only PR #5 was merged to `research/zi-hour-selector-date-convention`, not main. It adds only guarded prototypes/tests, not historical Tong Shu values or production wiring.
- The forecast signal policy and manual acceptance plan are written. They remain drafts/plans, not product acceptance.

### Current repository baseline
- `main` HEAD: `4a0e51a714e95f8c6a69ea8252489949e8e433c5`. This is documentation-only after verified Build #216 on `204b8694de189593cab7cdfee26a00b7e1b098f3`; no production app code changed on main after that build.
- Checkpoint branch contains the corrected Tong Shu scan ledger, Phase 1 forecast policy draft and expanded BaZi validation source/licensing notes.
- PR #28 is the only active production-code PR: [local SQLite migration API foundation](https://github.com/Bobbyteo/MyLuck/pull/28). It is backend-only, not merged, and current Windows run IDs `52344922640` and `52344929671` (commit `11e8e01fd0fdeaecdd2dc5b6274592c872e7ba92`) are pending. Do not merge until the latest fail-fast run passes.

### New verified research corrections
- NDL PID `2574123` is fascicle [5] of the 1741 `欽定協紀辨方書36卷`, not a standalone catalogued Volume 9 item. Its scan mirror reports 111 PDF pages. The exact Volume 9 page mapping remains unverified; prior 105-page and frames 35–39 references are provisional. See `TONGSHU-TRANSCRIPTION-LEDGER.md` and issue #8.
- CiNii's bibliographic record identifies Volume 9 as `立成`, Volume 10 as `宜忌`, and Volume 11 as `用事`. No selector cell values are approved and no hourly recommendations are enabled.
- HKO's Gan-Zhi reference supports the 60-cycle structure, Zi 23:00–01:00 clock mapping and day-stem/hour-stem table. It does not settle all schools' day-rollover interpretations; MyLuck continues to apply the user's fixed 23:00 effective-day rollover.
- Astrodienst's current Swiss Ephemeris 3 terms require a pre-distribution choice between AGPL and a signed Professional License. This is an explicit release gate if the product uses/bundles Swiss Ephemeris; do not assume the test-only uninstall step resolves production licensing.

### Remaining P0/P1 work
1. **Storage:** wait for PR #28's latest fail-fast Windows tests. If it passes, merge the backend-only migration foundation; then implement a separate UI migration flow with explicit conflict handling, backup, one-time migration, read-back verification and unified SQLite CRUD. Do not delete browser data automatically.
2. **BaZi validation:** expand beyond 78 sparse HKO Day Pillar observations; verify more years, all month-boundary Jies, historical timezone/DST and birthplace handling; compare against a second independent ephemeris; resolve Swiss Ephemeris licensing or choose another provider.
3. **Tong Shu:** verify exact NDL frame/page mapping for Volumes 9–11, complete rights review, diplomatic cell transcription and second-reader adjudication. Keep selectors disabled until deterministic fixtures pass.
4. **Forecast method:** policy remains draft; no category/overall score, weighting, probability or activity recommendation is approved.
5. **Windows release acceptance:** perform clean-machine/manual install, profile, history, backup/restore, offline, privacy, accessibility and uninstall checks using `WINDOWS-MANUAL-ACCEPTANCE.md`.

No defensible overall completion percentage or delivery ETA is recorded while source mapping, licensing, storage UI integration and manual acceptance remain open. Build success is not product release acceptance.


## Storage milestone correction — 2026-12-29

- PR #28 is now merged to main as a8026817ed223540e44cf3541ee52db47ce05eb0. This locks the backend-only SQLite migration API milestone.
- Main Windows Build #274 passed end-to-end on that merge: 320 application tests/284 subtests, 25 repository tests/6 subtests, frontend regression, Python compilation, frozen EXE, installer and install/launch/uninstall. Artifact #18070054186 SHA-256 6582be4703d351449389221274ca0b72c2adc7e12d0e4fe690c5ab7eb7324da5, expires 2027-01-11.
- The storage workstream is **not complete**. The UI still requires the follow-up migration patch to stop using localStorage for profile/journal writes.
- Draft PR #30 is now the active production-code PR. It adds one-time browser-to-SQLite migration, exact read-back verification, conflict selection, read-only recovery, SQLite profile/journal CRUD and backup/restore. It never automatically deletes legacy localStorage; invalid legacy JSON can be exported as a raw recovery file.
- PR #30's frontend syntax and migration mapping tests now pass. Its full Windows test suite and installer smoke run are pending. Do not merge until the latest run passes.
- After PR #30, clean Windows upgrade testing with existing WebView2 localStorage, conflict recovery, backup/restore and manual acceptance remain required.

Current active code work: PR #30. Current independent research blockers remain BaZi multi-year/second-ephemeris/timezone validation, Tong Shu Volumes 9–11 rights-cleared transcription and second-reader review, and approval of forecast signal methodology. No defensible overall completion percentage or ETA is recorded.


## Active PR consolidation — 2026-12-29

- PR #30 is closed without merge. Its complete Windows run #283 passed, but the branch was based before two inactive source/test files were added to main, resulting in an add/add mergeability issue.
- PR #31 is the single active draft replacement, based on current main. It carries the same SQLite UI migration and adds tests for successful migration, conflict selection, exact read-back mismatch and API outage recovery.
- PR #31 head: 28dbba5cf240e399af70e573e8f38dea0369212b. Windows run ID 52348578737 is in progress; frontend syntax and patch application have passed, with full Python tests and packaging pending.
- Main Build #276 on 38f6e7308301e9fd9bf6bbf023c46ed755186b31 passed: 320 application tests/284 subtests, 25 repository tests/6 subtests, EXE/installer and install/launch/uninstall. Artifact #18071077962 SHA-256 f0f171f9f9dbe4a2f03ac6f1618950afbd001bc20fefe2045f1ea1fcf18a13f8, expires 2027-01-11.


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

Active PR: https://github.com/Bobbyteo/MyLuck/pull/31
Main: 38f6e7308301e9fd9bf6bbf023c46ed755186b31
Checkpoint branch: checkpoint/handoff-2026-12-29 (updated separately; verify its latest commit after this write).


## 30 December 2026 — concurrent validation work

- Draft PR #32 adds 12 HKO 2026 daily Day Pillar fixtures, one first-of-month sample per month, transcribed from the official monthly calendar PDFs. CI runs #52776973610 (pull_request) and #52776961926 (push) are in progress; not yet merged or counted as completed.
- Ephetron v0.2.0 is documented as an Apache-2.0 candidate for independent solar-term cross-checking. No production dependency or provider change is approved; offline kernel bundling and Windows packaging remain to be evaluated.
- Tong Shu primary-source correction: dedicated NDL Volume 9 scan PID 2574127 is now identified; old exploratory frame/crop references from PID 2574123 remain a separate fascicle [5] witness and must be remapped, not relabelled.
- The active storage UI migration remains PR #31; its previously verified CI pass is not a substitute for real Windows WebView2 migration acceptance.


## 30 December 2026 — latest parallel CI and research milestones

- PR #32 merged to main as 732fe6cce0a6947b5195ace4cf32132541ecf809. It adds 12 HKO 2026 daily Gan-Zhi observations (one per month). Its Windows CI passed 320 application tests/284 subtests and 26 repository tests/18 subtests, plus executable, installer and install/launch/uninstall smoke. Total independent HKO day-pillar observations in the matrix are now 90; this is still sampled coverage, not full-year certification.
- PR #33 is the isolated Ephetron research spike. First Windows run installed Ephetron 0.2.0 successfully but the script failed because the runner lacked IANA tzdata. The script now uses fixed UTC+8 for HKO; the corrected research workflow and the separate full Windows workflow are in progress.
- PR #31 remains the active storage UI migration draft; its earlier complete Windows CI pass is verified, but real Windows WebView2 migration acceptance remains open.
- Dedicated NDL Volume 9 scan PID 2574127 is identified; page/frame mapping still needs visual collation. Earlier PID 2574123 exploratory crops must not be relabelled.


## Ephetron comparison result — 30 December 2026

- PR #33's corrected Windows research run #52777842344 passed all 12 2026 Jie crossings against HKO minute-resolution HKT times. Ephetron 0.2.0 / DE440s maximum absolute residual: 28.53 seconds (大雪).
- Exact UTC results and signed residuals are recorded in research/ephetron_hko_2026_results.csv on PR #33.
- Initial issues were isolated and fixed: missing IANA timezone database on Windows (use fixed UTC+8 HKT) and Windows console encoding (force UTF-8). The Windows CPython 3.11 wheel installed successfully.
- The separate main Windows build workflow triggered by PR #33 is still running. Keep PR #33 draft until it passes and the research code is reviewed.
- This is promising cross-check evidence, not production adoption. Offline kernel bundling, exact model/time-scale audit, licence notices and historical tests remain open.


## Ephetron offline feasibility milestone — 30 December 2026

- The two-year HKO comparison now covers 15 observations (3 exact-time 2025, all 12 2026 month-changing Jie terms); max absolute residual 28.53 seconds.
- A Sun-only DE440s subset for 1900–2100 dates was generated: 8,920,064 bytes, SHA-256 355f26037306b570bce8d204cae24192eb3bbc35bd22426d2589e274ec8891ad.
- Explicit-path Ephetron loading passed with the downloader monkeypatched to raise. A PyInstaller 6.22.3 one-file Windows executable bundled with the kernel ran successfully, emitting OFFLINE_EPHEMERON_OK.
- Artifact #18252677205, 37,900,580 bytes, expires 2027-01-29. This is a research prototype, not integration into MyLuck.
- PR #33 remains draft until the normal Windows desktop build workflow on the current source commit completes successfully. Production use still requires licence notices, pinned kernel provenance, historical/time-scale tests and full app installer acceptance.


## WebView2 persistence defect and PR #35 fix — 30 December 2026

- Source inspection found the desktop shell did not override pywebview's default private_mode=True. pywebview documents that private mode clears localStorage and other web storage when the app closes; this invalidated the prior assumption that browser localStorage recovery copies survive relaunch.
- PR #35 now sets private_mode=False and an explicit app-specific persistent storage_path at data_dir/webview, and updates desktop runtime regression tests.
- The SQLite database remains at data_dir/my-luck-forecast.sqlite3. The WebView2 profile is a separate subdirectory, not the installer folder or shared pywebview default.
- The migration patch applied successfully in Windows run #52780772356. Full tests/packaging/install smoke are still in progress.
- Embedded WebView2 and system-browser fallback use different browser profiles. Their legacy localStorage copies are not interchangeable; manual acceptance must test both modes separately.
- PR #35 is the active clean-base SQLite UI migration PR. The older PR #31 was closed without merge after main advanced.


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


## HKO 2027 fixture expansion — 30 December 2026

- PR #36 merged to main as a679c8a842a3a32db4dc9003f99b595380f94a20. It adds 3 daily Gan-Zhi observations from the HKO 2027 Almanac: 1 September 癸未, 1 October 癸丑 and 1 December 甲寅.
- PR #36 Windows CI passed 320 application tests/284 subtests and 27 repository tests/21 subtests, plus EXE/installer and install/launch/uninstall smoke.
- HKO daily Day Pillar reference inventory is now 93 observations across six years: 2022 15, 2023 15, 2024 20, 2025 13, 2026 12, 2027 18. Still sampled, not full-year certification.
- Post-merge main Windows run #52782346513 is in progress.


## Fixed Zi-hour convention independently cross-checked — 30 December 2026

- PR #37 merged to main as ff321cb56bb722b541e336f83f4ce11a272a0dbc.
- HKO 2026 December daily labels 23 December 辛未 and 24 December 壬申 are now used to test 22:59, 23:00, 23:59, 00:00, 00:59 and 01:00.
- The test confirms the day changes at 23:00; 23:00–23:59 and 00:00–00:59 share the same effective BaZi day, and 01:00 remains on that effective date.
- PR #37 Windows CI passed 320 application tests/284 subtests and 28 repository tests/27 subtests, plus installer smoke. Post-merge main run #52783280683 is in progress.
- HKO day-pillar sample count is now 95 across 2022–2027; 2026 has 14 observations. Still sampled, not full-year certification.


## Full-year 2026 Day Pillar sequence test merged — 30 December 2026

- PR #39 merged to main as e4fe28aa7ea1e4e38abed2a91ff061f2124811cc.
- Adds 365 day-pillar assertions across all dates in 2026. Expected values are generated from the standard 60-day sexagenary cycle, anchored by the 12 independent HKO first-of-month labels; expected values are not generated by MyLuck's own day_pillar function.
- The external HKO sample remains 95 observations across six years; 2026 includes 14 unique HKO dates (12 month starts plus 23/24 December). The 365 checks are derived cycle-consistency assertions, not 365 independent HKO transcriptions.
- PR #39 Windows CI passed 320 application tests/284 subtests and 29 repository tests/392 subtests, plus EXE/installer smoke. Post-merge main run pending.
