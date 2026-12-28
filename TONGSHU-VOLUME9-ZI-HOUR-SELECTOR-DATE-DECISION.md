# MyLuck Volume 9 Zi-hour selector-date decision

Decision date: 28 December 2026
Status: **User-approved application convention**
Scope: Phase 1, BaZi + Tong Shu; Volume 9 hourly selectors keyed by day stem/day branch.

## Fixed convention

1. Zi is one continuous double-hour period: 23:00–01:00.
2. The BaZi effective date changes at 23:00.
3. Both 23:00–23:59 on civil date D and 00:00–00:59 on civil date D+1 belong to effective BaZi date D+1.
4. V9-T01 (`時神從日干起者`) and V9-T02 (`時神從日支起者`) use the day stem/branch of that BaZi effective date as their selector key.
5. Keep `civil_almanac_date` and `bazi_effective_date` distinct. Do not overwrite the civil date when calculating the effective BaZi date.
6. Do not split Zi into early/late subperiods or roll the BaZi date at midnight.

## Boundary test matrix

| Civil clock time | Civil date | Effective BaZi date | Selector key |
|---|---|---|---|
| 22:59 | D | D | D's day stem/branch |
| 23:00 | D | D+1 | D+1's day stem/branch |
| 23:59 | D | D+1 | D+1's day stem/branch |
| 00:00 | D+1 | D+1 | D+1's day stem/branch |
| 00:59 | D+1 | D+1 | D+1's day stem/branch |
| 01:00 | D+1 | D+1 | Next double-hour begins |

## Evidence and scope note

This is the user's explicit application decision for MyLuck. It should not be represented as proof that the 1741 《欽定協紀辨方書》 explicitly describes the same modern effective-date field semantics. Historical source transcription remains important for the selector contents and interpretation, but the selector-date choice itself is no longer unresolved.

## Production gate

This decision does not approve any selector mapping values. T01/T02 mapping cells still require diplomatic transcription from the 1741 NDL scan, independent second-reader verification, and derived test fixtures. Hourly recommendations, signals and scores remain disabled until those gates are met.
