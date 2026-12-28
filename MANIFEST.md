# MyLuck — Master Project Manifest

Last checkpoint: 2026-12-29
Repository: https://github.com/Bobbyteo/MyLuck
Checkpoint branch: `checkpoint/handoff-2026-12-29`
Checkpoint purpose: portable continuation across ChatGPT conversations.

## Source-of-truth rules
- GitHub is the durable source of truth for code, project decisions, tests, data, status and handoff notes.
- Do not claim a change is saved until GitHub confirms the commit.
- Preserve production/research branch separation. Do not merge research work into `main` without the user's explicit approval.
- Update this manifest, `PROJECT-STATUS.md` and a dated checkpoint file at meaningful milestones and before a chat handoff.
- Keep the original Checkpoint 42 archive unchanged.

## Current navigation
- [Project status](PROJECT-STATUS.md)
- [Latest Windows-first handoff checkpoint](CHECKPOINT-TRANSFER-2026-12-29-WINDOWS-FOCUS.md)
- [Earlier handoff checkpoint](CHECKPOINT-TRANSFER-2026-12-29.md)
- [Historical checkpoint / detailed research log](CHECKPOINT-TRANSFER-2026-12-24.md)
- [Open PR #5](https://github.com/Bobbyteo/MyLuck/pull/5)
- [Repository Actions](https://github.com/Bobbyteo/MyLuck/actions)

## Current release scope
- Phase 1: BaZi + Tong Shu only.
- Windows standalone application/installer first; iOS Phase 1 follows when Windows is usable.
- Phase 2 and Phase 3 are later releases. Zi Wei Dou Shu remains Phase 3.
- Fixed BaZi Zi hour: continuous 23:00–01:00; effective BaZi date rolls at 23:00.
- Keep Tong Shu civil almanac date distinct from BaZi effective date.
- Approved Option A for Volume 9 selector date is an application convention in the research helper; it is not proof of historical source practice. Keep historical basis unresolved until primary-source evidence and independent verification are complete.

## Branch and PR policy
- `main` is the production/release baseline.
- Research branches and PRs remain isolated unless explicitly approved for merge.
- PR #5 is open against `research/zi-hour-selector-date-convention`, from `feature/tongshu-rule-import-and-zi-tests`; its added tests have not yet been executed.
- PR #4 was merged into the research branch, not the production `main` branch.
- Check live GitHub state before relying on any branch head or PR status.

## Checkpoint maintenance
At every meaningful milestone, record:
1. branch and exact commit SHA;
2. files changed and purpose;
3. tests/CI run IDs and exact outcomes;
4. known failures, blockers and unverified assumptions;
5. current task and next task;
6. updated progress estimate, clearly labelled as estimate where not measured.

Never overwrite historical checkpoint notes; append dated updates or create a new dated checkpoint.

- [Windows Phase 1 manual acceptance test plan](WINDOWS-MANUAL-ACCEPTANCE.md)

- [Windows Phase 1 dependency-ordered release backlog](WINDOWS-PHASE1-RELEASE-BACKLOG.md)

- [Verified Windows source-level audit](WINDOWS-SOURCE-AUDIT-2026-12-29.md)

- [Windows local data migration plan](WINDOWS-DATA-MIGRATION-PLAN.md)

- [Phase 1 forecast signal and aggregation policy (draft)](PHASE1-FORECAST-SIGNAL-POLICY-DRAFT.md)
- [Tong Shu primary-source transcription ledger](TONGSHU-TRANSCRIPTION-LEDGER.md)

- [Windows local data consolidation and migration plan](WINDOWS-LOCAL-DATA-MIGRATION-PLAN.md)

- [BaZi validation coverage matrix](BAZI-VALIDATION-COVERAGE-MATRIX.md)
