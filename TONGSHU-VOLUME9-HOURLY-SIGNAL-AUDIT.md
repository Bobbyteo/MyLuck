# Volume 9 hourly selector audit

Audit date: 24 December 2026

## Source finding

The Siku Quanshu transcription of 《欽定協紀辨方書》 Volume 9 《立成》 explicitly contains several classes of time (時) selectors. This is a significant primary-method discovery for Phase 1 hourly work. The selected 1741 Wuyingdian scan still needs direct page/folio collation; the Siku transcription is a secondary research witness.

Source:
https://zh.wikisource.org/wiki/欽定協紀辨方書_(四庫全書本)/卷09

Volume 9 describes its purpose as gathering year, month, day and time auspicious/inauspicious spirits from the calendar and Tong Shu traditions into tables with their calculation methods. The time-selector sections are grouped by their calculation basis.

## Time selector groups identified

| Source grouping | Listed indicators | Calculation dependency |
|---|---|---|
| 時神從日干起者 | 日祿、天乙貴人、喜神、天官貴人、福星貴人、五不遇時、路空 | Day stem |
| 時神從日支起者 | 日建、日合、日馬、日破、日害、日刑; 青龍、明堂、天刑、朱雀、金匱、寶光、白虎、玉堂、天牢、元武、司命、勾陳 | Day branch |
| 時神隨月將者 | 四大吉時 | Monthly general (月將) |
| 時神隨月將及日干支者 | 貴登天門時; day-specific tables for stems | Monthly general plus day stem/branch |
| 時神隨日六旬者 | A separate 60-cycle time-selector section is identified | Day's position in the 60-cycle; detailed table still needs transcription |

The selector inventory is in `data/tongshu/hourly_selector_inventory.csv`.

## What this establishes — and what it does not

Established by the secondary witness:
- The Qing imperial method has a structured time-selector layer; hourly work need not be sourced from a modern commercial almanac.
- Several selectors are calculated from the day stem, day branch, monthly general or 60-cycle position.
- The method is broader than a simple generic "auspicious hour" list.

Not yet established:
- Exact 1741 Wuyingdian scan page/folio for each table.
- Full table contents and calculation rules for every selector.
- Which time selectors are favourable or unfavourable for which specific activities.
- The precedence or strength comparison between simultaneous time selectors.
- Whether a time selector is a general hour-quality marker or an activity-specific hour recommendation.
- Historical timezone/day-boundary convention for applying a selector around Zi hour.
- Independent fixtures and reference outputs.

## Critical calendar-boundary separation

The project's fixed 23:00 Zi-hour rollover is a BaZi convention. Do not automatically apply the BaZi effective-day rollover to the Tong Shu daily/hourly selector date unless the selected Xie Ji source and its historical calendar convention establish that this is correct. Keep:
1. BaZi effective day/hour pillar context.
2. Tong Shu civil almanac date.
3. Tong Shu two-hour branch and time-selector context.

These contexts may share an instant and location, but their date-boundary semantics must be documented separately. No alternative Zi-hour convention is introduced into BaZi; its fixed 23:00 rule remains unchanged.

## Engineering requirements

1. Create a separate time-selector calculation layer; do not reuse BaZi Hour Pillar as a proxy for all Tong Shu hour selectors.
2. Compute each selector from the exact source grouping (day stem, day branch, monthly general, 60-cycle).
3. Retain the 12 double-hour branch mapping, location/timezone and source calendar-date context.
4. Apply the selected method's explicit conflict/precedence policy; do not sum signals into an invented score.
5. Keep activity-specific hour guidance disabled until the source explicitly links activities to time selectors and the mapping is independently reviewed.
6. Do not label a time slot auspicious solely because one positive selector matches if the source's other applicable selectors and precedence are unresolved.

## Rights and transcription

Wikisource labels the transcription text CC BY-SA 4.0. Use it for research and cross-check only. Independently transcribe the public-domain 1741 scan for the proprietary application dataset. Record scan page, printed folio, reviewer and reference fixture for every selector table. The scan catalogue alone does not identify the relevant Volume 9 pages.


## Implementation safeguard — unresolved selector-date basis (24 December 2026)

The ruleset importer now follows this audit's mandatory separation: it returns the Tong Shu civil almanac date and the BaZi effective date as distinct values, without selecting one for the historical day-stem/day-branch hour selectors. The source-date basis remains unresolved until verified from the selected 1741 edition. While unresolved or not independently verified, the importer returns no hourly rules. It does not assume that the BaZi 23:00 rollover determines the historical Tong Shu selector date.

The continuous clock interval remains 子时 23:00–01:00; this safeguard changes only the date context used for source selectors. BaZi calculation and its fixed day boundary are unchanged.



## 24 December 2026 — Volume 9 table-structure collation update

### 1741 witness identification

The National Diet Library volume-9 scan is now directly identified at the file level:
- NDL volume transcription: [9].
- Persistent identifier: 2574127; DOI: 10.11501/2574127.
- Publisher/edition: 內府刊朱墨套印, 乾隆六年 (1741).
- Scan dimensions: 10,014 × 9,093 pixels; 105 PDF pages.
- Source record: https://commons.wikimedia.org/wiki/File:NDL2574127_%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B836%E5%8D%B7.%289%29.pdf

This verifies that a high-resolution NDL scan of the correct 1741 textual volume is available. It does **not** yet identify the PDF pages or printed folios containing each hourly table. The actual page-by-page collation against this scan remains outstanding.

### Table structure visible in the Siku Quanshu comparison witness

The Siku Quanshu text and its associated page images provide a useful structural cross-check:
- The day-stem section is headed 時神從日干起者 and contains columns for 日祿、天乙貴人、喜神、天官貴人、福星貴人、五不遇時、路空.
- The day-branch section is headed 時神從日支起者 and contains 日建、日合、日馬、日破、日害、日刑 and the named time-god columns 青龍、明堂、天刑、朱雀、金匱、寶光、白虎、玉堂、天牢、元武、司命、勾陳.
- Separate headings identify 時神隨月將者 / 四大吉時, 時神隨月將及日干支者 / 貴登天門時, and 時神隨日六旬者.
- The page images show tabular columns indexed by 日干 or 日支 and hour-branch entries. They are helpful for finding the corresponding tables in the 1741 scan, but they are not a substitute for transcribing that edition.

Comparison witnesses:
- Wikisource Siku Quanshu Volume 9 transcription: https://zh.wikisource.org/zh-hans/%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B8_(%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8%E6%9C%AC)/%E5%8D%B709
- Siku-derived Volume 9 chapter and page images: https://www.shidianguji.com/zh/book/SK1619/chapter/1l9llrk4bizp0 and https://www.shidianguji.com/zh/book/SK1619/chapter/1l9llrk4bk1mc

The Wikisource text is CC BY-SA 4.0; it is a research locator and comparison witness only. Do not copy its transcription into the app's proprietary production dataset. The Shidianguji witness is also treated as a secondary comparison aid; its page images do not establish the 1741 Wuyingdian readings.

### What remains unresolved

Neither the headings nor the table layout state which civil-date convention supplies the 日干 / 日支 at the Zi boundary. The source's use of 日干 and 日支 identifies the selector inputs, but does not, by itself, establish whether the historical Tong Shu day selector uses the civil almanac date or the project's BaZi effective date for 23:00–00:59.

Therefore:
1. Do not adopt either date basis from these comparison witnesses.
2. Keep the source basis as unresolved in the ruleset and selector inventory.
3. Keep hourly rules unavailable until the 1741 scan, its related explanatory text and independent review establish the basis.
4. Preserve the app's fixed BaZi 23:00 effective-day rollover without alteration.
5. Continue page/folio mapping in NDL2574127, then collate the same tables against the 1741 Wuyingdian witness where available.

No selector values have been accepted into production data and no hourly forecast signal has been enabled.


## NDL API route and page-search plan — continuation, 24 December 2026

The official NDL Next Digital Library API documentation confirms these research endpoints:

- Book metadata: `/dl/api/book/{PID}`.
- Whole-book OCR JSON: `/dl/api/book/fulltext-json/{PID}`.
- Page search: `/dl/api/page/search?f-book={PID}&q-contents={term}&size=100`.
- Per-page OCR/layout XML: `/dl/api/page/layout/{PID}_{page}`.
- Original scan image: IIIF Image API, `https://dl.ndl.go.jp/api/iiif/{PID}/R{7-digit-frame}/full/full/0/default.jpg`.

The NDL documentation explicitly warns that the structured XML's inferred layout and reading order are automatically generated and may contain errors. OCR, page-search hits, and layout XML are locators only; visual inspection of the IIIF page image remains mandatory. The API documentation describes these as research-accessible interfaces; this project must still observe NDL's usage terms and avoid continuous/high-volume requests.

For PID 2574127, run page searches separately for:
1. `時神從日干起者`
2. `時神從日支起者`
3. `四大吉時`
4. `貴登天門時`
5. `時神隨日六旬者`
6. `日祿` and `五不遇時` as fallback terms if heading OCR fails.

For each hit, record the API-reported page/frame number and snippet. Then retrieve its page-layout record and the matching IIIF image. Identify the printed folio independently from the image; do not infer it from the frame number. Preserve separate fields for NDL PID, NDL frame, PDF page if a downloaded PDF is later created, and printed folio.

### Access outcome in this continuation

The official API documentation was reviewed and the documented endpoint/query structure was confirmed. The live JSON API and IIIF manifest endpoints did not return content through the current research access channel, so no page-search response, OCR page number, frame number, or printed folio has been verified in this continuation. No table values are newly transcribed. This is an access limitation, not evidence that the NDL API lacks the record. Continue with the existing research helper in an internet-enabled environment or inspect the NDL digital collection manually.

Official API documentation: https://lab.ndl.go.jp/service/tsugidigi/apiinfo/
NDL digital item landing page: https://dl.ndl.go.jp/pid/2574127
NDL scan catalogue inventory identifying PID 2574127 as Volume [9]: https://commons.wikimedia.org/wiki/Commons:Library_back_up_project/file_list/NDL/197

No hourly rules, selector values, or selector-date basis are approved by this update.

## Live NDL retrieval results — 25 December 2026

The existing research helper was run successfully from a GitHub-hosted runner against the selected NDL PID. This supersedes the earlier statement that the current access channel could not retrieve the live API.

### Confirmed catalogue metadata

The NDL metadata endpoint returned:
- PID: `2574127`
- Title: `欽定協紀辨方書36卷`
- Volume: `[9]`
- Responsibility: `清允祿等奉敕撰`
- Publisher: `内府刊朱墨套印`
- Publication year: `1741` (乾隆6)
- `autoTOCFlag=false`, `index=[]`, `autoTOCindex=[]`

The IIIF Presentation manifest was also retrieved successfully. It contains one sequence with **105 canvases**, labelled 1 through 105. Canvas index N maps to the NDL IIIF image identifier `R{N padded to 7 digits}` (for example, canvas 97 maps to `R0000097`). The manifest's canvas index is not a printed folio number.

### OCR/page-layout outcome

Seven targeted page searches were run for:
- `時神從日干起者`
- `時神從日支起者`
- `四大吉時`
- `貴登天門時`
- `時神隨日六旬者`
- `日祿`
- `五不遇時`

All seven returned `hit=0` and an empty result list. This is consistent with the metadata's empty search index/TOC fields, but does **not** establish that the relevant tables are absent from the scan.

The page-layout endpoint returned HTTP 500 for test frames 1, 50, 100 and 105. No OCR text, page-layout XML, or search hit has been obtained from this NDL volume so far.

### Next image inspection

A separate research-only workflow is downloading reduced-size IIIF images for NDL frames 85–105, using the manifest's exact image identifiers. The range is chosen only as a navigation lead because a different 1741 Wuyingdian scan's Volume 9 OCR candidate places the hourly selector headings near its PDF page 97. The Tianjin Library scan is a separate digital copy; its PDF page number must not be transferred to the NDL scan.

Workflow:
- Initial metadata/search probe: https://github.com/Bobbyteo/MyLuck/actions/runs/51681109808
- Page-layout probe: https://github.com/Bobbyteo/MyLuck/actions/runs/51681339672
- IIIF manifest/canvas-map probe: https://github.com/Bobbyteo/MyLuck/actions/runs/51681460179
- Frame-image retrieval is queued/running from the latest research workflow update; verify the live run status before relying on any downloaded frames.

The IIIF manifest and search/layout artifacts are research-only. No frame has yet been visually matched to the hourly tables, no printed folio has been identified, and no selector cell has been transcribed or approved. The Volume 9 selector-date basis at Zi remains unresolved; all hourly rules/signals remain disabled.


## Catalogue-volume versus printed-fascicle correction — 25 December 2026

The successful limited image retrieval for NDL PID 2574127 is complete. Workflow #4 succeeded and downloaded 21 reduced-size IIIF images for canvases 85–105 (artifact 17805949197; SHA-256 `a842b8b93a242193d26a25322f52439b58400d93f2f1a1fed1818ffcecce7472`). The contact sheet and individual images were visually inspected.

**Critical correction:** the NDL metadata field `volume: [9]` identifies the ninth physical item/volume in the NDL multi-volume catalogue record, not necessarily printed fascicle 卷九. The parent NDL Search record states the complete work is 15 册. On the retrieved scan, the printed inner-margin marking visible on canvas 85 appears to read `卷十九`; canvas 97 is from the same physical item and also shows later almanac tables. Therefore PID 2574127 must not be cited or used as the primary scan for printed fascicle 卷九. The earlier description of PID 2574127 as “Volume 9” was an ambiguity in the catalogue field and is superseded by this visual finding.

Evidence:
- NDL Search parent bibliographic record: https://ndlsearch.ndl.go.jp/books/R100000002-I000007567664 (15 册; child items [1]–[15]).
- NDL child record for PID 2574127 is item [9]: https://ndlsearch.ndl.go.jp/books/R100000039-I2574127.
- Retrieved image workflow: https://github.com/Bobbyteo/MyLuck/actions/runs/51681579683 (success; artifact 17805949197).
- Visually inspected original NDL IIIF canvases 85 and 97 for PID 2574127. Canvas number is not a printed folio.

A separate, research-only branch `research/ndl-volume9-fascicle-check` is testing the adjacent NDL child record PID 2574121 (catalogue item [3]) because the PID mapping must be established from printed fascicle headings rather than assumed from the item number. The first attempt failed because the helper's reviewed-PID allow-list did not include 2574121; the allow-list was extended on that branch and the retry is running as workflow #6 (run 51682351573). This candidate is not yet confirmed as fascicle 卷九. Do not infer that item [3] contains 卷九; inspect its scan before accepting it.

No table values, hourly selector rules, or Zi-hour selector-date basis are approved. Production hourly signals remain disabled.


## Candidate item [3] rejected; item [11] probe — 26 December 2026

The limited IIIF image workflow for PID 2574121 (NDL catalogue item [3]) completed successfully. Artifact: https://github.com/Bobbyteo/MyLuck/actions/runs/51682351573, artifact ID 17807458216, SHA-256 `4f9e2bbfa4402b9ae5d93700ca35c42b7ff6ef0d93f957979b176b4c516f8732`. It contains canvases 1–21 and the metadata/search results.

Visual inspection of canvas 2 (NDL IIIF frame R0000002) clearly shows the title-page heading `欽定協紀辨方書卷五`; the inner-margin text also identifies `卷五·義例三`. OCR search result for 日祿 on page 48 includes the page footer `欽定協紀辨方書巻五義例三`. Thus PID 2574121 / catalogue item [3] is printed fascicle 卷五, not 卷九. Reject it as a Volume 9 source. This is direct scan evidence, not an inference from item number.

The next limited probe targets PID 2574129 / catalogue item [11], based on the public catalogue mirror listing it as item [11]. This is only a candidate; no printed fascicle identity has yet been established. Workflow #7: https://github.com/Bobbyteo/MyLuck/actions/runs/51892673686 (queued at the time of this note). Inspect title page and printed running headings before accepting any scan.

The 15-volume parent NDL record and its item numbering are not a mapping to the 36 printed fascicles. The source scan's own printed heading remains the acceptance criterion. No hourly table values, selector rules, or Zi-hour date basis are approved.


## NDL candidate item [11] rejected; next item [12] probe — 26 December 2026

The limited IIIF retrieval for PID 2574129 (NDL catalogue item [11]) completed successfully. Workflow #7: https://github.com/Bobbyteo/MyLuck/actions/runs/51892673686; artifact ID 17890256970; SHA-256 `92cef218ae47005a158bf24d85d4f5e414aff37543180397c2c22d69c11e4715`. The artifact contains IIIF canvases 1–21 and the metadata/search results.

Visual inspection of original canvas 2 / frame R0000002 shows the title-page heading `欽定協紀辨方書卷二十三`; the adjacent heading identifies `月表四`. This directly establishes that PID 2574129 / catalogue item [11] is printed fascicle 卷二十三, not 卷九. Reject it as the Volume 9 primary scan. Do not treat catalogue item [11] as printed fascicle 卷十一.

The next probe will target PID 2574130 / catalogue item [12]. This is a candidate only; its printed fascicle identity is unknown until its title page and running headings are visually inspected. The public NDL parent record describes 15 physical 册, not a one-to-one mapping to the 36 printed fascicles. Catalogue item numbering is not an acceptance criterion.

No table values, hourly selector rules, or Zi-hour selector-date basis are approved. The BaZi 23:00 effective-day convention remains fixed; Tong Shu selector-date basis at Zi remains unresolved; hourly production signals remain disabled.


## NDL candidate item [12] rejected; next candidate PID 2574128 — 26 December 2026

The corrected limited IIIF probe for PID 2574130 (NDL catalogue item [12]) completed successfully. Workflow #9: https://github.com/Bobbyteo/MyLuck/actions/runs/51893379341; artifact ID 17891260060; SHA-256 `217cb7a5e5a5ccd6ec97618c9176fdebbfadcdb1c2f40f6e13d0163ac4e76c2a`. The artifact contains canvases 1–21 and metadata/search output.

Visual inspection of original canvas 2 / frame R0000002 clearly shows the printed title `欽定協紀辨方書卷二十六`; the adjacent heading is `月表七`. Therefore PID 2574130 / catalogue item [12] is printed fascicle 卷二十六, not 卷九. Reject it as the Volume 9 primary scan. The earlier run for this candidate failed before retrieval because PID 2574130 had not yet been added to the research helper allow-list; after adding it, the corrected run succeeded.

The next candidate is PID 2574128, already present in the reviewed helper allow-list. Verify the NDL child-record number and inspect its original title page and printed running headings. Do not infer printed fascicle identity from catalogue item numbering. No table values, hourly selector rules, or Zi-hour selector-date basis are approved. Hourly production signals remain disabled.


## NDL candidate PID 2574128 rejected — 26 December 2026

The research-only NDL probe for PID 2574128 completed successfully: workflow #10 https://github.com/Bobbyteo/MyLuck/actions/runs/51918721460; artifact ID 17900227544; artifact SHA-256 `4dffeef717512a9d89cf613067556c5adc8495cc931e779bd70c03eb1211f2b7`. The artifact contains NDL IIIF canvases 1–21 and the associated manifest, canvas index and metadata.

Visual inspection of original canvas 2 / frame R0000002 (1200 × 1100 image) clearly shows the printed title-page heading `欽定協紀辨方書卷二十`; the adjacent section heading is `月表一`. Therefore PID 2574128 is printed fascicle 卷二十, not 卷九. Reject it as the Volume 9 primary scan. This is direct visual evidence, not an inference from the NDL catalogue item number or OCR.

Four inspected NDL candidates are now rejected:
- PID 2574127 / catalogue item [9] — printed 卷十九.
- PID 2574121 / catalogue item [3] — printed 卷五.
- PID 2574129 / catalogue item [11] — printed 卷二十三.
- PID 2574130 / catalogue item [12] — printed 卷二十六.
- PID 2574128 — printed 卷二十.

The NDL parent record has 15 physical catalogue items; their item numbers do not map one-to-one to the work's 36 printed fascicles. Continue checking the remaining child items systematically, using the original title page and running headings as the acceptance criterion. No hourly table values, selector rules, or Zi-hour selector-date basis are approved. BaZi's fixed continuous Zi interval and 23:00 effective-day rollover remain unchanged; Tong Shu selector-date basis remains unresolved and hourly production signals remain disabled.


## NDL candidate PID 2574122 rejected — 26 December 2026

Research-only workflow #11 completed successfully: https://github.com/Bobbyteo/MyLuck/actions/runs/51919837784; artifact ID 17901262060; artifact SHA-256 `999b712689e9c04f8f266b51d004f37605144776938508e1b130aa17798748b0`. The NDL metadata identifies PID 2574122 as catalogue volume [4] of the 36-volume work. Visual inspection of original IIIF canvas 2 / frame R0000002 (1200 × 1100) clearly shows the printed title-page heading `欽定協紀辨方書卷七` and adjacent heading `義例五`. Therefore PID 2574122 is printed fascicle 卷七, not 卷九. Reject it as the Volume 9 primary scan. This is direct visual evidence, not OCR or an inference from the catalogue item number.

Six candidates visually rejected to date: PID 2574127/item [9] = printed 卷十九; PID 2574121/item [3] = printed 卷五; PID 2574129/item [11] = printed 卷二十三; PID 2574130/item [12] = printed 卷二十六; PID 2574128 = printed 卷二十; PID 2574122/item [4] = printed 卷七. Continue systematically through the remaining NDL physical catalogue items. The catalogue item number and printed fascicle number are distinct. No hourly table values, selector rules, or Zi-hour selector-date basis are approved; hourly production signals remain disabled.


## Printed fascicle 卷九 located — 26 December 2026

A visually inspected NDL original scan has now positively identified printed fascicle 卷九 《立成》.

### Primary scan identity

- NDL PID: `2574123`
- IIIF manifest: `https://www.dl.ndl.go.jp/api/iiif/2574123/manifest.json`
- NDL research workflow #12: https://github.com/Bobbyteo/MyLuck/actions/runs/51921198849 (success)
- Artifact ID: `17901207749`
- Artifact SHA-256: `829e459df3beab9d32ff71d7900312d4e65191ddf0f2fb2ea5611cb6ffc1f00c`
- Original IIIF canvas 2 / frame `R0000002` (1200 × 1125 px) visually displays the printed title `欽定協紀辨方書卷九` and section title `立成`.
- NDL metadata and the printed title page are distinct evidence: the acceptance is based on the visible printed title page, not the catalogue child-item number.

This is the first confirmed scan of printed 卷九 in the current candidate search. It supersedes the previous candidate-only status. Six other candidates remain rejected as recorded above; the parent NDL catalogue's 15 physical items are not a one-to-one mapping to the 36 printed fascicles.

### Initial scan inspection and scope

Original canvases 3–21 were also visually inspected at reduced size. They show tables/sections including `金神從歲干起者`, `年神從歲支取納甲卦變者`, `年神從歲支順行者`, `月神從歲干起者`, `月神從三元起者`, `月神從八節九宮順逆行者`, `月神從月納音起者`, and related annual/monthly table material. These are direct visual navigation observations only; no table cells have been transcribed or accepted.

The hourly selector tables identified in the Siku comparison witness have **not yet been located in the inspected NDL canvases 1–21**. The next task is to retrieve and inspect the remaining canvases 22–105, locate the original headings for `時神從日干起者`, `時神從日支起者`, `時神隨月將者`, `時神隨月將及日干支者`, and `時神隨日六旬者`, then record each NDL canvas and printed folio independently. OCR/page-search results remain locators only.

### Workflow trigger correction

The earlier commit `b35f8a4d45c3eacb5a95bf319c50571585ce1cf9` triggered workflow #13 while a temporary incomplete workflow file was present. That temporary workflow version omitted the IIIF-manifest retrieval step and must not be used as evidence. It was immediately corrected in commit `72ac439989381c62e9a79232139882eafe0a2de4`, which triggered workflow #14. Workflow #12 on commit `a560afb79b45a0fea0def8d004467098ef04a589` independently completed successfully and produced the artifact used for this positive identification. Verify run #14's status separately; do not conflate it with the valid #12 artifact.

### Methodology status unchanged

The printed Volume 9 source is now located, but no hourly selector table has yet been transcribed, independently verified, or approved. In particular, the historical selector-date basis at Zi remains unresolved. Keep Tong Shu civil almanac date separate from BaZi effective date; do not assume the BaZi 23:00 rollover determines the historical Tong Shu selector date. No hourly rules, selector values, auspicious-hour recommendations or forecast signals are enabled. The fixed BaZi 子时 convention remains continuously 23:00–01:00 with effective-day rollover at 23:00.


### Follow-up workflow verification — 26 December 2026

Workflow #14 on the restored complete workflow definition completed successfully: https://github.com/Bobbyteo/MyLuck/actions/runs/51921848402. Artifact ID `17901224550`, SHA-256 `737dd393446afe9f24aa51b393dd3a0b7b989f9a183fc8f67136da0fe3b9349e`. This independently confirms the corrected PID 2574123 retrieval workflow runs end-to-end. Workflow #13 (temporary incomplete definition) failed as expected and is excluded from source evidence.

A new research-only workflow #15 has now been triggered to retrieve the remaining canvases 22–105 for the confirmed PID 2574123 scan: https://github.com/Bobbyteo/MyLuck/actions/runs/51922251352. It is in progress; no output from this run has yet been inspected. The research branch remains unmerged.


## Primary-scan hourly table locations identified — 26 December 2026

The full reduced-size IIIF scan retrieval for NDL PID `2574123` completed successfully.

- Research workflow #15: https://github.com/Bobbyteo/MyLuck/actions/runs/51922251352 (success)
- Artifact ID: `17902485913`
- Artifact SHA-256: `766427ceb1c179154bbaecd950be8b910adaa9eb32ab74c9ef180d391f3cf422`
- Retrieved original IIIF canvases 22–105 (84 images); together with the earlier canvases 1–21, the 105-canvas Volume 9 scan has now been visually navigated.
- Image dimensions in this retrieval are 1200 px wide. Use the NDL original IIIF service for larger crops when preparing diplomatic transcription.

### Visually located selector headings and tables

The following are direct visual observations from original NDL images, not OCR-only hits:

| NDL canvas / frame | Visible content |
|---|---|
| 35 / `R0000035` | Heading `時神從日干起者`; adjacent material includes `日神按節氣取日數者`, `四離`, `四絕` and `氣往亡`. |
| 36 / `R0000036` | Day-stem columns visibly include `日祿`, `天乙貴人`, `喜神`, `天官貴人`, `福星貴人`, `五不遇時`, `路空`; the facing page begins/continues the day-branch group with `日建`, `日合`, `日馬`, `日破`, `日害`, `日刑`. |
| 37 / `R0000037` | Continuation of day-branch time-god columns, including `天刑`, `朱雀`, `金匱`, `寶光`, `白虎`, `玉堂`, `天牢`, `元武`, `司命`; also visible are headings `時神隨月將者`, `四大吉時`, `時神隨月將及日干支者`, and `貴登天門時`. |
| 38 / `R0000038` | Continuation of table material, including the section labelled `九醜`; inspect at full resolution to establish exact table boundaries and column continuities. |
| 39 / `R0000039` | Heading `時神隨日六旬者` and its associated 60-cycle table. |

**Important numbering rule:** these are NDL IIIF canvas/frame references. They are not asserted to be printed folio numbers. The printed folio must be transcribed from the original page markings independently; do not equate frame 35 with printed folio 35.

### What this establishes

The primary 1741 Wuyingdian scan has now been positively identified as printed 卷九 《立成》, and the original images for the expected hourly selector families have been located. This resolves the source-location blocker and provides the first primary-witness page map for the hour-selector transcription.

### What remains unapproved

No individual selector cell has yet been transcribed, double-entered, or independently checked. The headings and table layout do not establish the historical selector-date basis at the Zi boundary. No hourly selector values/rules, activity recommendations, favourable-hour labels, or forecast signals are enabled. Continue to keep Tong Shu civil almanac date separate from BaZi effective date; BaZi's fixed continuous 23:00–01:00 convention and 23:00 effective-day rollover remain unchanged.

### Next source-collation work

1. Retrieve full-resolution/cropped originals for canvases 35–39 and capture all table boundaries, row/column headings and any printed folio markings.
2. Make a diplomatic transcription worksheet with one source cell per row, preserving original characters, table coordinates, NDL frame, printed folio (only once visually established), and uncertainty notes.
3. Collate the 1741 scan against the Siku comparison witness, recording variants rather than silently normalising them.
4. Obtain independent second-person verification and create test fixtures before any rules are accepted.
5. Investigate the source's explanatory text and other primary evidence for the selector date at 23:00–00:59. Keep this question unresolved until evidence is sufficient.


## High-resolution primary-scan inspection — 26 December 2026

Research workflow #16 completed successfully on branch `research/ndl-volume9-fascicle-check`:
- Workflow: https://github.com/Bobbyteo/MyLuck/actions/runs/51924680817
- Commit: `5162331b16a086fe5cd83fb15daa0d24b98e9f2f`
- Artifact: `ndl-volume9-page-search-research`, ID `17902822174`
- Artifact SHA-256: `99e4eeea1d02a595ebc7d792c1f3ab573ce39644f5bbc38ea50b56e26e51e6a9`
- Artifact contains high-resolution images for NDL PID `2574123`, frames 35–39, each 3000 × 2813 pixels.

The five original images were individually inspected. They confirm and refine the table map:

| NDL canvas/frame | Direct visual observation from 3000 px image |
|---|---|
| 35 / `R0000035` | Seasonal-day material, including `日神按節氣取日數者` and `日神按月朔取日數者`; `時神從日干起者` section begins on this spread. |
| 36 / `R0000036` | Day-stem selector columns on one side and day-branch selector columns on the facing side. Visible labels include `日祿`、`天乙貴人`、`喜神`、`天官貴人`、`福星貴人`、`五不遇時`、`路空` and `日建`、`日合`、`日馬`、`日破`、`日害`、`日刑`. |
| 37 / `R0000037` | Continuation of day-branch time gods; the spread also visibly contains `時神隨月將者`、`四大吉時`、`時神隨月將及日干支者` and `貴登天門時`. |
| 38 / `R0000038` | `九醜` section and its associated tabular entries. |
| 39 / `R0000039` | `時神隨日六旬者` heading and associated 60-cycle table; explanatory 宜忌 text follows. |

The image labels and edge/running headings identify the work and section, but a distinct printed folio numeral could not be read with sufficient confidence from these five spreads. Therefore record only NDL canvas/frame identifiers at this stage; do not equate canvas 35–39 with printed folios 35–39 or invent folio numbers.

This is a structural/source-location finding only. No individual selector cell has been transcribed, double-entered, independently reviewed or accepted. The historical date basis for selectors at Zi remains unresolved. Keep Tong Shu civil almanac date separate from BaZi effective date; all hourly production rules and signals remain disabled.

### Next transcription protocol

Prepare a diplomatic worksheet with one source cell per row. Preserve exact characters, table heading, row/column coordinates, NDL PID, IIIF frame, image dimensions, any printed folio only if independently legible, uncertainty notes, and comparison-witness variant. Transcribe the primary scan first, then collate against the Siku witness without silently normalising differences. Obtain independent second-person verification before creating executable rules or fixtures.
