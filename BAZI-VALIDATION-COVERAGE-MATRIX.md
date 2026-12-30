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
| 2026 | 0 merged; 12 proposed in PR #32 | One first-of-month observation per month from HKO monthly calendars; CI/review pending | Partial draft coverage |
| 2027 | 15 | March 1–15 | Consecutive sample |
| **Total** | **78** | Across five calendar years | Not exhaustive |

The fixtures are valuable independent checks of the sexagenary day-cycle arithmetic, but they do not prove every date in those years. The 2025 fixture is sparse outside February, and 2026 daily Ganzhi is currently unrepresented.

## Solar-term / Jie fixture inventory

- HKO 2023: all 12 Jie timestamps and month-branch transition tests.
- HKO 2024: all 12 Jie exact-time reference tests.
- HKO 2025: all 12 Jie date fixtures, with selected exact-time comparisons.
- HKO 2026: all 12 Jie timestamp fixtures and conservative boundary tests.
- Swiss Ephemeris is an optional test adapter, not the packaged production provider. The production default remains the low-order Meeus-style estimate; the packaged application removes the optional Swiss test dependency.

The recent 30-minute manual-review guard is a conservative mitigation for the observed sampled residual plus an assumed ±15-minute birth-time uncertainty. It is not proof that the low-order provider is authoritative or that all years/terms are within a known bound.

## Required expansion

1. Add independently transcribed HKO 2026 daily Ganzhi fixtures across all months, not only Jie timestamps.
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

HKO's 2026 Gregorian-Lunar conversion table gives lunar dates and solar-term dates but does not expose daily Gan-Zhi labels in the retrieved table. The 2026 daily day-pillar fixture gap therefore remains open. Do not synthesize expected labels from MyLuck's own 2000-01-07 = 甲子 anchor and call them independent fixtures.


## 30 December 2026 — HKO daily fixture gap partially addressed

The HKO 2026 Almanac's 12 monthly calendar PDFs do show daily Gan-Zhi labels in each daily calendar cell. This was not visible in the separate annual Gregorian-Lunar conversion table. Twelve first-of-month daily labels, one per month, have been added as draft tests in PR #32. They are not counted as merged baseline fixtures until CI passes and the PR is reviewed/merged. The 2026 row therefore remains 0 merged / 12 proposed in the current coverage inventory; additional within-month and boundary sampling is still needed.
