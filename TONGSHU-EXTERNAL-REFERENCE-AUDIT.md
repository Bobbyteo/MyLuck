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


## More specific public method disclosure — MyTongShu (reviewed 24 December 2026)

The current public `Our method` page gives more detail than the general methodology summary:
- Overall day verdict (吉 / 平 / 凶) is described as following the Dong Gong (董公) date-selection system, calculated from the solar month and the day's position in the 60-day cycle.
- The page separately describes twelve Day Officers and published verdicts for eight everyday activities.
- It explicitly states that the day verdict and activity verdict are separate layers and one does not override the other.
- Its solar-term table is stated to cover 1900–2101 and to be checksum-verified.
- Its public reading uses Malaysia time; personal chart inputs use the recorded local birth time/place, with boundary cases withheld rather than guessed.
- Its public content says AI does not calculate or change the results; interpretations are generated from the method itself.

References:
- https://mytongshu.com/our-method
- https://mytongshu.com/methodology
- https://mytongshu.com/learn/how-to-read-tong-shu

My Luck Forecast design decision:
- Treat Dong Gong overall day verdict, Twelve Day Officer, activity-specific verdicts and hourly references as four separate method outputs.
- Do not assume the activity list or the Dong Gong day verdict can be derived from the Qing imperial 《欽定協紀辨方書》 Volume 11. They are separate method/source questions until a documented historical cross-reference establishes otherwise.
- The Phase 1 school-selection gate must explicitly state whether it adopts the Qing imperial Xie Ji method, Dong Gong, or a carefully bounded combination with independently justified precedence. Do not combine them merely because a commercial almanac presents them together.
- Do not reproduce MyTongShu's eight activity mappings, rule table, solar-term data or personal calculations. Public disclosure is used only to understand its declared architecture and user-facing distinctions.

## Additional 1741 Wuyingdian physical fascicle found — mapping unresolved

Wikimedia Commons lists another primary scan from the same 1741 Wuyingdian edition and Tianjin Library collection:
- File ID: NLC892-GBZX0301011955-284899
- Physical fascicle label: 第11冊
- 53 PDF pages; original file 23.73 MB.
- The Commons page marks the mechanical scan as public domain.

Important: `第11冊` is the eleventh physical fascicle in a 24-book set; it is **not proof that it contains 卷十一**. The exact juan/page mapping has not been visually checked. Register it as a candidate primary scan only, not as the confirmed Volume 11 opening.

Reference: https://commons.wikimedia.org/wiki/File:NLC892-GBZX0301011955-284899_%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B8_%E4%B8%89%E5%8D%81%E5%85%AD%E5%8D%B7_%E7%AC%AC11%E5%86%8A.pdf


See `TONGSHU-EXTERNAL-REFERENCE-COMPARISON.md` for the six-site method and rights comparison, including the Kaucim Zi-hour continuity check and the distinction between primary sources and black-box output references.


## Fixed Zi-hour compatibility audit — 24 December 2026

The MyTongShu public method disclosure and double-hour guide were reviewed directly:

- Its double-hour guide correctly gives 子 as 23:00–00:59.
- Its methodology states that day pillars follow a fixed civil-date sequence.
- That means its published description does not establish one continuous effective BaZi day across 23:00–01:00; its civil-date day sequence changes at midnight.
- **Decision:** exclude MyTongShu day-pillar and hour-pillar outputs as Phase 1 validation fixtures. Retain its public material only for terminology and user-experience research. Do not copy its activity rules or proprietary data.

Kaucim's published default keeps late Zi on the current date and makes next-day rollover an option; exclude the default. Cellarius defaults to midnight (School B) with a separate 23:00 option; only a separately captured and explicitly selected 23:00 profile could be assessed, but it is not an approved Tong Shu ruleset. TongShuToday visibly separates 子 00:00–01:00 and 子 23:00–00:00 and is excluded. CrystalStones and SHAstrology remain unverified for this exact effective-date requirement; SHAstrology also states personal-use-only restrictions on its tool page.

References:
- https://mytongshu.com/our-method
- https://mytongshu.com/methodology
- https://mytongshu.com/learn/best-hours
- https://www.kaucim.ai/en/mcp
- https://cellariushoroscope.com/en-gb/four-pillars-of-destiny
- https://tongshutoday.com/
- https://crystalstones.com/almanac
- https://shastrology.com/tools/tong-shu/

No third-party site's outputs are imported into production rules. Convention compatibility, historical source lineage, and permission to reuse data are separate requirements.
