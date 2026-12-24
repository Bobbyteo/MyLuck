# Tong Shu Phase 1 Implementation Plan

Status: **method identified; transcription and validation in progress; no production signals enabled**

## Selected source and edition

Leading Phase 1 method: 《钦定协纪辨方书》, 1741 Wuyingdian edition (清乾隆六年武英殿刻本), from the 24-fascicle scan collection. The original scan is marked public domain as a mechanical scan of a public-domain historical work. Use the original scan as the transcription source; do not copy the modern Wikisource CC BY-SA transcription wholesale.

Confirmed source roles:

| Source volume | Section | Implementation role |
|---|---|---|
| 9 | 立成 | Lookup tables / calculation starts for year, month, day and time gods; includes day-stem and day-branch time gods, 四大吉时 and 贵登天门时. |
| 10 | 宜忌 | Meaning of day/time gods, activity suitability, prohibitions and precedence / conflict resolution. |
| 11 | 用事 | Activity vocabulary and activity-specific 宜 / 忌 selectors. |
| 20–31 | 月表 | Twelve solar-term-month almanac tables and daily classifications; use as independent reference outputs to validate the rule engine, not as an opaque source to copy without understanding. |

Primary source references:
- Original scan metadata and public-domain status: https://commons.wikimedia.org/wiki/File:NLC892-GBZX0301011955-284829_欽定協紀辨方書_三十六卷_第6冊.pdf
- Full text reading reference: https://zh.wikisource.org/zh-hans/欽定協紀辨方書_(四庫全書本)/全覽1
- Volume 9 time-god tables are visible in the PDF text extraction around scan page 97.
- Volume 10 explains that favourable and unfavourable factors have differing strengths and must not be combined by a simplistic “any bad factor cancels all good factors” rule.
- Volume 11 lists activity-specific 宜 / 忌 selectors for activities such as opening markets, contracts/trading, receiving wealth, travel, relocation, personal care, construction and other undertakings.

## Activity precedence policy

The source-derived, activity-specific precedence design is documented in [TONGSHU-ACTIVITY-PRECEDENCE-POLICY.md](TONGSHU-ACTIVITY-PRECEDENCE-POLICY.md). This policy captures the 《铺注条例》 patterns for relative strength, 吉凶相抵, 德犹忌 exceptions, 专忌 and cross-activity suppression/substitution. It is design-only until the 1741 scan is transcribed and independently reviewed. No forecast signals are enabled by this policy.

## Daily assessment pipeline

1. Resolve the effective Chinese calendar date, solar-term month and sexagenary day using the already documented calendar conventions.
2. Calculate each applicable day god / day indicator from the volume 9 tables and relevant source rules.
3. Load the source's activity-specific 宜 and 忌 selectors from volume 11.
4. Apply volume 10's interpretation and precedence rules, including its exceptions and conditional combinations.
5. Return one of:
   - YI: source rules support the activity as 宜;
   - JI: source rules support the activity as 忌;
   - UNCLASSIFIED: the source gives neither a positive nor negative instruction;
   - CONFLICT_REVIEW: source precedence is incomplete or conflicting.
6. Validate daily outputs against the corresponding volume 20–31 monthly tables and manually checked source examples.

Do not treat UNCLASSIFIED as neutral, favourable, or unfavourable. Do not infer suitability from zodiac clash alone. Preserve the source's exact selector and explanation separately from the modern product category.

## Hourly assessment pipeline

1. Apply My Luck Forecast's fixed Zi-hour convention: 子时 is 23:00–01:00, begins at 23:00 on the previous civil date, and the BaZi day/hour derivation follows the locked project rule.
2. Calculate volume 9 time gods indexed by day stem and day branch.
3. Transcribe and validate the month-general time gods, six Yellow/Black Path gods, 四大吉时 and 贵登天门时.
4. Apply volume 10's time-god interpretation. The six Yellow/Black Path gods are not to be treated as universal activity-specific recommendations by themselves; the source says they follow the relevant accompanying auspicious or inauspicious time gods.
5. Preserve the activity-specific time signal and any general time-quality signal as separate evidence.
6. Return YI, JI, UNCLASSIFIED or CONFLICT_REVIEW for each activity/hour combination.

Do not combine the source's specialised 奇门用时法 with the general hour-god tables unless a distinct method profile is explicitly approved. A reproducible Phase 1 subset must be documented; do not mix methods merely because both appear in the same historical work.

## Modern five-category presentation mapping

The product categories remain:
- Career and work
- Wealth and financial opportunities
- Relationships and social interactions
- Health and energy (non-medical)
- Travel and important activities

The mapping in TONGSHU-ACTIVITY-TAXONOMY.md is a product taxonomy, not a claim made by the historical text. Keep historical activity IDs/terms separate from the category. Leave unmapped activities uncategorised. Exclude medical-treatment rules from the Health and Energy category.

## Data schema and provenance

Every imported rule must contain:
- unique rule ID;
- source title, edition, volume, printed page and scan page;
- original activity term / indicator name;
- selector (month, day stem/branch, hour branch, seasonal condition, or explicit date condition);
- polarity (YI, JI, or source-defined conditional);
- precedence / exception reference;
- original-source explanation reference;
- transcription status and reviewer;
- independent fixture IDs;
- rights/provenance record.

Importability is not forecast eligibility. A rule is forecast-eligible only after rights review, transcription review, independent reference fixtures and a second-person sign-off.

## Immediate transcription sequence

1. Verify scan fascicle 6 / volume 9 title and time-god tables; proofread the time-stem and time-branch tables from the original scan.
2. Verify fascicle 7 / volumes 10–11 and transcribe 宜忌 precedence plus 用事 activity selectors.
3. Verify fascicles 12–17 / expected volumes 20–31 and transcribe selected reference examples for daily output comparison.
4. Add independent tests for all ten day stems, twelve day branches, month/season exceptions, each precedence path and the fixed Zi-hour boundary.
5. Only then implement the daily/hourly rule matcher and enable forecast signals.

## Release gate

No daily or hourly Tong Shu recommendation may be shown until the complete chosen method subset is transcribed, reviewed and validated. Until then, the Phase 1 UI must continue to disclose that Tong Shu activity suitability and auspicious-hour recommendations are not available.


## Mandatory separation of BaZi and Tong Shu date contexts

The fixed project Zi-hour convention is not negotiable:

- The clock interval is one continuous 子时 from 23:00 through 00:59.
- The BaZi effective day changes at 23:00.
- The BaZi Day Pillar and Hour Pillar calculation at both 23:00–23:59 and 00:00–00:59 use the same effective day; the Hour Pillar stem is derived from that effective Day Pillar.
- 01:00 begins 丑时.

Do not silently assume that every historical Tong Shu time-selector table uses the same day context as the BaZi Hour Pillar. Volume 9 classifies some time gods as arising from the day stem or day branch, but the searchable secondary witness does not by itself establish which day label is used at the 23:00–01:00 boundary. This must be resolved from the selected source edition and its own rules before the Tong Shu hourly layer is enabled.

Implementation must therefore keep explicit fields for:
1. civil local date/time and IANA timezone;
2. BaZi effective date under the fixed 23:00 rule;
3. Tong Shu almanac date context under the selected Xie Ji method;
4. two-hour branch for the local clock time;
5. day stem/branch inputs actually used by each Volume 9 time-selector family.

No Tong Shu hour selector indexed by 日干 or 日支 may be evaluated if its source-defined day context is unresolved. Do not substitute a midnight convention, split early/late Zi, or change the fixed BaZi convention to make an external website agree. External site outputs that do not explicitly pass the continuous Zi and effective-day screen remain excluded from validation and data ingestion.


## 24 December 2026 — primary-scan confirmation for Volume 9

A targeted search has now located direct OCR/indexed page references inside the **1741 Wuyingdian edition**, rather than relying only on the Siku transcription:

- The Wikimedia-hosted Tianjin Library scan is physical fascicle **第6冊**, file identifier `NLC892-GBZX0301011955-284829`.
- Indexed page 62 of that scan shows the heading **欽定協紀辨方書卷九／立成** and the opening text of Volume 9.
- Indexed page 75 also identifies 卷九／立成 and shows the original table layout.
- Indexed page 89 shows the six-path spirit table headings including 青龍、明堂、天刑、朱雀、金匱 and associated branches.
- Indexed page 96 shows the day-branch/day-building table and six-path sequence headings, including 青龍、助堂、天刑、朱雀、金匱、寶光、白虎、玉堂、天牢、元武.

This is a meaningful bibliographic correction: the exact 1741 scan fascicle containing textual 卷九 is now positively identified as **第6冊**, not inferred from a fascicle number. The search-indexed page extracts establish page location and visible headings; they do not yet constitute a complete manual transcription of the original table cells.

Direct scan links:
- Volume 9 opening, scan page 62: https://upload.wikimedia.org/wikipedia/commons/1/1a/NLC892-GBZX0301011955-284829_%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B8_%E4%B8%89%E5%8D%81%E5%85%AD%E5%8D%B7_%E7%AC%AC6%E5%86%8A.pdf#page=62
- Volume 9 table page 75: same PDF, #page=75
- Volume 9 six-path table page 89: same PDF, #page=89
- Volume 9 day-branch/hour-god table page 96: same PDF, #page=96

**Next:** obtain high-resolution page images for the relevant tables and transcribe them cell-by-cell, retaining both original scan page and printed leaf/page references. Do not implement any hourly formula from OCR alone.


## 24 December 2026 — Volume 9 primary scan transcription findings

The OCR-indexed 1741 Wuyingdian scan (Tianjin Library physical fascicle 第6冊) has now exposed the Volume 9 hourly selector headings and provisional values. The detailed cell-by-cell working record is in `TONGSHU-VOLUME7-HOURLY-METHOD-AUDIT.md`, section 10.

The scan distinguishes at least six families: selectors from 日干, selectors from 日支, selectors following 月將, 勾陳／司命, 四大吉時, 贵登天門時, and selectors following the sixty-day cycle. These are separate source methods, not interchangeable labels for a generic auspicious-hour list.

Two OCR-indexed rows were extracted:
- 時神從日干起者: 甲寅、乙卯、丙巳、丁午、戊申、己酉、庚亥、辛子、壬丑、癸辰.
- 時神從日支起者: only ten day-branch columns are visible in the extraction (子 through 酉); 戌 and 亥 are missing.

The day-branch table is incomplete in the available extraction. The day-stem row and the remaining hourly families also require visual verification against the page image. No values have been imported into production data or used to generate forecasts.

### Immediate next source tasks

1. Manually collate every Volume 9 selector cell against the high-resolution page image, including missing 戌／亥 day-branch entries.
2. Determine the intended day-stem/day-branch date basis for the source's hour selectors and document it explicitly; My Luck's fixed BaZi effective day remains 23:00 rollover regardless.
3. Identify the 1741 Wuyingdian physical fascicle and scan pages containing textual 卷十《宜忌》 and 卷十一《用事》. Do not infer their physical fascicle numbers from textual volume numbers.
4. Transcribe Volume 11 activity IDs and Volume 10 precedence/strength rules only after primary-page identity is confirmed.


## Retracted — earlier Tianjin scan page claim

The earlier assertion that PDF page 7 is the opening of Volume 11 is withdrawn. The structured scan-page register records pages 7–22 as Volume 10 continuation and pages 23–25 as unresolved candidates. The exact Volume 11 opening page in the Wuyingdian fascicle has not been verified. The NDL separately catalogued Volume 11 scan is a parallel edition witness, not evidence that the same folio appears at a particular page in the Wuyingdian scan.

## 24 December 2026 — scan evidence correction and activity mapping guard

A cross-file consistency audit identified that the earlier narrative claim that Volume 11 begins on PDF page 7 was inconsistent with the scan-page register. The structured register currently records pages 7–22 as Volume 10 continuation and pages 23–25 as unresolved candidates. The Volume 11 primary-scan location is therefore reset to **unverified** until the running title is read from an actual page image. The earlier page-7/page-8 Volume 11 claim is retracted; it must not be used as transcription provenance.

The Commons file page for fascicle 7 confirms the 1741 Wuyingdian edition, Tianjin Library provenance and a 95-page PDF, but reports page dimensions of only 639 × 1,204 pixels. That is not a high-resolution transcription source. We need to obtain a better scan from the library or locate a separate high-resolution digitisation before character-level transcription.

A second consistency correction was made to `data/tongshu/activity_category_crosswalk.csv`: 求醫療病 is no longer mapped to the Phase 1 Health and Energy category. The Health and Energy category is explicitly non-medical; traditional medical-treatment timing must not be presented as health guidance or as a reason to delay care.

These corrections preserve the fail-closed state: no Volume 11 activity rule and no medical-treatment recommendation is enabled.


## 24 December 2026 — high-resolution primary scan route identified

The low-resolution Tianjin Library scan is no longer the only source option. Wikimedia Commons' category index lists the National Diet Library's 1741 edition scans by textual volume. Two exact files are now confirmed:

- Volume 10 《宜忌》: NDL2574128, DOI 10.11501/2574128, 102 pages, 9,993 × 9,160 pixels.
- Volume 11 《用事》: NDL2574129, DOI 10.11501/2574129, 102 pages, 9,993 × 9,070 pixels.

The Commons file descriptions identify the National Diet Library as source, publication date 1741 乾隆六年, and 内府刊朱墨套印. This is a higher-resolution parallel scan suitable for visual collation. Exact page/folio mapping remains outstanding; the earlier unverified Tianjin PDF page 7 claim remains withdrawn.

Volume 10 and 11 scan records have been added to `data/tongshu/source_scan_concordance.csv`; Volume 11 evidence is now marked as edition-volume verified but page-level pending. No rule data has been enabled.


The same NDL collection also provides Volume 9 《立成》 as NDL2574127 (DOI 10.11501/2574127; 105 pages; 10,014 × 9,093 pixels). This gives high-resolution parallel witnesses for all three key volumes: 9 《立成》, 10 《宜忌》 and 11 《用事》. These are catalogue-confirmed 1741 imperial palace red/black overprint edition volumes, but are not assumed identical to the Wuyingdian scan; cross-edition collation is required before production transcription.


## NDL Next Digital Library OCR/API workflow (24 December 2026)

NDL's Next Digital Library documents public APIs that can accelerate primary-source collation:

- Book search: `https://lab.ndl.go.jp/dl/api/book/search?keyword=...`
- Full OCR JSON: `https://lab.ndl.go.jp/dl/api/book/fulltext-json/{PID}`
- Full OCR ZIP: `https://lab.ndl.go.jp/dl/api/book/fulltext/{PID}`
- Page search: `https://lab.ndl.go.jp/dl/api/page/search?f-book={PID}&q-contents=...`
- Page-level OCR/layout XML: `https://lab.ndl.go.jp/dl/api/page/layout/{PID}_{PAGE}`
- IIIF image: `https://dl.ndl.go.jp/api/iiif/{PID}/R{FRAME}/full/full/0/default.jpg`

NDL says OCR text includes page-coordinate information. It also says the structured XML layout and reading order are experimental and may contain errors. OCR is therefore a discovery aid only. Every rule selector, table cell and exception must be checked visually against the matching scan before acceptance.

The Next Digital Library viewer search result confirms the 1741 book and a sample PID 2574125 for catalogue volume [7]. Exact PID mapping and OCR availability for the candidate Volume 9, 10 and 11 files (2574127, 2574128, 2574129) still require individual API checks. Do not assume the Wikimedia Commons file identifier and Next Digital Library PID are interchangeable without a successful metadata response.

NDL technical references:
- https://lab.ndl.go.jp/service/tsugidigi/apiinfo/
- https://lab.ndl.go.jp/service/tsugidigi/tsugidigi_en/
- https://www.ndl.go.jp/en/dlib/standards/lod/uri
- https://lab.ndl.go.jp/dl/book/2574125?page=13

Next: verify each PID via Book API; if OCR is available, collect only the relevant pages and build a review sheet with OCR text, coordinates, page-image reference, corrected transcription, confidence and reviewer notes. No OCR-only rule activation.


## Reference-source filter updated — fixed Zi effective day (24 December 2026)

MyTongShu's public method statement says day pillars follow the fixed civil-date sequence even though its glossary shows 子 as 23:00–00:59. Its day- and hour-pillar outputs are therefore excluded as validation fixtures. Kaucim's default late-Zi rule and TongShuToday's split Zi listings are also excluded. Cellarius defaults to midnight and is not admitted unless a separate 23:00 profile can be captured and independently checked. CrystalStones and SHAstrology remain unverified and are not admitted.

The project will not relax the fixed convention to fit a reference source. A source must prove that 23:00–00:59 is one continuous Zi interval and that both halves use the same effective BaZi day, with the effective day rolling at 23:00. A displayed 子 label or clock interval alone is insufficient.


A machine-readable admission register has been added at `data/tongshu/reference_admission_matrix.csv`. It records the observed Zi clock interval, effective-day behaviour, admission status and permitted research use for MyTongShu, Kaucim.ai, Cellarius, TongShuToday, CrystalStones and SHAstrology. This register is a source-screening aid, not an endorsement of any source's calculation accuracy.


## 24 December 2026 — NDL OCR retrieval helper added

Official NDL API documentation confirms:
- Book metadata: `/dl/api/book/{PID}`.
- Full OCR JSON with text and coordinate data: `/dl/api/book/fulltext-json/{PID}`.
- Full OCR ZIP: `/dl/api/book/fulltext/{PID}`.
- Page-level structured OCR/layout: `/dl/api/page/layout/{PID}_{PAGE}`.
- The OCR dataset is not universal: full-text retrieval is offered for eligible digitised books whose rights status is marked expired and which are included in NDL's dataset.
- The layout/reading-order XML added in August 2025 is experimental and may contain errors.

A standalone research-only utility is committed at `research/ndl_ocr_probe.py` in the repository. It is kept outside the packaged application source. It is restricted to the three reviewed candidate PIDs (2574127, 2574128, 2574129), saves raw metadata and OCR JSON, exports a review CSV with OCR text and coordinate payload, and can retrieve selected page-layout records. It records retrieval failures rather than treating unavailable OCR as empty content. It does not ingest data into the app or create forecast rules.

Example after the next Windows CI artifact is built, or in a local Python 3.10+ environment:
```powershell
python research/ndl_ocr_probe.py --pid 2574129 --output ndl_ocr_research --page 1 --page 2
```

The first task is to verify the exact NDL PID-to-volume mapping through the metadata response and confirm OCR endpoint eligibility. Then use OCR snippets to locate likely pages, visually inspect original scans, record PDF page and printed folio separately, and have a second reviewer confirm every selector. OCR confidence or search hits alone do not make a rule eligible.

Official references:
- https://lab.ndl.go.jp/service/tsugidigi/apiinfo/
- https://lab.ndl.go.jp/service/tsugidigi/tsugidigi_en/
- https://lab.ndl.go.jp/news/2025/2025-08-26/


### NDL helper response-format correction

NDL documents the page-layout endpoint as structured XML, whereas the full-book endpoint is JSON. The generated research helper therefore saves page-layout responses as raw `.xml` files and keeps full-book OCR as JSON. This avoids assuming that both API families return the same format. XML reading order remains experimental and must be checked against the scan.


### NDL API use and permission boundary

The NDL Next Digital Library terms state that API use may be freely available without application except for commercial and continuous use; other uses should contact NDL. Therefore:

- The standalone probe is for limited manual research only and is not part of the Windows installer.
- Do not run it as a continuous scheduled crawler, CI download step or production app dependency.
- Before any commercial or continuous API use, obtain NDL's permission/clarification.
- The NDL material's Public Domain Mark does not automatically answer separate API-service terms or other rights questions.
- Record that OCR text/layout was machine-generated and processed, retain source attribution and do not present NDL as having authored our corrected transcription.

NDL's English terms: https://lab.ndl.go.jp/service/tsugidigi/tsugidigi_en/


### Targeted NDL retrieval and offline tests (24 December 2026)

The NDL API specification confirms the endpoint shapes used by the helper: book metadata at `/book/{PID}`, OCR JSON at `/book/fulltext-json/{PID}`, and page search at `/page/search?f-book={PID}&q-contents={TERM}`. Page search returns matching page/frame snippets and is preferable for initial page discovery to downloading the entire OCR payload. The helper now supports:
- `--metadata-only` to confirm the PID/title/volume metadata without requesting OCR;
- repeated `--search-term` parameters for targeted OCR page searches;
- `--skip-ocr` to avoid a full-book download while searching or retrieving page layout;
- full OCR JSON and coordinate export only when explicitly requested.

The NDL Commons catalogue index independently lists PIDs 2574127, 2574128 and 2574129 as volumes 9, 10 and 11 respectively, all dated 1741 and identified as 内府刊朱墨套印. This confirms the public scan-to-volume mapping; it does not yet confirm that all three PIDs are included in the Next Digital Library OCR corpus. Metadata and OCR endpoint availability must still be checked separately.

Five offline unit tests now cover OCR response-shape normalization, URL encoding of Chinese search terms, metadata-only no-download behaviour, targeted page-search mode, and rejection of unreviewed PIDs. These tests do not call NDL or claim that the live endpoints have been tested.

References:
- NDL API specification: https://lab.ndl.go.jp/service/tsugidigi/apiinfo/
- NDL Commons volume index: https://commons.wikimedia.org/wiki/Commons:Library_back_up_project/file_list/NDL/197
- NDL Volume 11 scan record: https://commons.wikimedia.org/wiki/File:NDL2574129_%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B836%E5%8D%B7.%2811%29.pdf


## Implementation status — separate Tong Shu and BaZi hour date contexts (24 December 2026)

The ruleset importer has been corrected to preserve the distinction already required by this plan. The continuous Zi clock interval remains 23:00–01:00, but the date used by a historical Tong Shu day-stem/day-branch selector is no longer assumed to be the BaZi effective date.

The resolver now exposes both the Tong Shu civil almanac date and the BaZi effective date. A candidate hourly ruleset must declare its source-defined selector-date basis as unresolved, civil_almanac_date or bazi_effective_date. The current Volume 9 basis remains unresolved, so hourly rule matching returns no rules until the source basis is documented and independently verified. This does not alter the fixed BaZi 23:00 rollover.



## 24 December 2026 — Volume 9 high-resolution witness and table-structure collation

The high-resolution National Diet Library scan for textual Volume 9 is now verified at file level: NDL PID 2574127 / DOI 10.11501/2574127, catalogue volume [9], 1741 乾隆六年, 內府刊朱墨套印, 105 pages, 10,014 × 9,093 pixels. The file page is https://commons.wikimedia.org/wiki/File:NDL2574127_%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B836%E5%8D%B7.%289%29.pdf.

A Siku Quanshu comparison witness confirms the Volume 9 table families and headings: selectors from 日干, 日支, 月將, 月將 combined with 日干支, and 日六旬. The day-stem and day-branch table layouts are visible in the comparison witness's page images. This establishes the structure to search for in the 1741 scan, not the exact 1741 readings or page/folio locations.

The 1741 scan's individual hourly-table pages and printed folios have not yet been located and visually collated. More importantly, the table headings do not define the historical selector date basis at 子时. The Tong Shu source date must therefore remain unresolved; the fixed BaZi effective-day rollover at 23:00 is not to be borrowed as an assumed Tong Shu selector rule. The ruleset importer now fails closed while that source question is unresolved.

Next source task: locate the table headings and full table extents in NDL2574127, record PDF page and printed folio separately, and compare each table with the Wuyingdian witness. Do not import OCR-derived or secondary-witness cells into production.
