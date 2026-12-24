# Phase 1 Tong Shu method selection record

Status: scoped source candidate selected for further validation; not approved for forecast release.

Decision date: 24 December 2026

## 1. Scope of this decision

For the Phase 1 activity-specific daily 宜/忌 layer, use the Qing imperial 《欽定協紀辨方書》 Volume 11 《用事》 as the **primary historical method candidate**. It has a clearly described activity-led structure and activity-specific selector lists. This is a narrower decision than selecting a complete Tong Shu system for all daily and hourly outputs.

The selected 1741 Wuyingdian scan remains the intended primary edition. The currently accessible full-text Siku Quanshu transcription is a secondary witness for research only. No rule is production-approved until collated against the 1741 scan and independently reviewed.

## 2. Explicitly outside this decision

The following remain separate and must not be silently blended into Volume 11 activity rules:

- Dong Gong (董公) overall-day verdict.
- Twelve Day Officer cycle as a general day-character layer.
- Other schools' daily stars, mansion verses and local customs.
- Hourly auspicious-time selection.
- BaZi personal chart comparison.

MyTongShu's public method disclosure identifies its overall verdict as Dong Gong and separately presents Day Officers and activity verdicts. This is a useful product-architecture comparison, not a licence or authority to import its rule tables.

## 3. Why this is the bounded candidate

Volume 11 explains that the almanac is organised by activity and that the activity's 宜/忌 are annotated according to the relevant day influences. It compiles three catalogues (67 imperial-use, 37 civilian-use and 60 Tong Shu selection entries) and provides activity-specific selector conditions.

This is suitable as the historical source basis for a daily activity suitability layer. It does not, by itself, provide a complete overall daily verdict or an hourly auspicious-time table.

## 4. Release gates before enabling any output

1. Identify the exact Volume 11 opening and activity pages in the 1741 Wuyingdian scan.
2. Independently transcribe each selected activity entry from the scan; do not import third-party OCR/transcriptions into the proprietary product dataset.
3. Preserve exact selector vocabulary, exceptions, cross-references, and explicit no-positive-宜 semantics.
4. Implement and independently validate each named selector calculation.
5. Build date fixtures from independent, rights-cleared references and have a second reviewer check the transcription and result.
6. Keep the output categorical and explain the source rule; do not invent a probability or score.
7. Keep a missing rule UNCLASSIFIED. Only an explicit source declaration of no positive 宜 list may use `SOURCE_HAS_NO_POSITIVE_YI_LIST`, which can return `NOT_LISTED_AS_AVOIDANCE`, never 宜.
8. Keep the separate hourly method disabled until its own source, licensing, selector definitions and validation fixtures are approved.

## 5. User-facing language guardrails

- Say "traditional activity timing reference", not "this will make the activity succeed".
- Never imply a traditional date marker replaces practical, legal, medical, financial or safety judgement.
- For medical activities, never advise delaying or changing treatment.
- For wealth and business activities, never promise financial gain or commercial success.
- Show the method and its limitations; distinguish historical rule, computed selector and AI explanation.

## 6. Source references and rights boundary

- Siku Quanshu Volume 11 transcription: https://zh.wikisource.org/zh/欽定協紀辨方書_(四庫全書本)/全覽1
- 1741 Wuyingdian scan catalogue: https://commons.wikimedia.org/wiki/File:NLC892-GBZX0301011955-284830_%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B8_%E4%B8%89%E5%8D%81%E5%85%AD%E5%8D%B7_%E7%AC%AC7%E5%86%8A.pdf
- MyTongShu method disclosure: https://mytongshu.com/our-method
- TaoDial Volume 11 transcription (comparison only; reuse rights not established): https://taodial.com/learn/classics/xie-ji-bian-fang-shu/read/011/

Wikisource's page identifies its transcription text as CC BY-SA. The product must independently transcribe from the public-domain historical scan rather than copy the Wikisource transcription into the proprietary dataset. TaoDial is a secondary comparison reference only. No permission to use MyTongShu data or private rule tables is inferred from its public method disclosure.

This record selects only a bounded source candidate for the Phase 1 activity layer. It does not certify the source transcription, selector calculations, daily forecasts or hourly forecasts as release-ready.


## 7. Expanded source family after Volume 9 discovery — 24 December 2026

The candidate is now a coherent three-volume source family, not Volume 11 in isolation:

| Volume | Traditional title | Role in the candidate |
|---|---|---|
| 9 | 立成 | Calculation tables for year, month, day and time selectors, including dedicated time-selector groups. |
| 10 | 宜忌 | Defines the meaning, relative force, interactions, exceptions and 《铺注条例》 precedence for auspicious/inauspicious indicators. |
| 11 | 用事 | Supplies the activity catalogue and activity-specific 宜/忌 selector relationships. |

This is a stronger historical basis for Phase 1 than trying to reproduce a modern website's composite verdict. The three volumes form a method family within the Qing imperial Xie Ji work. It remains a **candidate pending primary scan collation and independent validation**, not a production-approved method.

### Hourly scope refinement

Volume 9 identifies general hourly selectors calculated from the day stem, day branch, monthly general and 60-cycle. It does not yet establish a complete activity-to-hour rule table. The Phase 1 app may eventually show a general hourly selector layer and an activity-specific hourly layer separately, but only after the source and precedence rules establish which outputs are justified.

### Calendar boundary safeguard

The fixed 23:00 Zi-hour rollover is mandatory for BaZi in My Luck Forecast. Do not assume the same effective-day rule governs the Qing Xie Ji Tong Shu almanac date or its hourly selectors. Keep the BaZi effective day and Tong Shu almanac date as separate inputs until the selected source's date convention is verified.


## Separate hourly source candidate: Volume 7 《義例五》

A separate research audit has identified Volume 7 《義例五》 as a primary historical source candidate for the hourly layer. It covers the twelve Yellow/Black Path spirits, 四大吉時（四煞沒時）, 貴登天門時, 五不遇時, 九醜, 旬中空亡 and 截路空亡.

This does not make the hourly method release-ready. The text records multiple explanations for assigning the twelve spirits to days and hours and distinguishes the Yellow/Black Path hour spirit from Four Great Auspicious Times and Nobleman Enters the Heavenly Gate. The selected 1741 Wuyingdian scan must be collated, the source's final adjudication identified, and the relevant algorithms independently validated. See `TONGSHU-VOLUME7-HOURLY-METHOD-AUDIT.md`.

Volume 11 remains the bounded candidate for activity-specific daily 宜/忌. Volume 7 is the separate candidate for hourly selection. Do not infer hourly results from Volume 11 activity selectors.


## External source conformance gate

External reference material is not eligible for BaZi day/hour pillar or Tong Shu hour validation unless it demonstrably uses the fixed Zi hour 23:00–01:00 as one continuous interval and assigns both civil-date segments to the same effective BaZi day. Kaucim's documented default late-Zi convention is excluded; MyTongShu's 23:00–00:59 interval definition is retained only as a clock-interval reference until its effective-day assignment is verified. Other providers with unknown assignment are excluded from hour validation. See `TONGSHU-EXTERNAL-REFERENCE-COMPARISON.md` for the source-by-source screen.

