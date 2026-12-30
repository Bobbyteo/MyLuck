# MyLuck Windows Phase 1 — Manual Acceptance Test Plan

Status: prepared; execution pending on a clean Windows test machine.
Release target: installable Windows desktop application, Phase 1 BaZi + Tong Shu only.
This plan is not evidence that the tests have passed.

## Test environment record

Record before execution:
- Windows edition, version/build, architecture and patch level.
- Clean VM or physical device; whether prior MyLuck versions/data existed.
- Installer filename, version, SHA-256 and source workflow run.
- App version/build identifier shown in the UI.
- User account privilege level (standard/admin).
- Network state (offline/online).
- Date/time/timezone and test profile birth location.
- Test operator and execution date.

Do not claim OS support for a Windows version until it has actually been tested and the product's support policy names it.

## A. Installer and first launch

1. Install using the signed/unsigned release candidate as supplied, recording any Windows SmartScreen or security warnings.
2. Verify install destination, Start Menu shortcut, desktop shortcut if provided, and displayed publisher/version.
3. Launch from the shortcut and executable; confirm no console window, crash, blank screen, or unhandled error is exposed to the user.
4. Close and relaunch; verify clean startup and no duplicate local server/process.
5. Repeat install/upgrade over an earlier test build if upgrade support is claimed.
6. Verify uninstall entry, uninstaller execution, and removal of application binaries/shortcuts.
7. Verify user data handling against the explicit product disclosure: whether uninstall retains or deletes profile/history/backups. Never silently delete personal data.

## B. Profile workflow and validation

1. Create a birth profile with all required fields.
2. Edit each field and save; close/reopen the app and confirm the saved values.
3. Test missing, malformed and out-of-range date/time/location inputs.
4. Test leap-day birth date and historical timezone/location examples within the declared supported range.
5. Verify civil birth datetime, timezone and location are shown accurately and are not silently rewritten.
6. Verify the fixed Zi-hour convention is explained and cannot be changed to midnight in the UI.
7. Confirm profile data remains device-local; inspect network activity and local storage location as part of privacy review.

## C. BaZi calculation and explanation

Use only independently approved fixture cases. For every case record input, expected pillars, actual pillars, timezone, local civil datetime, effective BaZi date and source fixture.

Mandatory boundary cases:
- 22:59 on a civil date.
- 23:00 and 23:59 on the same civil date.
- 00:00 and 00:59 on the next civil date.
- 01:00 on the next civil date.
- At 23:00, the Hour Pillar stem must derive from the newly effective BaZi Day Pillar.
- 23:00–00:59 must remain one continuous Zi hour and one effective BaZi day.
- Confirm the app retains the original civil date separately from the effective BaZi date.

Also exercise approved Li Chun/Jie boundary fixtures, leap years, timezone transitions and solar-time modes only after their independent reference cases have been approved. Do not use the app's own calculation as the expected answer.

## D. Tong Shu and forecast behaviour

1. Verify the displayed Tong Shu almanac/civil date is distinct from the BaZi effective date.
2. Verify only rules and date coverage with approved source provenance can produce user-facing signals.
3. Verify unknown, missing, out-of-coverage or unreviewed selectors display a clear unavailable/unclassified state; they must not silently become neutral, auspicious or inauspicious.
4. Verify no historical hourly signal appears until its primary source, date convention, transcription, licensing and independent tests are approved.
5. Verify BaZi and Tong Shu individual results are separately labelled and explainable.
6. Verify any combined category assessment identifies the contributing rules and calculation confidence separately from favourability.
7. Verify unsupported numeric luck scores remain disabled. No percentage/probability of success may be implied.
8. Verify the five categories: career/work, wealth/financial opportunities, relationships/social interactions, health/energy (non-medical), and travel/important activities.
9. Verify disclaimers do not imply replacing medical, legal, financial or safety judgement.

## E. Local data, history and backup/restore

1. Create profile and forecast/reflection history; restart app and verify persistence.
2. Export a backup and record file size/hash.
3. Import backup into a clean test profile; verify exact profile and history restoration.
4. Import the same backup twice; verify no duplicate journal/history entries.
5. Test malformed JSON, unsupported schema version, duplicate IDs, oversized file, invalid timestamps and non-finite numeric values; verify safe rejection without partial overwrite.
6. Simulate storage-write/quota failure where feasible; verify rollback or a clear failure state.
7. Verify backup export fails clearly if local data is malformed rather than creating an unusable backup.
8. Confirm backup files are readable only as documented and that the user is told where they are stored.

Important architecture question already identified in the release plan: current UI profile/history persistence uses browser localStorage, while a separate SQLite LocalStore is also exposed through API endpoints. Confirm which store is authoritative, whether data is backed up consistently, and whether any split-brain/stale-data risk exists before release.

## F. Offline, network and local API safety

1. Launch and use supported offline features with network disconnected.
2. Verify any required bundled data is present and no hidden online dependency blocks basic startup.
3. Confirm the local API binds only to loopback; it must not listen on public network interfaces.
4. Test port conflict/reservation behaviour and verify the error is actionable and does not expose a traceback.
5. Verify browser/UI requests cannot access arbitrary local files or external network destinations.
6. Check firewall prompts, antivirus detection and Windows Defender SmartScreen behaviour.
7. Confirm no birth data or journal content is transmitted externally without explicit user action/consent.

## G. Display and usability

1. Test common display scaling settings (100%, 125%, 150%) and a small supported screen resolution.
2. Verify Chinese characters, Traditional Chinese terms, date/time formats and all five categories render correctly.
3. Check keyboard navigation, focus order, visible focus, form labels and error messages.
4. Verify long explanations and narrow windows do not hide critical warnings or controls.
5. Confirm the app clearly distinguishes calculated facts, traditional interpretation, AI-generated explanation and unverified/missing data.

## Exit criteria

A test passes only when actual results and evidence are recorded. Release acceptance requires:
- all critical installer, launch, profile, persistence, calculation-boundary, data-safety and uninstall cases pass;
- no open Severity 1 or Severity 2 defect;
- all enabled BaZi/Tong Shu outputs trace to approved source/method fixtures;
- unsupported outputs remain disabled;
- test environment, installer hash and build commit are recorded;
- user-facing data retention, privacy and limitation disclosures are reviewed.

## Defect severity

- S1 Critical: data loss/corruption, wrong core pillar at Zi boundary, unsupported recommendations presented as verified, external exposure of personal data, installer prevents launch/uninstall.
- S2 High: profile/history/backup workflow broken, wrong calculation outside an explicitly unsupported coverage range, major UI obstruction, local API exposed beyond loopback.
- S3 Medium: recoverable UI defects, unclear but non-misleading explanations, minor compatibility issues.
- S4 Low: cosmetic issues and non-blocking text/layout polish.

Each defect record must include build commit, environment, reproducible steps, expected/actual result, logs/screenshots with personal data redacted, severity and retest result.


## H. WebView2 persistent profile and renderer-specific legacy data

1. Confirm the embedded Windows window calls pywebview with private_mode=False.
2. Confirm storage_path is the stable app-specific directory MLF_DATA_DIR/webview (default under the user's home application-data folder), not the install directory and not the shared pywebview default.
3. Save a test profile/journal in the embedded window, close the app fully, relaunch, and verify the browser localStorage recovery copy remains present until SQLite migration is completed.
4. Confirm another pywebview application does not share this app-specific profile directory.
5. Test the system-browser fallback separately. Its browser profile is not the same as the embedded WebView2 profile; do not assume legacy localStorage transfers between them.
6. Complete SQLite migration, close and relaunch, then verify the original browser copy remains available for export and SQLite remains authoritative.
