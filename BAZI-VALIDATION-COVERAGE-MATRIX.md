# BaZi Validation Coverage Matrix — Phase 1

**Status:** Evidence inventory and gap analysis; not a sign-off that the engine is production-accurate.

## Independent HKO Day Pillar fixture inventory

The current test source contains 78 individually specified HKO Almanac day-pillar observations:

| HKO year | Fixture count | Coverage shape | Current interpretation |
|---|---:|---|---|
| 2022 | 15 | Consecutive sampled dates | Spot/sequence validation |
| 2023 | 15 | Consecutive sampled dates | Spot/sequence validation |
| 2024 | 20 | Multiple selected dates | Spot/sequence validation |
| 2025 | 13 | Feb 1–8 plus selected Aug/Oct/Nov dates | Sparse calendar-year sample |
| 2026 | 14 | 12 first-of-month observations plus 23/24 December independent Zi-boundary labels; PR #32/#37 merged | Sparse sample plus boundary test |
| 2027 | 18 | March 1–15 plus 1 September, 1 October and 1 December; merged in PR #36 | Partial-year sample across four months |
| **Total** | **95** | Across six calendar years | Not exhaustive |

The fixtures are valuable independent checks of the sexagenary day-cycle arithmetic, but they do not prove every date in those years. The 2025 and 2026 samples remain sparse, and the 2027 sample covers only four months.

## Solar-term / Jie fixture inventory

- HKO 2023: all 12 Jie timestamps and month-branch transition tests.
- HKO 2024: all 12 Jie exact-time reference tests.
- HKO 2025: all 12 Jie date fixtures, with selected exact-time comparisons.
- HKO 2026: all 12 Jie timestamp fixtures and conservative boundary tests.
- Swiss Ephemeris is an optional test adapter, not the packaged production provider. The production default remains the low-order Meeus-style estimate; the packaged application removes the optional Swiss test dependency.

The recent 30-minute manual-review guard is a conservative mitigation for the observed sampled residual plus an assumed ±15-minute birth-time uncertainty. It is not proof that the low-order provider is authoritative or that all years/terms are within a known bound.

## Required expansion

1. Expand HKO 2026 beyond one first-of-month anchor per month and add second-reader review across the 2026/2027 samples.
2. Increase multi-year day-pillar coverage and include leap-year, month/year transitions and dates around 23:00 Zi rollover.
3. Validate effective BaZi date at 22:59, 23:00, 23:59, 00:00, 00:59 and 01:00 across multiple day-cycle cases, not just one.
4. Add independent solar-term timestamps over a broader span (e.g. 1900–2100) from a rights-cleared high-precision provider, with exact source provenance.
5. Compare the production solar-term provider against a second independent astronomical implementation and published almanac timestamps; record residuals by term/year.
6. Verify historical IANA timezone/DST handling for birth instants and location changes. Do not infer birthplace coordinates or historical timezone from free-text city labels.
7. Record the selected solar-time convention and lineage rationale before enabling longitude correction. Civil local time remains the current default.
8. Define an explicit near-boundary review policy based on validated provider error bounds and user time-accuracy classification.
9. Obtain independent reviewer sign-off on fixture transcription and calculation conventions.

## Release gate

The current evidence supports continued diagnostic testing, not a blanket accuracy claim. Do not enable personalised category scoring or treat estimated solar-term boundaries as authoritative until the provider, time-zone handling, Zi-hour edge cases and independent fixtures meet the agreed acceptance standard.


## 30 December 2026 — independent ephemeris candidate

See BAZI-EPHEMERIS-CANDIDATE-EVALUATION.md. Ephetron v0.2.0 is a promising Apache-2.0 candidate based on JPL DE440s with explicit time scales and documented independent-code validation. Its Python path downloads a 32 MB kernel on first use; offline Windows operation requires a pinned and bundled kernel or a verified alternative. This is a candidate only, not an approved production dependency.

HKO's separate 2026 Gregorian-Lunar conversion table gives lunar dates and solar-term dates but not daily Gan-Zhi. Its 12 monthly Almanac calendar PDFs do show daily labels; 12 first-of-month samples were merged in PR #32. Do not synthesize expected labels from MyLuck's own 2000-01-07 = 甲子 anchor and call them independent fixtures.


## 30 December 2026 — HKO daily fixture gap partially addressed

The HKO 2026 Almanac's 12 monthly calendar PDFs do show daily Gan-Zhi labels in each daily calendar cell. This was not visible in the separate annual Gregorian-Lunar conversion table. Twelve first-of-month daily labels, one per month, were added in PR #32 and merged to main after full Windows CI passed. The 2026 row now contains 12 merged observations; additional within-month, month-transition and Zi-boundary sampling is still needed.


## HKO 2027 sample expansion — 30 December 2026

PR #36 merged three independent HKO 2027 labels for 1 September 癸未, 1 October 癸丑 and 1 December 甲寅, supplementing the existing 1–15 March sample. The 2027 count is now 18 and the total HKO Day Pillar sample is 93 across 2022–2027. The post-merge Windows build is pending; PR CI passed.


## Independent Zi-hour boundary validation — 30 December 2026

PR #37 adds HKO-backed boundary checks at 22:59, 23:00, 23:59, 00:00, 00:59 and 01:00 using 23 December 辛未 and 24 December 壬申. It verifies the fixed 23:00 effective-day rollover against an external daily calendar, rather than only against the app's own Jia-Zi anchor. Total HKO day-pillar reference observations are now 95 (2026 count 14). PR CI passed; post-merge main build pending.
# BaZi Validation Coverage Matrix — Phase 1

**Status:** Evidence inventory and gap analysis; not a sign-off that the engine is production-accurate.

## Independent HKO Day Pillar fixture inventory

The current test source contains 78 individually specified HKO Almanac day-pillar observations:

| HKO year | Fixture count | Coverage shape | Current interpretation |
|---|---:|---|---|
| 2022 | 15 | Consecutive sampled dates | Spot/sequence validation |
| 2023 | 15 | Consecutive sampled dates | Spot/sequence validation |
| 2024 | 20 | Multiple selected dates | Spot/sequence validation |
| 2025 | 13 | Feb 1–8 plus selected Aug/Oct/Nov dates | Sparse calendar-year sample |
| 2026 | 14 | 12 first-of-month observations plus 23/24 December independent Zi-boundary labels; PR #32/#37 merged | Sparse sample plus boundary test |
| 2027 | 18 | March 1–15 plus 1 September, 1 October and 1 December; merged in PR #36 | Partial-year sample across four months |
| **Total** | **95** | Across six calendar years | Not exhaustive |

The fixtures are valuable independent checks of the sexagenary day-cycle arithmetic, but they do not prove every date in those years. The 2025 and 2026 samples remain sparse, and the 2027 sample covers only four months.

## Solar-term / Jie fixture inventory

- HKO 2023: all 12 Jie timestamps and month-branch transition tests.
- HKO 2024: all 12 Jie exact-time reference tests.
- HKO 2025: all 12 Jie date fixtures, with selected exact-time comparisons.
- HKO 2026: all 12 Jie timestamp fixtures and conservative boundary tests.
- Swiss Ephemeris is an optional test adapter, not the packaged production provider. The production default remains the low-order Meeus-style estimate; the packaged application removes the optional Swiss test dependency.

The recent 30-minute manual-review guard is a conservative mitigation for the observed sampled residual plus an assumed ±15-minute birth-time uncertainty. It is not proof that the low-order provider is authoritative or that all years/terms are within a known bound.

## Required expansion

1. Expand HKO 2026 beyond one first-of-month anchor per month and add second-reader review across the 2026/2027 samples.
2. Increase multi-year day-pillar coverage and include leap-year, month/year transitions and dates around 23:00 Zi rollover.
3. Validate effective BaZi date at 22:59, 23:00, 23:59, 00:00, 00:59 and 01:00 across multiple day-cycle cases, not just one.
4. Add independent solar-term timestamps over a broader span (e.g. 1900–2100) from a rights-cleared high-precision provider, with exact source provenance.
5. Compare the production solar-term provider against a second independent astronomical implementation and published almanac timestamps; record residuals by term/year.
6. Verify historical IANA timezone/DST handling for birth instants and location changes. Do not infer birthplace coordinates or historical timezone from free-text city labels.
7. Record the selected solar-time convention and lineage rationale before enabling longitude correction. Civil local time remains the current default.
8. Define an explicit near-boundary review policy based on validated provider error bounds and user time-accuracy classification.
9. Obtain independent reviewer sign-off on fixture transcription and calculation conventions.

## Release gate

The current evidence supports continued diagnostic testing, not a blanket accuracy claim. Do not enable personalised category scoring or treat estimated solar-term boundaries as authoritative until the provider, time-zone handling, Zi-hour edge cases and independent fixtures meet the agreed acceptance standard.


## 30 December 2026 — independent ephemeris candidate

See BAZI-EPHEMERIS-CANDIDATE-EVALUATION.md. Ephetron v0.2.0 is a promising Apache-2.0 candidate based on JPL DE440s with explicit time scales and documented independent-code validation. Its Python path downloads a 32 MB kernel on first use; offline Windows operation requires a pinned and bundled kernel or a verified alternative. This is a candidate only, not an approved production dependency.

HKO's separate 2026 Gregorian-Lunar conversion table gives lunar dates and solar-term dates but not daily Gan-Zhi. Its 12 monthly Almanac calendar PDFs do show daily labels; 12 first-of-month samples were merged in PR #32. Do not synthesize expected labels from MyLuck's own 2000-01-07 = 甲子 anchor and call them independent fixtures.


## 30 December 2026 — HKO daily fixture gap partially addressed

The HKO 2026 Almanac's 12 monthly calendar PDFs do show daily Gan-Zhi labels in each daily calendar cell. This was not visible in the separate annual Gregorian-Lunar conversion table. Twelve first-of-month daily labels, one per month, were added in PR #32 and merged to main after full Windows CI passed. The 2026 row now contains 12 merged observations; additional within-month, month-transition and Zi-boundary sampling is still needed.


## HKO 2027 sample expansion — 30 December 2026

PR #36 merged three independent HKO 2027 labels for 1 September 癸未, 1 October 癸丑 and 1 December 甲寅, supplementing the existing 1–15 March sample. The 2027 count is now 18 and the total HKO Day Pillar sample is 93 across 2022–2027. The post-merge Windows build is pending; PR CI passed.


## Independent Zi-hour boundary validation — 30 December 2026

PR #37 adds HKO-backed boundary checks at 22:59, 23:00, 23:59, 00:00, 00:59 and 01:00 using 23 December 辛未 and 24 December 壬申. It verifies the fixed 23:00 effective-day rollover against an external daily calendar, rather than only against the app's own Jia-Zi anchor. Total HKO day-pillar reference observations are now 95 (2026 count 14). PR CI passed; post-merge main build pending.


## 2026 full-year sequence test (derived from independent HKO anchors)

PR #39 adds a deterministic 365-date sequence test. The expected day-pillar values are generated from the standard 60-day cycle, anchored by the 12 independently transcribed HKO first-of-month labels. The app's day_pillar function is not used to generate expected values. The 2026 year therefore has 14 unique independent HKO date labels (12 month starts plus 23/24 December boundary pair) and 365 cycle-consistency assertions. Do not describe the 365 assertions as 365 independent HKO observations.
