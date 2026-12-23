# Tong Shu Ruleset Import Contract

## Purpose

Phase 1 requires a reproducible, rights-cleared Tong Shu ruleset for daily activity 宜忌 and auspicious-hour assessments. The current repository does not contain a verified complete ruleset. This contract prepares a safe import path without inventing calendar advice or copying a commercial almanac.

The new `engine/tongshu_ruleset.py` module validates candidate source packages and exposes explicit matching only. It does not contain production rules, rank schools, resolve conflicting schools, or create favourable/neutral/unfavourable recommendations by itself.

## Required provenance

Every imported ruleset must include:

- Stable ruleset ID, name, version, publisher and exact edition.
- Source URL and licence URL, both HTTPS.
- Licence name and explicit confirmation that commercial reuse and redistribution are allowed.
- Required attribution wording.
- Calendar convention and method notes.
- Retrieval date and coverage start/end.
- IANA timezone used by the source.
- A source reference for every individual rule.

A public webpage is not, by itself, permission to copy or redistribute its contents. If the licence or permission is unclear, do not bundle the data.

## Rule structure

### Activity rules

Each activity rule must identify:
- Unique rule ID.
- Canonical activity ID.
- At least one applicable selector: Day Officer, day branch or month branch.
- Explicit polarity from -2 to +2.
- Human-readable explanation.
- Source reference within the licensed source.

### Hour rules

Each hour rule must identify:
- Unique rule ID.
- Canonical activity ID.
- Hour branch.
- Explicit polarity from -2 to +2.
- Human-readable explanation.
- Source reference within the licensed source.

## Release gates

A structurally valid, licensed package is only importable. It remains in `IMPORTABLE_PENDING_INDEPENDENT_REVIEW` until both independent review and reference fixtures are recorded as passed. Only then does the validator mark it forecast-eligible.

This is a technical gate, not an automatic endorsement of the tradition, school, or interpretation. A human methodology review and reproducible reference fixtures are still required.

## Missing data and conflicts

- No matching rule returns `None`; it is not treated as neutral.
- No activity or hour recommendation may be inferred from a zodiac clash, Day Officer alone, or branch opposition alone.
- Conflicting rules from different schools must remain separate until a documented school-selection and conflict-resolution policy is approved.
- Coverage gaps must be reported; do not extrapolate beyond the imported source's date coverage.
- The validator does not score or consolidate rules. Forecast aggregation remains disabled until the ruleset and interpretation method pass their release gates.

## Current status

**No real Tong Shu activity or auspicious-hour dataset has been imported.** The test data in `tests/test_tongshu_ruleset.py` are artificial fixtures used only to verify the schema and fail-closed behaviour. They must never be shown to users as calendar advice.

## Next dependency

Identify a source whose publisher explicitly permits redistribution and commercial reuse of the required activity and hour rules, or obtain written permission for a specified edition. Then create a source register, import the licensed content, and independently reproduce a reference sample before enabling any forecast signal.
