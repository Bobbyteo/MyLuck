# Phase 1 Forecast Signal and Aggregation Policy — Draft for Evidence Review

**Status:** Draft only; not an approved interpretation or scoring specification.  
**Scope:** Windows Phase 1, BaZi + Tong Shu only.  
**Decision:** No numeric category score, overall score, probability, ranking or activity recommendation is enabled by this document.

## 1. Governing principles

1. BaZi and Tong Shu remain separate evidence streams. Do not blend their outputs into one verdict before the relevant source rules and interpretation method are approved.
2. Chinese methods carry the product's primary interpretive weight. This does not justify inventing missing rules or assigning arbitrary weights.
3. Keep three concepts separate:
   - **Calendar/calculation fact:** reproducible output such as a pillar, branch, Day Officer or source-table cell.
   - **Traditional interpretation:** a documented interpretation from a named school/source with scope and caveats.
   - **Product wording:** a plain-language explanation that must not overstate the first two.
4. Confidence describes evidence quality and calculation uncertainty. It is not a favourability score.
5. A missing or unverified rule means **not assessed**, not neutral, unlucky, lucky or zero.
6. Conflicting rules are preserved with provenance and shown as unresolved until a predeclared precedence rule is supported by the selected source tradition.
7. Branch opposition, Day Officer labels and other isolated calendar descriptors must not be converted into an auspicious/inauspicious result by themselves.
8. Keep the fixed Zi convention: one 23:00–01:00 period; effective BaZi date changes at 23:00. Do not import calendars that split 23:00 and 00:00 into different effective BaZi days.

## 2. Phase 1 category coverage matrix

The table below is a product taxonomy, not an instruction to infer a result from any one pillar or almanac label.

| User-facing category | BaZi evidence candidates | Tong Shu evidence candidates | Current production status |
|---|---|---|---|
| Career / work | Validated natal structure and explicitly selected timing method; any interpretation must name the school and rule | Rights-cleared, independently checked activity 宜忌 entries specifically covering work, employment, signing or business actions | Not assessed; no approved category rule set |
| Wealth / financial opportunities | Validated natal/timing evidence under a documented school; never infer guaranteed gain | Explicit source entries for financial/commercial actions, with source-defined scope | Not assessed; no approved category rule set |
| Relationships / social interactions | Validated, named-school relationship indicators; no deterministic claims about another person's behaviour | Explicit source entries for meetings, marriage, engagement, social visits or relevant activities | Not assessed; no approved category rule set |
| Health / energy | Only non-medical traditional context from a documented method; never diagnose, predict illness or advise treatment | Explicit source entries for rest, travel or relevant traditional activities, if the source actually supports them | Not assessed; no medical or wellness prediction |
| Travel / important activities | Validated timing indicators, with method and uncertainty stated | Rights-cleared activity-specific 宜忌 and verified hour selectors where applicable | Not assessed; current activity finder intentionally returns unavailable |

No category may be activated merely because a field is present in the data model. Each signal needs a rule identifier, source locator, exact input context, test fixture and independent review.

## 3. Signal record contract

A future production signal must carry, at minimum:

- `signal_id`: stable unique identifier.
- `system`: BaZi or Tong Shu.
- `category`: one of the five categories above.
- `direction`: source-supported favourable / unfavourable / mixed / descriptive only; never a numeric value by default.
- `rule_id` and `rule_version`.
- `source_title`, `source_edition`, `source_url_or_scan_id`, `page_or_frame`, and exact table/row/column locator.
- `rights_status` and permitted-use note.
- `school_or_method` and any known alternative readings.
- `inputs_used`, including civil date, effective BaZi date, timezone, birth-time accuracy and relevant pillars.
- `verification_status`: provisional, second-reader-verified, approved, rejected.
- `calculation_confidence` and its reasons, kept separate from direction.
- `limitations` and any unresolved conflict.

A record without a source locator, rights status, or verification state cannot be activated.

## 4. Conflict and missing-data handling

- **No matching rule:** return `NOT_ASSESSED_NO_VERIFIED_RULE`.
- **Rule exists but source is provisional:** return `PROVISIONAL_NOT_FOR_USER_RECOMMENDATION`.
- **Two applicable rules conflict:** preserve both and return `CONFLICT_REQUIRES_REVIEW`; do not average or select the most favourable.
- **Rules have a source-documented precedence:** apply only that declared precedence and record the rule that prevailed plus the alternatives.
- **Inputs are uncertain or cross a relevant boundary:** return a qualified/descriptive result and identify the affected pillar or date context.
- **Tong Shu date selector is ambiguous:** keep the affected selector unavailable. The app's approved Volume 9 selector convention (BaZi effective date key) is an application rule for the prototype; it is not evidence that the historical source used that same date basis.
- **Unsupported activity or hour:** show unavailable; do not fall back to generic zodiac clashes or Day Officer labels.

## 5. Combined assessment policy

A combined assessment is not enabled in Phase 1 until all of the following are met:

1. Each included system rule is rights-cleared, independently transcribed/checked and formally approved.
2. The rule-to-category mapping is documented and supported by the selected tradition.
3. Source precedence and conflict treatment are deterministic and covered by fixtures.
4. BaZi calculation boundaries, timezone assumptions and birth-time uncertainty are validated for the intended scope.
5. Tong Shu daily/hourly selectors and their civil-date/effective-date semantics are validated against primary sources.
6. A separate written methodology explains why any weighting or combination is legitimate. Weights must not be chosen to make a pleasing score.
7. Tests prove missing, provisional, conflicting and unsupported evidence cannot emit an unjustified recommendation or score.

Until then, individual outputs may show only verified calculation facts and source-attributed descriptive interpretations. The overall assessment remains null / not generated.

## 6. Explicitly prohibited in current Phase 1

- Numeric luck scores, percentages, success probabilities or rankings.
- Claims that an isolated clash or Day Officer proves an hour/day is bad or good.
- Medical diagnosis, illness prediction, treatment advice or health-risk scoring.
- Financial return predictions or investment recommendations.
- Unsupported activity 宜忌, daily stars, 28 mansions, sanctions or auspicious-hour rules.
- AI-generated wording presented as if it were a historical source rule.
- Importing restricted OCR or third-party content without documented rights.
- Activating Phase 2/3 systems (I Ching, Tarot, Flying Stars, Zi Wei Dou Shu, numerology, etc.) in the current Phase 1 product flow.

## 7. Review and approval checklist

- [ ] BaZi lineage/method named and source-supported for each proposed signal.
- [ ] Primary source and edition identified.
- [ ] Rights clearance recorded.
- [ ] Exact source locator and diplomatic transcription recorded.
- [ ] Independent second-reader verification complete.
- [ ] Deterministic fixture added and passes.
- [ ] Conflict and missing-data behaviour tested.
- [ ] User-facing wording reviewed for overclaiming.
- [ ] Safety review complete where health or finance language is involved.
- [ ] Formal approval recorded before activation.

**Current implementation gate:** keep all category scores and the overall score disabled. This draft does not approve any signal or weighting.
