# Windows Phase 1 Release Backlog — Dependency-Ordered

Status date: 2026-12-29
Scope: Windows installable Phase 1 only (BaZi + Tong Shu). iOS remains paused.
This is a planning and audit artifact; listed work is not claimed complete.

## Release gates (must all pass)

1. **Reproducible source and build**
   - Establish the exact source tree used by the Windows build and a durable, reviewable source-of-truth layout.
   - Keep Checkpoint 42 archive immutable while migrating or extracting source, if migration is chosen.
   - Make CI run on pull requests affecting app source, tests, patches or build workflow.
   - Produce a clean, versioned Windows installer from a reviewed commit; record SHA-256 and build run.
2. **BaZi calculation validation**
   - Confirm the fixed 23:00–01:00 Zi convention end-to-end: effective day changes at 23:00; 23:00–00:59 is one effective BaZi day; 01:00 begins the next earthly-branch hour.
   - Independently validate day-pillar fixtures across a broad multi-year sample, Li Chun/year rollover and all month-changing Jie boundaries.
   - Validate exact solar-term instants against a second independent ephemeris/reference, timezone conversions and boundary behaviour.
   - Validate birthplace coordinates, IANA timezone history/DST and the declared civil/local-mean/apparent-solar-time convention.
   - Resolve Swiss Ephemeris redistribution/licensing and verify the packaged runtime's actual provider/fallback. The current workflow installs pyswisseph for tests and uninstalls it before packaging; do not assume the executable includes it.
3. **Tong Shu source and rules validation**
   - Collate the selected Qing Xie Ji Volume 9/10/11 source family against primary scans and record exact frame/page references.
   - Complete a diplomatic transcription with a second independent reader; resolve ambiguous rows/columns before encoding.
   - Document the source edition, rights and explicit commercial redistribution permission for every bundled data asset.
   - Verify the distinction between Tong Shu civil date and BaZi effective date. The research helper's approved Option A is an application convention, not proof of historical Volume 9 practice.
   - Implement only selectors supported by approved transcription and independent fixtures. Keep unknown, missing, out-of-coverage and unreviewed rules UNCLASSIFIED.
   - Keep hourly recommendations disabled until the hourly source, date convention, selector definitions and precedence are independently verified.
4. **Forecast policy and UI**
   - Approve category-to-source mapping for career/work, wealth, relationships/social, health/energy (non-medical), and travel/important activities.
   - Keep BaZi and Tong Shu results separately visible and explainable; distinguish evidence quality from favourable/unfavourable interpretation.
   - Define conflicts, missing data, coverage limits and source precedence before any combined assessment.
   - Do not publish probabilities or numeric luck scores without a validated, documented basis. Keep unsupported signals fail-closed.
5. **Windows product and data acceptance**
   - Resolve browser localStorage versus SQLite LocalStore authority; eliminate split-brain and stale-data risks.
   - Verify profile/history persistence, schema migration, backup/restore, malformed import rejection and uninstall data-retention disclosure.
   - Verify local API binds only to loopback, offline operation and privacy/network behaviour.
   - Execute the manual acceptance plan on a clean Windows environment, including first install, first run, profile workflow, Zi-hour fixtures, Tong Shu unavailable states, restart, backup/restore, upgrade and uninstall.
   - Record environment, installer hash, actual results, screenshots/logs where appropriate, defects and retest evidence.

## Dependency order and parallel work

| Work package | Can proceed now? | Depends on | Exit evidence |
|---|---|---|---|
| A. Build/source architecture | Yes | Repository source access | Exact patched source snapshot; reviewed source-of-truth decision; reproducible CI |
| B. BaZi external validation | Yes | Rights-cleared reference material | Versioned fixtures, provenance, second-review record, passing tests |
| C. Tong Shu primary-source transcription | Yes | Scan access and rights review | Diplomatic transcription, scan references, rights record, independent sign-off |
| D. Persistence/runtime audit | Partly | Exact application source snapshot | Authoritative storage design, API/data-flow map, tests |
| E. Forecast aggregation policy | Partly | Approved BaZi/Tong Shu rule inventory | Signed-off policy and fail-closed test cases |
| F. Windows manual acceptance | Prepare now; execute later | Release-candidate installer and test machine | Completed acceptance record with defects closed |

A, B and C can proceed in parallel. D can prepare its test matrix now but requires the actual source tree for a reliable implementation audit. E can define policy boundaries now but must not invent missing source signals. F is prepared in `WINDOWS-MANUAL-ACCEPTANCE.md`; execution is gated on a reviewable installer.

## Verified findings from the current audit

- `.github/workflows/windows-build.yml` extracts `my-luck-forecast-checkpoint-42.zip`, applies `patches/apply_ci_fixes.py`, runs tests, packages with PyInstaller, builds an Inno Setup installer, then performs install/launch-self-test/uninstall checks.
- The workflow currently declares `workflow_dispatch` and path-filtered `push`, but no `pull_request` trigger. PR changes therefore do not automatically run this Windows workflow.
- The workflow installs `pyswisseph` before tests and uninstalls it before packaging. The packaged runtime provider and fallback need explicit audit; licensing remains open.
- Build #98 previously passed its automated test/build/install smoke checks, but that historical development artifact is not a release acceptance.
- The patch script contains the fixed Zi-hour implementation and boundary regression fixtures. These are regression checks, not independent proof of all traditional or astronomical conventions.
- The BaZi baseline records independent HKO samples, including 13 daily 2025 day-pillar entries, 2025 Jie-date/time comparisons and 2026 Jie-time comparisons. This is useful but remains limited in year coverage and independent ephemeris diversity.
- Tong Shu Volume 9/10/11 remains a research candidate. No selector cell values are approved for production, and hourly signals remain disabled.

## Immediate next actions

1. Obtain the exact post-patch source tree from a workflow run or another reviewable repository snapshot. PR #6 is a temporary draft attempt; its source artifact has not been produced because the current workflow does not run on PR events. Do not merge PR #6 as a workaround.
2. Audit the exact app runtime for BaZi provider selection, persistence data flow, local API binding, backup/restore and user-visible unsupported states.
3. Expand and independently review BaZi fixtures without deriving expected values from the production engine.
4. Continue primary scan transcription and rights clearance for Tong Shu; do not import third-party OCR or unlicensed tables.
5. Once the above evidence exists, implement the highest-priority safe Windows product fixes, run a fresh CI build, then execute clean-machine acceptance.

## Progress reporting rule

Do not assign an overall percentage or delivery date until the exact app source tree and feature inventory have been audited. Report verified completed work, in-progress work, blockers and estimates separately. A passing CI package job is one completed engineering gate, not a proxy for total Phase 1 completion.


## Ephemeris licensing gate — checked 2026-12-29

The official Swiss Ephemeris licensing page states that developers must choose AGPL or the Swiss Ephemeris Professional License before distributing software that contains Swiss Ephemeris. The AGPL path requires the whole software project to be AGPL or compatible; the professional license is listed at CHF 700 for six years. Source: https://www.astro.com/swisseph/swephinfo_e.htm

The `pyswisseph` repository's published `LICENSE.txt` is AGPL-3.0: https://github.com/astrorigin/pyswisseph/blob/master/LICENSE.txt. Do not assume that the core Swiss Ephemeris dual-license terms automatically resolve the separate Python binding's licensing. Confirm the exact package/version and obtain written clarification from the relevant rights holder or qualified counsel before bundling or distributing it.

Current build workflow installs `pyswisseph` for tests, then uninstalls it before packaging. First establish whether any production BaZi code imports or relies on it, what fallback is used in the frozen app, and whether that fallback meets the accuracy requirements. No license choice or purchase has been made.


## Source-level audit results added — 2026-12-29

See [WINDOWS-SOURCE-AUDIT-2026-12-29.md](WINDOWS-SOURCE-AUDIT-2026-12-29.md) for the full exact-source findings. The source artifact was retrieved from successful Windows workflow run #129; artifact #18066238484, SHA-256 `6d5eacd3dcf93483f687d9f5011a7773e298a207373ec9c9cc1b13b03fa01676`.

The audit confirms a P0 split-brain storage issue: UI profile/journal/backup are localStorage-based; SQLite is separately initialised and its profile/journal/backup APIs are not called by the UI. Backup schemas differ. The first implementation priority should be a single SQLite source of truth, explicit per-user storage path, verified localStorage migration and one shared backup format.

Additional P0: current production BaZi uses the low-order Meeus-style solar-term provider; the optional Swiss adapter is not the default and pyswisseph is removed before packaging. The sampled 2026 HKO Jie residual reaches about 13m53s. PR #13 proposes a 30-minute conservative review guard, tests against published HKO boundaries and a Zi-hour branch descriptor correction; it remains pending full CI. Birth-time accuracy/place metadata is collected but not sent into the calculation request. Production Tong Shu is limited to Day Officers/basic branch descriptors; no activity/hour rules are integrated.

CI run #129 passed all Windows build/install smoke steps. This validates the development build pipeline, not product acceptance. Overall completion percentage remains withheld until these P0 workstreams and the actual Phase 1 acceptance are closed.


## Recent completed remediations — 2026-12-29

- PR #18: hourly diagnostic UI now displays actual API descriptors for all 24 clock hours and 12 traditional double-hours, including effective BaZi dates; branch opposition is descriptive only.
- PR #20: birth-time accuracy and birthplace metadata now flow into BaZi reports; uncertainty is qualified, Unknown is the default, and no timezone/longitude is inferred from birthplace.
- PR #26: Windows CI now fails immediately if either Python test suite returns non-zero, preventing false-green builds.

Validation: PR #20 run #201 and PR #26 run #210 each passed 313 app tests/284 subtests, 25 repository tests/6 subtests, frontend checks, EXE/installer build and install/launch/uninstall smoke tests. Main run #216 is pending final verification.

Remaining P0 work is unchanged: unify localStorage/SQLite and implement loss-safe migration; replace or validate the provisional solar-term provider; complete rights-cleared Tong Shu source transcription and production selector rules; then perform clean Windows manual acceptance.


## Verified status correction — 2026-12-29

The earlier notes above are historical snapshots and several items have since been resolved or updated:

- Main run #216 on `204b8694de189593cab7cdfee26a00b7e1b098f3` **passed**: 313 application tests/284 subtests, 25 repository tests/6 subtests, frontend checks, compile, frozen EXE, installer and install/launch/uninstall. Main HEAD `4a0e51a714e95f8c6a69ea8252489949e8e433c5` is documentation-only after that build.
- Birth-time accuracy/birthplace disclosure is now implemented on main via PR #20, with Unknown as the safe default; PR run #201 passed. Issue #14 is closed. Do not continue the older PR #27 follow-up; it was closed as redundant.
- Hourly diagnostic UI remediation is merged and verified in main Build #208; issue #15 is closed. It is a presentation fix only and does not add historical Tong Shu auspicious-hour rules.
- Fail-fast test execution is merged via PR #26 and verified by main run #216.
- PR #28 is the active backend-only storage migration foundation: transaction/idempotence, conflict refusal if SQLite already contains data, migration status and profile/journal deletion endpoints. Latest PR run #269 is in progress on commit `5e5f5c4d10626a64042eb6c1d907730c5c99d8bf`. It is not merged; UI migration/read-back verification and single-store CRUD remain outstanding.
- The Tong Shu scan ledger now records that NDL PID `2574123` is fascicle [5] (111-page mirror) and that its exact Volume 9 page mapping remains unverified. Do not treat earlier 105-page / frames 35–39 notes as confirmed.
- HKO's official Gan-Zhi reference confirms Zi hour 23:00–01:00 and the hour-stem mapping; it does not override the user's fixed 23:00 effective-day rule.
- Astrodienst's Swiss Ephemeris 3 dual-license requirements and the separate `pyswisseph` AGPL-3.0 binding terms remain an explicit legal/architecture gate before any bundling or distribution. The test dependency uninstall is not a license clearance.

### Current release gates

1. Complete PR #28 CI and merge only after all fail-fast tests and Windows packaging checks pass.
2. Implement UI migration with backup, conflict handling, read-back verification, no automatic localStorage deletion and one authoritative SQLite store.
3. Complete multi-year BaZi day/Jie validation, second ephemeris comparison, timezone/DST and solar-time handling; settle the ephemeris/binding license.
4. Complete rights-cleared Volume 9/10/11 transcription, exact scan page mapping, independent second-reader review and selector fixtures. Keep hourly activity recommendations disabled.
5. Approve no forecast scores or category weights until the draft signal policy's evidence gates are met.
6. Complete the Windows manual acceptance plan on a clean Windows account.

Do not publish an overall completion percentage or ETA while these release gates remain open. Build success is not product acceptance.


## Storage follow-up update — 2026-12-29

- PR #28 has been merged to main as a8026817ed223540e44cf3541ee52db47ce05eb0; main Build #274 passed the complete Windows pipeline and installer smoke tests. Artifact #18070054186 SHA-256 6582be4703d351449389221274ca0b72c2adc7e12d0e4fe690c5ab7eb7324da5.
- PR #30 is now the active draft UI migration PR. It applies the SQLite UI adapter and tests for data mapping/read-back. The first run exposed test harness issues (existing backup test helper scope and cross-realm array comparison); those have been corrected. Frontend syntax and migration mapping tests pass; the full Windows run is still pending.
- The UI change leaves legacy browser storage intact, asks before choosing between conflicting stores, and uses read-only recovery if migration cannot be verified. Do not merge until the latest full PR run passes.
- After merge, clean Windows upgrade tests using existing WebView2 data, conflict recovery and backup/restore remain required.
