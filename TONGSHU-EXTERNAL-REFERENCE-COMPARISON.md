# External Tong Shu reference comparison

Audit date: 24 December 2026
Status: public-methodology review only; no third-party output or dataset imported.

## Purpose

The following public sites were suggested as comparison references for Phase 1 Tong Shu research. They are not presumed to implement the same school, calendar convention, selector precedence, translations or licensing terms. Their displayed outputs may be used as independently sourced comparison observations only after recording the exact date, timezone, selected method/version and page evidence.

## Comparison matrix

| Reference | Publicly disclosed coverage and outputs | Method/source disclosure | Useful comparison role | Important limits / unresolved questions |
|---|---|---|---|---|
| Kaucim.ai | English daily almanac for 1902–2098; Yi/Ji, clash, sha direction, Day Officer, Yellow/Black Path, auspicious double-hours; Chinese terms with translations. | States records come from lunar-typescript calendar library; describes 12 Yellow Path hour gods and the officer cycle tied to solar months/Jie. | Strong day-level and hour-level output comparator; English term glossary; date-range regression samples. | Public page says 00:00–00:59 Zi belongs to the displayed date and 23:00–23:59 takes the next day's pillar. This is incompatible with My Luck Forecast's fixed 23:00 effective-day rollover. Normalize only for comparisons and never adopt this boundary. API/content reuse terms must be checked separately; MIT adapter licence does not license returned data. |
| MyTongShu | Public daily reading; 2026/2027 calendar; MYT display; eight everyday activity verdicts; BaZi-personal layer. | Public method page says overall day verdict is Dong Gong, based on solar month and 60-day cycle; separately shows Day Officers and activity verdicts. | Compare UX, term translation, separation of general day verdict from activity verdict, MYT/UTC+8 display and personal-vs-general distinction. | Does not disclose its private activity tables in the public method summary. Do not copy mappings, rules, calculations or solar-term table. Opening hours/publication schedule is not calculation evidence. |
| Cellarius Horoscope | Date picker 1900–2053; pillars, Chinese date, solar terms, Day Officer, Day Guardian, clash, sha, special days, selected folk layer. | Field-level source references to Qing imperial Xie Ji volumes. Explicitly separates classical core from folk material; notes no conclusive source rule for some fields. States Yi/Ji activity lists and hourly method are not yet included. | Best reference for source-by-source provenance, volume mapping, distinctions between classical and folk layers, and date-fact validation. | Not a Yi/Ji or auspicious-hour comparator on current public page. Its 28-mansion anchor is calibrated against lunar-python because the cited book does not supply the starting number. Its historical UTC+8 treatment needs date-specific care. |
| SHAstrology | Public tools index lists Tong Shu / Tong Shu Monthly and Jie Qi calendar. | The retrieved public tools index does not expose a sufficiently detailed algorithm, rule source or data provenance for its Tong Shu output. | Potential additional black-box comparison after manually recording its exact output and date. | Methodology, date coverage, timezone, rule precedence, source edition and reuse terms remain unverified. Do not use as an authority or import data based on the tools index alone. |
| CrystalStones | Public deterministic almanac describes day pillar, Day Officer, 28 Mansion, Yi/Ji, clash and auspicious hours. | Claims source lineage to a 1739 協紀辨方書 edition; describes day-selection as layered cycles. | Additional cross-check for the public almanac fields and activity/hour outputs. | The claimed 1739 source date differs from our selected 1741 Wuyingdian edition. Bibliographic relationship and exact source passages need verification. A public claim of deterministic/source-based output is not itself independent validation or a data licence. |
| TongShuToday | Free public day pages, activity-specific verdicts, hours, mansions, stars, directions and clash; no account required for public pages. | Publishes a detailed methodology, editorial/source policy, source ranking, corrections log and distinction between classical sources and regional customs. | Particularly useful for rule-provenance workflow, source precedence documentation, deterministic test cases, explanations and corrections/version history. | Its fixed precedence (Day Officer, broad warnings, activity stars, black-path, clash, seventh lunar month) is its own implementation policy. Its Neutral verdict when an activity's officer is neither listed nor avoided is not a universal Tong Shu rule and must not be copied without source-specific authority. Verify each selector against the chosen primary edition. |

## Important method distinctions

### Kaucim hour convention versus My Luck Forecast

Kaucim describes the Zi double-hour as 23:00–01:00 but splits the output at midnight: 00:00–00:59 is assigned to the displayed date; 23:00–23:59 uses the following day's pillar. My Luck Forecast has a fixed, non-configurable rule: the effective BaZi day changes at 23:00, and 23:00–00:59 belongs to the newly effective BaZi day. This is a deliberate project convention. Any Kaucim comparison must compare raw time labels and separately normalize the day-boundary interpretation; no code or data from Kaucim may override this requirement.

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

For Phase 1, continue with the bounded Qing imperial Xie Ji Volume 11 activity-rule candidate, subject to primary-scan collation and independent review. Use Cellarius as a detailed classical-core provenance comparator; TongShuToday as a methodology and audit-trail comparator; Kaucim as a date/hour output comparator with an explicit Zi-hour incompatibility warning; and MyTongShu, CrystalStones and SHAstrology as supplementary references whose rule tables are not imported. Keep the separate hourly source/method gate open.
