const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");

const app = fs.readFileSync("app.js", "utf8");
const start = app.indexOf("function sortJournalEntries");
const end = app.indexOf("function readLegacyJson", start);
assert.ok(start >= 0 && end > start, "SQLite migration mapping helpers must exist");

const sandbox = { Date, JSON, Number, String, SQLITE_BACKUP_FORMAT: 'my-luck-forecast-backup-v1' };
vm.runInNewContext(
  app.slice(start, end) +
  "\nthis.mapSqliteJournal=mapSqliteJournal;this.verifyMigrationReadback=verifyMigrationReadback;this.legacyToSqliteBackup=legacyToSqliteBackup;",
  sandbox
);

const legacy = {
  profile: { displayName: "Test", birthDate: "1990-01-01", birthTime: "12:30", timeAccuracy: "exact", gender: "unspecified" },
  journal: [
    { id: "older", date: "2026-12-20", category: "Career", note: "Older entry", createdAt: "2026-12-20T10:00:00+08:00" },
    { id: "newer", date: "2026-12-21", category: "Wealth", note: "Newer entry", createdAt: "2026-12-21T10:00:00+08:00" }
  ]
};

const sqliteRowsNewestFirst = [
  { id: 2, created_at: "2026-12-21T10:00:00+08:00", entry_type: "reflection",
    payload: { legacy_id: "newer", date: "2026-12-21", category: "Wealth", note: "Newer entry" } },
  { id: 1, created_at: "2026-12-20T10:00:00+08:00", entry_type: "reflection",
    payload: { legacy_id: "older", date: "2026-12-20", category: "Career", note: "Older entry" } }
];

const mapped = sandbox.mapSqliteJournal(sqliteRowsNewestFirst);
assert.equal(mapped[0].id, "newer");
assert.equal(mapped[0].dbId, 2);
assert.equal(mapped[1].id, "older");
assert.equal(sandbox.verifyMigrationReadback(legacy, { profile: legacy.profile, journal: mapped }), true);

const backup = sandbox.legacyToSqliteBackup(legacy);
assert.equal(backup.format, "my-luck-forecast-backup-v1");
assert.equal(JSON.stringify(backup.journal.map(x => x.payload.legacy_id)), JSON.stringify(["newer", "older"]));
assert.equal(backup.journal[0].created_at, "2026-12-21T10:00:00+08:00");

const mismatch = mapped.map(x => ({ ...x }));
mismatch[0].note = "Altered note";
assert.equal(sandbox.verifyMigrationReadback(legacy, { profile: legacy.profile, journal: mismatch }), false);
assert.equal(sandbox.verifyMigrationReadback(legacy, { profile: legacy.profile, journal: mapped.slice(0, 1) }), false);

const nonLegacy = sandbox.mapSqliteJournal([
  { id: 17, created_at: "2026-12-22T10:00:00+08:00", entry_type: "note", payload: { text: "new record" } }
]);
assert.equal(nonLegacy[0].id, "17");
assert.equal(nonLegacy[0].dbId, 17);
assert.equal(nonLegacy[0].note, "new record");

console.log("SQLite UI migration mapping and exact read-back tests passed.");
