# External Tong Shu Reference Audit

Audit date: 24 December 2026

Purpose: compare publicly described user-facing Tong Shu concepts and bibliographic structure. This is a methodology/product-design audit only. It does not import third-party daily data, rules, source code, or proprietary calculations into My Luck Forecast.

## MyTongShu public reference

Public pages reviewed:
- https://mytongshu.com/learn/tong-shu
- https://mytongshu.com/methodology
- https://mytongshu.com/tong-shu/today
- https://mytongshu.com/auspicious-dates

Observed product concepts:
1. Separates the general almanac reading from the user's personal BaZi comparison.
2. Shows Day Officer and an overall day verdict separately from activity-specific 宜 / 忌 / Neutral markers.
3. Treats activity suitability as activity-specific, not as a blanket verdict for the whole day.
4. Describes the almanac as a planning reference, not a prediction or guarantee.
5. Publishes Malaysia Time (MYT) as the public general-date timezone; personal readings use supplied birth date/time/place and resolved location/time rules.
6. Its public methodology refers to classical Tong Shu writings, Twelve Day Officers and other traditional materials, but does not disclose the full underlying rule table or implementation in the reviewed page.

Design implications for My Luck Forecast:
- Keep Day Officer, overall day assessment, activity-specific suitability and hour references as distinct signals.
- Do not infer an activity's 宜/忌 from the overall day verdict or Day Officer alone.
- Clearly label general Tong Shu facts separately from personal BaZi comparison.
- Use the user's forecast location/timezone consistently; do not copy MyTongShu's MYT public-time convention into a Singapore-based forecast without an explicit project decision.
- Preserve provenance and source references for every imported rule.

Reuse boundary:
- The public pages are useful as product and terminology references only.
- No permission to reuse MyTongShu's underlying data, rule tables, private calculations, source code, or paid content is inferred from public accessibility.
- Do not scrape or bundle its calendar outputs as My Luck Forecast's rules.

## Historical chapter and bibliographic references

- The Siku Quanshu witness of Volume 11 《用事》 describes an activity-led organisation: almanac annotations are arranged by activity, while choosing auspicious dates is arranged by spirits/signals. This is a secondary witness, not the selected 1741 Wuyingdian edition.
- NII bibliographic record BA81953529 lists the work's physical grouping and identifies Volume 10 as 《宜忌》 and Volume 11 as 《用事》. Its record is useful for volume sequence and bibliographic cross-check, not for assigning an exact page in the Tianjin Library scan.
- Commons identifies NLC892-GBZX0301011955-284830 as the seventh fascicle of the 1741 Wuyingdian edition, 95 PDF pages, from Tianjin Library. The Volume 11 opening leaf within that fascicle still requires direct visual verification.

References:
- NII: https://ci.nii.ac.jp/ncid/BA81953529
- 1741 fascicle 7 scan: https://commons.wikimedia.org/wiki/File:NLC892-GBZX0301011955-284830_%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B8_%E4%B8%89%E5%8D%81%E5%85%AD%E5%8D%B7_%E7%AC%AC7%E5%86%8A.pdf
- Siku Quanshu Volume 11 transcription reference: https://www.shidianguji.com/zh/book/SK1619/chapter/1l9llrr4rdde7
- MyTongShu method page: https://mytongshu.com/methodology

## Open verification items

1. Visually identify the Volume 11 opening in the 1741 scan, recording PDF page and printed folio separately.
2. Confirm whether the preceding pages are the end of Volume 10 and the exact boundary leaf.
3. Collate the opening and selected activity entries against the Siku Quanshu witness without mixing editions.
4. Transcribe only from the selected public-domain scan; retain a reviewer, source leaf, transcription status and confidence for each entry.
5. Do not enable any rule for forecasts until independent review and test fixtures are complete.


## Cross-site disagreement observed

Public almanac pages for 23 December 2026 were compared as a demonstration of why third-party output cannot be treated as a canonical data source:
- MyTongShu's public page labels the day Poor and shows no activities as Suited, with eight activities Not suited.
- MingPan and Satellite Feng Shui publish different activity lists for the same civil date, including several activities marked suitable and others to avoid.
- These differences may reflect different schools, source tables, scope and time conventions. The comparison is not a benchmark proving which site is correct.

Implementation rule:
- Do not scrape any site's daily results to fill gaps in our own ruleset.
- Do not majority-vote across commercial almanacs.
- Store the selected classical source, edition, rule selector, polarity and review trail for each rule.
- If two approved sources or schools disagree, preserve the conflict and show the method/source context; do not silently resolve it through a score.
- A daily overall verdict must not override an activity-specific marker, and a Day Officer must not be used as a substitute for missing activity evidence.

Comparison pages:
- MyTongShu: https://mytongshu.com/tong-shu/today
- MingPan: https://mingpan.co/almanac
- Satellite Feng Shui: https://www.satellitefengshui.com/tools/almanac
