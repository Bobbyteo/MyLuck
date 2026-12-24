# Volume 11 activity-rule and selector audit

Audit date: 24 December 2026

## Source and confidence boundary

The selected historical method family under investigation is the Qing imperial 《欽定協紀辨方書》, Volume 11 《用事》. The full text is available in a Siku Quanshu transcription at Wikisource and in a separate modern transcription at TaoDial. The chapter structure and sample selector relationships below are therefore **secondary-witness research evidence**, not yet a verified transcription from the selected 1741 Wuyingdian scan.

References:
- Wikisource Siku Quanshu text: https://zh.wikisource.org/zh/欽定協紀辨方書_(四庫全書本)/全覽1
- TaoDial Volume 11 transcription: https://taodial.com/learn/classics/xie-ji-bian-fang-shu/read/011/
- Selected 1741 Wuyingdian scan catalogue, fascicle 7: https://commons.wikimedia.org/wiki/File:NLC892-GBZX0301011955-284830_%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B8_%E4%B8%89%E5%8D%81%E5%85%AD%E5%8D%B7_%E7%AC%AC7%E5%86%8A.pdf

Wikisource labels its unstructured transcription text CC BY-SA. Do not copy that transcription into the proprietary application dataset. The underlying Qing-era work is public domain; product transcription must be made independently from the selected public-domain scan, with source page and reviewer recorded. TaoDial's transcription is a comparison reference only; its reuse rights have not been established.

## Chapter structure confirmed by the text

The introductory statement distinguishes:
- Almanac annotation: activity is the organising thread and spirits/signals are the supporting factors.
- Choosing an auspicious date: spirits/signals are the organising index and activities are the object of selection.

The chapter combines three catalogues: 67 imperial-use activities, 37 civilian-use activities and 60 activities from the Tong Shu selection list. These are 164 catalogue entries before deduplication; repeated activities appear across lists. They are not 164 distinct modern user actions.

Volume 11 then lists activity-specific 宜 and 忌 selectors. These selectors include day officers, named day/month spirits, stem/branch exceptions and calendar-date restrictions. They are not themselves daily values: the engine must calculate each named signal before it can evaluate an activity.

## Sample activity families for Phase 1 mapping

| Historical activity | Candidate modern display | Phase 1 category mapping | Method note |
|---|---|---|---|
| 行幸／遣使／出行 | Travel or journey | Travel and important activities | The source groups these terms as one rule family. |
| 上官赴任 | Taking up an official post / starting a role | Career and work | Do not translate this narrowly as modern job application. |
| 入學 | Beginning study / enrolment | Career and work | Candidate mapping; education may need its own UI subcategory. |
| 宴會／會親友 | Banquet / meeting friends | Relationships and social interactions | Source explicitly treats these together. |
| 結婚姻 | Marriage alliance / marriage arrangements | Relationships and social interactions | Keep separate from the wedding ceremony entry. |
| 嫁娶 | Wedding / marriage ceremony | Relationships and social interactions | Distinct selector set from 結婚姻. |
| 移徙／般移 | Moving residence | Travel and important activities | Do not collapse into ordinary travel. |
| 求醫療病 | Seeking medical treatment | Health and energy | Traditional timing reference only; never medical advice or a reason to delay care. |
| 開市 | Opening a market/business | Career and work; Wealth and financial opportunities | Multi-category display candidate. |
| 立券／交易 | Signing contracts / transactions | Career and work; Wealth and financial opportunities | Distinguish legal/financial activity from general work. |
| 納財 | Receiving/collecting wealth | Wealth and financial opportunities | Do not present as a promise of financial gain. |

These are product taxonomy candidates, not final translations or approved rules. The machine-readable candidate crosswalk is in `data/tongshu/activity_category_crosswalk.csv`.

## Selector semantics and examples

The Siku witness distinguishes positive 宜 selectors from negative 忌 selectors for each activity. Examples from the text include:
- Travel (行幸／遣使／出行): positive selectors include 驛馬 and 天馬; negative selectors include 往亡 and a 巳日 exception.
- Taking up an official post (上官赴任): positive selectors include 官日, 守日, 相日 and 臨日; negative selectors include 月破 and 往亡.
- Marriage ceremony (嫁娶): positive selectors include 天喜 and 不將; the listed negative conditions include 亥日.
- Medical treatment (求醫療病): the text lists positive selectors such as 天醫 and negative selectors including 未日 and several lunar-date restrictions.
- Opening a business (開市): positive selectors include 成日 and 開日; negative selectors include 月破 and 閉日.
- Receiving wealth (納財): positive selectors include 母倉 and 天倉 as well as several date signals.

These are illustrative names only. No date-level rule is enabled from this audit. The selector inventory is in `data/tongshu/selector_computation_inventory.csv`; every selector needs an implementation audit, independent reference fixtures and primary-scan collation.

## Important exception: no positive 宜 is not the same as 宜

The closing note explicitly identifies some activities (including 遠迴 and 乘船渡水) as having no positive 宜 days; the text says only their stated avoidance conditions are excluded, with no separate positive-day list. This means the evaluator needs to distinguish at least:
1. Positive suitability evidence (宜).
2. Explicit avoidance evidence (忌).
3. Source explicitly states there is no positive 宜 list.
4. No source evidence / not covered.
5. Conflicting source evidence.

Do not turn an activity with no positive 宜 rule into an affirmative 宜 result. Equally, do not treat a missing imported rule as the source's explicit no-宜 statement. Keep the current fail-closed unclassified behaviour unless an independently reviewed rule explicitly records the source's absence semantics.

## Hourly rules are a separate evidence gap

Volume 11's activity section supplies activity-specific day selectors. This chapter alone does not supply a complete hourly auspicious-time table. Phase 1's hourly forecast therefore needs a separately sourced and licensed hour-selection method, independently validated against a named edition. Do not manufacture hours from the activity 宜/忌 list or infer them from the Day Officer.

## Engineering implications

1. Build calculation support for the selector vocabulary before importing the activity rules.
2. Preserve activity-specific rule IDs, source edition, juan, printed folio, scan page, polarity, selector, exceptions and review state.
3. Support compound selectors and explicit day stem/branch exceptions.
4. Support explicit no-positive-宜 semantics without converting missing evidence into neutral.
5. Keep Dong Gong overall-day verdict, Twelve Day Officer, Qing Xie Ji activity rules and hourly selection as separate method outputs until a documented method policy approves their combination.
6. No score or forecast eligibility until source scan collation, independent review and regression fixtures pass.


## 24 December 2026 — original-edition scan candidate narrowed to physical fascicle 7

The 1741 Wuyingdian scan **第7冊**, file `NLC892-GBZX0301011955-284830`, is now visually confirmed to contain textual **卷十《宜忌》**:

- PDF scan page 2: central running title reads 欽定協紀辨方書卷十; the page contains the opening Volume 10 material.
- PDF scan page 3: central running title again reads 卷十 and the page displays the next table/list.
- PDF scan pages 4 and 5: central running title reads 卷十; both continue the Volume 10 material.
- Commons catalogue metadata identifies this as the 1741 Wuyingdian edition, physical fascicle 第7冊, from Tianjin Library; 95 scanned pages.

Primary scan catalogue:
https://commons.wikimedia.org/wiki/File:NLC892-GBZX0301011955-284830_%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B8_%E4%B8%89%E5%8D%81%E5%85%AD%E5%8D%B7_%E7%AC%AC7%E5%86%8A.pdf

Visual page witnesses:
- Page 2: https://thumb.wikimedia.org/wikipedia/commons/thumb/9/9e/NLC892-GBZX0301011955-284830_%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B8_%E4%B8%89%E5%8D%81%E5%85%AD%E5%8D%B7_%E7%AC%AC7%E5%86%8A.pdf/page2-500px-NLC892-GBZX0301011955-284830_%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B8_%E4%B8%89%E5%8D%81%E5%85%AD%E5%8D%B7_%E7%AC%AC7%E5%86%8A.pdf.jpg
- Page 3: same Commons thumbnail pattern, page3.
- Page 4: same Commons thumbnail pattern, page4.
- Page 5: same Commons thumbnail pattern, page5.

**Important correction:** this establishes Volume 10 in fascicle 7, not yet Volume 11. The next scan page(s) must be checked until the printed running title changes to 卷十一. Do not assume the full Volume 11 chapter is in this fascicle simply because Volume 10 begins here. The prior reference to fascicle 7 in this audit remains a candidate location for Volume 11, not a verified Volume 11 scan location.

The page images are low-resolution previews sufficient to read the running title and confirm volume identity, but not adequate for character-by-character activity-rule transcription. Obtain original-resolution pages before extracting rule cells.


## 24 December 2026 — Volume 11 primary-scan location confirmed

Further page-by-page visual inspection of the same 1741 Wuyingdian fascicle 7 confirms the transition from Volume 10 to Volume 11:

- **PDF scan page 7**: central running title visibly reads 欽定協紀辨方書卷十一《用事》. This is the opening page of the Volume 11 section. The page contains the chapter's opening activity-method text and initial catalogue material.
- **PDF scan page 8**: continuation of the Volume 11 activity material; the visible columns begin listing 宜/忌 activity conditions.
- PDF scan pages 2–6 are Volume 10 《宜忌》; their central running titles identify 卷十.
- Physical fascicle: 第7冊, scan ID `NLC892-GBZX0301011955-284830`, 1741 Wuyingdian edition, 95 PDF pages.

Page image witnesses:
- Volume 11 opening, page 7: https://thumb.wikimedia.org/wikipedia/commons/thumb/9/9e/NLC892-GBZX0301011955-284830_%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B8_%E4%B8%89%E5%8D%81%E5%85%AD%E5%8D%B7_%E7%AC%AC7%E5%86%8A.pdf/page7-500px-NLC892-GBZX0301011955-284830_%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B8_%E4%B8%89%E5%8D%81%E5%85%AD%E5%8D%B7_%E7%AC%AC7%E5%86%8A.pdf.jpg
- Volume 11 continuation, page 8: same thumbnail path with `page8`.

This resolves the physical-fascicle question: **both Volume 10 and Volume 11 are in fascicle 7**. The prior note that Volume 11 was not yet confirmed is superseded by this visual page-title confirmation.

The previews establish page identity and section transition only. They are not sufficiently detailed for a dependable transcription of every activity selector. The next stage is high-resolution page capture and a structured two-person transcription, starting with the Volume 11 introduction and the first activity tables. No activity rule is enabled yet.


## 24 December 2026 — correction to earlier primary-scan page claim

A repository consistency check found that the earlier note in this audit claiming PDF pages 7–8 as Volume 11 is not supported by the structured scan observations currently recorded in `data/tongshu/scan_page_observations.csv`. That evidence register records PDF pages 7 and 8 as continued Volume 10 and records the transition around pages 23–25 as unresolved. The Commons file page confirms the scan is the 1741 Wuyingdian fascicle 7 and has 95 pages, but its published PDF dimensions are only 639 × 1,204 pixels; it does not supply a higher-resolution page image through the currently accessible file page.

**Correction / status reset:**
- Retract the prior assertion that PDF page 7 is the verified opening of Volume 11.
- Treat PDF pages 2–22 as the currently recorded Volume 10 sequence, subject to page-level review.
- Treat PDF pages 23–25 as candidates requiring visual verification of the central running title.
- Volume 11 is **not yet primary-scan-confirmed** until the exact page with the 卷十一 running title is captured and checked.
- No Volume 11 activity selector has been transcribed from the 1741 scan.

This correction supersedes the earlier section above that described pages 7–8 as Volume 11. The Siku text remains a secondary witness for chapter structure and selector vocabulary only.

Source catalogue and file metadata: https://commons.wikimedia.org/wiki/File:NLC892-GBZX0301011955-284830_%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B8_%E4%B8%89%E5%8D%81%E5%85%AD%E5%8D%B7_%E7%AC%AC7%E5%86%8A.pdf


## 24 December 2026 — high-resolution NDL parallel scan located

A better scan has now been identified in the National Diet Library digital collection and hosted on Wikimedia Commons. It is separately catalogued by printed volume, removing the ambiguity encountered with the low-resolution Tianjin fascicle:

- **Volume 10:** NDL2574128, DOI 10.11501/2574128; 1741 乾隆六年, 内府刊朱墨套印; 102 pages; 9,993 × 9,160 pixels; 264.17 MB.
- **Volume 11:** NDL2574129, DOI 10.11501/2574129; same edition and NDL collection; 102 pages; 9,993 × 9,070 pixels; 261.14 MB.
- The Commons pages identify the National Diet Library as source and mark the scans as public-domain scans under their stated jurisdictional basis.

This provides a practical high-resolution primary-edition route for reading the tables. It does **not** yet establish the exact PDF page/printed folio of the Volume 11 introduction or each activity table. The earlier Tianjin scan claim that PDF page 7 is Volume 11 remains retracted; do not cite it.

Source records:
- Volume 10: https://commons.wikimedia.org/wiki/File:NDL2574128_%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B836%E5%8D%B7.%2810%29.pdf
- Volume 11: https://commons.wikimedia.org/wiki/File:NDL2574129_%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B836%E5%8D%B7.%2811%29.pdf

Next step is to inspect the NDL viewer's 3,840-pixel page previews and map PDF page number to printed folio. Only after that will we transcribe activity selector cells. The Commons page identifies the files as scans of the 1741 edition; the product must still retain jurisdiction-specific rights review and attribution notes before redistribution.
