# MyLuck continuation checkpoint — 28 December 2026

Repository: https://github.com/Bobbyteo/MyLuck  
Research branch: `research/zi-hour-selector-date-convention`

## New Volume 10/11 scan-access lead

The NDL catalogue record for PID `2574124` confirms this is the 1741 (乾隆6) NDL digital item [6] of 欽定協紀辨方書36卷. The record identifies the IIIF manifest as:

`https://dl.ndl.go.jp/api/iiif/2574124/manifest.json`

It reports internet-public access and PDM rights metadata. Catalogue item [6] is a physical fascicle identifier, not a printed juan number. The printed contents of this scan have **not** yet been visually confirmed.

A Wikimedia Commons file page was located for a PDF copy of this same NDL item:
- File page: https://commons.wikimedia.org/wiki/File:NDL2574124_%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B836%E5%8D%B7.(6).pdf
- Commons page metadata identifies NDL DOI `10.11501/2574124`, 1741 publication date, 101 PDF pages, 9,860 × 9,225 px original PDF, and public-domain scan status.
- The Commons file page is a promising alternate access route, but the original PDF endpoint could not be opened by the current web viewer or downloaded into the current runtime. No PDF page has been visually inspected from this copy.

Official references:
- NDL catalogue: https://ndlsearch.ndl.go.jp/books/R100000039-I2574124
- NDL IIIF manifest: https://dl.ndl.go.jp/api/iiif/2574124/manifest.json
- NDL IIIF interface documentation: https://dl.ndl.go.jp/static/files/IIIF_interface_En.pdf

## Evidence status and next steps

1. Treat PID 2574124 as the next scan candidate only. Do not label any page as printed Volume 10 《宜忌》 or Volume 11 《用事》 until the title leaves and boundaries are visually inspected.
2. Keep NDL canvas/frame index, PDF page number, printed juan and printed folio as separate identifiers.
3. Retry retrieval through an IIIF-capable client or an accessible Commons page-rendering route. If successful, inspect the full 101-page PDF for printed juan title leaves, then map the exact opening/ending pages for Volumes 10 and 11.
4. Keep the Siku Quanshu text as a comparison witness only; do not import its rules or values into the 1741 image transcription.
5. Continue Volume 9 T01/T02 work independently. The sole row-甲 T01 candidate remains 天官貴人=酉, provisional and pending independent verification. The other six row-甲 cells remain untranscribed. T02 frame-37 gutter key alignment remains unconfirmed.
6. User-approved Volume 9 selector-date rule remains Option A: day-stem/day-branch hourly selector lookups use `bazi_effective_date`; retain `civil_almanac_date` separately. This is a MyLuck implementation convention, not a historical-source claim.
7. No mapping values, production hourly signals, scores or recommendations are enabled. No app code or production data changed in this continuation.

## Phase 1 release boundary

Phase 1 remains BaZi + Tong Shu only. Windows installable release first; iOS follows after Windows Phase 1 is usable. Zi Wei Dou Shu remains Phase 3. Existing Windows CI #98 is a successful development build, not final release acceptance. No PR merge is authorised by this note.


## New primary-scan visual verification — 28 December 2026 (continued)

### NDL PID 2574124: Volume 11 confirmed

The Wikimedia Commons page viewer successfully exposed the PDF page images for the Commons copy of NDL PID 2574124. This is the same scan identified by DOI `10.11501/2574124`, and the Commons metadata reports the 1741 Wuyingdian edition, catalogue item [6], 101 PDF pages and 9,860 × 9,225 pixel original.

Visual inspection:
- PDF page 1: bound blue cover; no printed juan title.
- **PDF page 2: title leaf visibly reads `欽定協紀辨方書卷十一` and `用事`. This confirms that PID 2574124 contains printed Volume 11 《用事》.**
- PDF page 3: opening body spread; the running marginal label visibly includes `卷十一 用事目錄`, and the contents list begins. This corroborates the page-2 title leaf.
- PDF page numbers are Commons/PDF viewer indices, not NDL IIIF canvas indices and not printed folios. The printed folio on the title leaf is not established by this inspection.

The NDL catalogue's item label [6] is therefore not to be interpreted as printed 卷六. It contains printed 卷十一. The Commons scan is a route to inspect the same NDL source; use NDL PID and DOI as source identity, and record Commons PDF page separately.

### Volume 10 status

Volume 10 《宜忌》 is **not yet located or verified**. Do not infer that it is in PID 2574124 merely because Volume 11 is there. The immediately preceding NDL PID 2574123 (item [5]) has a Commons PDF copy listed as 111 pages, but its final pages/title leaves have not yet been inspected for the Volume 10 ending/opening boundary. Next inspect the final pages of PID 2574123 and adjacent scans as necessary to locate the printed 卷十 title leaf.

### Source links and visual evidence

- NDL PID 2574124 record: https://ndlsearch.ndl.go.jp/books/R100000039-I2574124
- Commons PDF page viewer: https://commons.wikimedia.org/wiki/File:NDL2574124_%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B836%E5%8D%B7.(6).pdf
- PDF page 2 preview (title leaf): https://thumb.wikimedia.org/wikipedia/commons/thumb/c/cb/NDL2574124_%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B836%E5%8D%B7.%286%29.pdf/page2-960px-NDL2574124_%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B836%E5%8D%B7.%286%29.pdf.jpg
- PDF page 3 preview (opening contents): https://thumb.wikimedia.org/wikipedia/commons/thumb/c/cb/NDL2574124_%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B836%E5%8D%B7.%286%29.pdf/page3-960px-NDL2574124_%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B836%E5%8D%B7.%286%29.pdf.jpg
- NDL PID 2574123 Commons file record (next candidate for Volume 10 location): https://commons.wikimedia.org/wiki/File:NDL2574123_%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B836%E5%8D%B7.(5).pdf

No Volume 10 rule extraction has begun. No new Tong Shu values or production signals are approved.


## Further source-structure analysis — 28 December 2026

### Corrected scan-location interpretation

PID 2574123 is already the verified NDL scan used for printed Volume 9 《立成》 (frames 35–39 inspected earlier). Its Commons record identifies the scan as NDL DOI `10.11501/2574123`, item [5], 1741 edition, 111-page PDF, 9,883 × 9,268 pixel original. This is not a new scan candidate for Volume 10; it is the existing Volume 9 witness. Its final PDF pages have not yet been visually inspected, so a possible Volume 10 continuation/boundary there remains unverified.

PID 2574124, item [6], is confirmed by its PDF page-2 title leaf as printed Volume 11 《用事》. The gap in verified printed-volume coverage is specifically Volume 10 《宜忌》. Do not assume that item [5] contains Volume 10 at its end, and do not infer volume sequence from physical item numbers. Inspect the end of PID 2574123 and adjacent item scans to determine where Volume 10 is physically located.

### Volume 10 and Volume 11 structural witness (secondary transcription only)

The accessible Siku Quanshu transcription provides useful chapter-opening structure, but is not the selected 1741 NDL image witness and must not supply production values:

- Volume 10 《宜忌》 opening states that older almanac 宜忌 often failed to match the meanings of the spirits and treated any encountered 凶煞 as an absolute prohibition regardless of relative strength. Its stated editorial approach is to compare and collate the spirits' dispositions and relative force, so that avoidance/selection reflects their interaction. This indicates that Volume 10 extraction must preserve conditions, relative strength, combinations and exceptions rather than flattening each spirit into a universal YI/JI list.
- Volume 11 《用事》 opening explains the complementary organisation: for almanac annotation, activities are the organising sequence and spirits are supporting factors; for selecting auspicious dates, spirits are the index and activities are the organising key. It then describes combining 67 imperial-use activities, 37 public-use activities and 60 Tong Shu activities, arranging 宜忌 beneath each activity.
- This supports a two-layer research model: (a) spirit-level interpretation/precedence from Volume 10; (b) activity-indexed selector rules from Volume 11. The Volume 11 title leaf and opening contents were visually verified in the 1741 NDL PID 2574124 scan; the detailed structural statements above are only cross-witness research notes pending comparison with the NDL pages.

Secondary witness URLs:
- Volume 10 chapter: https://www.shidianguji.com/zh/book/SK1619/chapter/1l9llro8ce5n3
- Volume 11 chapter: https://www.shidianguji.com/zh/book/SK1619/chapter/1l9llrr4rdde7

### Current evidence boundary

No Volume 10 primary title leaf or folio boundary has yet been inspected. No Volume 10 or Volume 11 rule values have been transcribed from the NDL images. The secondary text is an outline aid only; do not convert it into app rules or test fixtures. Keep the existing source-verification, rights and second-reader gates.


## New alternate-witness discovery — 28 December 2026

### CADAL / Zhejiang University scan for printed Volumes 9–10

Wikimedia Commons category for 欽定協紀辨方書 exposes a separate CADAL/Zhejiang University scan:
- `CADAL06056510 欽定協紀辨方書·卷九~卷十.djvu`
- 231 pages, 957 × 1,359 px, 8.16 MB
- Commons file page: https://commons.wikimedia.org/wiki/File:CADAL06056510_%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B8%C2%B7%E5%8D%B7%E4%B9%9D~%E5%8D%B7%E5%8D%81.djvu
- Source institution recorded by Commons: Zhejiang University / CADAL, identifier 06056510.
- Commons page describes the content as 四庫全書; this is a distinct witness/edition from the 1741 Wuyingdian NDL scan. It is public-domain-marked on Commons, but its provenance/edition should be independently documented before any textual comparison.

The same Commons category lists a separate adjacent scan:
- `CADAL06056511 欽定協紀辨方書·卷十一~卷十二.djvu`
- 112 pages, 957 × 1,359 px, 3.2 MB.
This provides an independently catalogued alternate witness for Volume 11, but is not the NDL 1741 scan.

The category therefore gives a useful independently organised scan sequence: combined 卷九~卷十, followed by 卷十一~卷十二. This is a lead for locating printed Volume 10 in the primary NDL material, not proof of the NDL fascicle boundaries. No page-level title-leaf inspection or transcription from the CADAL DjVu was completed in this pass.

### Implication for NDL scan search

PID 2574123 is the known NDL item [5] used for printed Volume 9, and PID 2574124 item [6] begins with the verified printed Volume 11 title leaf. Inspect the last pages of PID 2574123 first for a Volume 10 title/continuation. If Volume 10 is absent there, inspect the adjacent physical item(s) and compare title-leaf/folio evidence. Do not infer the missing location from the CADAL witness or from item numbering.

### Secondary text discovery

A separate accessible TaoDial transcription page is explicitly headed `卷十 宜忌` and provides a searchable chapter sequence. This can be used as a locator/checklist when inspecting primary pages, but remains a secondary text witness and must not supply MyLuck production values:
- https://taodial.com/learn/classics/xie-ji-bian-fang-shu/read/010/

The Volume 10 opening argument in the secondary transcription emphasises that 宜忌 should be judged by spirits' dispositions, relative force and mutual overcoming/interaction, rather than applying every 凶煞 as an absolute prohibition. Treat this as a hypothesis to compare against the 1741 NDL pages, not an extracted rule.

### Evidence boundary

- NDL PID 2574124 Volume 11 title leaf remains visually verified.
- NDL PID 2574123 is Volume 9 scan; final pages not yet inspected.
- Volume 10 primary 1741 title leaf and page boundary remain unverified.
- CADAL scan is a separate witness; do not conflate its pages or text with the NDL witness.
- No new rule values, test fixtures or production signals are approved.


## Further scan investigation — 28 December 2026

### Confirmed source metadata and page-count facts

Re-opened the Wikimedia Commons file record for NDL PID 2574123:
- DOI: `10.11501/2574123`
- 1741 乾隆6, 内府刊朱墨套印
- NDL physical item [5]
- 111-page PDF; original scan dimensions 9,883 × 9,268 px
- Commons file record explicitly identifies National Diet Library as source.
- The PDF page count and dimensions are now re-confirmed from the file record. They do not establish the printed-juan contents of the final pages.

The Commons file page exposes a page navigation control and a direct original-PDF link. However, this research pass did not successfully retrieve or visually inspect PDF pages 105–111. Therefore the presence/absence of printed Volume 10 in the final portion of PID 2574123 remains unverified. Do not state that Volume 10 is contained in this item until its title leaf or text is actually inspected.

### Cross-scan relationship caution

PID 2574124 (physical item [6]) begins with a visually verified printed Volume 11 title leaf. This alone does not prove that Volume 10 is at the end of PID 2574123; there may be a separate item, missing leaves, or another binding arrangement. Keep the physical item sequence and printed juan sequence as separate fields in the concordance.

### Newly confirmed Commons category listing

The Commons category lists the NDL items [3]–[11] as PID 2574121–2574129, and separately lists CADAL06056510 as the alternate witness titled 卷九~卷十. This corroborates catalogue identity and the alternate-witness lead, but does not resolve the 1741 NDL Volume 10 page boundary.

### Next retrieval attempt

Use the Commons page's own page navigation or MediaWiki API to request page-image thumbnail URLs for pages 105–111, then visually inspect each image. Record:
- NDL PID
- NDL physical item label
- Commons PDF page number (1-based)
- IIIF canvas index if independently obtained
- printed juan title
- printed folio/leaf marks

If Commons thumbnail access remains blocked, retrieve the original PDF through an alternate IIIF/PDF client or use the CADAL scan only to locate likely chapter structure, never as a replacement for primary-witness transcription.

No primary Volume 10 boundary has been established in this pass. No new text values, rules, fixtures or production signals are approved.


## Volume 10 structure and precedence analysis — secondary witness review (28 Dec 2026)

### Important new finding: explicit global application rules

Reviewed the full Wikisource transcription of the Siku Quanshu Volume 10 chapter, headed 欽定協紀辨方書卷十 宜忌. This remains a secondary witness, not the 1741 NDL image witness. It provides concrete examples to guide primary-page inspection.

The chapter opening states that auspicious/inauspicious meanings depend on the nature and strength of the spirits and their interactions; an encountered inauspicious spirit should not automatically override every auspicious indicator regardless of strength.

The opening section 表例附 contains global 鋪註條例 (annotation/application conventions). These must be extracted before coding individual spirit rules. Examples visible in the secondary text include:
- When auspicious influence is sufficient to overcome inauspicious influence, record 宜 and omit 忌, subject to named exceptions such as 德猶忌之事.
- When auspicious and inauspicious influences balance, record neither 宜 nor 忌, again subject to named exceptions.
- For specified high-virtue days, omit certain prohibitions unless a higher-priority exception applies.
- Some activity-specific prohibitions suppress the corresponding positive annotation; the text gives day/branch examples.
- Where an activity appears under both positive and negative classes, the global annotation rules determine the final label. This cannot be implemented by simply unioning positive and negative lists.

The transcription also presents a 宜忌等第表 and many individual spirit entries. Primary image review should capture the exact grades and stated exceptions, not just activity names.

### Example of conditional combination

The secondary witness entry for 天恩 says it supports a set of benevolent/governmental activities by itself, while certain activities become additionally suitable when combined with 驛馬/天馬, or with construction-related auspicious spirits. This indicates explicitly conjunctive rules rather than simple membership in one spirit's YI list.

This example is a locator/hypothesis for primary-source checking only. Do not implement until the matching 1741 NDL page is visually transcribed and independently verified.

### Suggested source-backed data model (research design only; no production rule values)

Represent each extracted rule with:
- source_witness_id, NDL_PID, physical_item, printed_juan, printed_folio, scan_page_or_canvas
- source_section (global annotation convention / spirit interpretation / activity selector / grade table)
- activity_id and normalized activity term, preserving exact Chinese source wording
- spirit_id(s), relation (single / conjunction / alternative / exclusion / exception)
- polarity or outcome (宜 / 忌 / neither / conditional / review)
- precedence/grade reference and exception condition
- temporal applicability (year/month/day/hour; stems/branches; seasonal qualifiers)
- exact quotation/transcription, transcription status, reviewer identities, confidence and evidence-image references
- witness status (primary 1741 NDL / secondary Siku / alternate CADAL)

Keep exact source wording separate from normalized app activity categories. Do not collapse neither into absence of data; it is a distinct explicit annotation outcome in the text's global conventions. Preserve CONFLICT_REVIEW for unresolved source conflicts and do not force a YI/JI decision.

### New structural locator

The Wikisource Volume 10 page is accessible and contains the opening sections, including 宜忌等第表, 鋪註條例, 表例附, then individual spirit entries:
https://zh.wikisource.org/wiki/欽定協紀辨方書_(四庫全書本)/卷10

The visible first entries include 天德/月德/天德合/月德合, 月空, 天恩, 天赦, 母倉, 天願, 月恩/四相/時德, etc. This list can be used as a chapter-navigation checklist when inspecting the 1741 pages. It is not an approved production transcription.

### Evidence boundary and next action

This analysis improves the Volume 10 extraction plan but does not resolve the NDL scan boundary. PID 2574123 PDF pages 105–111 remain uninspected. Next:
1. Retrieve and inspect those final pages, or inspect the CADAL combined Vol.9–10 witness for its title leaf as a secondary page locator.
2. Locate the exact 1741 NDL Volume 10 title leaf in PID 2574123 or an adjacent item.
3. Transcribe the Volume 10 global annotation rules and grade table first, then individual entries.
4. Compare all extracted content against an independent second reader and the secondary witness.
No production values, test fixtures, scoring, or recommendations are approved by this analysis.


## Parallel source-catalogue investigation — new adjacent-item lead (28 Dec 2026)

### New NDL item [7] candidate: PID 2574125

A search of the NDL next-generation digital library located the official item [7] reader:
- Reader URL: https://lab.ndl.go.jp/dl/book/2574125?page=13
- Catalogue label: 欽定協紀辨方書36卷 [7]
- Publisher: 内府刊朱墨套印
- Publication: 1741
- This is a separate adjacent physical item from PID 2574123 [5] and PID 2574124 [6].

An independent CiNii catalogue record for a related 1741 edition describes the bound volumes as 卷8–9 and 卷10–11, among other combined groupings. This is useful evidence that printed juan boundaries do not necessarily align one-to-one with physical fascicles, but the CiNii holding is a separate catalogue record and must not be treated as a definitive mapping of NDL items [5]–[7].

Sources:
- NDL reader [7]: https://lab.ndl.go.jp/dl/book/2574125?page=13
- CiNii record: https://ci.nii.ac.jp/ncid/BA53512208
- NDL Commons scan [5] metadata: https://commons.wikimedia.org/wiki/File:NDL2574123_%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B836%E5%8D%B7.(5).pdf

### Page-retrieval result

The Commons file page for PID 2574123 confirms:
- 111 PDF pages;
- 1741 NDL source identity, DOI 10.11501/2574123;
- original scan 9,883 × 9,268 px;
- Commons viewer exposes a page selector.

The attempt to open the direct original PDF and a page-105 thumbnail through the web viewer failed. Therefore pages 105–111 remain uninspected. Do not claim Volume 10 is in PID 2574123 based on page count or sequence alone.

The NDL next-generation reader page for PID 2574125 is discoverable, but the web text extractor returns no readable lines. It is a promising visual inspection route for the next adjacent item; no printed juan/page identification has yet been made from it.

### Parallel research workstreams

1. Volume 10 primary scan location: inspect NDL PID 2574125 [7] through the next-generation reader, then compare adjacent item title leaves. In parallel, retry the Commons page selector or a direct PDF client for PID 2574123 pages 105–111.
2. Volume 10 structural checklist: use the secondary Wikisource/Siku text to prepare a heading checklist only; do not transcribe its rules as 1741 values.
3. Volume 9 table evidence: continue the T01/T02 linked-cell verification; retain the provisional-only status and do not guess unreadable cells.
4. Implementation safety: preserve the approved effective-date selector rule and the separate civil almanac date. No production signals or scoring enabled.

### Current limitation

This pass produced a new catalogue/reader lead but no new primary-page visual confirmation, no new transcription, and no application-code changes.


## Parallel Volume 10/11 content-structure pass — 28 December 2026

### Volume 10 secondary-witness content inventory

A fresh indexed retrieval of the Siku Quanshu Wikisource Volume 10 transcription confirms the chapter opening and its contents sequence. This is a secondary witness and is not a substitute for 1741 NDL image transcription.

The opening states the editorial principle: 宜忌 is determined by the nature (情) and force (力) of spirits and their relative interaction (分合/相勝); blanket treatment of every 凶煞 as overriding all 吉神 regardless of strength is explicitly criticised.

The chapter's listed spirit/topic sequence begins:
天德/月德/天德合/月德合; 月空; 天恩; 天赦; 母倉; 天願; 月恩/四相/時德; 陽德/陰德; 王日; 官日/守日/相日; 民日; 三合; 臨日; 驛馬〈天后〉; 天馬; 建日〈兵福〉; 除日〈吉期/兵寶〉; 滿日〈天巫/福德〉; followed by the 建除十二日 family (平、定、執、破、危、成、收、開、閉 and associated stars), then other selectors including 兵吉、六合、六儀、五富、天倉, 無祿日, 反支, 上朔、四離、四絶、晦日, 長星、短星 and 百忌日. The exact full sequence and pagination must be checked against the primary 1741 scan before treating it as a source inventory.

### Volume 10 global 鋪註條例: candidate rule classes

The secondary text gives explicit classes of global application rules:
1. Activity synonym/canonicalisation: where 宣政事 and 布政事 are both favourable, annotate only the canonical 宣政事; similarly prefer 營建宮室 over a duplicate 修宮室 label.
2. Relative-strength precedence: 吉足勝凶 generally follows 宜 rather than 忌, except 德猶忌之事.
3. Balanced conflict: 吉凶相抵 yields neither 宜 nor 忌, with named exceptions.
4. Protective virtue-day exceptions: 德合、赦願、月恩、四相、時德 days suppress specified prohibitions, unless 德猶忌 or 從忌不從宜 conditions apply.
5. Paired activity suppression: specific day-branch prohibitions suppress related positive annotations (e.g. 寅祭祀 vs 求福祈嗣; 卯穿井 vs 開渠; 壬開渠 vs 穿井; 巳出行 vs 出師遣使; 酉宴會 vs 慶賜賞賀; 丁剃頭 vs 整容).
6. Reciprocal suppression: where certain negative annotations apply, related positive annotations such as 祈福/求嗣 or public appointment activities may be omitted.
7. Distinct negative-only / positive-only cases must be preserved as stated; do not reduce these conventions to a generic numeric score.

These are transcription candidates for the 1741 image review, not production rules. Preserve exact classical wording, variant glyphs, and exceptions. A future transcription must distinguish source statements from modern normalisation and interpretation.

### Volume 11 activity taxonomy: secondary-witness inventory

The Volume 11 Siku Quanshu transcription explicitly states that it combines:
- 67 御用 activities,
- 37 民用 activities,
- 60 通書 activities.

It explains the two perspectives: almanac annotation is activity-led (事為經、神為緯); date selection is spirit-led with activity as the organising key (神為目、事為綱). It then places 宜忌 under each activity. This confirms that Volume 11 should be modelled as an activity-indexed rule catalogue, not as a flat list of generic lucky/unlucky hours.

The 67/37/60 counts are chapter-level secondary-witness facts; do not assume all are distinct after collation, and do not hard-code categories until the 1741 pages and source vocabulary are transcribed.

### Proposed parallel extraction artifacts (design only)

A. Volume 10 rule register: one row per source clause, with fields for clause ID, section, exact text, spirit(s), activity term(s), condition, exception, precedence class, outcome (宜/忌/neither/conditional), page/folio locator, witness, reviewer and verification status.

B. Volume 11 activity register: one row per activity heading and sub-entry, with exact source term, activity group (御用/民用/通書), attached宜 clauses, attached忌 clauses, conditional spirits, cross-references, page/folio locator, witness, reviewer and status.

C. Cross-volume link table: connect Volume 11 activity entries to Volume 10 spirit/precedence clauses without flattening their source relationships. Preserve multiple-to-many relationships and unresolved links.

D. Concordance: NDL PID, physical item, PDF page, IIIF canvas, printed juan, printed folio, title/running header, image URI, scan quality, independent witness locator.

### Parallel retrieval status

Search results reconfirm official NDL IIIF manifest URL pattern and NDL's documented manifest URI format, but no successful manifest JSON/image retrieval for PID 2574125 has yet been obtained in this pass. The NDL reader at page 13 remains a visual inspection lead only. PID 2574123 PDF pages 105–111 also remain uninspected.

### Source links
- Wikisource Volume 10 Siku text: https://zh.wikisource.org/wiki/欽定協紀辨方書_(四庫全書本)/卷10
- Wikisource Volume 11 Siku text: https://zh.wikisource.org/wiki/欽定協紀辨方書_(四庫全書本)/卷11
- NDL IIIF interface specification: https://dl.ndl.go.jp/static/files/IIIF_interface_En.pdf
- NDL item [7] reader: https://lab.ndl.go.jp/dl/book/2574125?page=13

No primary Volume 10 title leaf/page boundary has been confirmed in this pass. No production rule values, test fixtures, scores or recommendations are approved.


## Calculation development started — source-neutral rule engine prototype

A separate development branch `feature/tongshu-rule-engine-prototype` was created from the research branch. This keeps the prototype isolated from main and avoids changing the app's production path.

Added:
- `research/prototypes/tongshu_rule_engine_prototype.py`
- `research/prototypes/test_tongshu_rule_engine_prototype.py`
- `research/prototypes/README.md`

The prototype establishes executable mechanics without inventing historical rules:
- only enabled + independently verified clauses can execute;
- exact required and forbidden signal conditions;
- explicit precedence priority;
- equal-priority disagreement => `CONFLICT_REVIEW`;
- explicit `NEITHER` outcome remains distinct from `UNCLASSIFIED`;
- missing admissible match => `UNCLASSIFIED`;
- enabled rules require a source locator and verified status.

Eight synthetic software tests cover no-match, provisional-rule blocking, NEITHER preservation, explicit priority, equal-priority conflict, forbidden-signal blocking, unverified activation rejection and missing-source-locator rejection. These are software-mechanics tests only, not historical Tong Shu fixtures. They must be run in the repository's supported Python/test environment before the prototype can be considered validated.

No historical spirit values, activity mappings, date selectors, Volume 10 precedence values or Volume 11 activity rules were inserted. The module is not wired into the app. It is not a production calculation engine.

### Parallel workstream status
1. Rule engine mechanics: initial research prototype committed to isolated feature branch.
2. Volume 10/11 source acquisition: primary page-boundary blocker remains; secondary-witness inventory is a locator only.
3. Volume 9 source transcription: T01/T02 cell values remain provisional/unverified; no source values promoted.
4. Existing app integration: not attempted until source records, independent review and repository test harness are reconciled.

### Next development tasks
- Run the eight tests in the repo's supported environment and fix any issues.
- Add schema/JSON import-export validation and provenance requirements.
- Add deterministic test vectors for civil date vs BaZi effective date and the approved Zi-hour selector key, without adding historical selector values.
- Inspect existing app architecture and determine a minimal integration seam; keep all prototype code isolated until a reviewed integration PR.
- Continue obtaining the 1741 Volume 10/11 scan pages and independent transcription.


## Prototype development and merge status — 28 December 2026

### PR #4 merged into research branch

The source-neutral evaluator prototype was reviewed and merged into `research/zi-hour-selector-date-convention` via PR #4:
- PR: https://github.com/Bobbyteo/MyLuck/pull/4
- Merge commit: `1075ed0a49a7eb85dc5c9ce9ba914078362156d6`
- Scope: evaluator skeleton, README and eight synthetic mechanics tests.
- Local test run: `python -m unittest -v test_tongshu_rule_engine_prototype.py` — 8 passed.
- This is research-only; it does not add historical rules or wire the evaluator into production.

### New parallel branch: import validation and Zi-hour date tests

Branch: `feature/tongshu-rule-import-and-zi-tests`

Added:
- `research/prototypes/tongshu_rule_import.py`: strict JSON import, known-field enforcement, required identifiers, enum validation, duplicate-ID checks, signal list validation, and activation provenance guard.
- `research/prototypes/tongshu_date_convention.py`: helper implementing the fixed 23:00 effective BaZi date rollover and approved Volume 9 selector-date Option A.
- `research/prototypes/test_tongshu_import_and_date.py`: synthetic tests for JSON shape, unknown fields, duplicate IDs, enabled-unverified records and 22:59 / 23:00 / 23:59 / 00:00 / 00:59 / 01:00 boundary behaviour, shared Zi selector date and civil/effective date separation.
- `research/prototypes/IMPORT-AND-DATE-TESTS.md`: scope and limitations.

The new files were fetched back from GitHub to verify that they exist on the branch. Their tests have not yet been executed in the current repository runtime; do not claim these new tests pass until run.

### Safety and integration boundaries

- These helpers are research prototypes, not integrated application modules.
- No historical Volume 9 selector values or Volume 10/11 activity rules are included.
- Date helper uses naive local civil datetime inputs; timezone conversion and birthplace/time-zone history remain upstream responsibilities and must be resolved before production use.
- Caller must preserve civil almanac date separately; helper only returns effective BaZi date.
- No production score or auspicious recommendation is enabled.

### Immediate next tasks

1. Run the import/date tests in the repository's supported Python environment and resolve failures.
2. Inspect existing app architecture before any integration; keep research helpers isolated until a dedicated integration review.
3. Continue Volume 10 primary-page acquisition and Volume 9 T01/T02 independent transcription.
4. Keep PR #4 merge limited to the research branch; do not merge research/prototype branches into main as a release change.
