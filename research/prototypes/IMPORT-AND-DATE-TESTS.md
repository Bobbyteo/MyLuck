# Tong Shu rule import and Zi-hour date tests

This research-only package extends the source-neutral evaluator with strict JSON
record loading and a date-key helper for the user's fixed Zi-hour convention.

## Rule import
- JSON must be an array of objects with known fields.
- Required identifiers and outcome are validated.
- Signal lists reject duplicates and non-string/blank values.
- Priority must be an integer (booleans are rejected).
- Enabled records must be independently VERIFIED and carry a source locator.
- Duplicate rule IDs are rejected.
- Loading does not establish historical correctness.

## Zi-hour convention
- Effective BaZi date rolls at 23:00.
- 23:00–23:59 and 00:00–00:59 share one effective date.
- 22:59 remains on the prior effective date.
- The caller retains civil almanac date separately.
- Tong Shu Volume 9 day-stem/day-branch selector date follows the effective BaZi date (approved Option A).

All date tests are synthetic boundary tests. No historical Volume 9 selector values are included.
