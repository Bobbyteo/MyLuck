# Volume 7 hourly and Yellow/Black Path method audit

Audit date: 24 December 2026
Status: historical method candidate; not yet approved for production calculations.

## 1. Source scope

The Qing imperial 《欽定協紀辨方書》 Volume 7 《義例五》 is a relevant primary-method candidate for the Phase 1 hourly layer. Its table of contents and text cover:
- 黃道黑道十二神 (twelve Yellow/Black Path spirits), for both day and time.
- 天乙貴人 and other nobleman/star systems.
- 四大吉時（四煞沒時）.
- 貴登天門時.
- 五不遇時, 九醜, 旬中空亡 and 截路空亡.

The available full-text witness is the Siku Quanshu transcription; ManticArts provides a page-by-page transcription with folio labels; Xuebz provides a modern annotated transcription and explanation. These are research witnesses, not the selected 1741 Wuyingdian scan. Do not copy modern translations, diagrams or explanatory prose into the proprietary product. Each formula must be collated against the intended primary scan before production use.

References:
- Siku Quanshu text: https://zh.wikisource.org/zh/欽定協紀辨方書_(四庫全書本)/全覽1
- ManticArts Volume 7 transcription: https://www.manticarts.com/zh-hant/texts/KR3g0051/007?page=1
- Xuebz annotated Volume 7: https://xuebz.com/baike/guoxue/xiejibianfangshu/7-juan7

## 2. Twelve Yellow/Black Path spirits

The chapter identifies six Yellow Path spirits:
- 青龍 — Green Dragon
- 明堂 — Bright Hall
- 金匱 — Golden Coffer
- 天德 — Heavenly Virtue
- 玉堂 — Jade Hall
- 司命 — Life Governor

And six Black Path spirits:
- 天刑 — Heavenly Punishment
- 朱雀 — Vermilion Bird
- 白虎 — White Tiger
- 天牢 — Heavenly Jail
- 元武／玄武 — Black Tortoise
- 勾陳 — Hooked Array

The text gives different explanatory traditions and cycles for assigning the spirits to dates and hours. It includes Li Dingzuo's starting-branch explanation, a 考原 rule for starting the daily sequence and hourly sequence, and a later explicit 按 section that proposes using 天罡加建: add the Tian Gang to 建, using 月建 for date selection and 日建 for time selection. This is a source-internal method discussion, not one simple unambiguous formula.

**Do not implement a convenient sequence copied from a modern site without first resolving which formula the selected edition adopts and how the chapter's 按 section relates to the preceding quotations.** The primary scan collation and a method-selection note must record the chosen interpretation.

## 3. 天德 and 寶光 naming reconciliation

Volume 7 explicitly notes that the Yellow Path spirit 天德 is also called 天對明星 and 寶光. Therefore the 24 December 2026 labels seen on Kaucim (天德) and on TongShuToday / Chinese Metasoft (寶光, Precious Light) are alternate names for the same Yellow Path spirit in this source context, not necessarily different hour calculations.

The external comparison document has been updated to avoid treating this label difference as a calculation conflict. Exact hour assignment still needs to be checked against the primary formula.

## 4. Do not conflate three different time-selection outputs

Volume 7 discusses several related but distinct systems:

### A. Yellow/Black Path hour spirit
The twelve spirits are assigned to the twelve double-hours using a day-based method. The Yellow Path six and Black Path six are displayed as the spirit governing that hour. This is the most direct candidate for a 12-slot hour table.

### B. 四大吉時（四煞沒時）
The chapter separately describes the Four Great Auspicious Times, based on 月將加時 and the four-sha method. The cited rule groups months into:
- 四孟月 (寅申巳亥): 甲、丙、庚、壬 hours.
- 四仲月 (子午卯酉): 癸、乙、丁、辛 hours.
- 四季月 (辰戌丑未): 艮、巽、坤、乾 hours.

This is not simply the six Yellow Path hour spirits. The rule uses 24-mountain / stem-and-direction concepts and requires careful conversion to modern local clock intervals before any display.

### C. 貴登天門時（神藏煞沒）
The chapter treats this as a separate Great Six Ren (大六壬) timing method based on 月將加時 and the Heavenly Nobleman reaching 乾亥 (the Heavenly Gate). It explicitly distinguishes this from 四煞沒時 and discusses day stem, yin/yang nobleman and double-mountain time boundaries.

This method is substantially more involved than a simple 12-branch hourly table. It must remain a separate optional traditional marker unless fully transcribed, implemented and validated.

The chapter also lists 五不遇時, 九醜, 旬中空亡 and 截路空亡. These are potential warning/exception layers, not interchangeable with the three outputs above.

## 5. Project display and calculation proposal

Subject to primary-source validation, the app should keep separate fields for:
1. Hour's Yellow/Black Path spirit and its source label.
2. Four Great Auspicious Times (only after 24-mountain/time conversion is validated).
3. Nobleman Enters the Heavenly Gate (only after the full 六壬 calculation is validated).
4. Additional hour exclusions (五不遇時, 九醜, 旬空, 截路空亡), each with its own source and rule explanation.

Do not collapse all of these into one generic "lucky hour" boolean. A Yellow Path hour does not automatically mean every activity is suitable, and an hour exclusion must not be inferred from a day-level clash.

## 6. Zi-hour and timezone integration

The project convention remains fixed: Zi hour is 23:00–01:00, beginning at 23:00 on the previous civil date; the BaZi effective day changes at 23:00. Kaucim's documented default late-Zi rule is incompatible and its default output must be excluded; a split early/late display alone does not prove conformance. Only sources that demonstrate both segments share the effective day D+1 may be used. The implementation must preserve one continuous two-hour Zi interval and derive its Hour Pillar from the effective BaZi Day Pillar.

Do not assume that every Tong Shu time-selection formula uses the same day context as BaZi merely because both use the twelve double-hours. Record separately:
- civil event date/time and IANA timezone;
- BaZi effective day under the fixed 23:00 rule;
- Tong Shu almanac date context as defined by the selected source;
- local clock interval of each double-hour.

## 7. Release gates

1. Collate Volume 7's relevant folios against the 1741 Wuyingdian scan.
2. Record the exact source wording and the chosen rule among the source's quoted and adjudicated formulae.
3. Build calculation tables from the selected method, not from a third-party output.
4. Create independent date/hour fixtures across all 12 day branches and relevant solar-month groups.
5. Compare the resulting Yellow/Black Path hour spirits against multiple published calendars, recording disagreements rather than majority-voting.
6. Independently validate the Four Great Auspicious Times conversion and the Nobleman Enters the Heavenly Gate algorithm before enabling either.
7. Verify the Zi-hour continuity, timezone and local-time presentation.
8. Keep hourly recommendations disabled until all applicable gates pass.

## 8. Research conclusion

Volume 7 supplies a plausible historical foundation for the hourly layer, but it also exposes method complexity and source-internal differences that modern almanacs may conceal. The immediate engineering task is to collate the selected primary scan and formalise the Yellow/Black Path hourly rule first. The Four Great Auspicious Times and Nobleman Enters the Heavenly Gate should remain separate, later submodules. No hourly forecast has been enabled by this audit.


## Edition and scan identity audit — 24 December 2026

A bibliographic check found that three resources previously grouped too loosely must be distinguished:

1. **Wikisource full text:** the cited page explicitly labels the text as the 四庫全書本 and identifies 欽定協紀辨方書卷七／義例五. It is a useful searchable textual witness for locating passages, but it is not proof of wording in the selected 1741 Wuyingdian printing.
2. **Source Library / CADAL06056508:** the scan is explicitly titled 卷七 and is a 98-page Zhejiang University Library / CADAL scan. Its catalog metadata describes a 四庫全書 witness and estimates the edition as 1779–1787. It is a later textual witness, not the 1741 Wuyingdian edition. It may assist collation, but must not be described as the selected primary printing.
3. **Wikimedia Commons NLC892-GBZX0301011955-284830:** this is a 95-page scan labelled 第7冊 of a 24-book 1741 Wuyingdian set from Tianjin Library. “第7冊” is a physical book/fascicle label, not proof that the file contains textual 卷七. Its contents must be inspected before citing it for 卷七.

The 1741 Wuyingdian edition itself is independently confirmed by the National Diet Library catalogue and Google Books bibliographic records, but the specific 1741 leaves for textual 卷七 have not yet been positively identified in the accessible scans. Consequently, the formulas in this audit remain a preliminary reading of the Siku full text and secondary transcription. **No formula from this audit is ready for production implementation until it is collated against the actual 1741 卷七 pages.**

References:
- Siku full text, explicit 卷七／義例五: https://zh.wikisource.org/zh/欽定協紀辨方書_(四庫全書本)/全覽1
- CADAL / Zhejiang University scan explicitly labelled 卷七: https://commons.wikimedia.org/wiki/File:CADAL06056508_%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B8%C2%B7%E5%8D%B7%E4%B8%83.djvu
- 1741 Wuyingdian physical fascicle 第7冊 (not yet mapped to textual juan): https://commons.wikimedia.org/wiki/File:NLC892-GBZX0301011955-284830_%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B8_%E4%B8%89%E5%8D%81%E5%85%AD%E5%8D%B7_%E7%AC%AC7%E5%86%8A.pdf
- National Diet Library catalogue, 1741 edition: https://ndlsearch.ndl.go.jp/en/books/R100000002-I000007567664
- Google Books, 1741 Wuyingdian bibliographic record: https://books.google.com/books?id=OhKmveGMNzoC


## 9. Textual extraction from the searchable Volume 7 witness — 24 December 2026

The searchable Siku Quanshu transcription and the ManticArts page-by-page transcription were checked against one another for the relevant 《義例五》 passage. Both locate the same sequence in the section beginning 黃道黑道.

### 9.1 The chapter's quoted 考原 formula

The text first quotes a rule attributed to 《考原》. It gives a set of starting branches for the twelve spirits and then states:

> 起時則子日申時起青龍酉時為明堂依次順數

Operationally, this is a candidate table-sequence rule: on a 子 day, 申 hour starts at 青龍, 酉 is 明堂, and the sequence proceeds in order. This is not yet selected for My Luck because the same passage proceeds to a compiler's own 按 section that discusses a different basis.

### 9.2 The compiler's subsequent 按 method

The following section assigns the twelve spirit names to branches:

| Branch | Spirit |
|---|---|
| 子 | 司命 |
| 丑 | 勾陳 |
| 寅 | 青龍 |
| 卯 | 明堂 |
| 辰 | 天刑 |
| 巳 | 朱雀 |
| 午 | 金匱 |
| 未 | 天德 |
| 申 | 白虎 |
| 酉 | 玉堂 |
| 戌 | 天牢 |
| 亥 | 元武 |

It then states the method as **天罡加於建上**, and explicitly distinguishes date selection from time selection: date selection adds 天罡 to 月建; time selection adds 天罡 to 日建. The spirit governing the resulting branch determines whether the influence is auspicious or inauspicious. The text further explains 天罡 by reference to 厭對、招摇 and 六儀.

This is a substantive methodological distinction. The chapter does not merely provide one universal list of hourly spirit labels. It presents an earlier quoted 考原 sequence and then a compiler's adjudicating discussion based on 天罡 and 建. A modern implementation that uses only the simple sequence may therefore select a different interpretation from the chapter's later 按.

### 9.3 What is established and what remains unresolved

Established from the Siku witness and corroborating transcription:
- Volume 7 contains the quoted 子日申時起青龍 hourly sequence.
- The compiler's subsequent 按 maps the twelve spirits to the twelve branches as tabulated above.
- The compiler's method distinguishes time selection (日建) from date selection (月建).
- The text separately treats 四大吉時 and 貴登天門時; neither should be folded into the Yellow/Black Path hour result.

Not established:
- Whether the selected 1741 Wuyingdian textual 卷七 uses precisely the same wording and layout.
- The exact operational derivation of 天罡 for every date/time input, including its calendar/time context and conversion to the modern two-hour branch.
- Which formula should be treated as the production rule after the compiler's commentary is reconciled with the quoted 《考原》 passage.
- Independent expected outputs across the twelve day branches and all relevant month groups.

**Implementation remains blocked.** The Siku text is a searchable research witness, not a substitute for collation against the selected 1741 Wuyingdian textual 卷七. Do not turn the table above into a production formula until the unresolved derivation and edition questions are answered.

### 9.4 Checked witnesses

- Siku Quanshu full text, Volume 7, 《義例五》, especially the 黃道黑道 passage: https://zh.wikisource.org/zh/欽定協紀辨方書_(四庫全書本)/全覽1
- ManticArts transcription, Volume 7, page 8 recto and page 8 verso / page 9 recto, which displays the quoted 考原 rule followed by the compiler's 按: https://www.manticarts.com/zh-hant/texts/KR3g0051/007?page=1

ManticArts identifies its text as the 四庫全書·文淵閣本. It is useful for locating folios and checking transcription, but it is not the 1741 Wuyingdian printing.


## 10. Primary 1741 scan: Volume 9 hourly selector tables located — 24 December 2026

A direct OCR-indexed page in the Wikimedia-hosted Tianjin Library scan has now been opened. The scan is the 1741 Wuyingdian edition, physical fascicle 第6冊, file identifier `NLC892-GBZX0301011955-284829`. The PDF's searchable extraction identifies textual 卷九／立成 in this same fascicle. This is primary-edition evidence, unlike the previously used Siku transcription.

### 10.1 Source location

- Scan: https://upload.wikimedia.org/wikipedia/commons/1/1a/NLC892-GBZX0301011955-284829_%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B8_%E4%B8%89%E5%8D%81%E5%85%AD%E5%8D%B7_%E7%AC%AC6%E5%86%8A.pdf
- Volume 9 opening and 立成 title: scan page 62.
- Day/time table region: scan page 96.
- The PDF search extraction locates the relevant passage around its text lines 2979–3047 and the following time-god tables around lines 3094–3145. These are PDF extraction line references, not printed folio numbers.

### 10.2 OCR-indexed transcription — time gods indexed by day stem

The scan extraction labels this section **時神從日干起者** and gives the following day-stem to starting-branch sequence:

| Day stem | 甲 | 乙 | 丙 | 丁 | 戊 | 己 | 庚 | 辛 | 壬 | 癸 |
|---|---|---|---|---|---|---|---|---|---|---|
| Extracted branch | 寅 | 卯 | 巳 | 午 | 申 | 酉 | 亥 | 子 | 丑 | 辰 |

The same page separately lists 日祿、天乙貴人、喜神、福星貴人、五不遇時 and 路空. These are distinct selectors and must not be merged into the 時神 row.

### 10.3 OCR-indexed transcription — time gods indexed by day branch

The extraction labels another section **時神從日支起者** and returns only ten columns:

| Day branch | 子 | 丑 | 寅 | 卯 | 辰 | 巳 | 午 | 未 | 申 | 酉 |
|---|---|---|---|---|---|---|---|---|---|---|
| Extracted branch | 酉 | 未 | 申 | 午 | 巳 | 辰 | 卯 | 寅 | 子 | 戌 |

The extracted table omits 戌 and 亥 day columns. It is therefore incomplete and must not be padded, extrapolated or used as a complete selector. The original page image must be visually checked to determine whether the omitted columns are outside the OCR crop, on a continuation, or genuinely absent.

### 10.4 Other hourly families explicitly distinguished by the scan

The same Volume 9 region separately labels:
- 時神隨月將者;
- 勾陳 and 司命;
- 四大吉時;
- 時神隨月將及日干支者;
- 貴登天門時;
- 時神隨日六旬者.

The extraction identifies 司命 as 午、申、戌、子、寅、辰 and 勾陳 as 未、酉、亥、丑、卯、巳 in a repeating sequence. The detailed seasonal/month and day-stem selectors for 四大吉時 and 貴登天門時 remain only partially extracted and are not transcribed as production data here.

### 10.5 Important convention finding: no implicit day rollover

The 1741 scan labels some hour selectors as indexed by 日干 and others by 日支, but the extracted page does **not** state whether the day stem/branch at the 子 interval should be taken from the civil midnight date or the effective BaZi day. That question must be answered by the source's complete textual method, not guessed from the table heading.

For My Luck:
- The BaZi effective day remains fixed to the project rule: 23:00–00:59 is one continuous Zi hour, and the day changes at 23:00.
- The Tong Shu implementation must preserve a separate source-day context until the historical text's intended day index is established.
- Do not use the incomplete day-branch table or infer the missing 戌/亥 columns.
- Do not enable any of these hour signals merely because a selector table has been located.

### 10.6 Transcription status

**Status: primary-scan location confirmed; OCR transcription provisional; visual collation and independent fixtures outstanding.**

The OCR/indexed text is useful for finding and drafting the table, but it is not a substitute for reading the original page image. In particular, the day-branch table is visibly incomplete in the text extraction. A second reviewer must confirm each cell against the page image before any import.


## 11. High-resolution NDL parallel witness for Volume 9 located

The National Diet Library's 1741 red/black overprint edition has a separately catalogued Volume 9 file:

- File: NDL2574127, DOI 10.11501/2574127.
- Catalogue transcription volume: 9.
- Publication: 1741 乾隆六年; publisher description 内府刊朱墨套印.
- 105 pages; 10,014 × 9,093 pixels; 273.19 MB.
- Commons file page identifies the National Diet Library as source and marks the scan public domain under the stated Japanese-law basis.

This is a high-resolution **parallel edition witness**, not yet collation-confirmed as textually identical to the 1741 Wuyingdian copy in the Tianjin scan. It provides a practical source for locating and reading Volume 9's hourly tables. Every table must still be compared against the selected Wuyingdian witness where possible, and its day-stem/day-branch convention at Zi must be resolved before implementation.

Source:
https://commons.wikimedia.org/wiki/File:NDL2574127_%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B836%E5%8D%B7.%289%29.pdf
