# External Tong Shu Reference Review and Zi-Hour Eligibility

Last reviewed: 24 December 2026

## 1. Non-negotiable calendar convention

My Luck Forecast uses one continuous Zi hour (子时) from **23:00 to 01:00**, start included and end excluded. The BaZi effective day changes at 23:00:

- Civil date D, 22:59: effective BaZi date D.
- Civil date D, 23:00–23:59: effective BaZi date D+1.
- Civil date D+1, 00:00–00:59: still effective BaZi date D+1.
- Civil date D+1, 01:00: Chou hour (丑时) begins, effective BaZi date remains D+1.

A website is not eligible for BaZi day/hour pillar, Tong Shu hour or Zi-boundary validation merely because it displays a 子 label or a 23:00–01:00 clock range. It must also assign both civil-date segments to the same effective day. Unknown or non-conforming sources are excluded, not assumed compatible.

## 2. Source-by-source screen

| Source | Public evidence | Zi-hour result | My Luck Forecast decision |
|---|---|---|---|
| Kaucim.ai | Its public MCP convention disclosure says late Zi (23:00–23:59) keeps the old date's Day Pillar by default. An optional `late_zi=next_day` setting changes the day at 23:00. | **Default fails.** This directly conflicts with the fixed My Luck convention. | Exclude default charts, calendar outputs, hour tables and terminology from all validation. Do not assume the optional setting was used. Reconsider only a specifically configured request after all boundary tests pass. |
| Cellarius Horoscope | Its BaZi method page says midnight rollover is the default; it offers 23:00 as a separate setting and shows both near-boundary results. | **Default fails.** The optional 23:00 mode may conform, but must be selected and verified. | Exclude default charts and outputs. Reconsider only an explicitly 23:00-configured result after 23:00, 00:00 and 01:00 tests. Its current almanac page does not provide daily Yi/Ji or hourly selection. |
| MyTongShu | Its hour guide defines Zi as 23:00–00:59 and Chou as 01:00–02:59. Its methodology describes day pillars as a fixed civil-date sequence and says public calendar facts are tied to the displayed Malaysia civil date; the public activity rules are not published. | **Clock interval passes; 23:00 effective-day rollover is not established.** | Glossary/UI research only. Exclude its day-pillar, personal hour, and day-specific hourly outputs from validation until it explicitly proves that 23:00 and the following 00:00 share the next effective date. Do not copy private activity tables. |
| TongShuToday | Its current public page lists early Zi as 00:00–01:00 and late Zi as 23:00–00:00 (next day), and explicitly says its public page changes to the next date at midnight Malaysia time. | **Fails.** It splits Zi at midnight and changes the public almanac date at midnight, not 23:00. | Exclude its day-pillar, hourly, activity and clash outputs from all Phase 1 validation and data ingestion. Its published rule-order and methodology may be studied as editorial research only, not adopted as My Luck's method. |
| CrystalStones | Its current public almanac page displays day pillar, Day Officer, mansion, clash and activity lists by calendar date. The methodology guide describes two-hour periods but does not establish the effective-day mapping across 23:00–01:00, and the reviewed daily page does not expose an auditable hourly rules table. | **Unverified; not admitted.** | Exclude its daily pillars, Yi/Ji and any hour data from validation or ingestion until it documents and passes the full Zi boundary tests. Treat its 1739 lineage claim as a research lead only; reconcile the edition and exact source passages against primary scans. |
| SHAstrology / Chinese Metasoft | SHAstrology links to a Tong Shu tool that advertises daily Yi/Ji, clash and all twelve hourly periods. Its page states free personal use and expressly prohibits copying, reproducing or redistributing the tool; the embedded output's Zi effective-date behaviour was not verifiable from the public page. | **Unverified and reuse-restricted.** | Do not ingest or redistribute its output. Exclude its calculations from validation until the 23:00/00:00/01:00 boundary behaviour is independently demonstrated. SHAstrology is the publisher of the linked tool; do not double-count a separate provider as an independent witness. |
| Cellarius daily almanac | It provides day-level almanac fields and source references, but its associated BaZi calculator defaults to midnight rollover. | **Not admitted by default.** | Bibliographic/source references may be researched, but no Cellarius calculated output is admitted as a My Luck validation fixture unless the 23:00 option is explicitly selected and tested. |

### Evidence required to reinstate any source

A source must document or reproducibly demonstrate all of the following in a named timezone and a known configuration:

1. 子时 is exactly 23:00–01:00, with 01:00 excluded.
2. 23:00 and 23:59 on civil date D use effective BaZi date D+1.
3. 00:00 and 00:59 on civil date D+1 continue to use effective BaZi date D+1.
4. 01:00 on D+1 begins 丑时 and remains on effective BaZi date D+1.
5. Day Pillar and Hour Pillar at 23:00 and 00:00 derive from the same effective Day Pillar; the Hour Pillar stem follows My Luck Forecast's fixed rule.
6. Timezone, DST and any solar-time correction are explicit and can be normalized without changing the selected 23:00 civil-clock boundary.

A source marked excluded is not a weak vote. It must not be included in majority counts, accuracy statistics, reference fixtures, training/reference datasets or user-facing source claims for those fields.

## 3. Research use of the suggested sites

The sites can still help identify terminology, user-interface patterns and questions to check against primary texts, but their calculated outputs remain ineligible until they pass the Zi-hour screen above.

- **MyTongShu:** useful clock-interval glossary and explanation of its separate day-verdict and activity layers. Its day-pillar method is described as a fixed civil-date sequence, so its daily facts are not admitted as 23:00-effective-day validation. The private activity tables are not a data source.
- **TongShuToday:** useful example of transparent rule-order documentation and correction practices, but its current public calendar changes date at midnight and splits Zi into early/late segments. Its calculated outputs are excluded; its precedence order is the site's own policy, not a universal Tong Shu rule.
- **Cellarius:** useful bibliography and source-volume references. It distinguishes classical core material from folk layers, but its BaZi calculator's default midnight convention makes default outputs ineligible.
- **CrystalStones:** a research lead for identifying possible daily fields and classical references only. Its reviewed pages do not establish the fixed Zi effective-day convention or provide a verifiable hourly ruleset; source edition and reuse permissions remain unverified.
- **Kaucim.ai:** its default Zi convention conflicts with My Luck Forecast. Do not use its default output or integrate its package as a Phase 1 reference. An MIT-licensed adapter or library does not license third-party almanac data.
- **Chinese Metasoft:** the actual provider linked by SHAstrology for Tong Shu tools. Do not double-count the directory and provider as independent sources.

## 4. Historical source work is separate from website comparison

The primary-method work remains focused on the Qing imperial 《欽定協紀辨方書》:

- Volume 11 《用事》 is the candidate source for activity-specific daily 宜/忌.
- Volume 7 《義例五》 is a separate candidate for Yellow/Black Path hour spirits, 四大吉時, 貴登天門時 and time exclusions.

Volume 7's Siku text notes that 天德黃道 is also known as 天對明星 / 寶光. This is a textual glossary observation, independent of the website outputs previously compared. It does not establish the correct hourly assignment formula.

The 24 December 2026 preliminary website comparison that included Kaucim, Cellarius, TongShuToday and Chinese Metasoft has been withdrawn as validation evidence. The providers had not all passed the strict Zi-hour screen; none of that sample's day pillars, hour labels, activity lists or clashes may be used to create production fixtures or select a method.

## 5. Source edition and scan identity caution for Volume 7

Three resources must not be conflated:

1. **Wikisource full text** identifies itself as the 四庫全書本 and labels the text 欽定協紀辨方書卷七／義例五. It is a searchable textual witness, not the selected 1741 Wuyingdian printing.
2. **CADAL06056508 / Zhejiang University scan** is explicitly labelled 卷七 and is a 98-page 四庫全書 witness. Catalog metadata estimates the edition as 1779–1787. It is a later witness, not the 1741 edition.
3. **Wikimedia Commons NLC892-GBZX0301011955-284830** is a 95-page physical fascicle labelled 第7冊 in a 24-book 1741 Wuyingdian set. 第7冊 is not proof that its contents are textual 卷七; its contents have not yet been positively mapped.

The 1741 Wuyingdian edition is bibliographically confirmed by the National Diet Library and Google Books records, but the specific 1741 leaves for textual 卷七 have not yet been positively identified in the accessible scans. The Volume 7 formulas remain preliminary and cannot be implemented until collated against the actual 1741 卷七 pages.

## 6. Rights and data handling

- Do not scrape or bulk-copy site Yi/Ji lists, translations, API payloads, hour tables or personal readings without written permission or a clear licence covering the intended commercial distribution.
- A source's code licence does not automatically license embedded traditional rule tables or returned data.
- Public methodology disclosures may be cited as research; they do not authorize copying private rule tables.
- Store only necessary, lawful comparison observations, with URL, retrieval date, version/configuration and timezone.
- Missing or unverified source data must remain unavailable; never convert missing matches into neutral or auspicious results.

## 7. Sources reviewed

- Kaucim convention disclosure: https://www.kaucim.ai/en/mcp
- MyTongShu double-hour guide: https://mytongshu.com/learn/best-hours
- MyTongShu method: https://mytongshu.com/our-method
- Cellarius BaZi method: https://cellariushoroscope.com/en-gb/four-pillars-of-destiny
- Cellarius almanac: https://cellariushoroscope.com/en-gb/chinese-almanac
- TongShuToday methodology: https://tongshutoday.com/methodology
- CrystalStones method: https://crystalstones.com/auspicious-dates/tong-shu
- SHAstrology tools index: https://shastrology.com/tools/
- Chinese Metasoft Tong Shu chart: https://chinesemetasoft.com/TongShu/Chart
- Siku full text, Volume 7: https://zh.wikisource.org/zh/欽定協紀辨方書_(四庫全書本)/全覽1
- CADAL Volume 7 scan: https://commons.wikimedia.org/wiki/File:CADAL06056508_%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B8%C2%B7%E5%8D%B7%E4%B8%83.djvu
- 1741 Wuyingdian physical fascicle 第7冊: https://commons.wikimedia.org/wiki/File:NLC892-GBZX0301011955-284830_%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B8_%E4%B8%89%E5%8D%81%E5%85%AD%E5%8D%B7_%E7%AC%AC7%E5%86%8A.pdf
- National Diet Library 1741 edition catalogue: https://ndlsearch.ndl.go.jp/en/books/R100000002-I000007567664
- Google Books 1741 Wuyingdian bibliographic record: https://books.google.com/books?id=OhKmveGMNzoC

## 8. Current conclusion

My Luck Forecast's 23:00–01:00 Zi-hour convention is fixed and non-configurable. Do not bend it to match an external website. Kaucim and Cellarius default calculations are excluded; MyTongShu is only an interval reference pending effective-day proof; TongShuToday, CrystalStones and Chinese Metasoft remain excluded from Zi-hour and pillar validation until they demonstrate the complete convention. Historical Volume 7 and Volume 11 rules remain subject to primary-edition collation, rights review and independent fixtures. No website output has been imported into the production ruleset.


## 9. Expanded site audit — 24 December 2026

This review checked live methodology pages and, where accessible, actual public almanac pages rather than relying on a site's marketing summary.

- **Kaucim.ai:** its Tong Shu page visibly lists two distinct 子 periods: 00:00–00:59 and 23:00–23:59. Its BaZi method disclosure also describes a midnight day boundary by default. Both conflict with the project's one continuous 23:00–01:00 Zi interval and 23:00 effective-day rollover. Exclude it as a calculation/reference fixture source.
- **MyTongShu:** the hour glossary is correct for the clock interval (子 23:00–00:59; 丑 01:00–02:59). However, its methodology describes day pillars as a fixed civil-date sequence and its public calendar is keyed to Malaysia civil dates. It does not publish enough detail to prove that 23:00 on D and 00:00 on D+1 share the same effective BaZi day. Keep only for terminology, interval glossary and UI research. Its private activity rules are not a data source.
- **Cellarius Horoscope:** the BaZi methodology explicitly supports both day-boundary schools. Its default is midnight (School B); it offers a separate 23:00 setting (School A). Only outputs generated with School A explicitly selected could be considered for BaZi comparison, after checking 23:00, 00:00 and 01:00. Its day-level Tong Shu page is useful for tracing fields to named 協紀辨方書 volumes, but does not provide daily 宜/忌 or a complete auspicious-hour dataset. The site itself says its reading of the 23:00 convention is not established in the classical texts it consulted; that is the site's historical position, not a reason to alter My Luck's fixed convention.
- **TongShuToday:** the live home page explicitly says the public page changes to the next day at midnight Malaysia time. It displays 子 00:00–01:00 and 子 23:00–00:00 (next day) as separate periods. This is a direct mismatch. Exclude its calculated day, activity, clash and hour outputs from validation and ingestion. Its public rule precedence is an editorial/method example only.
- **CrystalStones:** its public daily page displays date-keyed day pillar, Day Officer, mansion, clash and 宜/忌. Its guide describes two-hour periods but does not state how the 23:00–01:00 interval is assigned to an effective day; the reviewed daily page does not expose an auditable hourly rules table. It remains unverified and is not admitted. The 1739 source-lineage claim must be checked against actual edition leaves and exact passages; do not treat the website's claim as primary evidence.
- **SHAstrology:** the publisher's tool page confirms that its Tong Shu tool includes Yi/Ji, clash and twelve two-hour periods. Its terms on the tool page restrict it to personal use and prohibit copying, reproducing or redistributing it. The public page does not demonstrate the required Zi effective-date mapping. Do not copy or ingest its outputs; keep it excluded from validation unless convention evidence is published, and even then obtain explicit data rights before any use.

### Directly checked public pages

- Kaucim Tong Shu: https://www.kaucim.ai/en/tong-shu
- MyTongShu methodology: https://mytongshu.com/methodology
- MyTongShu date validation: https://mytongshu.com/methodology/accuracy
- MyTongShu double-hours: https://mytongshu.com/learn/best-hours
- Cellarius BaZi methodology: https://cellariushoroscope.com/en-gb/four-pillars-of-destiny
- Cellarius daily almanac: https://cellariushoroscope.com/en-gb/chinese-almanac/2026-12-23
- TongShuToday current almanac: https://tongshutoday.com/
- TongShuToday methodology: https://tongshutoday.com/methodology
- CrystalStones current almanac: https://crystalstones.com/almanac
- CrystalStones Tong Shu guide: https://crystalstones.com/auspicious-dates/tong-shu
- SHAstrology Tong Shu tool and its terms: https://shastrology.com/tools/tong-shu/

No output from these websites has been imported into the Phase 1 production ruleset. Their public pages are research evidence only; reuse rights, effective-date convention, and exact source lineage remain separate gates.


## Additional MyTongShu Zi-day compatibility finding (24 December 2026)

Direct review of the public method page now resolves an earlier uncertainty. Although its double-hour guide displays 子 23:00–00:59, its methodology says day pillars follow a fixed civil-date sequence. A matching hour-branch interval does not establish a matching effective day pillar. The project therefore excludes MyTongShu's day-pillar and hour-pillar outputs as validation fixtures, retaining only terminology and UI research. Its proprietary activity verdicts remain excluded.

References:
- https://mytongshu.com/our-method
- https://mytongshu.com/methodology
- https://mytongshu.com/learn/best-hours
