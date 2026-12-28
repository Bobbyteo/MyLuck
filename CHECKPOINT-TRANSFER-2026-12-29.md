# MyLuck — Continuation Checkpoint

Checkpoint date: 2026-12-29
Repository: https://github.com/Bobbyteo/MyLuck
Checkpoint branch: `checkpoint/handoff-2026-12-29`
Purpose: resume development in another ChatGPT chat without relying on conversation history.

## Start here
1. Read `MANIFEST.md`.
2. Read `PROJECT-STATUS.md`.
3. Read this checkpoint.
4. Review historical detail in `CHECKPOINT-TRANSFER-2026-12-24.md` and the Volume 9 transcription worksheet/audit files.
5. Recheck live GitHub branch heads, PRs and Actions before changing code.

## Latest activity in the continuation chat
- Recovered project context from the prior “Continue IOS app work” conversation.
- Rechecked GitHub PR status and commit history.
- Confirmed PR #5 remains open and its test file has not been executed according to the PR description.
- Retrieved and inspected the actual research helper source files:
  - `research/prototypes/tongshu_rule_import.py`
  - `research/prototypes/tongshu_date_convention.py`
  - `research/prototypes/test_tongshu_import_and_date.py`
  - `research/prototypes/tongshu_rule_engine_prototype.py`
  - `research/prototypes/test_tongshu_rule_engine_prototype.py`
- Confirmed PR #4's eight synthetic tests were reported passing in its PR description.
- Checked for a workflow run on PR #5 head `a985f9040f0f8f435835fd116dff86da3b9196aa`; no associated pull_request workflow run was returned.
- No application code was changed in this continuation. No PR was merged.

## Current PR state
- PR #5: OPEN, mergeable flag true in latest returned GitHub issue snapshot.
- Title: Add strict Tong Shu rule import and Zi-hour date tests.
- Base: `research/zi-hour-selector-date-convention`.
- Head: `feature/tongshu-rule-import-and-zi-tests`.
- Head SHA: `a985f9040f0f8f435835fd116dff86da3b9196aa`.
- Do not merge PR #5 without review and explicit user approval.

## Code review observations
- Importer rejects unknown/missing fields, invalid types, duplicate signal entries and duplicate rule IDs.
- Rules default to disabled and PROVISIONAL.
- Enabling a rule requires VERIFIED status and a non-empty source locator through rule-set validation.
- Date helper returns the next civil date for local times >=23:00 and current date before 23:00.
- Tests cover 22:59, 23:00, 23:59, 00:00, 00:59, 01:00; Zi halves sharing selector date; civil/effective date separation; and importer validation cases.
- These are software-mechanics tests only, not historical validation of Volume 9 selector conventions.
- Run tests in the repository environment before reporting them as passing.

## Immediate next actions
1. Check out PR #5 head in a clean working tree or use an appropriate CI workflow.
2. Run the research prototype test suite, including both:
   - `python -m unittest -v test_tongshu_rule_engine_prototype.py`
   - `python -m unittest -v test_tongshu_import_and_date.py`
   Ensure import paths/workdir match the repository layout.
3. Record exact command, environment, result and any failures. Do not claim tests passed until executed.
4. Review edge cases and validation gaps, including date/timezone assumptions and rule import schema.
5. Inspect production source tree and `PHASE1-WINDOWS-RELEASE-PLAN.md` to establish current Phase 1 integration work.
6. Continue primary-source Volume 9 transcription and independent review without activating hourly production rules.
7. Update manifest/status/checkpoint after meaningful work.

## Fixed decisions — do not change
- Phase 1 = BaZi + Tong Shu only.
- Windows installer first; iOS follows after Windows Phase 1 is usable.
- Zi Wei Dou Shu remains Phase 3.
- BaZi Zi hour remains continuous 23:00–01:00; effective BaZi date rolls at 23:00.
- Both halves of Zi hour use the same effective BaZi date in the approved application convention.
- Civil Tong Shu almanac date remains separate from BaZi effective date.
- Historical Volume 9 selector-date basis is not established by the application convention; retain unresolved status until primary evidence and independent verification.
- Do not import incompatible calendars/data or secondary OCR values as production truth.
- No unverified hourly rules, auspicious-hour labels, recommendations or forecast signals in production.
- Preserve original Checkpoint 42 ZIP unchanged.

## Windows validation evidence
Build #98 remains the latest successful development build explicitly recorded in the historical manifest:
https://github.com/Bobbyteo/MyLuck/actions/runs/51594034583
It passed 304 application tests, 260 additional subtests, 5 research-helper tests, executable build/self-test and installer build/install/launch/uninstall. It is not final release acceptance. Recheck Actions for newer runs before relying on this as current.

## Source and research follow-up
The historical manifest and worksheet contain detailed NDL scan retrieval and crop review notes. Latest recorded primary scan is NDL PID 2574123, frames 35–39, 3000 × 2813 px. Preliminary headings/layout only; no mapping cells approved. T02 frame-37 gutter linkage remains provisional. Independent second reader and Siku witness collation pending. The 286-card linked evidence package is not committed and is only a research aid.

## Chat-to-chat operating rule
At every meaningful milestone, save code and documentation to GitHub, update `MANIFEST.md` and `PROJECT-STATUS.md`, and add a dated checkpoint update. Before a chat ends or nears its limit, commit the latest code and all handoff context, then verify the exact branch and commit SHA. Never imply background work continues between sessions.
