# MyLuck — Windows Phase 1 Continuation Checkpoint

Checkpoint date: 2026-12-29
Repository: https://github.com/Bobbyteo/MyLuck
Checkpoint branch: `checkpoint/handoff-2026-12-29`
Purpose: continue Windows Phase 1 delivery without relying on chat history.

## User's active instruction
Complete the installable Windows application first. Keep iOS development on hold until the Windows Phase 1 application is functionally complete and accepted. Do not divert effort into iOS now.

## Locked product scope
- Phase 1: BaZi + Tong Shu only.
- User-facing categories: career/work, wealth/financial opportunities, relationships/social interactions, health/energy (non-medical), travel/important activities.
- Show individual system outputs, combined assessment, explanations and calculation confidence separately.
- Fixed Zi hour: one continuous 23:00–01:00 interval; effective BaZi day changes at 23:00. Both 23:00–23:59 and 00:00–00:59 use the same effective BaZi day.
- Keep Tong Shu civil almanac date separate from BaZi effective date. Historical Volume 9 selector-date basis remains unresolved despite the approved application convention in the research helper.
- Do not activate unverified Tong Shu values, hourly recommendations or unsupported forecast scores.
- Zi Wei Dou Shu remains Phase 3. Other Phase 2/3 systems are out of scope.

## Verified repository and build state
- Latest observed `main` head: `efca510e555ee9621626a6192d43152e2d67c604`; its change is a research-document clarification, not a new application-code change.
- Windows Build #98: https://github.com/Bobbyteo/MyLuck/actions/runs/51594034583
- Build #98 tested merge commit: `3e610056de0b928215240863c4acb7b78d0d74f8`.
- GitHub workflow job and logs were re-fetched. Confirmed: 304 application tests passed, 260 subtests passed, 5 research-helper tests passed, frontend syntax and Python compilation passed, standalone executable and frozen smoke test passed, Inno Setup installer built, install/launch smoke test/uninstall passed.
- Artifact: `my-luck-forecast-windows-dev`, ID `17770453372`, SHA-256 `4b50d10d2557c9cb89d1bd4986ee1e2e06506933e7741942259c56942c7db647`, expires 2027-01-07.
- This proves the historical development build/package pipeline worked. It is not a release candidate or evidence that the forecasts/data are complete or correct.
- PR #5 remains open, research-only, based on research branches. Head `a985f9040f0f8f435835fd116dff86da3b9196aa`; no associated `pull_request` workflow run was returned. It does not wire into the Windows app. Park it while Windows release work is prioritised; do not merge it into `main` as product code.

## Main blockers to Windows Phase 1 acceptance
1. Tong Shu: no real licensed/rights-cleared activity or hour ruleset is imported. Primary-source transcription, provenance/rights clearance, independent second-reader review and named reference fixtures remain outstanding. No production hourly signal is enabled.
2. BaZi: wider independent validation remains incomplete, including day-pillar fixtures, solar-term boundary accuracy, timezone/DST and historical birthplace handling, solar-time convention and ephemeris licensing.
3. Forecast: signals and overall scores remain fail-closed until the methodology, source data and aggregation policy are verified and approved.
4. Product acceptance: CI has tested install/build/launch/uninstall, but manual clean-Windows acceptance is outstanding for first run, profile creation/editing, daily/hourly results, local persistence across restarts, backup/restore, out-of-coverage handling, and data retention/uninstall behaviour.
5. Architecture: current production source/runtime integration points need a focused audit before accurate work estimates or implementation changes.

## Immediate next work
1. Audit the current production source tree, Windows packaging workflow and actual user-facing app paths.
2. Turn release blockers into a dependency-ordered Windows backlog, separating implementation tasks from methodology/licensing dependencies.
3. Complete safe Windows product work without fabricating missing Tong Shu content or changing the fixed Zi-hour rule.
4. Run fresh Windows CI and documented manual clean-machine acceptance.
5. Resume iOS only after Windows Phase 1 is complete and accepted.

## Progress reporting
Do not reuse old percentages. Recalculate Phase 1 completion and remaining time after the production-tree audit. Distinguish verified completion, estimates and blockers.

## Source-of-truth rule
Keep code, manifests, status and handoff notes in GitHub. At each meaningful milestone update `MANIFEST.md`, `PROJECT-STATUS.md` and a dated checkpoint. Do not claim code was changed or saved when only documentation was updated. Verify every commit and file after writing.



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


## Dependency-ordered release backlog added — 2026-12-29

Created [WINDOWS-PHASE1-RELEASE-BACKLOG.md](WINDOWS-PHASE1-RELEASE-BACKLOG.md) with five release gates and six dependency-linked work packages. Source/build architecture, independent BaZi validation and Tong Shu source transcription can proceed in parallel. Persistence/runtime audit requires the exact patched source tree; forecast aggregation must remain constrained by verified rules; clean Windows manual acceptance requires a reviewable installer.

### Additional audit observations
- Windows workflow: extracts Checkpoint 42 ZIP, applies `patches/apply_ci_fixes.py`, tests and packages the resulting tree. This is a verified maintainability/reproducibility concern, not proof of a broken build.
- `pyswisseph` is installed for testing then removed before packaging. Verify the shipped ephemeris provider/fallback and licensing; do not assume Swiss Ephemeris is included in the executable.
- Workflow triggers are `workflow_dispatch` and path-filtered `push`; there is no `pull_request` trigger. PR #6 therefore has not produced the requested source snapshot artifact. PR #6 remains temporary and must not be merged just to obtain a snapshot.
- The patch script includes HKO 2025 daily day-pillar and Jie fixtures, HKO 2026 all-12 Jie timestamp checks, and a DST standard-meridian correction/test. This is useful regression coverage, but multi-year independent day-pillar sampling, a second ephemeris and timezone/birthplace coverage remain open.
- No application source was changed. This checkpoint update and backlog are documentation-only.

### Next execution sequence
1. Obtain exact post-patch app source from a workflow artifact or another reviewable snapshot.
2. Audit the real runtime paths for ephemeris, localStorage/SQLite authority, local API binding, backup/restore and unsupported Tong Shu states.
3. Expand independent BaZi fixture coverage and continue Tong Shu primary scan transcription/rights review in parallel.
4. Implement only fixes supported by evidence, then run a fresh Windows build and clean-machine acceptance.

Do not publish an overall completion percentage or time estimate until the exact source tree and actual Phase 1 feature inventory have been audited.


## PR #5 isolated test execution and review — 2026-12-29

Fetched the exact PR #5 prototype files (rule engine, JSON importer, date helper and test module) and ran the eight tests in an isolated Python 3 runtime assembled from those files. Result: **8/8 passed**. This is an isolated reviewer run only, not GitHub Actions CI and not execution inside the full Windows app runtime. A review comment was added to PR #5 documenting the evidence and remaining limitations.

PR #5 remains open/research-only. No production integration or merge is approved. Review follow-ups: add malformed-input/boundary tests and strengthen provenance/rights evidence. The current `source_locator` field alone cannot establish source edition, second-reader transcription approval, commercial redistribution rights or selector-date correctness. The date helper expects the caller to supply the intended local wall-clock datetime; timezone conversion and historical birthplace handling remain upstream.


## Swiss Ephemeris licensing review — 2026-12-29

The official Astrodienst licensing page says Swiss Ephemeris users must select AGPL or the Professional License before distribution; the AGPL route requires the whole project to be AGPL or compatible, while the listed Professional License is CHF 700 for six years. The current `pyswisseph` repository LICENSE.txt is AGPL-3.0. This creates a real distribution gate: do not assume the core Swiss Ephemeris dual license automatically covers the third-party Python binding's own terms. Confirm the exact package/version and actual app usage, obtain rights-holder/qualified legal clarification, and verify the packaged app's fallback because the current workflow uninstalls pyswisseph before packaging. No license choice or purchase has been made.

Sources: https://www.astro.com/swisseph/swephinfo_e.htm ; https://github.com/astrorigin/pyswisseph/blob/master/LICENSE.txt


## CI pull-request trigger and Tong Shu evaluator test expansion — 2026-12-29

PR #11: https://github.com/Bobbyteo/MyLuck/pull/11 adds a `pull_request` trigger with the existing path filters, leaving `workflow_dispatch`, `push`, permissions and build steps intact. Workflow run 52336277978 was observed running on the PR. At checkpoint update time the Windows job had passed source extraction, patch application, Node/frontend checks and build-tool installation; the automated test suite was still in progress. Merge only after complete successful workflow and diff review.

PR #5 research branch now includes evaluator tests for fail-closed missing data, verification gating, priority resolution, conflict review, required/forbidden signals, NEITHER and validation errors. New evaluator tests have not yet run. No historic Tong Shu selector values or production integration were added.


## Source-level audit completed — 2026-12-29

Obtained the exact patched app tree from temporary audit PR #12 (source artifact #18066238484; SHA-256 `6d5eacd3dcf93483f687d9f5011a7773e298a207373ec9c9cc1b13b03fa01676`). Full report: [WINDOWS-SOURCE-AUDIT-2026-12-29.md](WINDOWS-SOURCE-AUDIT-2026-12-29.md).

Windows workflow run #129 passed all steps: 304 tests, 260 subtests, Python compile, frontend syntax, frozen EXE smoke, installer build and install/launch/uninstall smoke. Local source-only run passed 301 tests and 260 subtests after excluding the repository-level installer-config test because the source artifact intentionally omits `.github/workflows`; Node syntax and frontend backup tests passed.

Confirmed P0: UI profile/journal/backup remain in localStorage while the backend separately creates SQLite and exposes unconnected profile/journal/backup APIs with a different backup format. UI-created records are not covered by SQLite backup tests. Recommended SQLite single source of truth with one-time localStorage migration, deliberate per-user storage location and one backup format.

Other blockers: the production BaZi provider is the low-order Meeus-style implementation (not optional Swiss Ephemeris); sampled 2026 HKO residual reaches ~13m53s; birth-time accuracy/place metadata is collected but not used by the calculation request; Tong Shu production output is limited to Day Officers and branch descriptors; hourly UI field mapping is wrong. Full detail and remediation order are in the audit report.

PR #13 is the first targeted calculation correction: fix the 23:00 descriptor's stale day-branch input, widen the provisional Jie guard to 30 minutes with tests against published HKO times, and replace the self-referential 2022 Swiss test expectation with an HKO fixed timestamp. Earlier push run #139 failed on a patch-script syntax error; that was corrected. Latest PR run #140 has passed source extraction, patch application and frontend checks and is still progressing. Do not merge until full Windows CI passes.

PR #11 is merged after successful run #123. Temporary source-snapshot PRs #6 and #12 are closed after artifact retrieval. No application source changes from the audit have been merged.


## PR #13 merged and main build passed — 2026-12-29

PR #13 merged as `19c3d64d385ed6a728037457694383eb6648fe9c`. Fixes: 23:00 hourly branch-opposition descriptor now uses the hour's effective Day Branch; provisional Jie manual-review guard increased to 30 minutes; HKO 2026 all-12-Jie ±15-minute guard tests added; optional Swiss 2022 Li Chun regression now pins the date/time to HKO's published minute.

PR run #140 and main push run #141 both passed **306 tests, 284 subtests and 5 research-helper tests**, plus frontend syntax, compile, PyInstaller EXE smoke, installer build and install/launch/uninstall checks. Main artifact #18068246806 SHA-256 `31b56d7f759242946aefcae1141bb678769f4704c57060c18f7afca17a54ae32` expires 2027-01-11. The production solar-term provider remains estimated/provisional; the wider guard does not make it authoritative.

New work items: issues #14 (birth-time accuracy/birthplace inputs) and #15 (hourly UI field mapping); PR #16 ports the research-only Tong Shu rule prototype onto a clean mainline branch so its tests can run in Windows CI. No historical selector values or production integration are included.


## Additional parallel work completed — 2026-12-29

- Drafted the Phase 1 signal/aggregation policy and Tong Shu source transcription ledger; both are checkpoint documentation only and do not approve calculations or scores.
- Research-only PR #5 passed Windows workflow #132 and was merged into the research base branch only, not main.
- PR #17 targets the verified Home-screen hourly descriptor mapping defect. Run #155 caught a syntax error in the first implementation; patch matcher and newline handling have been corrected in the latest branch head, awaiting a fresh Windows run.


## Tong Shu research prototype merged; hourly UI fix in progress — 2026-12-29

PR #16 merged as `9fc8bfceb6ce3ed237305d8410d14f6447b69a2c`. Research-only evaluator/importer/date helper is now in `research/prototypes`; tests are run from repository-level `tests`. PR run #150 passed 306 app tests/284 subtests plus 25 prototype tests/6 subtests and the full Windows package/install pipeline. Main push run #156 passed the same suites and build/install checks. Artifact #18068237120 SHA-256 `2ea934e38264b87fe5274ee825d137f62a0ddeecdfdde7f1a355541bca55bc51`. Original PR #5 is closed as superseded. No historic selector values or production wiring were added.

PR #18 is the hourly diagnostic UI correction: render all 24 civil-clock rows and all 12 traditional double-hour periods using actual API fields, show effective BaZi date and explicitly label branch opposition as descriptive only. Initial CI failed due an async modifier and test newline escaping; the latest run #164 passed patch application, frontend syntax and Python tests and is progressing through packaging. Do not merge until complete.

P0 data architecture: [WINDOWS-DATA-MIGRATION-PLAN.md](WINDOWS-DATA-MIGRATION-PLAN.md) documents the proposed loss-safe localStorage-to-SQLite migration; no migration code yet.


## Hourly diagnostic UI correction merged — 2026-12-29

PR #18 merged as `40b8ef4796b1deb2dc1c690f57e78cc5f4971055`. The daily diagnostic now renders all 24 civil-clock descriptors and 12 traditional double-hour periods with correct API fields and effective BaZi dates; branch opposition is explicitly descriptive, not a favourable/unfavourable judgement. Synthetic Node renderer test passed; PR CI passed 306 app tests/284 subtests and 25 research tests/6 subtests plus complete EXE/installer/install/uninstall validation. Main push run is pending.


## Latest verified changes and active CI — 2026-12-29

Main commit #141 (`19c3d64d385ed6a728037457694383eb6648fe9c`) passed 306 tests + 284 subtests + 5 research-helper tests and all Windows packaging/install smoke steps. Dev artifact #18068246806 SHA-256 `31b56d7f759242946aefcae1141bb678769f4704c57060c18f7afca17a54ae32`. Current main advanced to `977f4634bb0ff9cdcdca2808cfd6d11e5be0953f` with a local data migration plan doc.

The hourly UI renderer is present on main in commit `40b8ef4796b1deb2dc1c690f57e78cc5f4971055`. Main run #174 failed only in the frontend VM test harness because its extracted snippet included the next function's `async ` prefix. PR #25 fixes the test boundary; run #203 passed patch application and frontend syntax and is running Python tests. Duplicate PRs #17/#21/#23 are closed.

PR #22 carries birth-time accuracy and location assumptions into BaZi reports. It compares approximate-time interval endpoints, flags unknown Hour Pillar as unestablished, and does not geocode or infer solar time. The initial CI was blocked by the same test harness bug; branch commit `a3810541586ec4f4b19cd75eb73db030b609e00d` fixes the test boundary. Run #198 is progressing; do not merge until complete Windows CI passes.

Research-only Tong Shu PR #5 passed workflow #132 and merged into the research base branch only (merge `54a1e8983a710fbc7f39de5ccc4e090a2a1d3beb`). Draft forecast signal policy, Tong Shu transcription ledger and Windows local-data migration plan are indexed in the manifest. No production Tong Shu selector values are approved; all scores remain disabled.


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


## BaZi birth-time context and fail-fast CI merged — 2026-12-29

PR #20 merged as `9baa8e3a42aa709b522351680136b04d8ee19f66`: report now carries birth-time accuracy and birthplace metadata, qualifies day/hour pillars for approximate/unknown time, flags possible Zi rollover uncertainty, states that birthplace is not used to infer timezone/longitude, and defaults accuracy to Unknown. PR run #201 logs confirmed 313 app tests/284 subtests and 25 repo tests/6 subtests passed, plus EXE/installer/install/uninstall checks.

PR #26 merged as `204b8694de189593cab7cdfee26a00b7e1b098f3`: each pytest suite now checks `$LASTEXITCODE` immediately, preventing masked failures. Branch run #210 passed 313 app tests/284 subtests and 25 repo tests/6 subtests, plus packaging/install checks. Main push run #216 is in progress.

Earlier main run #174 failed because the hourly renderer test included the async loader prefix; PR #20 corrected the test extraction. The first PR #20 run's five fixture failures were masked by the old workflow; the later run #201 logs were inspected and both suites passed. Fail-fast is now merged.

Remaining P0: localStorage/SQLite split-brain migration, provisional low-order solar-term provider, and incomplete production Tong Shu data/rules.


## Default-branch fail-fast CI verified; storage API foundation in progress — 2026-12-29

Main run #216 on `204b8694de189593cab7cdfee26a00b7e1b098f3` passed with fail-fast enabled: 313 app tests/284 subtests, 25 repo tests/6 subtests, frontend checks, Python compile, frozen EXE, installer and install/launch/uninstall. Artifact #18070935275 SHA-256 `a67201c955136bf8a6a19262da1937476fb88c2e546dedb17f82f5bb29d78dbd` expires 2027-01-11.

PR #28 adds backend-only transactional/idempotent legacy browser-data migration, conflict refusal if SQLite is already populated, storage status and profile/journal DELETE endpoints. Windows CI is running. UI still uses localStorage; full API integration and read-back verification remain the next storage work.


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
