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

