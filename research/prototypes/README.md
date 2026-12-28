# Tong Shu rule-engine prototype — research only

## Purpose
This module is a source-neutral execution skeleton for later Volume 10/11 rules. It deliberately contains **no historical selector values or activity mappings**. Its test records are synthetic software fixtures, not claims about the 1741 text.

## Execution contract
- A rule must be both `VERIFIED` and explicitly `enabled` before it can affect an evaluation.
- A matching rule requires all `required_signals` and none of `forbidden_signals`.
- Higher explicit priority takes precedence; equal-priority disagreement produces `CONFLICT_REVIEW`.
- `NEITHER` is a first-class outcome, distinct from missing evidence.
- No admissible matching rule produces `UNCLASSIFIED`.
- Enabled rules require a source locator; enabling an unverified rule is a validation error.

## Deliberate limitations
- Priority values are not assigned to historical rules.
- No source rule, spirit value, activity term, date selector, solar-term calculation or forecast score is included.
- The prototype does not infer precedence from a numeric score.
- It is not wired into the app or production forecast path.
- The synthetic tests verify software behaviour only, not historical correctness.

## Next integration gates
1. Confirm the exact 1741 Volume 10/11 pages and printed folios.
2. Transcribe exact clauses, conditions and exceptions.
3. Obtain independent second-reader verification.
4. Map exact source activity terms to separately reviewed app activity IDs.
5. Create source-backed fixtures and compare against independent manual cases.
6. Only then review whether any rule can be enabled for production.


CI note: the research base branch now runs this directory's prototype tests on pull requests, separately from the main application test suite. These tests validate prototype behaviour only and do not approve any historical almanac values or production integration.


Mainline placement note: the rule engine/importer/date helper remain research-only and are not wired into the production daily report. Their test modules are executed by the repository-level Windows CI test command. No historical selector values are included.
