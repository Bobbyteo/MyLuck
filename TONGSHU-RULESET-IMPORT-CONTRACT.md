# Tong Shu Ruleset Import Contract

## Purpose

Phase 1 requires a reproducible, rights-cleared Tong Shu ruleset for daily activity 宜忌 and auspicious-hour assessments. The current repository does not contain a verified complete ruleset. This contract prepares a safe import path without inventing calendar advice or copying a commercial almanac.

The new `engine/tongshu_ruleset.py` module validates candidate source packages and exposes explicit matching only. It does not contain production rules, rank schools, resolve conflicting schools, or create favourable/neutral/unfavourable recommendations by itself.

## Required provenance

Every imported ruleset must include:

- Stable ruleset ID, name, version, publisher and exact edition.
- Source URL and licence URL, both HTTPS.
- Licence name and explicit confirmation that commercial reuse and redistribution are allowed.
- Required attribution wording.
- Calendar convention and method notes.
- Retrieval date and coverage start/end.
- IANA timezone used by the source.
- A source reference for every individual rule.

A public webpage is not, by itself, permission to copy or redistribute its contents. If the licence or permission is unclear, do not bundle the data.

## Rule structure

### Activity rules

Each activity rule must identify:
- Unique rule ID.
- Canonical activity ID.
- At least one applicable selector: Day Officer, day branch or month branch.
- Explicit polarity from -2 to +2.
- Human-readable explanation.
- Source reference within the licensed source.

### Hour rules

Each hour rule must identify:
- Unique rule ID.
- Canonical activity ID.
- Hour branch.
- Explicit polarity from -2 to +2.
- Human-readable explanation.
- Source reference within the licensed source.

## Release gates

A structurally valid, licensed package is only importable. It remains in `IMPORTABLE_PENDING_INDEPENDENT_REVIEW` until both independent review and reference fixtures are recorded as passed. Only then does the validator mark it forecast-eligible.

This is a technical gate, not an automatic endorsement of the tradition, school, or interpretation. A human methodology review and reproducible reference fixtures are still required.

## Missing data and conflicts

- No matching rule returns `None`; it is not treated as neutral.
- No activity or hour recommendation may be inferred from a zodiac clash, Day Officer alone, or branch opposition alone.
- Conflicting rules from different schools must remain separate until a documented school-selection and conflict-resolution policy is approved.
- Coverage gaps must be reported; do not extrapolate beyond the imported source's date coverage.
- The validator does not score or consolidate rules. Forecast aggregation remains disabled until the ruleset and interpretation method pass their release gates.

## Current status

**No real Tong Shu activity or auspicious-hour dataset has been imported.** The test data in `tests/test_tongshu_ruleset.py` are artificial fixtures used only to verify the schema and fail-closed behaviour. They must never be shown to users as calendar advice.

## Next dependency

Identify a source whose publisher explicitly permits redistribution and commercial reuse of the required activity and hour rules, or obtain written permission for a specified edition. Then create a source register, import the licensed content, and independently reproduce a reference sample before enabling any forecast signal.


## Candidate source audit (23 December 2026)

### 6tail/lunar-javascript — candidate for technical and rights review

- Repository: https://github.com/6tail/lunar-javascript
- Published package version observed during review: 1.7.9.
- Repository declares MIT licence and includes the standard MIT grant for use, modification, distribution and sale of the software, with copyright and licence notice retention.
- Its package description advertises daily 宜忌, 时辰宜忌, 建除十二值星, 28 lunar mansions and related calendar features.
- The README identifies it as a solar/lunar calendar library but does not, in the reviewed material, explain the original provenance of each embedded activity/hour rule or identify a specific Tong Shu edition/school.

**Decision: candidate only; not approved for bundling or as the Phase 1 authoritative ruleset.** The MIT licence is promising for the repository's software, but before adopting the embedded rule content we must establish whether the rule tables are original, traditional/public-domain facts, or derived from a third-party almanac with separate rights. We must also select and document the exact school, compare outputs against independently published references, and confirm the source's day/hour conventions match the fixed My Luck Forecast conventions.

### Other candidates not selected

- `RedSC1/chinese_lunar_almanac` declares MIT, but its repository description says its festival, deity and 宜忌 rules were ported from `cnlunar`. The upstream origin and applicable rights/attribution chain need review before use.
- `RoxyAPI/chinese-almanac-api` advertises day officers, 28 mansions, 宜忌 and auspicious-date search through a hosted API. No data redistribution rights or pricing/availability terms have been approved for this project; do not depend on it without a written provider agreement.

### Audit conclusion

There is now at least one technically promising open-source candidate, so the next step is not to copy its rules into the app. It is to audit the provenance of the embedded data and compare its outputs against a named, independently checked Tong Shu edition. The import validator remains fail-closed until that review is complete.


### Additional 6tail changelog review — 23 December 2026

The upstream changelog adds an important qualification to the candidate assessment:
- Version 1.7.0 (12 February 2025) records corrections to daily 宜忌 text and duplicate entries.
- Version 1.7.1 (5 March 2025) records a change to the default 宜忌 school/流派 and an update to the post-2018 ΔT parameter.
- Versions 1.7.5 and 1.7.6 (October 2025) record further changes/corrections to auspicious/inauspicious deity data and related calendar calculations.

This confirms that the library's almanac outputs are method/version-sensitive and have been revised over time. It does **not** identify the original source edition or establish the redistribution rights of the embedded rule tables. The MIT software licence alone is therefore insufficient evidence to approve the 宜忌/hour-rule content for My Luck Forecast.

**Decision remains unchanged: do not bundle the library's Yi/Ji or hour rules until the upstream author provides a clear provenance/rights statement and the selected school is compared with an independently named almanac edition.** The library may still be evaluated separately for calendar arithmetic after technical and licence review.

Upstream evidence:
- CHANGELOG: https://github.com/6tail/lunar-javascript/blob/master/CHANGELOG.md
- Package metadata and declared MIT licence: https://github.com/6tail/lunar-javascript/blob/master/package.json
- Project README and feature description: https://github.com/6tail/lunar-javascript/blob/master/README.md


### 6tail source-code inspection — embedded rules and fallback behaviour

A direct review of the upstream `lunar.js` implementation found:
- Daily activity suitability is read from a large embedded `DAY_YI_JI` encoded table.
- Hourly activity suitability is read from an embedded `TIME_YI_JI` encoded table.
- Day deity data is stored separately in `DAY_SHEN_SHA`.
- The public methods `getDayYi`, `getDayJi`, `getTimeYi`, and `getTimeJi` return a generic `SHEN_SHA[0]` fallback item when the relevant table lookup yields no result.

The inspected code does not itself identify the original almanac publication, author/source edition, or a rights grant for these encoded rule tables. The generic fallback also means a caller must not assume every returned array item is a genuine activity 宜/忌 entry without inspecting the library's fallback semantics.

**Integration decision:** do not import these methods directly into My Luck Forecast as forecast signals. Any future evaluation must separately establish table provenance/licensing, document the intended school/section parameter, distinguish no-match from genuine rule entries, and compare a representative daily and hourly fixture set against an independently identified almanac edition.

Technical locations reviewed:
- https://github.com/6tail/lunar-javascript/blob/master/lunar.js (embedded `DAY_YI_JI`, `TIME_YI_JI`, `DAY_SHEN_SHA` tables and the four lookup methods).
- https://github.com/6tail/lunar-javascript/blob/master/CHANGELOG.md (recorded changes to the default 宜忌 school and subsequent corrections).

This is a source-code behaviour audit, not a legal conclusion about the upstream author's rights.


### Additional source-screening findings — 23 December 2026

Two more public projects were inspected. Neither is approved as a Phase 1 Tong Shu source.

**OPN48/cnlunar**
- Repository: https://github.com/OPN48/cnlunar
- Its README says the traditional 宜忌 and related material is mainly based on 《钦定协纪辨方书》 and describes its rule scripting approach, including date/month selectors and additions/removals to daily 宜忌.
- The current repository LICENSE is not standard MIT. It labels itself “MIT + NO CLAUDE License (MITNC-1.0)” and adds an express exclusion and reservation of rights for Anthropic and its affiliates/systems. This is a non-standard, party-specific restriction and is unsuitable for a clean, broadly distributable dependency.
- The README also describes the project as non-profit/free, which is not by itself a commercial redistribution grant.
- Even though a historical source text is named, the reviewed README does not provide a complete per-table source/edition and rights chain for every embedded rule and translation.

**Decision: do not copy, bundle, or depend on cnlunar's embedded 宜忌/hour rules.** A future independent implementation based directly on a rights-cleared edition of the historical source would need its own source transcription, selector review, translation policy and fixture validation; it must not reuse the repository's code or data.

**Kuangchujia/chinese-calendar-dataset**
- Repository: https://github.com/Kuangchujia/chinese-calendar-dataset
- Its NOTICE states CC BY 4.0 for the three named data assets: solar-term instants, historical calendar reforms and a sexagenary-day table, plus their READMEs and generator scripts. It requires attribution and indication of changes.
- Its README describes the data as calendrical facts, not interpretive judgements. The machine-readable README explicitly says the dataset's scope excludes astrology/fortune-telling use.
- It contains no daily 宜忌, auspicious-hour rule tables or Tong Shu activity verdicts.

**Decision: not a Tong Shu ruleset and not to be repurposed as divination content.** It is a possible bibliographic reference for factual calendrical research, but this project will not import its data into My Luck Forecast or use it to create interpretive signals. The explicit scope statement is respected.

These checks reinforce an important distinction: a repository-level code licence, a licence for a limited data directory, and permission to reuse an almanac's interpretive content are three different things. None of the reviewed sources removes the need for a separately rights-cleared Tong Shu activity/hour ruleset.


### Primary-source methodology candidate — 《钦定协纪辨方书》 (23 December 2026)

A substantially more promising primary-source route has been identified: the Qing imperial work **《钦定协纪辨方书》**, in the *Siku Quanshu* edition.

**What the inspected source actually contains**
- Volume 10, **宜忌**, explains the selection method, lists the relevant Shen Sha / day indicators, and includes the **宜忌等第表** and **铺注条例**. The latter records how favourable and unfavourable factors are compared, when a day should omit an 宜 or 忌 label, and when a stronger prohibition remains.
- Volume 11, **用事**, defines activity vocabularies and lists 67 imperial activities, 37 civilian activities and 60 activities used in Tong Shu selection. This gives a source-grounded activity taxonomy, rather than inventing modern categories at the rules layer.
- Volumes 20–31, **月表**, organise twelve solar-term months and enumerate the 60 sexagenary days in each month, with the day's traditional classification and a cross-reference to the corresponding activity 宜忌 table.
- The book's own preface describes its purpose as examining and correcting earlier inconsistent almanac rules. Therefore, this is a specific historical school/method, not a universal consensus.

**Rights and transcription handling**
- The Wikisource edition page identifies the historical work as public domain and states its reason (author deceased for over 100 years and publication before 1931).
- The Wikisource page's modern transcription is separately offered under CC BY-SA 4.0. My Luck Forecast must not simply copy that transcription into a differently licensed proprietary application. The safer implementation path is to consult a rights-cleared scan of the original public-domain edition, create and independently proofread our own structured transcription, retain bibliographic page/volume references, and have the source/rights treatment reviewed before bundling.
- A public-domain status statement on one repository/page is useful evidence, not a substitute for jurisdiction-specific rights review.

**Decision: adopt as the leading daily-rule methodology candidate, but not yet import or enable it.** The source's complete month-table activity columns and all relevant rule precedence must be transcribed and independently checked against the original edition before forecast eligibility. Modern five-category groupings (career, wealth, relationships, health/energy and travel/activities) must be a documented product taxonomy over the historical activities, not falsely attributed to the Qing source.

**Hourly-rule gap remains open.** The inspected volumes establish daily activity rules and contain selected time-use references, but they do not yet establish a complete, reproducible twelve-double-hour auspicious/inauspicious activity ruleset for the product. Do not infer a generic hourly judgement from a day's branch clash, a day officer, or a partial time-use statement. A separate rights-cleared source or a separately documented rule derivation is still required for hourly assessments.

Primary-source reading references:
- Wikisource, *Siku Quanshu* text, full work: https://zh.wikisource.org/zh-hans/欽定協紀辨方書_(四庫全書本)/全覽1
- Volume 10, 宜忌 and rule-precedence section: see the volume 10 section within the full work.
- Volume 11, 用事 activity taxonomy: see the volume 11 section within the full work.
- Volume 20, first monthly table: https://zh.wikisource.org/zh-hans/欽定協紀辨方書_(四庫全書本)/卷二十
- The source's title and contents are also catalogued by Siku-related classical text collections; access conditions and transcription rights must be checked separately before extracting material.


### Hourly-method source found — correction to the earlier gap assessment (23 December 2026)

Further inspection of **volume 9, 《立成》**, identified an explicit time-selection framework that had not been captured in the first review:

- **时神从日干起者**: 日禄、天乙贵人、喜神、天官贵人、福星贵人、五不遇时、路空.
- **时神从日支起者**: 日建、日合、日马、日破、日害、日刑, followed by the six Yellow-Path time gods 青龙、明堂、金匮、宝光、玉堂、司命 and the six Black-Path time gods 天刑、朱雀、白虎、天牢、元武、勾陈.
- **时神随月将者**: 四大吉时.
- **时神随月将及日干支者**: 贵登天门时, with day-specific entries.
- Volume 10, 《宜忌》, states that the six Yellow-Path time gods follow the activity's applicable auspicious rules when combined with auspicious time gods, and follow applicable prohibitions when combined with inauspicious time gods; it does not assign them one universal activity-specific recommendation.

This means the same historical work offers a **candidate daily and hourly methodology**, rather than requiring an unrelated modern hourly system. However, the volume 9 calculation tables/formulae are not fully represented in the text transcription: the headings are visible, but the complete table values must be recovered from a rights-cleared original-edition scan and independently checked. The six Yellow/Black Path labels alone are not sufficient to implement the full method.

**Updated decision:** keep the hourly release gate open, but investigate volume 9 and volume 10 as the preferred source for a coherent daily/hourly ruleset. Do not infer the missing formulas or treat 時陽 / 時陰 (which volume 10 associates with 開日 / 定日) as the hourly method. Transcribe and test the complete day-stem, day-branch, month-general, 四大吉时 and 贵登天门时 calculations before enabling hourly assessments.

Reference: Wikisource full work, volume 9 section 《立成》 (time-god tables) and volume 10 section 《宜忌》 (interpretation and precedence): https://zh.wikisource.org/zh-hans/欽定協紀辨方書_(四庫全書本)/全覽1


### Original-edition scan located and rights assessment improved — 23 December 2026

The original-edition scan route has now been verified, so the earlier requirement to find an unspecified rights-cleared scan can be narrowed to a concrete source:

- Wikimedia Commons file: **NLC892-GBZX0301011955-284829, 《欽定協紀辨方書》三十六卷 第6冊**.
- File page: https://commons.wikimedia.org/wiki/File:NLC892-GBZX0301011955-284829_欽定協紀辨方書_三十六卷_第6冊.pdf
- The file description identifies the edition as **清乾隆六年（1741）武英殿刻本**, 24 volumes/sets in the full work, and credits Tianjin Library / National Library of China source collections.
- The file page marks the scan public domain as a mechanical scan of a public-domain original, and marks the original public domain (published before 1931 / author-life term). The source itself is a 1741 edition.
- This sixth scan volume contains volumes 8–9, including volume 9 《立成》 and the time-god tables. The PDF has 99 pages.

This is materially stronger than relying on a modern software repository or a modern almanac data dump. It permits an independent transcription from the historical edition without copying the modern Wikisource CC BY-SA transcription. The scan has visible digitisation markings/watermarks, which must be preserved in provenance notes; the underlying historical content remains the source of the rule transcription.

**Updated next action:** use the 1741 scan as the primary transcription reference for volume 9 hourly tables, volume 10 activity/precedence rules, volume 11 activity taxonomy, and volumes 20–31 monthly/day tables. Obtain the corresponding scan volumes from the same Commons collection. Transcribe into the import schema with page-level provenance and a second-pass proofread. The source is a leading candidate, not yet production-approved: formulas, exceptions, day/month boundaries and all table entries still require independent review and test fixtures.

The Commons file page's public-domain tag is evidence for this scan and edition, not a blanket legal opinion for every jurisdiction or every modern derivative. The My Luck Forecast release record should retain the exact file ID, edition, source institution, access date and attribution.


### Companion scan-volume lookup queue

The Commons collection lists the following adjacent fascicles from the same 1741 edition. The volume 8–9 contents of fascicle 6 are confirmed from the extracted scan text. The following are **sequence-based candidates only** until their title pages/table-of-contents are checked:

| Commons fascicle | File identifier | Directly observed start on PDF page 2 | Status |
|---|---|---|---|
| 6 | NLC892-GBZX0301011955-284829 | Volume 8, 義例六 | Verified start; volume 9 boundary still to locate. |
| 7 | NLC892-GBZX0301011955-284830 | Volume 10, 宜忌 | Verified start; volume 11 end/start page still to locate. |
| 8 | NLC892-GBZX0301011955-284831 | Volume 12, 公規一 | Verified start; volume 13 boundary still to locate. |
| 9 | NLC892-GBZX0301011955-284832 | Volume 14, 年表一 | Verified start. |
| 10 | NLC892-GBZX0301011955-284898 | Volume 15, 年表二 | Verified start. |
| 15 | NLC892-GBZX0301011955-284903 | Volume 20, 月表一 | Verified start of monthly-table section. |
| 16 | NLC892-GBZX0301011955-284964 | Volume 21, 月表三 | Verified start; the volume 22 boundary remains to be located. |
| 17 | NLC892-GBZX0301011955-284965 | Volume 24, 月表五 | Verified start. |
| 18 | NLC892-GBZX0301011955-284966 | Volume 26, 月表七 | Verified start. |
| 19 | NLC892-GBZX0301011955-284967 | Volume 28, 月表九 | Verified start. |
| 20 | NLC892-GBZX0301011955-284968 | Volume 30, 月表十一 | Verified start. |

Commons collection index: https://commons.wikimedia.org/wiki/Category:欽定協紀辨方書

Do not mark any companion volume as verified solely from the fascicle number. Check each scan's internal title/contents pages and record the actual printed volume/page before transcribing.


### 1741 scan collection inventory check — 24 December 2026

The Wikimedia Commons category for 《欽定協紀辨方書》 lists a complete 24-part Tianjin Library scan series for the 1741 Wuyingdian edition, alongside other editions/scans. This confirms that a collection-level route exists for locating the complete original-edition set; it does **not** by itself prove which scan part contains each numbered textual volume or that the required tables have been transcribed.

Relevant inventory and file records:
- Collection inventory: https://commons.wikimedia.org/wiki/Category:欽定協紀辨方書
- File list / collection record: https://commons.wikimedia.org/wiki/Commons:Library_back_up_project/file_list/NLC/天津圖書館古籍/02
- Part 6 (previously inspected as containing volumes 8–9): https://commons.wikimedia.org/wiki/File:NLC892-GBZX0301011955-284829_欽定協紀辨方書_三十六卷_第6冊.pdf
- Part 7: https://commons.wikimedia.org/wiki/File:NLC892-GBZX0301011955-284830_欽定協紀辨方書_三十六卷_第7冊.pdf
- Part 11: https://commons.wikimedia.org/wiki/File:NLC892-GBZX0301011955-284899_欽定協紀辨方書_三十六卷_第11冊.pdf
- Part 15: https://commons.wikimedia.org/wiki/File:NLC892-GBZX0301011955-284903_欽定協紀辨方書_三十六卷_第15冊.pdf
- Part 16: https://commons.wikimedia.org/wiki/File:NLC892-GBZX0301011955-284964_欽定協紀辨方書_三十六卷_第16冊.pdf
- Part 22: https://commons.wikimedia.org/wiki/File:NLC892-GBZX0301011955-285036_欽定協紀辨方書_三十六卷_第22冊.pdf
- Part 23: https://commons.wikimedia.org/wiki/File:NLC892-GBZX0301011955-285037_欽定協紀辨方書_三十六卷_第23冊.pdf

The Commons inventory identifies the scans as the 1741 Wuyingdian edition and attributes the source collection to Tianjin Library. Individual file pages carry public-domain scan markings, including the Part 7 record. Retain each file's exact page-level provenance and visible digitisation credit in the transcription register. The public-domain markings are source evidence, not a jurisdiction-specific legal opinion.

**Next transcription step:** build a scan-part-to-text-volume concordance from each part's title/contents leaves, then identify exact folio/page ranges for volume 9 《立成》, volume 10 《宜忌》, volume 11 《用事》 and volumes 20–31 《月表》. No activity or hour rule should be imported until that concordance and a second-person transcription review are complete.


### Fascicle 7 page-level inspection — 24 December 2026

**Verified directly from the scan preview:** Commons fascicle 7, file identifier `NLC892-GBZX0301011955-284830`, 95 PDF pages, is the 1741 Wuyingdian edition. The preview for PDF page 2 shows the printed heading `欽定協紀辨方書卷十`; therefore this fascicle contains the beginning of textual volume 10. The visible page image also carries the library's scan watermark/credit.

- File description and edition metadata: https://commons.wikimedia.org/wiki/File:NLC892-GBZX0301011955-284830_欽定協紀辨方書_三十六卷_第7冊.pdf
- Direct page-2 preview: https://thumb.wikimedia.org/wikipedia/commons/thumb/9/9e/NLC892-GBZX0301011955-284830_%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B8_%E4%B8%89%E5%8D%81%E5%85%AD%E5%8D%B7_%E7%AC%AC7%E5%86%8A.pdf/page2-500px-NLC892-GBZX0301011955-284830_%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B8_%E4%B8%89%E5%8D%81%E5%85%AD%E5%8D%B7_%E7%AC%AC7%E5%86%8A.pdf.jpg

**Correction to the earlier sequence-based queue:** fascicle 7 is no longer merely a likely location for volume 10; the start of volume 10 is now visually verified on PDF page 2. The end of volume 10 and the presence/start of volume 11 in this same fascicle have **not** yet been verified. Do not label fascicle 7 as containing both volumes 10 and 11 until the volume 11 title leaf is located.

This is a page-level identification only. It is not yet a transcription of the activity rules, precedence clauses or complete tables.


### Fascicle 8 page-level inspection and volume boundary bracket — 24 December 2026

A second original-edition page preview was inspected:

- Commons fascicle 8: `NLC892-GBZX0301011955-284831`, 77 PDF pages.
- PDF page 2 preview shows the printed heading `欽定協紀辨方書卷十二` and the section title `公規一`.
- File page: https://commons.wikimedia.org/wiki/File:NLC892-GBZX0301011955-284831_欽定協紀辨方書_三十六卷_第8冊.pdf
- Page-2 preview: https://thumb.wikimedia.org/wikipedia/commons/thumb/8/84/NLC892-GBZX0301011955-284831_%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B8_%E4%B8%89%E5%8D%81%E5%85%AD%E5%8D%B7_%E7%AC%AC8%E5%86%8A.pdf/page2-500px-NLC892-GBZX0301011955-284831_%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B8_%E4%B8%89%E5%8D%81%E5%85%AD%E5%8D%B7_%E7%AC%AC8%E5%86%8A.pdf.jpg

Together with fascicle 7's PDF page 2 showing the beginning of volume 10, this brackets the fascicle 7 contents between the start of volume 10 and the start of volume 12 in fascicle 8. The table of contents in the same 1741 edition identifies volume 11 as 《用事》 and volume 12 as 《公規一》. This is strong evidence that fascicle 7 carries volume 10 and volume 11, but the volume 11 title leaf has not yet been directly located in the fascicle 7 scan.

**Concordance status:**
- Fascicle 7 / PDF page 2: start of volume 10 《宜忌》 — directly verified.
- Fascicle 7: volume 11 《用事》 — bracketed by the adjacent volume starts and the edition's contents, but its own title leaf/page range remains to be located.
- Fascicle 8 / PDF page 2: start of volume 12 《公規一》 — directly verified.

Do not record the exact end page of volume 10 or start/end pages of volume 11 until the intervening scan pages have been inspected. The page previews are navigational evidence, not a substitute for transcribing and proofreading the actual rule tables.


### Correction: verified scan-part starts supersede earlier sequence estimates — 24 December 2026

The earlier companion-volume table was sequence-based and included incorrect guesses for the location of volumes 20–31. It is superseded by the directly inspected PDF page-2 title leaves listed above.

The key finding is that **volume 20 《月表一》 begins in fascicle 15**, not fascicle 12. The page-2 previews show these additional starts:

- Fascicle 15 / PDF page 2: volume 20 《月表一》.
- Fascicle 16 / PDF page 2: volume 21 《月表三》.
- Fascicle 17 / PDF page 2: volume 24 《月表五》.
- Fascicle 18 / PDF page 2: volume 26 《月表七》.
- Fascicle 19 / PDF page 2: volume 28 《月表九》.
- Fascicle 20 / PDF page 2: volume 30 《月表十一》.

The numbering of the monthly-table headings is not the same as the textual volume number: for example, volume 21 is headed 月表三. Preserve both identifiers in the transcription register.

This establishes the start locations of the target monthly-table sequence and narrows the scan set for volumes 20–31 to fascicles 15–20. It does **not** establish the exact end pages or all intervening volume boundaries. Inspect the internal title leaves and final leaves of each fascicle before assigning complete page ranges or transcribing rules. In particular, locate the exact starts/ends of volumes 21–23 within fascicle 16 and volumes 25, 27, 29 and 31 within their respective fascicles.

Source file pages (1741 Wuyingdian edition, Tianjin Library scan series):
- Fascicle 15: https://commons.wikimedia.org/wiki/File:NLC892-GBZX0301011955-284903_欽定協紀辨方書_三十六卷_第15冊.pdf
- Fascicle 16: https://commons.wikimedia.org/wiki/File:NLC892-GBZX0301011955-284964_欽定協紀辨方書_三十六卷_第16冊.pdf
- Fascicle 17: https://commons.wikimedia.org/wiki/File:NLC892-GBZX0301011955-284965_欽定協紀辨方書_三十六卷_第17冊.pdf
- Fascicle 18: https://commons.wikimedia.org/wiki/File:NLC892-GBZX0301011955-284966_欽定協紀辨方書_三十六卷_第18冊.pdf
- Fascicle 19: https://commons.wikimedia.org/wiki/File:NLC892-GBZX0301011955-284967_欽定協紀辨方書_三十六卷_第19冊.pdf
- Fascicle 20: https://commons.wikimedia.org/wiki/File:NLC892-GBZX0301011955-284968_欽定協紀辨方書_三十六卷_第20冊.pdf


The page-level scan-start observations are also maintained in `data/tongshu/source_scan_concordance.csv`. It is a navigation register, not a rules dataset: blank/unlocated volume boundaries remain explicitly unresolved, and no rule text has been imported from it.


### Secondary comparison witness located: Siku Quanshu volume 9–10

A separate scan is available in the Wikimedia Commons category:

- File: `CADAL06056510 欽定協紀辨方書·卷九~卷十.djvu`
- Collection: 四庫全書；子部；術數類.
- Source institution: Zhejiang University, via the China Academic Digital Associative Library (CADAL record 06056510).
- 231 DJVU pages.
- PDF/DJVU preview page 2 is the Siku Quanshu title leaf; preview page 3 visibly begins `欽定協紀辨方書卷九`.
- Commons file record identifies this as the Siku Quanshu text and carries a Public Domain Mark.

Source record: https://commons.wikimedia.org/wiki/File:CADAL06056510_%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B8%C2%B7%E5%8D%B7%E4%B9%9D~%E5%8D%B7%E5%8D%81.djvu

**Methodological separation:** this is a different textual witness/collection from the 1741 Wuyingdian edition held in the Tianjin Library scan series. It is useful for independently checking wording, structure and possible transcription errors, but it must not be treated as page-equivalent or assumed identical. Any discrepancy must be logged as a variant and resolved against the explicitly selected Phase 1 source edition. Its Commons Public Domain Mark is useful rights evidence, not a jurisdiction-specific legal opinion.

The witness metadata and the observed page-3 volume 9 title leaf are recorded in `data/tongshu/alternate_witnesses.csv`. No rule content is yet imported from this witness.


### Page-by-page observations added for fascicles 6 and 7

The new `data/tongshu/scan_page_observations.csv` records visible PDF-page evidence separately from the higher-level scan-part concordance:

- Fascicle 6, PDF pages 2–3: volume 8 《義例六》, folio markers 1–2.
- Fascicle 7, PDF pages 2–6: volume 10 《宜忌》, folio markers 1–5.

The page-2 opening leaf for volume 10 and each of the next four folio markers were inspected visually. Fascicle 7 page 6 still shows volume 10; therefore volume 11's start is **after PDF page 6**, but its exact page remains unlocated. The volume 10 end page and volume 11 start must not be guessed from the adjacent fascicle's volume 12 start.

The observation register intentionally distinguishes an opening leaf from continuation leaves and carries an explicit unresolved-boundary status. It is not an OCR transcript and does not yet encode the table contents.


The fascicle 7 page register has now been extended through PDF page 9. Pages 7–9 continue volume 10, with printed folio markers 6–8. Page 7 includes seasonal/use-matter headings; pages 8–9 continue the 宜忌 material. The exact start of volume 11 remains unlocated. See `data/tongshu/scan_page_observations.csv` for the page-by-page records.


### Fascicle 7 extended inspection — PDF page 10 — 24 December 2026

The Commons page preview for PDF page 10 was opened and visually checked. The central running title still reads `欽定協紀辨方書卷十`; the printed folio marker is 9. The page continues the volume 10 宜忌 discussion, so the volume 11 title leaf has not yet appeared by PDF page 10.

The page 10 observation is recorded in `data/tongshu/scan_page_observations.csv`. The page preview is direct visual evidence; no OCR or rule transcription has been made. The next inspection target is PDF page 11 onward. If a preview cannot be retrieved or the title is not legible, keep the boundary unresolved rather than extrapolating.

Source page: https://commons.wikimedia.org/w/index.php?page=10&title=File:NLC892-GBZX0301011955-284830_%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B8_%E4%B8%89%E5%8D%81%E5%85%AD%E5%8D%B7_%E7%AC%AC7%E5%86%8A.pdf


### Fascicle 7 extended inspection — PDF page 12 — 24 December 2026

PDF page 12 was retrieved as a page image and inspected. Its central running title remains `欽定協紀辨方書卷十`, with printed folio marker 11. It continues volume 10. The page-level observation is added to `data/tongshu/scan_page_observations.csv`.

The PDF page 11 thumbnail could not be retrieved reliably during this pass. It remains unclassified; the page 12 observation does not establish what page 11 contains, nor does it locate the volume 11 title leaf. The verified evidence now extends through page 12, while the volume 10/11 boundary remains open.


### Fascicle 7 extended inspection — PDF pages 13–14 — 24 December 2026

Two more page previews were retrieved and visually inspected:

- PDF page 13: central running title `欽定協紀辨方書卷十`; printed folio marker 12.
- PDF page 14: central running title `欽定協紀辨方書卷十`; printed folio marker 13.

Both continue volume 10. These observations are now recorded in `data/tongshu/scan_page_observations.csv`. The page 15 thumbnail failed to load in this pass; no conclusion is recorded for that page. The latest confirmed continuation is therefore PDF page 14, folio 13. Volume 11's title leaf remains unlocated, and the exact volume 10 end page remains open.


### Fascicle 7 extended inspection — PDF page 16 — 24 December 2026

PDF page 16 preview was successfully retrieved. Its center running title visibly remains `欽定協紀辨方書卷十`; the printed folio marker is 15. This confirms volume 10 continues at least through PDF page 16. The observation is recorded in `data/tongshu/scan_page_observations.csv`.

PDF page 15 remains unverified because its preview failed to load. Do not infer its content from pages 14 and 16. Volume 11's opening leaf is still not located.


### Fascicle 7 extended inspection — PDF page 18 — 24 December 2026

PDF page 18 was retrieved and visually inspected. Its center running title reads `欽定協紀辨方書卷十`; the printed folio marker is 17. It continues volume 10. The observation is recorded in `data/tongshu/scan_page_observations.csv`.

PDF pages 15 and 17 remain unverified because their image previews failed to load. The confirmed volume 10 continuation now reaches PDF page 18, but no volume 11 title leaf has yet been observed.


### Fascicle 7 extended inspection — PDF pages 19–20 — 24 December 2026

Two further page previews were retrieved and checked:

- PDF page 19: running title `欽定協紀辨方書卷十`, printed folio marker 18.
- PDF page 20: running title `欽定協紀辨方書卷十`, printed folio marker 19.

Both continue volume 10. The page records are in `data/tongshu/scan_page_observations.csv`. The volume 10/11 boundary remains unresolved; previews for PDF pages 15 and 17 failed in this inspection session, and neither page is assigned a volume from inference.


### Fascicle 7 extended inspection — PDF pages 21–22 — 24 December 2026

Two further page images were inspected:

- PDF page 21: central running title `欽定協紀辨方書卷十`, printed folio marker 20.
- PDF page 22: central running title `欽定協紀辨方書卷十`, printed folio marker 21.

Both remain within volume 10. Their page observations have been added to `data/tongshu/scan_page_observations.csv`. The confirmed continuation now reaches PDF page 22 (folio 21). PDF pages 11, 15 and 17 have not been reliably inspected in this pass; the volume 11 title leaf and the end of volume 10 remain unresolved.


### Fascicle 7 page 23–25 inspection status — 24 December 2026

The file description confirms that fascicle 7 is a 95-page PDF scan of the 1741 Wuyingdian edition. During this pass, the page-specific Commons viewer and direct PDF endpoints for pages 23–25 could not be retrieved by the available inspection tools. Accordingly, the corresponding rows in `data/tongshu/scan_page_observations.csv` are explicitly marked `unverified_candidate`; they are navigation targets only, not observations and not evidence that volume 10 continues on those pages.

The last confirmed volume 10 leaf remains PDF page 22 (printed folio 21). No volume 11 start or volume 10 end is claimed. Resume by obtaining a locally accessible copy or a working page-image endpoint, then visually check pages 23 onward and record only what can be read from the scan.

Commons file description (95 pages; Tianjin Library holding; 1741 Wuyingdian edition; scan marked Public Domain Mark): https://commons.wikimedia.org/wiki/File:NLC892-GBZX0301011955-284830_%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B8_%E4%B8%89%E5%8D%81%E5%85%AD%E5%8D%B7_%E7%AC%AC7%E5%86%8A.pdf


## External Tong Shu reference-site review — 24 December 2026

The user identified MyTongShu and TongShuToday as useful references. Both have now been reviewed at the level of their public methodology, validation and legal-policy pages. They are useful for methodology comparison and test-case discovery, but their published readings or proprietary compilations must not be copied into My Luck Forecast without written permission.

### 1. MyTongShu

Public references:
- About and method overview: https://mytongshu.com/our-method
- Technical methodology: https://mytongshu.com/methodology
- Validation notes: https://mytongshu.com/methodology/validation
- Day/activity reference: https://mytongshu.com/auspicious-dates
- Terms: https://mytongshu.com/terms

Published method information:
- General day verdict uses the Dong Gong (董公) date-selection system and the Twelve Day Officers, with other traditional markers.
- The public day record separates the overall 吉/平/凶 verdict from eight activity-level 宜/忌/Neutral entries.
- Public dates and times are displayed in Malaysia Time (MYT); personal readings use supplied birth date, time and place.
- Its validation page says checks include daylight-saving, midnight, missing birthplace, leap years, year/month boundaries, solar-term transitions, civil-date convention and unusual historical time zones.
- The public methodology page says internal rules and source code are not published.

Important terms restriction:
- The site terms prohibit bots/scripts, bulk copying (including systematic manual copying), building another calendar/database/service from its readings, and systematic testing intended to imitate its calculation method.
- Public traditional knowledge is distinguished from MyTongShu's own compilation, text, software and generated readings.

Project treatment: cite the public methodology as a comparison/reference only. Do not scrape, bulk-copy, systematically sample dates to reverse-engineer the method, or import its displayed calendar data. If a specific data or method licence is desired, obtain written permission from the operator first.

### 2. TongShuToday

Public references:
- About: https://tongshutoday.com/about
- Methodology and rule order: https://tongshutoday.com/methodology
- Editorial and sources policy: https://tongshutoday.com/editorial-policy
- Terms: https://tongshutoday.com/terms
- How to use: https://tongshutoday.com/how-to-use

Published method information:
- Uses a deterministic, fixed-order rules engine; AI is described as explanatory only, not the authority that chooses dates or changes verdicts.
- Its published order considers activity-specific Day Officer rules, broad warnings (including 四廢 / 受死), activity-specific stars (神煞), Black/Yellow Path, zodiac clash and seventh lunar month.
- It keeps five activity verdicts distinct: Good, Good with a note, Neutral, Not advised and Not suited.
- It explicitly avoids averaging conflicting influences into a score. The first applicable disqualifying rule determines the verdict; ranking within a verdict uses stated tie-breakers.
- It distinguishes a personal BaZi layer from the public day verdict and documents limitations of that personal layer.
- Its published source hierarchy gives the 1741 Qing imperial almanac 《欽定協紀辨方書》 priority, with other classical works and regional customs separately identified. It says a source is marked verified only after a person has read the passage in a transcription or scan.
- Hour tables are exposed in the user guide, but the reviewed methodology page does not provide enough detail to adopt its hour-selection algorithm.

Important terms restriction:
- Terms expressly prohibit scraping, crawling or automated extraction without written permission, and prohibit reproducing, redistributing, modifying or making derivative works from its site content without prior written permission.
- The editorial policy identifies its own source hierarchy and rules; these are not a licence to copy the site's compiled rule tables or prose.

Project treatment: use the disclosed methodology to identify questions and possible rule categories for independent review against primary classical sources. Do not scrape or import its compiled data. Request written permission if we need access to a data export or licensed implementation.

### 3. My Luck Forecast implementation implications

These references provide useful design comparisons, not a ready-made licensed ruleset. The project should:
1. Keep each classical source, edition, chapter/page, activity selector, rule polarity, exceptions and local custom separately traceable.
2. Decide and document the Phase 1 school and conflict policy before coding activity/hour verdicts. Do not silently combine Dong Gong, Day Officer, stars, mansion verses and regional customs.
3. Preserve separate fields for overall day verdict, each activity verdict, Day Officer, daily stars, clash notes and hour quality. A favourable overall day must not override a negative activity-specific rule.
4. Avoid numerical scores unless the selected tradition itself supports a defensible scoring system; categorical outcomes and reason trails are preferable where sources prescribe ordered rules.
5. Build reference fixtures only from primary/public-domain or explicitly licensed sources, with independent human review. Website observations may be used only within their terms and must not be collected systematically to reconstruct proprietary outputs.
6. Obtain written permission before using either site's proprietary data, rule tables, compiled readings, text or software. This is a project compliance precaution, not a legal opinion.

Status: both sites are now registered as methodology comparison references. Neither is approved as a source of importable Tong Shu production data. The existing release gate for rights-cleared, method-specific daily activity and auspicious-hour data remains in force.


## Activity-level positive-evidence policy

Each activity record must declare one of the following, independently reviewed against the selected source edition:

- `REQUIRE_YI_MATCH`: a positive 宜 result requires at least one matching positive rule. Missing positive and negative evidence remains UNCLASSIFIED.
- `SOURCE_HAS_NO_POSITIVE_YI_LIST`: the source explicitly provides no positive 宜 list for this activity. If no 忌 rule matches, the evaluator may return `NOT_LISTED_AS_AVOIDANCE`. This is **not** an affirmative 宜 result and must not be displayed as "auspicious", "suitable" or "recommended".
- No other values are accepted. In particular, a missing/unreviewed activity record must never be assigned `SOURCE_HAS_NO_POSITIVE_YI_LIST`.

A matching 忌 rule continues to return JI even when the activity has no positive 宜 list. A source-declared no-宜 policy must be stored as activity metadata, not inferred from an empty imported rule array. The result must retain the policy in its audit trace and explain the non-avoidance wording.

This distinction is required by the Volume 11 closing note, which explicitly identifies activities for which no positive 宜 days are specified while separately retaining avoidance conditions.


## Separate source scope for hourly rules

The selected Volume 11 《用事》 activity chapter does not supply a complete hourly method. Volume 7 《義例五》 is separately under audit as a candidate source for Yellow/Black Path hour spirits, 四大吉時, 貴登天門時 and time exclusions. These must be transcribed, licensed/provenance-checked, independently validated and represented as distinct rule families. Do not create hourly rules by deriving them from Volume 11 activity selectors.


## Fixed Zi-hour integration in hourly rule matching

The ruleset module now provides `resolve_tongshu_hour_context(civil_date, local_time)` and `matching_hour_rules_for_local_time(...)`. The resolver maps the local wall-clock time to its double-hour branch and calls the fixed BaZi effective-day resolver. The matcher uses that effective date for source coverage and rule selection, not the raw civil date. Therefore 23:00 on D and 00:00 on D+1 use the same effective date D+1 and 子 branch; 01:00 begins 丑. The caller must convert the event instant to the ruleset's declared IANA timezone before passing local wall time. This is a calculation integration safeguard, not a source approval or an auspiciousness rule.


## Mandatory Zi-hour convention metadata and effective-date selectors

Every importable hourly ruleset must now declare the exact provenance field:

`zi_hour_convention = "23:00-01:00_continuous_effective_day_rollover_at_23:00"`

Any other value, including midnight rollover or a split late/early Zi assignment, is rejected by the import validator. The field is mandatory because an hourly dataset cannot be imported into this project without an explicit convention statement.

Hour rules may include an `effective_date` selector. When present, it must be a valid ISO date within the declared ruleset coverage. Local-time matching resolves the effective date first using the fixed 23:00 rollover, then filters the hour rule against that effective date and hour branch. Thus 23:00 on civil date D and 00:00 on D+1 can match the same dated Zi rule, while 01:00 begins Chou.

The resolver expects the caller to convert an instant into the ruleset's declared IANA timezone before passing local date and time. It does not itself perform timezone conversion or solar-time correction. Source convention declarations still require independent evidence and review; a metadata string alone is not proof that the source actually conforms.


## CI verification — 24 December 2026

The Windows Build #74 run applied and tested the mandatory `zi_hour_convention` metadata, rejects an incompatible midnight-rollover declaration, and verifies date-specific hour rules against the effective date. The tests explicitly confirm that 23:00 on D and 00:00 on D+1 share the same effective day and that 01:00 begins Chou.

Build #74 passed 298 automated tests and 248 additional subtests, then built, smoke-tested, installed, launched and uninstalled the Windows development package. This validates the implementation and packaging path, not the truth of any external traditional almanac data. A provider's declared convention remains subject to independent verification.


## Fixed Zi-hour and effective-date requirements

Every candidate hourly ruleset must explicitly declare this exact project convention in its provenance metadata:

`zi_hour_convention = 23:00-01:00_continuous_effective_day_rollover_at_23:00`

Any source that splits Zi into early/late periods, assigns 00:00–00:59 to a different effective BaZi day, or rolls the effective day at midnight is incompatible and must be excluded. Do not convert or adapt incompatible source tables to make them fit.

The importer requires the exact convention string and rejects other values. Hourly matching must resolve the local clock interval first and match date-specific rules against the effective date returned by the fixed resolver, not the civil date. The 23:00–23:59 interval on civil date D and 00:00–00:59 on D+1 therefore share effective date D+1 and branch 子; 01:00 begins 丑.

This software convention does not, by itself, prove that a historical selector indexed by 日干 or 日支 intended the same date label. Until the selected source edition explicitly resolves that interpretation, its day-stem/day-branch selector family remains ineligible. Do not substitute a midnight convention, split Zi, or silently infer source intent.


## Mandatory hourly convention metadata

Every candidate ruleset must include this exact provenance value:

`zi_hour_convention = 23:00-01:00_continuous_effective_day_rollover_at_23:00`

The importer rejects any other value. This is a hard project invariant, not a user preference. An hour-rule source that uses a midnight rollover, splits early/late Zi, or cannot demonstrate the effective date of its day-stem/day-branch selector is not eligible.

For date-specific hour rules, matching is performed using the effective date returned by the fixed local-time resolver. The 23:00–23:59 interval on civil date D and 00:00–00:59 on D+1 both resolve to effective date D+1 and branch 子; 01:00 begins 丑. The caller must first convert the instant to the local wall-clock date/time in the declared IANA timezone.

Regression tests cover incompatible convention rejection, all twelve double-hour boundaries, continuity across midnight, and effective-date matching. A build-time guard checks that the generated importer and these tests remain present.
