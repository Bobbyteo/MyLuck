# BaZi Validation Baseline — 23 December 2026

## Purpose and status

This document records the first hard-coded regression fixtures added after the fixed Zi-hour convention was enforced. It is a calculation regression baseline, **not** an independent certification of the BaZi engine. Phase 1 remains NOT RELEASE READY.

## Fixed Zi-hour convention

- Zi hour (子时) is 23:00–01:00.
- The BaZi day changes at 23:00 on the previous civil date.
- The 00:00–00:59 portion continues the same effective BaZi day.
- The Hour Pillar stem at 23:00 is derived from the newly effective Day Pillar.
- This is fixed and non-configurable in Phase 1.

## Hard-coded cycle arithmetic fixtures

The new test module `tests/test_bazi_boundary_fixtures.py` is generated from `patches/apply_ci_fixes.py` during the Windows build. It checks these expected labels directly:

| Civil date/time | Expected Day Pillar | Expected Hour Pillar |
|---|---|---|
| 2000-01-07 12:00 | 甲子 | — |
| 2000-01-08 12:00 | 乙丑 | — |
| 1990-01-01 12:00 | 丙寅 | — |
| 2024-02-09 12:00 | 癸卯 | — |
| 2024-02-10 12:00 | 甲辰 | — |
| 2026-12-23 22:59 | 辛未 | 丁亥 |
| 2026-12-23 23:00 | 壬申 | 庚子 |
| 2026-12-23 23:59 | 壬申 | 庚子 |
| 2026-12-24 00:00 | 壬申 | 庚子 |
| 2026-12-24 00:59 | 壬申 | 庚子 |
| 2026-12-24 01:00 | 壬申 | 辛丑 |

The test also checks selected year/month pillar formula fixtures (1984 = 甲子 year; 2024 = 甲辰 year; 甲 year 寅 month = 丙寅; 甲 year 丑 month = 丁丑).

These expected values are hard-coded rather than calculated by calling the production helper functions. The day-pillar fixtures still rely on the project's declared 2000-01-07 = 甲子 anchor; an independent published almanac comparison for a wider sample remains required.

## Independent Day Pillar reference observations

The new `tests/test_hko_2025_day_pillar_fixtures.py` compares the engine's Day Pillar labels against **13 daily 干支 entries** printed in the HKO 2025 Almanac:
- 1–8 February 2025 (eight consecutive dates, including the Li Chun date).
- 1 and 7 August 2025.
- 1 October 2025.
- 29 and 30 November 2025.

All 13 expected labels match the engine in local test execution. The published HKO calendar cells are independent of the engine's 2000-01-07 = 甲子 arithmetic anchor. This is an initial cross-check, not a comprehensive validation across centuries, leap-year edge cases, or all historical calendar conventions.

Reference: HKO Almanac 2025, daily calendar entries:
- February 2025 entries: https://my.weather.gov.hk/en/gts/astron2025/files/HKO_almanac_2025.pdf#page=7
- August 2025 entries: https://my.weather.gov.hk/en/gts/astron2025/files/HKO_almanac_2025.pdf#page=15
- October–December 2025 entries: https://my.weather.gov.hk/en/gts/astron2025/files/HKO_almanac_2025.pdf#page=17

## Independent solar-term reference observations

The Hong Kong Observatory (HKO) publishes annual almanacs with solar-term dates and times. Its 2025 almanac records:
- 立春: 3 February 2025, 22:10 Hong Kong time.
- 清明: 4 April 2025, 20:49 Hong Kong time.
- 立秋: 7 August 2025, 13:52 Hong Kong time.

The new `tests/test_hko_2025_jie_fixtures.py` fixture compares the estimated provider against HKO's 2025 Gregorian-Lunar Conversion Table for the local Gregorian date of **all 12 month-changing Jie terms**. All 12 dates match.

The same test compares three exact HKO Almanac timestamps:
- 立春: 3 February 2025, 22:10 HKT — model 2 minutes 34 seconds early (within 3-minute fixture tolerance).
- 清明: 4 April 2025, 20:49 HKT — model 8 minutes 14 seconds early (within 10-minute fixture tolerance).
- 立秋: 7 August 2025, 13:52 HKT — model 1 minute 08 seconds late (within 2-minute fixture tolerance).

This is a useful independent date-level check across the full Jie cycle for one year, but not yet multi-year time-of-day validation.

The second set, `tests/test_hko_2026_jie_times.py`, compares **all 12 exact 2026 HKT Jie timestamps** published by HKO's Date and Time of the 24 Solar Terms table. The largest observed difference is approximately **13 minutes 54 seconds** (立夏, 5 May 2026). The other sampled deviations also show that the low-order model is systematically early in these 2026 fixtures.

As a result, the default manual-verification guard has been widened from 10 to **20 minutes**. A chart within this window of a Jie boundary is flagged for manual verification. This is a conservative mitigation based on the 2025–2026 observations, not proof that the provider's maximum error is bounded by 14 minutes for all years. The provider remains provisional and near-boundary charts must not be presented as certain.

HKO reference material:
- 2025 Almanac index and contents: https://www.hko.gov.hk/en/gts/astron2025/almanac2025_index.htm
- HKO 2025 Gregorian-Lunar Calendar Conversion Table (all 24 solar-term dates): https://my.weather.gov.hk/en/gts/time/calendar/pdf/files/2025e.pdf
- 2025 Almanac PDF (February 立春): https://my.weather.gov.hk/en/gts/astron2025/files/HKO_almanac_2025.pdf#page=7
- 2025 Almanac PDF (April 清明): https://my.weather.gov.hk/en/gts/astron2025/files/HKO_almanac_2025.pdf#page=10
- 2025 Almanac PDF (August 立秋): https://my.weather.gov.hk/en/gts/astron2025/files/HKO_almanac_2025.pdf#page=15
- HKO 2026 Date and Time of the 24 Solar Terms (the 12 exact HKT Jie observations): https://www.weather.gov.hk/en/gts/astronomy/Solar_Term.htm
- HKO states its solar-term astronomical data are calculated based on data from the UK Hydrographic Office's Nautical Almanac Office and the US Naval Observatory: https://www.weather.gov.hk/tc/gts/astronomy/Solar_Term.htm

## Remaining validation gates

1. Expand HKO/independent almanac comparisons beyond the 2025 date and 2026 timestamp fixtures, including older years and an independent second ephemeris.
2. Compare solar-term instants against a second independent ephemeris/reference, documenting timescale and time-zone conversions.
3. Verify Li Chun year rollover and each Jie month rollover immediately before/at/after the event, including local civil dates that differ from UTC.
4. Expand the HKO Day Pillar comparison from the 13 sampled 2025 dates to a broad multi-year sample, including leap years and dates before/after Zi-hour boundaries.
5. Validate historical IANA timezone transitions and birthplace coordinate handling.
6. Verify local mean/apparent solar-time calculations against authoritative examples and keep the selected school convention explicit.
7. Resolve Swiss Ephemeris redistribution/licensing before bundling it in the Windows/iOS product.

## Important limitation

Passing regression tests proves that the implementation reproduces these expected fixtures. It does not prove that a BaZi school convention is universally accepted, that all astronomical boundary instants are accurate, or that traditional interpretations predict real-world outcomes.


## Expanded independent Day Pillar observations — HKO 2024

A second annual sample has been added in `tests/test_hko_2024_day_pillar_fixtures.py`, with **20 daily 干支 observations** transcribed from HKO Almanac 2024:
- 1–4 January 2024.
- 17–24 March 2024.
- 7–11 July 2024 and 28–30 July 2024.

These fixtures broaden the external comparison from 13 observations in 2025 to 33 observations across 2024–2025. They remain a sparse sample rather than a continuous year-long validation. The 2024 HKO Almanac January, March and July monthly calendar pages are the source of the expected daily labels.

Reference: HKO Almanac 2024:
- January calendar: https://my.weather.gov.hk/en/gts/astron2024/files/HKO_almanac_2024.pdf#page=6
- March calendar: https://my.weather.gov.hk/en/gts/astron2024/files/HKO_almanac_2024.pdf#page=8
- July calendar: https://my.weather.gov.hk/en/gts/astron2024/files/HKO_almanac_2024.pdf#page=12


## Expanded independent Day Pillar observations — HKO 2023

A third annual sample has been added in `tests/test_hko_2023_day_pillar_fixtures.py`, containing **15 consecutive daily 干支 observations** from 1–15 December 2023 in the HKO Almanac. Combined with the 20 observations from 2024 and 13 from 2025, the baseline now contains **48 independent published daily labels across three calendar years**. The 2023 observations provide a continuous 15-day sequence; the 2024 and 2025 samples remain distributed across their respective years.

Reference: HKO Almanac 2023 December calendar:
- https://www.weather.gov.hk/en/gts/astron2023/files/HKO_almanac_2023.pdf#page=20


### Correction after independent source cross-check — 23 December 2026

The first CI run for the 2024 sample exposed eight transcription errors in the July expected labels. The engine output was independently checked against the HKO's own 2024 Almanac July table and monthly calendar. The fixture has been corrected to the published sequence:
- 7–11 July: 壬申, 癸酉, 甲戌, 乙亥, 丙子.
- 28–30 July: 癸巳, 甲午, 乙未.

This was a fixture transcription error, not evidence of a calculation defect. The correction is based on HKO's published daily 干支 entries, not on copying the engine output. The affected test remains a genuine independent comparison.

Sources:
- HKO Almanac July 2024, daily entries: https://www.hko.gov.hk/en/gts/astron2024/files/HKO_almanac_2024.pdf#page=14
- HKO July 2024 calendar: https://www.weather.gov.hk/en/gts/astron2024/files/2024cal07.pdf


## Expanded independent Day Pillar observations — HKO 2027

A fourth annual sample has been added in `tests/test_hko_2027_day_pillar_fixtures.py`, containing **15 consecutive daily 干支 observations** from 1–15 March 2027, transcribed from the HKO Almanac 2027 March calendar. The baseline now contains **63 independent published daily labels across four calendar years (2023–2027)**: 15 from 2023, 20 from 2024, 13 from 2025, and 15 from 2027. The samples are deliberately described as sparse/partial annual coverage, not full-year validation.

Reference: HKO Almanac 2027, March daily calendar:
- https://www.hko.gov.hk/en/gts/astron2027/files/HKO_almanac_2027.pdf#page=8


## HKO 2024 all-12-Jie exact-time comparison — 24 December 2026

Added `tests/test_hko_2024_jie_times.py` using all twelve month-changing Jie timestamps from the Hong Kong Observatory Almanac 2024. The timestamps are transcribed in Hong Kong Time (UTC+8):

| Jie | HKO 2024 timestamp (HKT) |
|---|---|
| 小寒 | 6 Jan 04:49 |
| 立春 | 4 Feb 16:27 |
| 驚蟄 | 5 Mar 10:23 |
| 清明 | 4 Apr 15:02 |
| 立夏 | 5 May 08:10 |
| 芒種 | 5 Jun 12:10 |
| 小暑 | 6 Jul 22:20 |
| 立秋 | 7 Aug 08:09 |
| 白露 | 7 Sep 11:11 |
| 寒露 | 8 Oct 03:00 |
| 立冬 | 7 Nov 06:20 |
| 大雪 | 6 Dec 23:17 |

Local execution against the checkpoint's current solar-term provider passed all twelve comparisons. The largest absolute residual is approximately **8 minutes 02 seconds** (驚蟄). All twelve are within the 10-minute test tolerance. This is a comparison against one official annual almanac, not proof of ephemeris-grade accuracy or full historical coverage.

Primary source: Hong Kong Observatory Almanac 2024, published by HKO. Its introduction states the astronomical information is based on data provided by the HM Nautical Almanac Office (UK) and the United States Naval Observatory, with times in the almanac eight hours ahead of UTC. The relevant monthly solar-term entries appear in the January–December calendar pages.
- PDF: https://www.hko.gov.hk/en/gts/astron2024/files/HKO_almanac_2024.pdf
- HKO's official 24 Solar Terms 2024 sheet: https://www.hko.gov.hk/tc/gts/astron2024/files/2024SolarTerms24.pdf

The 2024 fixture complements the 2025 date/exact-time fixtures and 2026 all-12-Jie exact-time fixtures. Keep the provisional 20-minute manual-review guard; do not narrow it based only on the 2024 residuals.


The 2024 fixture also exercises the actual month-branch resolver 15 minutes before and after each HKO-published Jie timestamp. Local execution passed all 12 before/after branch-transition pairs, including the year-turning 小寒 and the December 大雪 transition. This tests both the solar-term instant comparison and the downstream month-branch selection. The CI-generated version is now included in the Windows workflow.


## Expanded independent Day Pillar observations — HKO 2022

Added `tests/test_hko_2022_day_pillar_fixtures.py` through the CI patch script. It contains 15 consecutive daily Ganzhi labels for 17–31 December 2022, transcribed from the Hong Kong Observatory Almanac 2022 December calendar. The 2022 sample extends the independent daily-label baseline to a fifth sampled calendar year; it is a consecutive partial-month sample, not full-year coverage.

Reference:
- HKO Almanac 2022, December calendar, PDF page 20: https://www.weather.gov.hk/en/gts/astron2022/files/HKO_almanac_2022.pdf#page=20
- Relevant daily entries: 17 December 甲辰 through 31 December 戊午.

The fixture compares at local midday to isolate the civil-date Day Pillar and avoid conflating this test with the separately specified 23:00 Zi-hour rollover. The fixed Zi-hour behaviour remains covered by its dedicated tests.


### Consolidated Day Pillar fixture inventory correction — 24 December 2026

The newly added 2022 partial-month fixture means the total Day Pillar reference inventory is now **78 daily observations across five calendar years**:
- 2022: 15 observations (17–31 December).
- 2023: 15 observations (1–15 December).
- 2024: 20 observations distributed across the year.
- 2025: 13 observations distributed across the year.
- 2027: 15 observations (1–15 March).

This is sparse/partial-year validation, not full-year coverage. The earlier statement describing 63 observations across four years remains historically correct for the pre-2022 baseline but is superseded by this consolidated inventory. The new HKO 2022 fixture was included in Windows CI Build #49, which passed all 267 tests and 200 additional subtests.


## HKO 2023 all-12-Jie timestamp validation — 24 December 2026

Added `tests/test_hko_2023_jie_times.py` through the Windows CI patch script. It contains all twelve month-changing Jie timestamps transcribed from the HKO Almanac 2023 monthly solar-term panels, in Hong Kong Time (UTC+8):

| Jie | HKO timestamp |
|---|---|
| 小寒 | 5 Jan 23:05 |
| 立春 | 4 Feb 10:43 |
| 驚蟄 | 6 Mar 04:36 |
| 清明 | 5 Apr 09:13 |
| 立夏 | 6 May 02:19 |
| 芒種 | 6 Jun 06:18 |
| 小暑 | 7 Jul 16:31 |
| 立秋 | 8 Aug 02:23 |
| 白露 | 8 Sep 05:27 |
| 寒露 | 8 Oct 21:16 |
| 立冬 | 8 Nov 00:36 |
| 大雪 | 7 Dec 17:33 |

Two tests are generated:
1. Compare the engine's twelve solar-term instants against HKO with a 20-minute threshold, matching the current manual-review guard.
2. Check the actual BaZi solar-month branch 15 minutes before and after every published Jie instant.

The fixture is a new independent annual sample. Its results are pending the next Windows CI run; no match or accuracy claim is made until CI completes.

Primary source: HKO Almanac 2023, monthly solar-term panels and introduction (which specifies UTC+8 and astronomical data from HM Nautical Almanac Office and US Naval Observatory):
https://www.weather.gov.hk/en/gts/astron2023/files/HKO_almanac_2023.pdf


## HKO 2023 all-12-Jie timestamp validation — 24 December 2026

Added `tests/test_hko_2023_jie_times.py` through the Windows CI patch script. It contains all twelve month-changing Jie timestamps transcribed from the HKO Almanac 2023 monthly solar-term panels, in Hong Kong Time (UTC+8):

| Jie | HKO timestamp |
|---|---|
| 小寒 | 5 Jan 23:05 |
| 立春 | 4 Feb 10:43 |
| 驚蟄 | 6 Mar 04:36 |
| 清明 | 5 Apr 09:13 |
| 立夏 | 6 May 02:19 |
| 芒種 | 6 Jun 06:18 |
| 小暑 | 7 Jul 16:31 |
| 立秋 | 8 Aug 02:23 |
| 白露 | 8 Sep 05:27 |
| 寒露 | 8 Oct 21:16 |
| 立冬 | 8 Nov 00:36 |
| 大雪 | 7 Dec 17:33 |

Generated tests compare the engine's twelve solar-term instants against HKO with a 20-minute threshold and check the actual BaZi solar-month branch 15 minutes before and after every published Jie instant. The results are pending the next Windows CI run; no accuracy claim is made until CI completes.

Primary source: HKO Almanac 2023, monthly solar-term panels and introduction (which specifies UTC+8 and astronomical data from HM Nautical Almanac Office and US Naval Observatory):
https://www.weather.gov.hk/en/gts/astron2023/files/HKO_almanac_2023.pdf


## Additional authoritative reference and licensing notes — 29 December 2026

### HKO Gan-Zhi and shichen convention reference

The Hong Kong Observatory's educational reference explains the 60-pair Gan-Zhi cycle, lists the 12 shichen against modern civil time, and gives the hour-stem mapping by day stem. It explicitly lists Zi hour as 23:00–01:00 and the following intervals as consecutive two-hour periods.

- HKO, *Heavenly Stems and Earthly Branches*: https://www.hko.gov.hk/en/gts/time/stemsandbranches.htm

This is a strong independent reference for the 60-cycle structure, the 12 double-hour clock mapping, and the day-stem-to-hour-stem table. It does **not**, by itself, settle every BaZi school's effective-day rollover interpretation at 23:00; MyLuck continues to follow the user's fixed convention, with the dedicated boundary fixtures covering 22:59, 23:00, 23:59, 00:00, 00:59 and 01:00.

### HKO solar-term astronomical provenance

HKO's *Date and Time of the 24 Solar Terms* page publishes the event date/time in Hong Kong Time (UTC+8) and states that its astronomical information is based on data provided by the HM Nautical Almanac Office (UK) and the United States Naval Observatory.

- HKO, *Date and Time of the 24 Solar Terms*: https://www.hko.gov.hk/en/gts/astronomy/Solar_Term.htm
- HKO, *The 24 Solar Terms* (15-degree solar-longitude framework and major/minor term structure): https://www.hko.gov.hk/en/gts/time/24solarterms.htm

These sources support the HKO event-time fixtures already recorded above. They do not remove the need to test MyLuck's own time-scale conversion, timezone conversion, ephemeris model and near-boundary behaviour.

### Swiss Ephemeris redistribution decision is a release gate

Astrodienst's current Swiss Ephemeris 3 documentation states that developers must choose between the GNU AGPL and the Swiss Ephemeris Professional License **before distributing software containing it** or activating a public service using it. The AGPL route imposes copyleft obligations on the whole project or a compatible license; the professional route requires a signed license contract.

- Astrodienst, Swiss Ephemeris 3 licensing information: https://www.astro.com/swisseph/swephinfo_g.htm
- Astrodienst, Swiss Ephemeris 3 documentation, section 1.1: https://www.astro.com/swisseph/swisseph3.pdf

Do not bundle or redistribute Swiss Ephemeris until the project owner has made and documented the licensing choice. If the Windows product is intended to remain under a non-AGPL license, the professional-license route or a different ephemeris implementation must be evaluated before release. A test-only optional dependency being uninstalled before packaging is not, by itself, proof that the production calculation path has no licensing dependency.

## Current validation caution

The HKO sources strengthen the external reference basis for Gan-Zhi structure, shichen mapping and solar-term timestamps. They do not expand the existing 78 daily Day Pillar observations, do not independently certify the production solar-term provider across historical years, and do not replace the pending second-ephemeris comparison or timezone/birthplace validation.


## 30 December 2026 — second ephemeris candidate identified

Ephetron (Apache-2.0; current docs built from v0.2.0) is recorded in BAZI-EPHEMERIS-CANDIDATE-EVALUATION.md as a candidate independent implementation for solar-term cross-checks. It uses JPL DE440s by default, supports apparent geocentric solar positions in the true ecliptic/equinox of date, explicit time scales and documents validation against JPL Horizons plus an independent jplephem/pyerfa computation.

It is not approved or integrated. The Python package requires Python 3.11+, its default DE440s kernel is approximately 32 MB and downloads on first use, and MyLuck must remain usable offline. A pinned, checksum-verified bundled kernel, exact time-scale conventions, Windows/PyInstaller compatibility, reproducible HKO residual comparisons and licence notices must be validated first.

The 2026 HKO Gregorian-Lunar conversion table retrieved for this review lists lunar dates and solar-term dates, not daily Gan-Zhi labels. It therefore does not close the missing 2026 daily day-pillar fixture gap. The HKO 2026 Almanac contains a traditional calendar and solar-term information, but a daily Gan-Zhi table suitable for independent transcription has not yet been identified.

No production provider change is authorised. The Meeus-style production provider remains provisional; current Zi-hour convention and near-boundary guard remain unchanged.


## 30 December 2026 — HKO 2026 daily Gan-Zhi source and fixture PR

The official HKO 2026 Almanac monthly calendar PDFs show a daily lunar-date cell with the corresponding day Gan-Zhi label. This is separate from the annual Gregorian-Lunar conversion summary, which shows lunar dates and solar-term dates but not daily Gan-Zhi.

Twelve observations (one first-of-month date per month) have been visually transcribed from the HKO monthly calendar cells and added in draft PR #32:
https://github.com/Bobbyteo/MyLuck/pull/32

| Date | HKO daily label | Source |
|---|---|---|
| 2026-01-01 | 乙亥 | https://www.hko.gov.hk/en/gts/astron2026/files/2026cal01.pdf |
| 2026-02-01 | 丙午 | https://www.hko.gov.hk/en/gts/astron2026/files/2026cal02.pdf |
| 2026-03-01 | 甲戌 | https://www.hko.gov.hk/en/gts/astron2026/files/2026cal03.pdf |
| 2026-04-01 | 乙巳 | https://www.hko.gov.hk/en/gts/astron2026/files/2026cal04.pdf |
| 2026-05-01 | 乙亥 | https://www.hko.gov.hk/en/gts/astron2026/files/2026cal05.pdf |
| 2026-06-01 | 丙午 | https://www.hko.gov.hk/en/gts/astron2026/files/2026cal06.pdf |
| 2026-07-01 | 丙子 | https://www.hko.gov.hk/en/gts/astron2026/files/2026cal07.pdf |
| 2026-08-01 | 丁未 | https://www.hko.gov.hk/en/gts/astron2026/files/2026cal08.pdf |
| 2026-09-01 | 戊寅 | https://www.hko.gov.hk/en/gts/astron2026/files/2026cal09.pdf |
| 2026-10-01 | 戊申 | https://www.hko.gov.hk/en/gts/astron2026/files/2026cal10.pdf |
| 2026-11-01 | 己卯 | https://www.hko.gov.hk/en/gts/astron2026/files/2026cal11.pdf |
| 2026-12-01 | 己酉 | https://www.hko.gov.hk/en/gts/astron2026/files/2026cal12.pdf |

The expected values were read from the printed HKO cells, not generated from MyLuck's 2000-01-07 = 甲子 anchor. Tests use local noon to avoid crossing the fixed 23:00 Zi-hour effective-day boundary. PR #32 has been squash-merged to main as 732fe6cce0a6947b5195ace4cf32132541ecf809 after its full Windows workflow passed. The 12 observations are now part of the merged test baseline. This remains a sample, not full-year daily coverage or independent second-reader sign-off.


## Additional HKO 2027 Day Pillar observations — 30 December 2026

PR #36 adds three more independent HKO 2027 daily 干支 observations transcribed from the HKO Almanac 2027:
- 1 September 2027: 癸未 (PDF page 16).
- 1 October 2027: 癸丑 (PDF page 18).
- 1 December 2027: 甲寅 (PDF page 20).

The earlier 2027 sample already contained 1–15 March (15 consecutive observations); the 2027 sample is now 18 observations spread across four months. PR #36 was merged to main as a679c8a842a3a32db4dc9003f99b595380f94a20 after Windows CI passed 320 application tests/284 subtests and 27 repository tests/21 subtests. A post-merge main Windows run is in progress.

The consolidated HKO daily Day Pillar inventory is now **93 independent published observations across six calendar years**:
- 2022: 15 (17–31 December).
- 2023: 15 (1–15 December).
- 2024: 20.
- 2025: 13.
- 2026: 12 (one first-of-month date per month).
- 2027: 18 (1–15 March, plus 1 September, 1 October and 1 December).

This is still sampled/partial-year validation, not continuous full-year certification. All samples are evaluated at local noon to isolate the civil-date Day Pillar from the fixed 23:00 Zi-hour boundary.

HKO sources:
- September 2027: https://www.hko.gov.hk/en/gts/astron2027/files/HKO_almanac_2027.pdf#page=16
- October 2027: https://www.hko.gov.hk/en/gts/astron2027/files/HKO_almanac_2027.pdf#page=18
- December 2027: https://www.hko.gov.hk/en/gts/astron2027/files/HKO_almanac_2027.pdf#page=20


## HKO 2026 Zi-hour boundary reference — 30 December 2026

PR #37 was merged to main as ff321cb56bb722b541e336f83f4ce11a272a0dbc. It adds an independent boundary test using HKO's December 2026 calendar:
- 2026-12-23 is 辛未.
- 2026-12-24 is 壬申.

The test checks six local times:
- 22:59 on 23 December → 辛未.
- 23:00 and 23:59 on 23 December → 壬申.
- 00:00 and 00:59 on 24 December → 壬申.
- 01:00 on 24 December → 壬申.

This independently confirms the fixed effective BaZi date rolls at 23:00 and that 23:00–23:59 plus 00:00–00:59 are one continuous Zi-hour period using the same effective day. PR #37 Windows CI passed 320 application tests/284 subtests and 28 repository tests/27 subtests. The post-merge main Windows build is pending.


## Full-year 2026 day-sequence consistency check — 30 December 2026

PR #39 merged to main as e4fe28aa7ea1e4e38abed2a91ff061f2124811cc. It adds 365 day-pillar assertions for every Gregorian date in 2026. Expected values are generated from the traditional 60-day sexagenary cycle, anchored independently by the 12 HKO first-of-month labels already transcribed and merged in PR #32. The test does not call MyLuck's own day-pillar function to generate expected values.

Evidence distinction:
- Independent external HKO daily labels: 95 observations across six years (2022–2027), with 14 unique 2026 dates including the 23/24 December Zi-hour boundary pair.
- Derived deterministic 2026 sequence assertions: 365 dates checked from the 12 HKO monthly anchors and the sexagenary cycle.
- This is not 365 independent HKO transcriptions and does not replace a second-reader review of the HKO monthly pages.

PR #39 Windows CI passed 320 application tests/284 subtests and 29 repository tests/392 subtests, plus executable/installer and install/launch/uninstall smoke.
