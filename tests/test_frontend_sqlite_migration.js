const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");

const crypto = require("node:crypto");
const serviceWorker = fs.readFileSync("service-worker.js", "utf8");
const indexHtml = fs.readFileSync("index.html");
const styles = fs.readFileSync("styles.css");
const expectedCacheDigest = crypto.createHash("sha256")
  .update(Buffer.concat([fs.readFileSync("app.js"), indexHtml, styles]))
  .digest("hex").slice(0, 12);
assert.ok(serviceWorker.includes("const CACHE = 'my-luck-forecast-" + expectedCacheDigest + "';"),
  "service-worker cache key must track the current app assets");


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


async function runMigrationScenario({ legacyData, initialStatus, initialDb, confirmValue = true, corruptReadback = false, apiUnavailable = false }) {
  const calls = [];
  const notices = [];
  const localStorageWrites = [];
  const db = { profile: initialDb.profile, rows: initialDb.rows.slice() };
  const status = { ...initialStatus };
  const flowSandbox = {
    Date, JSON, Number, String, Promise, Error, Boolean,
    legacy: legacyData, calls, notices, db, status, corruptReadback, apiUnavailable,
    localStorage: {
      getItem: () => null,
      setItem: (...args) => localStorageWrites.push(["set", ...args]),
      removeItem: (...args) => localStorageWrites.push(["remove", ...args])
    },
    window: { confirm: () => confirmValue },
    readJson: () => null,
    safeJournalEntries: value => Array.isArray(value) ? value : [],
    loadProfile: () => {},
    renderProfileStatus: () => {},
    renderJournal: () => {},
    setStorageModeUI: () => {},
    showStorageNotice: (message, actions) => notices.push({ message, actions: actions || [] }),
    downloadLegacyBackup: () => {},
    downloadSqliteBackup: () => {}
  };
  const start = app.indexOf("const SQLITE_BACKUP_FORMAT");
  const end = app.indexOf("function downloadJsonFile", start);
  assert.ok(start >= 0 && end > start, "migration startup code must exist");
  const setup = app.slice(start, end) +
    "\nreadLegacyData = () => legacy;" +
    "\nlocalApi = async (path, options = {}) => {" +
    "\n  calls.push({ path, method: options.method || 'GET' });" +
    "\n  if (apiUnavailable) throw new Error('simulated local API outage');" +
    "\n  if (path === '/api/storage/status') return status;" +
    "\n  if (path === '/api/profile') return { profile: db.profile };" +
    "\n  if (path === '/api/journal') return { entries: db.rows };" +
    "\n  if (path === '/api/migrate-browser-data') {" +
    "\n    const body = options.body;" +
    "\n    db.profile = body.profile;" +
    "\n    db.rows = body.journal.map((x, i) => ({ id:i+1, created_at:x.createdAt, entry_type:'reflection'," +
    "\n      payload:{ legacy_id:x.id, date:x.date, category:x.category || 'General', note:corruptReadback && i===0 ? 'corrupted' : x.note }" +
    "\n    })).reverse();" +
    "\n    status.legacy_browser_migration_complete = true;" +
    "\n    status.profile_present = !!db.profile;" +
    "\n    status.journal_count = db.rows.length;" +
    "\n    return { status:'migrated' };" +
    "\n  }" +
    "\n  throw new Error('unexpected API path ' + path);" +
    "\n};" +
    "\nshowStorageNotice = (message, actions) => notices.push({ message, actions: actions || [] });" +
    "\nsetStorageModeUI = () => {};" +
    "\nthis.initializeLocalData = initializeLocalData;" +
    "\nthis.readState = () => ({ storageMode, activeProfile, activeJournal });";
  vm.runInNewContext(setup, flowSandbox);
  await flowSandbox.initializeLocalData();
  return { state: flowSandbox.readState(), calls, notices, localStorageWrites };
}

(async () => {
  const legacyData = {
    profile: { displayName: "Test", birthDate: "1990-01-01", birthTime: "12:30", timeAccuracy: "exact", gender: "unspecified" },
    journal: [
      { id: "older", date: "2026-12-20", category: "Career", note: "Older entry", createdAt: "2026-12-20T10:00:00+08:00" },
      { id: "newer", date: "2026-12-21", category: "Wealth", note: "Newer entry", createdAt: "2026-12-21T10:00:00+08:00" }
    ]
  };
  const emptyStatus = { legacy_browser_migration_complete: false, profile_present: false, journal_count: 0 };
  const emptyDb = { profile: null, rows: [] };

  const migrated = await runMigrationScenario({ legacyData, initialStatus: emptyStatus, initialDb: emptyDb });
  assert.equal(migrated.state.storageMode, "sqlite");
  assert.equal(migrated.state.activeProfile.displayName, "Test");
  assert.deepEqual(Array.from(migrated.state.activeJournal, x => x.id), ["newer", "older"]);
  assert.ok(migrated.calls.some(x => x.path === "/api/migrate-browser-data" && x.method === "POST"));
  assert.equal(migrated.localStorageWrites.length, 0, "migration must not delete or rewrite browser data");
  assert.match(migrated.notices.at(-1).message, /copied to SQLite and verified/);

  const conflict = await runMigrationScenario({
    legacyData,
    initialStatus: { legacy_browser_migration_complete: false, profile_present: true, journal_count: 1 },
    initialDb: { profile: { displayName: "Existing SQLite" }, rows: [{ id:4, created_at:"2026-12-22T10:00:00+08:00", entry_type:"reflection", payload:{ date:"2026-12-22", category:"Existing", note:"SQLite copy" } }] },
    confirmValue: false
  });
  assert.equal(conflict.state.storageMode, "legacy-readonly");
  assert.equal(conflict.state.activeProfile.displayName, "Test");
  assert.equal(conflict.calls.some(x => x.path === "/api/migrate-browser-data"), false);
  assert.equal(conflict.localStorageWrites.length, 0);

  const mismatch = await runMigrationScenario({ legacyData, initialStatus: emptyStatus, initialDb: emptyDb, corruptReadback: true });
  assert.equal(mismatch.state.storageMode, "legacy-readonly");
  assert.equal(mismatch.state.activeProfile.displayName, "Test");
  assert.equal(mismatch.localStorageWrites.length, 0);
  assert.match(mismatch.notices.at(-1).message, /could not be verified/);

  const outage = await runMigrationScenario({ legacyData, initialStatus: emptyStatus, initialDb: emptyDb, apiUnavailable: true });
  assert.equal(outage.state.storageMode, "legacy-readonly");
  assert.equal(outage.state.activeProfile.displayName, "Test");
  assert.equal(outage.localStorageWrites.length, 0);
  const completedRows = [
    { id: 2, created_at: legacyData.journal[1].createdAt, entry_type: "reflection", payload: { legacy_id: "newer", date: "2026-12-21", category: "Wealth", note: "Newer entry" } },
    { id: 1, created_at: legacyData.journal[0].createdAt, entry_type: "reflection", payload: { legacy_id: "older", date: "2026-12-20", category: "Career", note: "Older entry" } }
  ];
  const completedVerified = await runMigrationScenario({
    legacyData,
    initialStatus: { legacy_browser_migration_complete: true, profile_present: true, journal_count: 2 },
    initialDb: { profile: legacyData.profile, rows: completedRows }
  });
  assert.equal(completedVerified.state.storageMode, "sqlite");
  assert.equal(completedVerified.calls.some(x => x.path === "/api/migrate-browser-data"), false);

  const completedMismatch = await runMigrationScenario({
    legacyData,
    initialStatus: { legacy_browser_migration_complete: true, profile_present: true, journal_count: 2 },
    initialDb: { profile: legacyData.profile, rows: completedRows.map((x, i) => i === 0 ? { ...x, payload: { ...x.payload, note: "different data" } } : x) },
    confirmValue: false
  });
  assert.equal(completedMismatch.state.storageMode, "legacy-readonly");
  assert.equal(completedMismatch.state.activeProfile.displayName, "Test");
  assert.equal(completedMismatch.calls.some(x => x.path === "/api/migrate-browser-data"), false);
  assert.equal(completedMismatch.localStorageWrites.length, 0);
  console.log("SQLite migration startup, conflict and recovery flow tests passed.");
})().catch(error => { console.error(error); process.exitCode = 1; });
