# Windows Phase 1 Local Data Migration Plan

Status: proposed implementation plan, not yet implemented.
Decision direction: SQLite becomes the single authoritative local store for profile and journal. WebView2 localStorage remains for non-sensitive UI preferences only. No cloud sync or remote account is introduced.

## Why

The exact source audit confirmed that the UI currently writes profile/journal to browser localStorage while the Python runtime separately creates SQLite and exposes profile/journal/backup APIs. The UI does not call those APIs, and the two backup formats differ. Keeping both as authoritative creates split-brain data and makes the backend backup tests irrelevant to actual UI records.

SQLite is already implemented locally with transactional restore, input bounds and profile/journal tests. Using it as the sole store avoids relying on the embedded browser's implicit profile location for important user data.

## Target architecture

- **Authoritative profile:** SQLite `profile` table through `GET/POST /api/profile`.
- **Authoritative journal:** SQLite `journal` table through `GET/POST/DELETE /api/journal`.
- **Backup/restore:** one versioned JSON format through `POST /api/backup` and `POST /api/restore`.
- **Data directory:** explicit per-user location under `%LOCALAPPDATA%\My Luck Forecast\Data` (or the equivalent user-local application-data directory), outside the install folder.
- **WebView2 storage:** browser storage is not the source of truth for profile/journal. Configure a deliberate WebView2 user-data directory for cache/preferences if supported by the selected pywebview version; do not assume its implicit default path.
- **Uninstall:** remove program files only; preserve user data by default. Clearly tell users where data remains and provide an in-app export/delete-all-data action.

## Legacy migration (must be loss-safe and idempotent)

The legacy UI keys are:
- `myLuckForecast.profile.v1`
- `myLuckForecast.journal.v1`

The legacy browser backup format is `{app, backupVersion: 1, profile, journal}`. The SQLite API format is currently `{format: "my-luck-forecast-backup-v1", profile, journal:[{created_at,entry_type,payload}]}`.

Implement a dedicated `POST /api/migrate-browser-data` operation rather than using ordinary restore. It must:
1. Validate the complete legacy profile and every journal entry before writing anything.
2. Run in a single SQLite transaction.
3. Record a migration marker/version in SQLite so retries cannot duplicate entries.
4. Preserve legacy journal IDs inside each entry payload as `legacy_id`; preserve created timestamps, date, category and note.
5. Avoid overwriting existing non-empty SQLite records. If both stores contain data, return a conflict state and require an explicit merge/backup path rather than silently replacing either.
6. Return a deterministic count and checksum/summary for the migrated profile/journal.
7. Leave legacy localStorage untouched until the UI reads back and verifies the SQLite records.
8. Only after successful read-back, write a localStorage migration marker. Do not immediately delete legacy data in the first migration release.

If migration fails, the UI must continue to display the legacy data in read-only recovery mode and provide a backup export; it must never show an empty profile as though migration succeeded.

## API/UI work required

- Add DELETE support for a journal entry ID; current backend supports list/add but not delete.
- Convert SQLite journal records into the UI's stable shape `{id,date,category,note,createdAt}`.
- Make profile load, save and clear asynchronous API operations.
- Make journal load, add and delete asynchronous API operations.
- Use backend backup/restore endpoints for UI export/import. Continue accepting legacy `backupVersion: 1` files through a one-time converter; all new exports use the SQLite versioned format.
- Show a clear error state if the local API is unavailable; do not silently fall back to a second writable store.
- Keep profile/journal operations local and loopback-only.

## Data validation and safety

- Enforce schema versioning and bounded payload sizes.
- Validate profile birth date/time, timeAccuracy, gender and text lengths server-side.
- Validate journal date, category, note length, timestamp and IDs.
- Reject malformed backup before opening a destructive transaction.
- Make restore atomic; preserve the existing database if any row fails.
- Do not log birth details, journal content or backup payloads.
- Use parameterised SQLite statements and WAL/busy timeout if concurrency needs it.
- Add a clear "Export my data" and "Delete all local data" user action. Deletion must require confirmation and should report exactly what was deleted.

## Required automated tests

1. New install with empty DB and no legacy localStorage.
2. One legacy profile and multiple journal entries migrate exactly once.
3. Repeated migration request is idempotent.
4. Interrupted/invalid migration writes nothing and leaves legacy data intact.
5. Existing SQLite records plus legacy browser records return a conflict; neither side is overwritten.
6. Read-after-write profile/journal roundtrip through the actual HTTP API.
7. Delete one journal entry and verify the others remain.
8. Export from the UI, restore through the API and verify exact profile/journal values.
9. Import legacy browser backup and verify conversion to the new SQLite format.
10. Restart app and verify persistence.
11. Upgrade from an older installation with legacy browser data.
12. Uninstall/reinstall preserves SQLite data by default; explicit in-app delete removes it.
13. Offline/API-unavailable state never writes to localStorage as a second store.

## Manual Windows acceptance

On a clean Windows user account, verify the data directory, WebView2 runtime profile, restart persistence, upgrade migration, backup/restore, uninstall/reinstall retention and explicit data deletion. Record the actual filesystem paths and installer SHA-256. Do not infer WebView2 data paths from assumptions.

## Implementation sequence

1. Add server-side migration, deletion and API tests.
2. Add UI API adapter and one-time migration flow with read-back verification.
3. Convert UI backup/restore to the single SQLite schema while retaining legacy import.
4. Set explicit per-user data directory and WebView2 profile handling.
5. Add migration/restart/uninstall manual acceptance.
6. Remove obsolete UI localStorage write paths only after successful migration tests.


## Backend foundation status — 2026-12-29 (PR #28, not merged)

PR #28 now contains the first implementation of the backend migration foundation, pending completion of Windows CI and merge:

- One-time SQLite migration marker and transactional migration method.
- Full-payload validation before writing, including allowed profile fields, canonical dates, unique legacy IDs, required note/timestamp fields and timezone-aware timestamps.
- Conflict refusal (HTTP 409) if SQLite already has profile or journal rows; no overwrite.
- Idempotent retry response after a successful migration.
- /api/storage/status plus DELETE /api/profile and DELETE /api/journal/{id}.
- Legacy journal IDs retained in each SQLite payload; migration insertion order is designed to preserve the browser's oldest-first stored list while SQLite returns newest-first by descending row ID.
- Latest Windows PR run #269 (run ID 52345185503, commit 5e5f5c4d10626a64042eb6c1d907730c5c99d8bf) has passed automated tests, dependency preparation and Python compilation; EXE/installer/install smoke steps are still running.

**Not yet implemented:** the UI does not call these endpoints. The app still reads/writes profile and journal through localStorage, so the two stores remain separate until the follow-up UI migration is implemented and accepted. The backend response currently provides migration status and counts; a canonical payload checksum is not yet exposed, so the UI must perform exact read-back comparison before marking migration complete.

Do not treat the backend PR as completing the storage workstream. Preserve browser data, add a clear conflict/recovery path, verify every migrated field and entry order, and only then switch UI CRUD to SQLite. Do not delete legacy localStorage in the first migration release.


## Backend milestone merged; UI migration in progress — 2026-12-29

- PR #28 was squash-merged to main as a8026817ed223540e44cf3541ee52db47ce05eb0.
- Main Windows Build #274 passed: 320 application tests/284 subtests, 25 repository tests/6 subtests, frontend regression, Python compile, frozen EXE, installer and install/launch/uninstall. Artifact #18070054186 SHA-256 6582be4703d351449389221274ca0b72c2adc7e12d0e4fe690c5ab7eb7324da5, expires 2027-01-11.
- PR #30 is the draft UI migration follow-up. It applies the SQLite UI adapter, one-time migration, exact read-back check, conflict choice, read-only recovery, SQLite profile/journal CRUD and backup/restore. It also keeps legacy browser data untouched and exports a raw recovery copy if legacy JSON cannot be validated.
- PR #30's latest frontend syntax and migration mapping tests pass after correcting the VM cross-realm assertion. Full Windows Python tests and packaging/install smoke are still in progress; do not merge until the latest PR run completes successfully.
- The UI migration does not delete legacy localStorage. If SQLite and browser data both exist, the user is asked which store to use; the other copy remains untouched and can be exported. If migration/read-back fails or the API is unavailable, editing is disabled and browser data remains read-only.

**Remaining after PR #30:** clean-install and upgrade testing on a Windows account with existing WebView2 localStorage, conflict-path validation, backup/restore testing, and verification that all profile/journal consumers now use SQLite. Only then can the storage workstream be considered complete.


## Source-level UI integration map and remaining manual checks

The current source snapshot used to target the UI migration was downloaded from GitHub Actions artifact 18066238484 (run #129), SHA-256 6d5eacd3dcf93483f687d9f5011a7773e298a207373ec9c9cc1b13b03fa01676. The snapshot confirms that the packaged desktop runtime imports ApiHandler from engine.local_api and creates LocalStore in DesktopRuntime, so the SQLite API is the same loopback service used by the Windows executable.

The UI patch replaces the legacy profile loader/status, journal reader/renderer, profile save/clear, journal add/delete, backup export/import and startup sequence. It also redirects the BaZi report and supporting-calculation profile consumers to the in-memory SQLite-backed profile. Legacy localStorage keys are read only for one-time migration/recovery; they are not removed.

Automated coverage now includes:
- mapping SQLite journal rows to the UI shape, including legacy IDs and numeric database IDs;
- newest-first ordering and exact profile/journal read-back comparison;
- successful one-time migration;
- simultaneous SQLite/browser data conflict with a read-only legacy choice;
- read-back mismatch and local API outage fallback;
- assertion that migration startup does not write to or delete localStorage.

Still required on an actual Windows user profile:
- migrate a real existing WebView2 profile and journal and verify the displayed values;
- start the app again and confirm the migration is not repeated;
- create, edit, delete and restart with profile/journal data;
- test both choices when SQLite and browser storage both contain data;
- export and restore both SQLite backups and legacy browser backups;
- verify that no profile/journal writes remain in localStorage and that no legacy data is deleted automatically.


## Superseding storage status — 30 December 2026

The historical sections above that say PR #28 is pending or PR #30 is active are superseded:

- PR #28 is merged to main as a8026817ed223540e44cf3541ee52db47ce05eb0; the SQLite backend migration API is complete.
- PR #30 is closed without merge; it was superseded because of a branch-base/add/add conflict.
- PR #31 is the only active draft UI migration PR: https://github.com/Bobbyteo/MyLuck/pull/31. Latest head 06f62494a0067ef8faa22ca6390bebe72e96b8ca has a successful full Windows CI run #52349137254.
- CI passed the migration patch, frontend checks, 320 application tests/284 subtests, 25 repository tests/6 subtests, Python compile, EXE/installer build and install/launch/uninstall smoke.

PR #31 still needs final source review and merge decision. Actual Windows WebView2 migration, idempotent relaunch, conflicting-store recovery, profile/journal CRUD persistence, backup/restore, offline behaviour, uninstall and data-retention checks remain manual acceptance gates. The storage workstream is not yet closed.


## 30 December 2026 — WebView2 private-mode persistence defect found and patched in PR #35

Review of the actual packaged desktop source found that open_embedded_window called webview.start(gui="edgechromium", debug=False) without overriding pywebview's default private_mode=True. pywebview documents that private mode deletes cookies, localStorage and other web storage when the application closes. It also documents that persistent storage requires private_mode=False and supports an explicit storage_path; the Windows default is a shared %APPDATA%\pywebview directory.

This undermines the prior promise that the original browser localStorage copy remains available as a recovery copy after app exit. It also means older embedded-window localStorage may not survive a prior session. The SQLite data itself is stored separately under the stable MLF_DATA_DIR / ~/.my-luck-forecast folder.

PR #35 now patches the embedded window to:
- call webview.start(gui="edgechromium", debug=False, private_mode=False, storage_path=str(data_dir / "webview"));
- create that app-specific profile directory before starting WebView2;
- keep SQLite in the sibling application data directory, separate from the installer folder;
- add a desktop runtime regression test asserting private_mode=False and the explicit stable path.

The patch applied successfully in Windows CI run #52780772356. The full test suite and packaging stages are still running. This fix is not yet merged.

Important migration caveat: the system-browser fallback and the embedded WebView2 use different browser profiles. A migration can only see the localStorage belonging to the renderer/profile currently opened. Test embedded and fallback modes separately; do not claim that browser-profile data automatically moves between them. After migration, SQLite is authoritative and the old browser copy is retained only as a recovery source.

Sources: pywebview architecture docs say private mode is on by default and localStorage is deleted at app close; pywebview API docs specify private_mode and storage_path. See https://github.com/r0x0r/pywebview/blob/master/docs/guide/architecture.md and https://pywebview.flowrl.com/api/.


## Superseding migration status — 30 December 2026

PR #35 has been merged to main as 1a6aa81a1ed8aff8d1530fc658a13ae45605b92a. It includes the SQLite UI migration and fixes pywebview private-mode data loss by setting private_mode=False and an app-specific persistent WebView2 storage_path at data_dir/webview. The PR's full Windows CI passed 320/284 application tests and 26/18 repository tests, plus EXE, installer and install/launch/uninstall smoke. Artifact #18253442176 SHA-256 a68273a17d14b9e1a0a1e622a1e3f835bcc413976cc394952a0da3eac51af5f0.

This closes the implementation/automated-test milestone, not the manual acceptance gate. The post-merge main Windows run #52781428002 is in progress. Existing WebView2 data migration, persistent localStorage across relaunch, system-browser fallback separation, conflict paths, backup/restore, offline behaviour, and uninstall/data retention still require real Windows user-profile acceptance.


## Post-merge main build verified — 30 December 2026

Main commit 1a6aa81a1ed8aff8d1530fc658a13ae45605b92a completed Windows Build #52781428002 successfully after PR #35 merged:
- 320 application tests / 284 subtests passed.
- 26 repository tests / 18 subtests passed.
- Frontend syntax, Python compilation, frozen EXE smoke, Inno Setup installer and install/launch/uninstall smoke all passed.
- Artifact #18254057461 (my-luck-forecast-windows-dev), SHA-256 427994f698067c6d84b77697d0e547edf4a8d43497d5bd9b02fc745ad332429f, expires 2027-01-13.
- The artifact contains MyLuckForecast.exe and MyLuckForecast-Setup-0.8.8-dev.exe. It is a development build, not release acceptance.

The persistent WebView2 profile patch is therefore verified on main by both the PR run and the post-merge main run. Actual user-profile migration/relaunch/fallback/backup/uninstall acceptance remains outstanding.
