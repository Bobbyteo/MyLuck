# Tong Shu Activity Precedence Policy — Phase 1

Status: **source-derived design policy; not yet executable or forecast-enabled**

## 1. Selected source boundary

This policy interprets the daily activity-selection framework in the 1741 Wuyingdian edition of 《钦定协纪辨方书》:
- Volume 10, 《宜忌》: meaning, relative strength and interactions of auspicious/inauspicious indicators; specific exceptions and the 《铺注条例》.
- Volume 11, 《用事》: activity vocabulary and the activity-specific 宜 / 忌 indicator lists.
- Volume 9, 《立成》: calculation tables for relevant day/time indicators (still awaiting verified transcription for hourly production use).

The Four Treasury / Siku transcription is used as a research and cross-check aid, not as a substitute for visual verification against the chosen 1741 scan. The online text is a discovery aid; each rule must be reconciled with the original-edition scan before import.

Primary text references:
- Volume 10: https://zh.wikisource.org/zh-hans/欽定協紀辨方書_(四庫全書本)/卷10
- Volume 11: https://zh.wikisource.org/zh-hans/欽定協紀辨方書_(四庫全書本)/卷11
- Volume 10 《铺注条例》 searchable transcription: https://www.shidianguji.com/book/SK1619/chapter/1l9llrodhvktk

## 2. Core design principle

The source explicitly rejects a crude rule that every inauspicious influence automatically cancels every auspicious influence. It says the nature and relative strength of the influences must be examined, and Volume 11 says the activity is the organising key when selecting a date. Therefore:
- Evaluate each requested historical activity independently.
- Apply only rules whose day/month/time selectors actually match.
- Preserve the source's relative strength, combinations, exceptions and cross-activity clauses.
- Do not use majority voting, arbitrary additive scores, or a universal "one bad sign cancels all good signs" rule.
- Do not convert absence of an instruction into neutral: return UNCLASSIFIED.
- Do not let a general daily verdict overwrite an activity-specific result.

This is a deterministic, traceable rule system. AI may explain the returned evidence but may not invent or change the verdict.

## 3. Source's explicit decision patterns

The 《铺注条例》 provides several distinct outcomes. These must be represented as separate rule types rather than collapsed into one numeric score.

| Source pattern | Required engine treatment |
|---|---|
| 吉足胜凶，从宜不从忌 | Where the source's own evaluated strength comparison says auspicious factors prevail, record 宜 and suppress the ordinary 忌 result, unless an explicit 德犹忌 exception applies. |
| 吉凶相抵，不注宜亦不注忌 | Return UNCLASSIFIED for that activity; do not call it neutral or favourable. Apply any explicit exception that says 忌 remains. |
| 德犹忌之事 | Preserve as an explicit exception class. A day with a 德 / 德合 / 赦愿 / 月恩 / 四相 / 时德 type indicator may still be 忌 for specified activities. The source enumerates activity-specific cases; do not generalise this exception to all activities. |
| 专忌之日 | A specific prohibition may remain in force even where general favourable/inauspicious influences would otherwise leave the activity unclassified. |
| Cross-activity implication | Apply only the exact source-stated relation (e.g. one activity's 忌 suppressing a related activity's 宜); do not infer broad semantic equivalence. |
| Conditional wording (并、遇、止、改) | Store as a structured conjunction, exception, scope limitation or output substitution. Do not flatten to a simple membership test. |

## 4. Confirmed examples to turn into regression fixtures

The following are examples from the published 《铺注条例》 text. They are **source examples for future fixtures**, not yet production rules until checked against the 1741 Wuyingdian scan and independently reviewed.

1. 德犹忌 exceptions: certain activities (including 进人口、安床、经络、酝酿、开市、立券、交易、纳财、开仓库、出货财) may remain 忌 in specified 德犹忌 / 从忌不从宜 circumstances.
2. Day-specific relation: 卯日忌穿井 suppresses 宜开渠; 壬日忌开渠 suppresses 宜穿井.
3. Day-specific relation: 巳日忌出行 suppresses 宜出师、遣使.
4. Day-specific relation: 酉日忌宴会 suppresses 宜庆赐、赏贺.
5. Day-specific relation: 丁日忌剃头 suppresses 宜整容.
6. Output substitution: 宜宣政事遇往亡，改宣为布政事.
7. Activity-specific balance exceptions: the text separately discusses 祈福、求嗣、结婚姻、嫁娶、冠带、纳采问名、进人口、般移、安床、解除、整容、剃头、修造、开市、立券、交易、纳财、开仓库、出货财、牧养、纳畜 and related pairs. Each clause must be captured individually; do not infer that one listed relationship automatically applies to all activities.

## 5. Proposed internal rule representation

Every rule record must include:
- rule_id, method_id, edition_id, source_volume, section, printed_folio, scan_pdf_page
- source_activity_id (or explicit GLOBAL scope), indicator_id, polarity (YI / JI / SUPPRESS_YI / SUPPRESS_JI / SUBSTITUTE_ACTIVITY / REQUIRE_COMBINATION)
- selector type and selector values (day stem/branch, month, day officer, indicator, hour branch, etc.)
- condition group and boolean operator (ALL / ANY / NOT), with explicit conjunctions
- strength class only where the source explicitly defines or compares strength; never invent a numeric strength
- exception rule IDs and precedence link IDs
- exact original-language short transcription, independent English explanation, transcription reviewer, review status
- provenance URL, scan identifier, rights status, and independent fixture IDs

The existing generic importer is not yet sufficient for these conditional and cross-activity relationships. Do not weaken its fail-closed behaviour or treat a basic 宜/忌 match as a complete verdict.

## 6. Decision pipeline to implement after transcription

1. Resolve calendar context and applicable indicators.
2. Gather activity-specific 宜 / 忌 candidates for the requested historical activity.
3. Evaluate compound selectors and source-defined combinations.
4. Apply activity-specific precedence and 《铺注条例》 exception clauses.
5. Resolve output as YI, JI, UNCLASSIFIED or CONFLICT_REVIEW; preserve any substitution separately.
6. Return a reason trace with all applied, suppressed and non-matching rules.
7. Compare the output against a manually reviewed fixture from the monthly tables (volumes 20–31) and a second independent reviewer.

A daily overview may be derived from activity results only under a separately approved policy. It must not replace or obscure each activity's own result.

## 7. Acceptance criteria before production use

- All rules transcribed from the 1741 scan, with volume/page/folio references.
- Two-person transcription review, including all selector glyphs and exception clauses.
- Independent fixtures for each precedence pattern above.
- Tests prove exact activity scoping: a rule for 出行 cannot silently apply to unrelated activities.
- Tests prove absence of a rule returns UNCLASSIFIED.
- Tests prove missing selector/data does not default to neutral.
- Tests prove rule order and trace are deterministic.
- Tests prove no numerical score is emitted from this source framework.
- Hourly verdicts remain disabled until volume 9 tables and volume 10 time precedence are fully transcribed and reviewed.

## 8. Relationship to external websites

MyTongShu and TongShuToday remain methodology comparison references only. Their proprietary readings, tables and rule implementations are not inputs to this policy. All executable rules must be independently derived from the selected historical source and verified against the original scan, or separately licensed in writing.

## 9. Current status

This document resolves an important design ambiguity: Phase 1 will not use a simple "any auspicious indicator means good / any inauspicious indicator means bad" aggregator. It will implement the selected source's activity-specific and exception-aware precedence, but **no rules are enabled yet**. The source scan transcription and independent verification gates remain open.


## Software evaluator contract (synthetic tests only)

A first deterministic evaluator has now been added in `engine/tongshu_precedence.py` (generated through `patches/apply_ci_fixes.py`). It supports:
- exact activity scoping;
- explicit equality selectors and nested ALL/ANY conditions;
- YI/JI outputs;
- exact-rule suppression, including a source activity suppressing a specifically named rule for a separately named target activity;
- separately preserved activity substitutions;
- CONFLICT_REVIEW when both YI and JI remain active;
- UNCLASSIFIED when no reviewed rule matches.

Suppression records must identify the target activity and exact target rule IDs. The evaluator validates that each target exists, has the expected polarity and belongs to the declared target activity. It does not infer semantic relationships between activities.

These tests use synthetic examples only. They do not encode the historical examples in this policy, and they do not prove the correctness of the selected classical source. The evaluator remains disconnected from forecast generation until the original scan transcription and independent review are complete.


## Alternate scan witness located — 24 December 2026

A second scan witness covering Volumes 11–12 has been identified: CADAL06067687, digitised by Zhejiang University and catalogued in Wikimedia Commons as a 112-page DJVU. It is a Siku Quanshu witness, not the selected 1741 Wuyingdian edition. It may be used to locate passages and compare readings, but any candidate rule must still be checked against the 1741 Wuyingdian scan before being accepted into the selected source transcription.

The Source Library record reports the underlying work as public domain but separately licenses its OCR/transcription CC BY-NC-SA 4.0 and states AI training requires authorisation. My Luck Forecast will therefore not import that site's OCR/transcription into product data. Use the public-domain scan image as a comparison witness, with attribution and edition distinction preserved.

The 1741 Wuyingdian fascicle 7 page-23 candidate has been corrected in the concordance: it is now explicitly marked Volume 10/11 unresolved, consistent with the page-observation ledger. No page boundary has been upgraded to verified on the basis of the alternate witness.


## 7. Explicit no-positive-宜 source declarations

The Volume 11 closing note identifies some activities for which the source provides no positive 宜 day list and states that, apart from their explicit 忌 conditions, no day is unsuitable. This is a source-declared rule policy, not missing data.

The evaluator now distinguishes:
- `UNCLASSIFIED`: source coverage or matching evidence is absent, incomplete or not independently reviewed.
- `NOT_LISTED_AS_AVOIDANCE`: the reviewed source explicitly declares no positive 宜 list for this activity, and no 忌 selector matches. This must never be displayed as 宜, auspicious or recommended.
- `YI` / `JI`: only when explicit, reviewed rules match.
- `CONFLICT_REVIEW`: unresolved positive and negative evidence.

The activity metadata must explicitly declare `SOURCE_HAS_NO_POSITIVE_YI_LIST`; missing metadata defaults to `REQUIRE_YI_MATCH`. A matching 忌 continues to return JI. Do not infer this policy merely because the imported activity rule list is empty.

Regression coverage was added to the deterministic evaluator in commit `064fbdd`. The ruleset schema metadata validation is being added separately; the latest passing Windows test evidence should be checked before treating the complete metadata path as verified.


## 10. Additional cross-witness findings — 24 December 2026

A closer reading of the searchable Siku Quanshu transcription of Volumes 9–11 has produced several useful implementation constraints. This is a **parallel textual witness only**. It is not the selected 1741 Wuyingdian transcription, and none of the following is activated as a production rule until reconciled against the 1741 scan.

### 10.1 Volume 10 uses six qualitative strength classes

The Siku text's discussion following the 平日 example describes six ordered qualitative cases for balancing auspicious and inauspicious influences:

1. **上吉** — auspicious factors prevail over inauspicious factors; follow 宜, not 忌.
2. **上次吉** — favourable and unfavourable factors balance; when the specified 德-type support is present, follow 宜, not 忌; otherwise retain both sides according to the stated pattern.
3. **中等吉** — favourable factors do not overcome unfavourable factors; with the specified 德 support, follow 宜, not 忌; without it, follow 忌, not 宜.
4. **中次凶** — unfavourable factors prevail; the specified 德 support only brings the result to a balance, while without it the result remains 忌, not 宜.
5. **下凶** — further unfavourable factors compound the result; even with the specified 德 support, follow 忌, not 宜; without it, all activities are 忌.
6. **最下凶** — the most severe compound case; even with 德 support, all activities remain 忌.

Implementation consequence: store a source-defined qualitative class and the exact supporting selector combination. Do not turn these classes into arbitrary numeric weights. A class may only be used where the selected edition provides the matching class and the full conditions are transcribed.

### 10.2 Yellow/Black Path labels are not activity rules by themselves

The Siku text says the six Yellow Path markers (青龙、明堂、金匮、宝光、玉堂、司命) follow the accompanying auspicious gods when combined with them, and follow the inauspicious gods when combined with those. It also cautions against assigning them a standalone fixed 宜 list. This supports keeping a general hour-quality marker separate from an activity-specific hour verdict. Verify the exact 1741 wording and time tables before implementation.

### 10.3 Volume 9 has distinct time-selector families

The Siku Volume 9 index distinguishes:
- time gods derived from the day stem (日禄、天乙贵人、喜神、天官贵人、福星贵人、五不遇时、路空);
- time gods derived from the day branch (日建、日合、日马、日破、日害、日刑 and the six Yellow/Black Path markers);
- time gods following the month general (月将);
- 四大吉时;
- 贵登天门时, with day-stem-specific day/night variants.

These are separate selector families, not one interchangeable “auspicious hour” formula. The Phase 1 hourly model must preserve which family produced each signal, the date/day context, and its precedence. The selected project Zi rule still applies to every family: 23:00–01:00 is continuous, effective day rolls at 23:00, and both portions must use the same effective BaZi day.

### 10.4 Volume 11 has multiple historical activity lists

The Siku Volume 11 text distinguishes the 67 imperial activities, 37 civilian activities and 60 Tong Shu selection activities. This is a useful reminder not to collapse the historical activity vocabulary into the five modern product categories. Phase 1 should select a documented, relevant activity subset; preserve each historical activity ID; then map to modern categories as a separate product layer.

### 10.5 Source-edition and licence controls

The Siku Quanshu transcription is used only to locate concepts and identify candidate rules for collation. It is not a substitute for the 1741 Wuyingdian scan, and its CC BY-SA transcription must not be copied wholesale into the application. The Volume 9 tables and all six strength classes remain pending direct 1741 scan verification and independent review.

References:
- Siku Volume 9: https://zh.wikisource.org/zh-hans/欽定協紀辨方書_(四庫全書本)/卷09
- Siku Volume 10: https://zh.wikisource.org/zh-hans/欽定協紀辨方書_(四庫全書本)/卷10
- Siku Volume 11: https://zh.wikisource.org/zh-hans/欽定協紀辨方書_(四庫全書本)/卷11
- Selected 1741 scan catalogue: https://commons.wikimedia.org/wiki/Commons:Library_back_up_project/file_list/NDL/197
