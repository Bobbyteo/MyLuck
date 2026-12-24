# External Tong Shu reference comparison

Audit date: 24 December 2026
Status: public-methodology review only; no third-party output or dataset imported.

## Purpose

The following public sites were suggested as comparison references for Phase 1 Tong Shu research. They are not presumed to implement the same school, calendar convention, selector precedence, translations or licensing terms. Their displayed outputs may be used as independently sourced comparison observations only after recording the exact date, timezone, selected method/version and page evidence.

## Comparison matrix

| Reference | Publicly disclosed coverage and outputs | Method/source disclosure | Useful comparison role | Important limits / unresolved questions |
|---|---|---|---|---|
| Kaucim.ai | English daily almanac for 1902–2098; Yi/Ji, clash, sha direction, Day Officer, Yellow/Black Path, auspicious double-hours; Chinese terms with translations. | States records come from lunar-typescript calendar library; describes 12 Yellow Path hour gods and the officer cycle tied to solar months/Jie. | Excluded as a validation source by default. Do not use its day/hour pillars, almanac output or term mappings unless an explicit next_day configuration is demonstrated and passes the full Zi boundary test. | Its public MCP convention disclosure says late Zi (23:00–23:59) keeps the old date's day pillar by default; an optional late_zi=next_day setting changes this. The default is incompatible with My Luck Forecast and is excluded from all validation. Do not treat the optional setting as compliant until a specific request and both boundary segments are independently tested. API/content reuse terms must be checked separately; MIT adapter licence does not license returned data. |
| MyTongShu | Public daily reading; 2026/2027 calendar; MYT display; eight everyday activity verdicts; BaZi-personal layer. Its hour guide explicitly defines Zi as 23:00–00:59 and Chou as 01:00–02:59. | Public method page says overall day verdict is Dong Gong, based on solar month and 60-day cycle; separately shows Day Officers and activity verdicts. | Compare UX, term translation, separation of general day verdict from activity verdict, MYT/UTC+8 display and personal-vs-general distinction. Use the hour guide only to confirm the clock interval; effective BaZi date assignment is not stated and its hour verdicts are excluded from validation. | Does not disclose its private activity tables in the public method summary. Do not copy mappings, rules, calculations or solar-term table. Opening hours/publication schedule is not calculation evidence. |
| Cellarius Horoscope | Date picker 1900–2053; pillars, Chinese date, solar terms, Day Officer, Day Guardian, clash, sha, special days, selected folk layer. | Its BaZi calculator defaults to midnight day change and offers 23:00 as a selectable alternative; it provides detailed source references. | Primary-source bibliography research only until an explicit 23:00 mode is selected and tested. | Exclude default charts and outputs from all My Luck validation. Reconsider only a specific 23:00-configured chart after boundary testing. It currently lacks daily Yi/Ji and hourly selection. |
| SHAstrology / Chinese Metasoft | SHAstrology links to Chinese Metasoft Tong Shu tools. | The public materials reviewed do not prove its Zi effective-day assignment. | Research lead only. | Excluded from all Zi-hour, hour-pillar and date-pillar validation until it demonstrates 23:00 rollover and continuity through 00:59. Do not count SHAstrology and Chinese Metasoft as separate sources. |
| CrystalStones | Public deterministic almanac describes day pillar, Day Officer, 28 Mansion, Yi/Ji, clash and auspicious hours. | Claims source lineage to a 1739 協紀辨方書 edition; its Zi effective-day convention has not been verified. | Research lead only; no output is currently admitted as validation evidence. | Excluded from all Zi-hour, hour-pillar and date-pillar validation until its 23:00 rollover and cross-midnight continuity are explicitly demonstrated. Its claimed 1739 source date also needs bibliographic reconciliation with the selected 1741 Wuyingdian edition. |
| TongShuToday | Free public day pages, activity-specific verdicts, hours, mansions, stars, directions and clash. | Publishes a detailed methodology and corrections policy, but the Zi effective-day assignment has not been verified. | Research lead only; its rule documentation can inform questions for primary-source review, not validation fixtures yet. | Excluded from all Zi-hour, hour-pillar and date-pillar validation until 23:00 rollover and continuity through 00:59 are demonstrated. Its precedence policy remains site-specific and must not be copied as a universal rule. |

## Important method distinctions

### Kaucim hour convention versus My Luck Forecast

Kaucim describes the Zi double-hour as 23:00–01:00 and splits its display across midnight: 23:00–23:59 on civil date D uses the following effective BaZi day, while 00:00–00:59 on civil date D+1 uses that same effective day. This is consistent with My Luck Forecast's fixed, non-configurable convention. The important regression is continuity: the late-Zi segment on one date page and early-Zi segment on the next date page must derive from the same effective day. This is a display split, not a competing midnight-boundary school.

### Day Officer and activity verdicts are not one universal layer

MyTongShu explicitly separates its Dong Gong overall day verdict from Day Officer and activity verdicts. TongShuToday instead publishes an explicit rule order for each activity. Volume 11 of the Qing imperial Xie Ji is being investigated as an activity-specific historical source. These are related but not identical approaches. The app must identify the source/method attached to each output and never average or silently combine verdicts from different schools.

### Historical date and edition differences

CrystalStones cites 1739; the My Luck selected primary scan is the 1741 Wuyingdian edition. Cellarius cites the Qing imperial compendium and specific volumes. These statements may refer to different compilation, promulgation, printing or edition dates. Resolve bibliographic details from catalogue records and scan title pages before claiming the witnesses are identical.

## Proposed comparison fixture protocol

For every date selected for cross-site checking, record:
- Gregorian date and event timezone (use Asia/Singapore for the Phase 1 default).
- Site URL, retrieval timestamp and displayed method/version.
- Year/month/day pillars, Chinese lunar date and solar-term boundary state.
- Day Officer and Day Guardian/Path Spirit, if shown.
- Activity 宜 and 忌 terms, preserving the original Chinese wording and the site's English translation separately.
- Day clash animal and sha direction.
- Each auspicious double-hour, with exact clock interval and explicit Zi-hour date-boundary interpretation.
- Source citation or method statement supplied by the site.
- Whether the item is a primary-source rule, a site's derived calculation, a regional custom or an unexplained output.

A disagreement is recorded, not automatically treated as an error. A site is not a gold standard merely because its output is deterministic or agrees with another site.

## Rights and data handling

- Do not scrape or bulk-copy any site's Yi/Ji lists, translations, API payloads, hour tables or personal readings into the application without written permission or a clear licence permitting the intended commercial use.
- Kaucim's public MCP adapter being MIT-licensed does not license the site's returned almanac data; the adapter documentation expressly leaves retrieved content under its existing terms.
- Public methodology disclosures may be cited as research, but do not authorize copying private rule tables.
- Use the historical primary scan and independently reviewed transcription as the intended source for the selected Volume 11 activity-rule candidate.
- Store comparison outputs as test observations only where lawful and necessary; preserve URL, retrieval date and terms.

## Sources reviewed

- Kaucim: https://www.kaucim.ai/en/tong-shu
- Kaucim public developer/API reference: https://www.kaucim.ai/developers
- MyTongShu method: https://mytongshu.com/our-method
- MyTongShu methodology: https://mytongshu.com/methodology
- Cellarius almanac: https://cellariushoroscope.com/en-gb/chinese-almanac
- SHAstrology tools index: https://shastrology.com/tools/
- CrystalStones method: https://crystalstones.com/auspicious-dates/tong-shu
- TongShuToday methodology: https://tongshutoday.com/methodology
- TongShuToday editorial policy: https://tongshutoday.com/editorial-policy
- TongShuToday about: https://tongshutoday.com/about

## Current conclusion

For Phase 1, continue with the bounded Qing imperial Xie Ji Volume 11 activity-rule candidate, subject to primary-scan collation and independent review. Do not use Kaucim or Cellarius default calculations as validation evidence: Kaucim's documented default retains the old date's Day Pillar during late Zi, while Cellarius defaults to midnight day change. MyTongShu explicitly documents the 23:00–00:59 interval but its effective-day mapping remains unverified, so it is only an interval glossary reference. Treat TongShuToday, CrystalStones and Chinese Metasoft as ineligible for Zi-hour or pillar validation until their effective-day assignment is explicitly verified. Re-screen all sources before admitting any data. Keep the separate hourly source/method gate open.


## Earlier same-date comparison sample — withdrawn from validation

A preliminary 24 December 2026 comparison was recorded before the Zi-hour source screen was complete. It included Kaucim and Cellarius default outputs, both now known to use non-conforming default day-boundary settings. TongShuToday and Chinese Metasoft outputs in that sample have not independently passed the effective-day screen. Therefore **the entire comparison sample is withdrawn as validation evidence**. None of its day pillars, Day Officers, clashes, hour labels or activity lists may be used to create fixtures, calculate accuracy, select a production method or populate the app. The Volume 7 primary-text glossary finding that 天德 and 寶光 are alternate names remains valid independently of the website observations.

## SHAstrology tool-provider clarification

The SHAstrology tools index links its Tong Shu and Tong Shu Monthly tools to Chinese Metasoft (chinesemetasoft.com), rather than documenting a proprietary SHAstrology calculation method on the tools page. Treat Chinese Metasoft as the actual linked tool provider for future inspection. The current public landing page identifies its available Chinese metaphysics tools but does not expose enough Tong Shu rule provenance, coverage or data reuse terms to approve it as a rules source.

Provider reference: https://chinesemetasoft.com/


### Provider inspection: Chinese Metasoft behind the SHAstrology Tong Shu link

The SHAstrology Tools page links its Tong Shu / Tong Shu Monthly entries directly to Chinese Metasoft. The linked Chinese Metasoft Tong Shu chart is publicly readable and, for 24 December 2026, displays:
- Day Officer 9 — Success (成).
- Day guardian / belt: Green Dragon.
- Activity description tied to Success (成), with a list of supported and avoided activities.
- An hourly table covering 00–01 through 23–24, with named hour gods.

Its page footer reports Asia/Shanghai (UTC+8), longitude 120°. The page exposes substantial additional metaphysical layers, but the retrieved public chart does not yet provide a clear source-by-source provenance and rule precedence statement sufficient for adoption.

For the same date, Chinese Metasoft and TongShuToday both label the 09:00–11:00 巳 interval as Precious Light (寶光), while Kaucim labels it Heavenly Virtue (天德). This sharpens the earlier discrepancy: two displayed outputs agree with each other, but that does not establish which source edition or calculation is correct. Keep the disagreement unresolved pending primary-source rule audit.

SHAstrology is therefore a directory/referrer for the Chinese Metasoft provider, not a separate independent calculation source in the comparison count. Avoid double-counting SHAstrology and Chinese Metasoft as two independent witnesses.

References:
- SHAstrology tools page: https://shastrology.com/tools/
- Chinese Metasoft Tong Shu chart: https://chinesemetasoft.com/TongShu/Chart


### Kaucim / lunar-typescript licensing note (not an approved validation source)

Kaucim states its almanac records come from the lunar-typescript calendar library. The public GitHub repository and package metadata identify lunar-typescript as MIT-licensed and advertise daily 宜忌, hourly 宜忌 and related almanac fields. This is a code-licensing observation only. Kaucim's documented default Zi convention is incompatible with My Luck Forecast, so neither its site outputs nor its package's default day-boundary results may be used as validation evidence. Do not integrate the package into Phase 1.

The MIT licence applies to the repository/package as published; it does not independently demonstrate that every embedded traditional rule table has a documented source edition, school, or independent correctness validation. The earlier source-code audit also found that some empty 宜/忌 lookups may fall back to a generic deity value. My Luck Forecast must preserve the distinction between an actual activity-specific rule match and a library fallback. Do not treat a non-empty returned string as proof that an activity rule matched.

Before any code reuse, pin an exact release/commit, preserve MIT notices, inspect the source tables and their provenance, and add independent fixtures. Before any data reuse, separately assess the data's provenance and intended commercial distribution.

References:
- Kaucim almanac method disclosure: https://www.kaucim.ai/en/tong-shu
- Kaucim developer resources: https://www.kaucim.ai/developers
- lunar-typescript repository: https://github.com/6tail/lunar-typescript
- lunar-typescript MIT licence: https://github.com/6tail/lunar-typescript/blob/master/LICENSE
- lunar-typescript package metadata: https://github.com/6tail/lunar-typescript/blob/master/package.json


## Mandatory source-screening rule: Zi hour 23:00–01:00

**No source may be used as a BaZi day-pillar, hour-pillar, Tong Shu hourly, or Zi-hour validation reference unless its displayed and calculated treatment respects one continuous Zi interval from 23:00 through 00:59 and the project's fixed effective-day assignment.** The effective BaZi day changes at 23:00. For civil date D, both 23:00–23:59 on D and 00:00–00:59 on D+1 belong to effective BaZi date D+1. The next branch, Chou, begins at 01:00.

### Current source-screen results

| Source | Evidence found | Zi interval screen | Effective-day assignment screen | Decision |
|---|---|---|---|---|
| Kaucim.ai | Its MCP convention disclosure says late Zi 23:00–23:59 keeps the old date's day pillar by default; an optional `late_zi=next_day` changes it. | It describes early and late Zi as separate windows. | Default directly conflicts with 23:00 rollover. | **Exclude its default output** from all My Luck validation. Do not cite its default calendar or chart as a conforming witness. Reconsider only if a specific request demonstrably enables next_day and test cases prove both segments share one effective day. |
| MyTongShu | Public hour guide explicitly defines Zi as 23:00 to 00:59 and Chou from 01:00. | **Pass** for the two-hour clock interval. | The guide does not state which effective BaZi date/pillar is assigned to each segment. | Use only as an interval/glossary reference. **Exclude its hourly verdicts and pillar outputs** from effective-day validation until its date assignment is independently confirmed. |
| Cellarius | Public almanac says daily Yi/Ji and hourly selection are not yet provided. | The BaZi calculator default conflicts with our fixed 23:00 convention; a selectable 23:00 alternative exists. | Default is non-conforming; only an explicitly selected 23:00 mode could be reconsidered. | Exclude default outputs from all validation; do not use any Cellarius BaZi chart unless the 23:00 option is explicitly set and boundary-tested. |
| TongShuToday | Public pages show early/late Zi slots, but reviewed public method material does not establish that both segments share the project's effective day. | Split labels alone are not enough to pass. | Unverified. | **Exclude all Zi-hour/hour-pillar comparisons** pending explicit source evidence and boundary test cases. Other non-hour fields may be separately assessed. |
| Chinese Metasoft (linked by SHAstrology) | Public charts show separate 00–01 and 23–24 slots. The displayed charts reviewed do not establish their day-pillar assignment across the date boundary. | Slot display alone does not establish one continuous effective-day treatment. | Unverified. | **Exclude all Zi-hour/hour-pillar comparisons** pending explicit proof. Do not count SHAstrology as an independent source; it links to this provider. |
| CrystalStones | Public method description claims historical source lineage but no explicit effective-day treatment was verified in this audit. | Unverified. | Unverified. | **Exclude hourly and Zi-boundary comparisons** pending evidence. |

A source marked excluded is not a weak vote and must not be included in majority counts, accuracy statistics, training/reference fixtures or user-facing source lists for those fields. Unknown means excluded until proven, not provisionally compatible.

### Required evidence to reinstate a source

A source must explicitly document or reproducibly demonstrate all of the following:
1. Zi is exactly 23:00–01:00, with start included and 01:00 excluded.
2. 23:00 and 23:59 on civil date D use effective BaZi date D+1.
3. 00:00 and 00:59 on civil date D+1 continue to use that same effective BaZi date D+1.
4. 01:00 on D+1 begins Chou and remains on effective BaZi date D+1.
5. The Day Pillar and Hour Pillar at 23:00 and 00:00 are derived from the same effective Day Pillar; the Hour Pillar stem follows the project's fixed rule.
6. The time zone and any solar-time correction are explicit and can be normalized without changing the civil-time Zi boundary.

Do not infer conformance merely because a page labels a slot 子, shows two adjacent one-hour cells, or prints a 23:00–01:00 clock range. The effective date assignment must also pass.

References inspected:
- Kaucim convention disclosure: https://www.kaucim.ai/en/mcp
- MyTongShu double-hour definition: https://mytongshu.com/learn/best-hours
- Chinese Metasoft public day chart: https://chinesemetasoft.com/TongShu/Day
- Cellarius public almanac: https://cellariushoroscope.com/en-gb/chinese-almanac
- TongShuToday methodology: https://tongshutoday.com/methodology
- CrystalStones method: https://crystalstones.com/auspicious-dates/tong-shu


## Correction to earlier cross-site observations

Earlier paragraphs in this file recorded a 24 December 2026 Kaucim / Cellarius / TongShuToday comparison and treated the Kaucim split display as compatible. That conclusion was incorrect. Kaucim's own convention disclosure says late Zi keeps the old date's Day Pillar by default; Cellarius's own BaZi method disclosure says midnight is its default and 23:00 is an alternative. Those observations are therefore withdrawn as validation evidence. They may remain as historical research notes only and must not be included in fixture generation, accuracy statistics or method selection. The Volume 7 textual identification of 天德 / 寶光 as alternate names remains independent of those website observations.

**Active eligibility rule:** unknown or non-conforming sources are excluded from all Zi-hour and pillar validation. A source can be reinstated only after its exact configuration and 23:00 / 00:00 / 01:00 boundary outputs are recorded and shown to conform.


## Source eligibility status — strict Zi-hour screen

The following status is active and supersedes any earlier descriptions of these websites as comparison witnesses:

- **Kaucim:** excluded by default; late Zi retains the old date's Day Pillar unless a special option is selected.
- **Cellarius:** excluded by default; midnight is the default day change. A 23:00 option exists but must be explicitly selected and boundary-tested before any output is admitted.
- **MyTongShu:** confirms the clock interval 23:00–00:59 only; effective-day assignment remains unverified. No daily/hourly output is admitted as a validation fixture.
- **TongShuToday, CrystalStones and Chinese Metasoft:** effective-day assignment unverified; excluded from Zi-hour, hour-pillar and date-pillar validation.
- **SHAstrology:** not independent of Chinese Metasoft for this tool; do not double-count.

Unknown is not a pass. Until a source demonstrates the full 23:00 / 00:00 / 01:00 boundary behaviour, its outputs remain outside the validation dataset.
