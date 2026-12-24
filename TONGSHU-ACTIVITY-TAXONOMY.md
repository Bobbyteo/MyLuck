# Tong Shu Activity Taxonomy — Phase 1 Draft

Status: **planning taxonomy only; not forecast-enabled**

## Source and method boundary

The leading daily-methodology candidate is the Qing work 《钦定协纪辨方书》, Siku Quanshu edition. Volume 11, 《用事》, distinguishes the activities used in traditional almanac selection and separately lists the 60 activities used in Tong Shu selection. Volume 10, 《宜忌》, supplies the rule framework and precedence principles.

This file maps selected historical activities into the five modern My Luck Forecast presentation categories. **The category mapping is a product-design decision, not a classification claimed by the historical source.** It does not create a favourable or unfavourable rule. No category should receive a signal until its underlying daily/hourly source rule has been transcribed, independently reviewed and approved.

Primary reading: [Wikisource — 《钦定协纪辨方书》, Siku Quanshu edition](https://zh.wikisource.org/zh-hans/欽定協紀辨方書_(四庫全書本)/全覽1), especially volumes 10–11. The work is identified on that page as public domain; the modern Wikisource transcription is separately licensed CC BY-SA 4.0. Do not copy its transcription wholesale into the application. The implementation path remains an independently proofread transcription from a rights-cleared original-edition scan, with bibliographic references and legal review.

## Draft mapping from historical activity terms to product categories

| Phase 1 category | Historical activity examples | Mapping rationale and limits |
|---|---|---|
| Career and work | 上官赴任、临政亲民、宣政事、布政事、入学、上表章 | Official duties, assuming office, administration, education and formal work. |
| Wealth and financial opportunities | 开市、立券、交易、纳财、开仓库、出货财、经络、酝酿 | Commercial activity, contracts, transactions, receipts and stock movement. |
| Relationships and social interactions | 会亲友、宴会、结婚姻、纳采问名、嫁娶、进人口 | Social gatherings, marriage-related events and family/household changes. |
| Health and energy (non-medical) | 沐浴、解除、整容、剃头、整手足甲、安床 | Personal care, rest and comfort only. **Do not turn 求医疗病 or other medical-treatment rules into health predictions or medical advice.** |
| Travel and important activities | 出行、移徙、远回、乘船渡水、修造动土、竖柱上梁、开渠穿井、栽种 | Travel, relocation and selected major undertakings. Keep subtypes visible so unrelated activities are not presented as one generic recommendation. |

This is a non-exhaustive first mapping. Activities not explicitly mapped remain **uncategorised** rather than being forced into a category. Some historical activities may overlap modern categories; those require an explicit reviewed mapping decision.

## Required implementation rules

1. Store the source activity ID/term separately from the modern product category.
2. Preserve the original activity-specific 宜 and 忌 separately; do not flatten them into one generic “good day” flag.
3. Preserve the source's day/month selectors, seasonal conditions, exceptions and precedence rules.
4. Preserve source explanations and volume/page/table references for each rule.
5. Where the source says an activity is not annotated as either 宜 or 忌, represent it as **unclassified/no instruction**, not neutral or favourable.
6. Conflicting rules must follow the documented source precedence; do not invent a generic majority vote.
7. Do not infer an activity's suitability from zodiac clash, day officer, or a single Shen Sha alone.
8. Keep historical activities and modern category labels visible as separate layers in the forecast explanation.
9. Do not map medical-treatment rules to the Health and Energy category; that category is strictly non-medical.
10. The activity taxonomy does not itself implement hourly auspiciousness. The same historical work's volume 9 contains time-god tables (day-stem, day-branch, month-general, 四大吉时 and 贵登天门时); volume 10 explains the Yellow/Black Path time-god precedence. These tables still require transcription from the original edition and independent validation before hourly use.

## Open questions before activation

- Obtain and identify a rights-cleared original-edition scan for volumes 10, 11 and 20–31.
- Determine whether the monthly tables' complete activity columns are present in the scan and transcribe them independently.
- Verify all day/month selectors and cross-references against the original pages.
- Decide whether the product will implement the complete historical activity vocabulary or a documented subset.
- Define modern category mapping coverage and explain unmapped activities.
- Identify a separate reproducible, rights-cleared hourly method; do not assume volume 10's labels 时阳 / 时阴 are a generic hourly auspiciousness table.
- Build independent reference fixtures for daily results and every exception/precedence path before enabling forecasts.

Until these gates are met, this document is a design and research aid only. The Phase 1 application must continue to show no Tong Shu activity recommendation or auspicious-hour claim.


## Original-edition scan identified

A concrete source scan is now identified: Wikimedia Commons, **NLC892-GBZX0301011955-284829**, 《欽定協紀辨方書》三十六卷第六冊, described as the 1741 Wuyingdian edition from Tianjin Library / National Library of China source collections. The Commons file page marks the scan and underlying pre-1931 historical work as public domain:

https://commons.wikimedia.org/wiki/File:NLC892-GBZX0301011955-284829_欽定協紀辨方書_三十六卷_第6冊.pdf

This sixth scan volume includes volumes 8–9 and the volume 9 time-god tables. Corresponding scan volumes for volumes 10, 11 and 20–31 must be identified from the same collection before transcription is complete. Use the original scan, not the modern Wikisource CC BY-SA transcription, as the primary transcription reference. Preserve file ID, edition, source institution, page references and retrieval date in every imported ruleset record.


## Volume 11 structure cross-reference (not product data)

A searchable chapter record for 卷十一 identifies the section as 《用事》. Its introduction distinguishes two organisational approaches: the almanac annotation is arranged by activity, while choosing auspicious dates is arranged by the relevant spirits/signals. It then describes combining the activity lists recorded in the 大清會典 with the 通書 selection list and placing 宜忌 beneath each activity.

This confirms the rationale for keeping historical activity IDs separate from the product's five modern categories. It does **not** prove that any individual activity is 宜 or 忌 on a particular date.

Reference: https://www.shidianguji.com/zh/book/SK1619/chapter/1l9llrr4rdde7
Witness caveat: this is a Siku Quanshu digital transcription. The selected product transcription must still be checked against the 1741 Wuyingdian scan. The Source Library transcription is CC BY-NC-SA 4.0 and requires authorisation for AI training; do not copy it into product data.


## Separate method families: Dong Gong versus Qing imperial Xie Ji

MyTongShu's current public method disclosure describes its overall day verdict as Dong Gong (董公), based on solar month and the 60-day cycle, while separately presenting the Twelve Day Officers and eight activity verdicts. This is a declared method architecture, not a complete disclosure of its private rule tables.

Do not treat this as equivalent to the Qing imperial 《欽定協紀辨方書》. Volume 11 《用事》 is an activity-organised historical chapter, but that fact alone does not prove it implements MyTongShu's Dong Gong daily activity algorithm.

Before Phase 1 activity forecasts can be enabled, the product methodology must select and document its primary method family and the relationship among:
1. Overall day verdict (if included).
2. Twelve Day Officer.
3. Activity-specific 宜 / 忌 / neutral.
4. Hourly reference markers.

No layer may silently override another. Any combined method must have an explicit, source-supported precedence table and independent fixtures. Public MyTongShu pages may inform UI distinctions only; do not copy its activity mappings, private tables, calculations or solar-term data.
