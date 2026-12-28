# Windows Local Data Consolidation and Migration Plan

**Status:** Engineering plan derived from the verified source audit. Not yet implemented.  
**Scope:** Windows Phase 1 only. Data remains on the user's device; no cloud sync.

## 1. Current verified state

- The UI stores profile and journal data in browser Web Storage under `myLuckForecast.profile.v1` and `myLuckForecast.journal.v1`.
- The Python desktop runtime separately creates `my-luck-forecast.sqlite3` under the current per-user data directory and exposes `/api/profile`, `/api/journal`, `/api/backup` and `/api/restore`.
- The inspected UI does not call those persistence endpoints.
- Browser backup version 1 (`app`, `backupVersion`, `profile`, `journal`) differs from the SQLite backup format (`format: my-luck-forecast-backup-v1`).
- The desktop shell does not explicitly configure a dedicated WebView2 user-data folder.
- Consequently, SQLite backup/restore tests do not prove that the profile and journal a user enters in the UI are protected.

## 2. Target architecture

**SQLite is the single authoritative store** for profile and journal records.

- Choose one deliberate per-user Windows data directory (for example, a documented folder under `%LOCALAPPDATA%\MyLuckForecast\Data`, subject to product decision and path tests).
- Configure WebView2 storage under a separate explicit per-user folder so Web Storage is not an accidental second database.
- UI CRUD, history listing, backup and restore must all call the loopback API.
- Browser localStorage is retained only as a one-time migration source, not as a live writable store.
- Do not add cloud services, telemetry or external data transmission as part of this work.

## 3. API contract needed by the UI

The existing local API already has profile/journal/backup routes. Before connecting the UI, define stable response shapes and complete the missing operations:

| Operation | API | Expected behaviour |
|---|---|---|
| Read profile | GET `/api/profile` | Return the one saved profile or null |
| Save profile | POST `/api/profile` | Validate and replace the profile atomically |
| List journal | GET `/api/journal` | Return all UI entries or explicit pagination metadata; do not silently truncate |
| Add journal | POST `/api/journal` | Preserve UI entry ID, date, category, note and created timestamp |
| Delete journal | DELETE `/api/journal/{id}` | Delete exactly one entry; return not-found if absent |
| Export backup | GET `/api/backup` | Return the one documented, versioned format |
| Restore backup | POST `/api/restore` | Validate all fields before a single transaction; replacement semantics and rollback on failure |
| One-time migration | POST `/api/migrate-browser-data` | Import only if database is empty; idempotent; never overwrite existing SQLite records |

The browser API must remain loopback-only, validate the expected UI origin and keep response bodies bounded. Add CSRF/DNS-rebinding tests for every new mutation route.

## 4. Browser-to-SQLite migration

1. On first desktop launch after this feature, query SQLite profile and journal state.
2. If SQLite contains data, treat it as authoritative and do not import browser storage.
3. If SQLite is empty, read both legacy localStorage keys and validate them using the existing strict browser backup validator.
4. Convert the legacy profile and journal entries to the new SQLite schema without changing IDs, dates, categories, notes or timestamps.
5. Send the complete migration payload to the one-time API route. The API rechecks that the database is empty and imports everything in one transaction.
6. Read the profile and full journal back from SQLite and compare counts plus stable IDs/content hashes with the validated source payload.
7. Only after a successful round-trip verification, write a migration marker and make SQLite the only active store.
8. Preserve the original browser keys as a temporary rollback copy for the first release cycle. Never silently delete them during migration. Provide a user-visible status and export path.
9. If validation, migration or verification fails, do not partially migrate or discard browser data. Continue to show a clear recovery message and allow a fresh backup export.

Migration must be idempotent. Re-launching the app or retrying after an interrupted migration must not duplicate journal entries or overwrite a non-empty database.

## 5. Backup format

Choose one documented versioned backup schema for both UI and API. It should preserve:

- product and format version;
- export timestamp;
- nullable profile with all currently supported fields;
- complete journal with stable string IDs, civil dates, category, note and original timestamp;
- schema validation and maximum-size/entry limits.

Restore should be replacement, not merge, unless a later explicit product decision says otherwise. Validate the complete file before opening the database transaction. Restore profile and journal together atomically. Test repeated import, malformed input, duplicate IDs, oversized content, rollback and preservation of timestamps.

Existing browser backup version 1 and SQLite backup `my-luck-forecast-backup-v1` require explicit import compatibility. Do not silently reinterpret or drop either format. A migration adapter should identify each supported version and convert it to the canonical internal model.

## 6. Windows data location and uninstall behaviour

- Install binaries under the per-user application install directory; keep user data outside the install directory.
- Configure SQLite path and WebView2 profile path explicitly and document both.
- Upgrades must retain user data and run schema migrations transactionally.
- Uninstall should retain user data by default and clearly say so before completion; offer a separate documented manual deletion/export process.
- A future "delete all local data" feature must delete SQLite, WebView2 profile and any legacy migration copies only after user confirmation.
- Do not claim data is deleted merely because the installer is uninstalled.

## 7. Required automated tests

- UI create/edit/clear profile persists after application restart.
- UI add/delete journal entries persist after restart and preserve IDs/timestamps.
- Empty database + valid browser data migrates once and verifies exactly.
- Existing non-empty database is never overwritten by legacy localStorage.
- Interrupted/failed migration is retry-safe and preserves both source and destination.
- Browser backup version 1 imports; SQLite backup version imports; canonical export round-trips.
- Malformed backup, duplicate IDs, unknown fields, invalid dates, invalid timestamps and oversized files fail closed.
- Restore is atomic and idempotent; a failure leaves prior data intact.
- Journal listing covers more than the first 100 records or explicitly paginates.
- API rejects non-loopback Host and unapproved Origin for every write route.
- App runs offline; no unexpected network calls occur.
- WebView2 profile directory and SQLite path are exactly the documented per-user paths.
- Upgrade retains data; uninstall retains data by default and communicates retention.

## 8. Release gate

Do not close issue #9 or claim persistence acceptance until:
- one authoritative store is used by the visible UI;
- migration and backup/restore are end-to-end tested on Windows;
- storage paths and uninstall retention are documented;
- there are no known split-brain writes;
- manual acceptance is completed on a clean Windows user profile.
