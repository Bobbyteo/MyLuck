# BaZi Solar-Term Ephemeris Candidate Evaluation — Phase 1

**Status:** Candidate assessment only. No provider is approved for production and no current calculation output changes as a result of this document.

## Executive finding

Ephetron is a promising independent implementation candidate for validating MyLuck's current low-order Meeus-style solar-term provider. It is Apache-2.0 licensed, uses public-domain NASA JPL DE440s data by default, exposes an apparent geocentric Sun position in the true ecliptic/equinox of date, and documents comparisons against JPL Horizons and an independent jplephem + pyerfa computation.

This is not yet an adoption recommendation. The project is relatively new (documentation reports v0.2.0), the Python package requires Python 3.11+, and its default DE440s kernel is approximately 32 MB and downloads on first use. MyLuck's Windows product must work offline, so any integration would need a pinned kernel bundled with the installer or a verified offline loading path. A packaged dependency, kernel provenance, licence notices, wheel availability and PyInstaller compatibility must all be tested.

## Candidate facts to verify

- Project: https://github.com/ephetron/ephetron
- Documentation: https://ephetron.org/docs/
- Current docs are built from Ephetron v0.2.0.
- Licence: Apache-2.0; the docs identify ERFA-derived routines under BSD-3-Clause and JPL planetary data as public domain.
- Default kernel: DE440s, coverage 1849–2150, approximately 32 MB, downloaded and SHA-256 checked on first Python use.
- Python: 3.11 or later; documented dependencies are NumPy and truststore.
- Position API: geocentric apparent position; default frame is true ecliptic/equinox of date. The solar longitude can be solved for the 15-degree crossings used for solar terms.
- Time support: UTC, TAI, TT, TDB and UT1 are represented explicitly; the library documents leap-second and ΔT models.
- Published validation: JPL Horizons comparisons and independent jplephem + pyerfa calculations. This is a project claim to reproduce and inspect, not a substitute for MyLuck's own validation.

## Why it is a candidate, not an automatic replacement

1. It is a separate numerical implementation from MyLuck's Meeus-style provider, useful for independent code-path comparison.
2. It uses the same JPL DE440s reference ephemeris that can be audited against HKO published event times; it is not an independent observational authority by itself.
3. Its time-scale, apparent-place and true-ecliptic conventions must be checked against the exact convention expected for BaZi Jie instants.
4. A default first-run network download is unacceptable for the offline Windows release unless the kernel is bundled and checksum-verified.
5. The minimum Python version, native Rust wheel, PyInstaller bundling, installer size and offline behaviour need to be checked against the actual project build environment.
6. The source, data and notices need a complete software bill of materials and redistribution review before inclusion.

## Proposed evaluation protocol

- Pin an exact Ephetron release and source commit; archive package metadata, wheel hashes, LICENSE, NOTICE and dependency licences.
- Obtain the exact DE440s BSP kernel, record its upstream URL, size and SHA-256, and bundle it only in an isolated experimental build.
- Run a standalone prototype that solves apparent geocentric solar longitude crossings at 15-degree intervals, with explicit time-scale conversion and no silent fallback.
- Compare 2023–2026 all 12 Jie instants against HKO published HKT timestamps and record signed residuals in seconds.
- Expand comparisons over 1900–2100 using a second independent reference where rights and access permit; keep the HKO event tables as separate validation fixtures.
- Test the solar-term transition at before/at/after instants and verify MyLuck's year/month pillar boundary mapping independently of the ephemeris.
- Test leap-second/time-scale conversion, date coverage limits, offline startup, missing/corrupt kernel handling and reproducible output.
- Build and run the frozen Windows executable and installer with the kernel present; verify no first-run network access is required.
- Compare against the current production provider and report residual distributions; do not tune the existing provider to force agreement.

## Acceptance gates

- Exact conventions and model versions documented.
- All HKO reference fixtures pass within a tolerance justified by the source's published precision.
- Independent reviewer reproduces a sample of crossings and verifies the time-scale handling.
- No hidden network dependency; missing kernel fails clearly rather than silently substituting another model.
- Windows packaging, offline operation, installer/uninstaller and licence notices pass.
- The project owner records a licensing and redistribution decision.

Until these gates pass, the current provider remains provisional and the existing conservative near-boundary review guard remains in force. This candidate assessment does not authorise personalised scoring or an accuracy claim.


## 30 December 2026 — Ephetron Windows research spike

Draft PR #33 adds a separate Windows workflow to install Ephetron 0.2.0, download/verify DE440s, solve all 12 2026 Jie crossings and compare signed residuals with HKO's published HKT times:
https://github.com/Bobbyteo/MyLuck/pull/33

The first run successfully installed the Windows CPython 3.11 wheel, NumPy and truststore, but the probe failed before calculation because the runner did not have the IANA timezone database for ZoneInfo("Asia/Hong_Kong"). The probe was corrected to use HKO's fixed UTC+8 offset (HKT has no daylight-saving transitions); new Windows research and full-build runs are in progress. No Ephetron calculation result is available yet and no production dependency is approved.


## 30 December 2026 — first successful Ephetron/HKO comparison

The corrected Windows research workflow passed on commit c19fab114f82bfe92e0b0bdb96d6a970a003667e, run #52777842344. Ephetron 0.2.0 installed from its CPython 3.11 Windows wheel, initialized DE440s and solved all 12 month-changing Jie crossings for 2026.

**Observed maximum absolute residual: 28.53 seconds** against HKO's published minute-resolution HKT timestamps (大雪). All 12 signed residuals are recorded in research/ephetron_hko_2026_results.csv in PR #33. The results are within the ±30-second interval implied by nearest-minute rounding for every one of the 12 HKO values.

The first research attempt failed because the Windows runner lacked IANA tzdata; HKT was changed to a fixed UTC+8 timezone. The next attempt exposed a Windows console code-page failure on the Greek delta character in Ephetron's model report; stdout is now explicitly UTF-8. The successful run includes both corrections.

Interpretation and limits:
- This is a different calculation implementation using JPL DE440s and a separate HKO published event-time reference. It is a strong cross-check candidate for solar-term instants.
- HKO times are minute-rounded; these residuals do not establish sub-second accuracy or a universal tolerance.
- The candidate still needs reproducible pinned-kernel checksum evidence, offline Windows packaging, installer size/licence notice review, and historical-time/ΔT/timezone tests.
- It does not validate daily day-pillar arithmetic, school-specific BaZi rules or Zi-hour rollover.
- No production provider switch is authorised yet.

PR #33: https://github.com/Bobbyteo/MyLuck/pull/33


## 30 December 2026 — two-year comparison and offline Windows packaging passed

The latest isolated research workflow (run #52778987444, commit e210bb3c6266bd9503b86e322b0cccab6309a6f9) passed:
- 15 Jie crossings compared against HKO published HKT times: three exact-time observations in 2025 and all 12 month-changing Jie terms in 2026.
- Maximum absolute residual: 28.53 seconds (大雪, 2026). HKO times are minute-rounded; this is a strong cross-check, not sub-second ground truth.
- A Sun-only DE440s subset covering 1899–2101 was generated for 1900–2100 app dates. Size: 8,920,064 bytes. SHA-256: 355f26037306b570bce8d204cae24192eb3bbc35bd22426d2589e274ec8891ad.
- Explicit-path Ephemeris loading passed after the downloader was replaced with a function that raises, proving the local-kernel path did not invoke the downloader.
- PyInstaller 6.22.3 built a one-file Windows smoke executable with the kernel bundled; it ran successfully and emitted OFFLINE_EPHEMERON_OK.
- Artifact #18252677205 (ephemeris CSV, offline kernel and frozen executable) is 37,900,580 bytes and expires 2027-01-29.

This materially reduces the offline packaging concern for a Phase 1 solar-only implementation: the tested Sun-only kernel is about 8.9 MB rather than the full 32.7 MB DE440s. It remains a prototype, not production integration. The actual MyLuck application/installer still needs its own packaging and offline migration tests, pinned provenance, licence notice review and historical/time-scale validation. No production provider switch is authorised.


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


## 30 December 2026 — direct comparison with current production provider

PR #38 loads the current production Meeus provider from the same source snapshot and compares it side-by-side with Ephetron against the same 39 HKO-published Jie timestamps across 2023–2026 (12 in 2023, 12 in 2024, 3 in 2025, 12 in 2026).

First successful 39-point result (run #52783119529):
- **Ephetron 0.2.0 / DE440s:** 39/39 observations within 60 seconds of HKO's minute-rounded times; maximum absolute residual 28.53 seconds; mean signed residual −0.97 seconds; median absolute residual 14.44 seconds.
- **Current production Meeus provider:** maximum absolute residual 833.50 seconds (13 minutes 53.5 seconds); mean signed residual −317.36 seconds (about 5 minutes 17 seconds early); median absolute residual 313.35 seconds; only 3/39 observations within 60 seconds.

The 39-row paired comparison is committed in PR #38 at research/ephetron_hko_2023_2026_results.csv. The first successful run uploaded the older 15-row CSV because the artifact path had not been updated; the workflow path was corrected and a new run is validating the 39-row artifact.

Interpretation:
- This is a strong reason to prototype Ephetron as the preferred solar-term provider for Phase 1, subject to remaining checks.
- The existing 20-minute manual-verification guard is still retained. The observed production-provider maximum error is under 14 minutes, but the app must not silently classify births near a Jie boundary as certain.
- HKO event times are rounded to the nearest minute, so these results do not prove sub-second accuracy.
- Ephetron uses a different implementation and DE440s kernel, while HKO is a separate published reference; this is a meaningful cross-check but not fully independent observational data.
- No production provider switch or reduction of the 20-minute guard is authorised until historical dates, ΔT/time scales, timezone conversions, supported date range, source/kernel licensing, pinned checksum, PyInstaller integration into the real app and manual Windows acceptance are complete.

PR #38: https://github.com/Bobbyteo/MyLuck/pull/38
