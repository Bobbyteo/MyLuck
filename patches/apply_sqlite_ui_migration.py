from pathlib import Path
import re
import hashlib

root = Path("my-luck-forecast-v0.8.2")
app_path = root / "app.js"
app = app_path.read_text(encoding="utf-8")

def replace_once(source, old, new, label):
    if new in source:
        return source
    if old not in source:
        raise SystemExit("Could not safely apply SQLite UI migration: " + label)
    return source.replace(old, new, 1)

def replace_regex(source, pattern, replacement, label):
    updated, count = re.subn(pattern, lambda _: replacement, source, count=1, flags=re.DOTALL)
    if count != 1:
        raise SystemExit("Could not safely apply SQLite UI migration: " + label)
    return updated

helpers = r"""const SQLITE_BACKUP_FORMAT = 'my-luck-forecast-backup-v1';
let activeProfile = null;
let activeJournal = [];
let storageMode = 'initializing';

async function localApi(path, options = {}) {
  const init = { method: options.method || 'GET', headers: { 'Content-Type': 'application/json' } };
  if (options.body !== undefined) init.body = JSON.stringify(options.body);
  const response = await fetch('http://127.0.0.1:8765' + path, init);
  let data = {};
  try { data = await response.json(); } catch {}
  if (!response.ok) { const error = new Error(data.error || 'Local data service returned ' + response.status); error.status = response.status; throw error; }
  return data;
}
function sortJournalEntries(entries) {
  return [...entries].sort((a,b) => {
    const ta = Date.parse(a?.createdAt ?? ''), tb = Date.parse(b?.createdAt ?? '');
    return (Number.isFinite(tb) ? tb : 0) - (Number.isFinite(ta) ? ta : 0);
  });
}
function mapSqliteJournal(entries) {
  return (Array.isArray(entries) ? entries : []).map(entry => {
    const p = entry && entry.payload && typeof entry.payload === 'object' && !Array.isArray(entry.payload) ? entry.payload : {};
    return { id:String(p.legacy_id ?? entry.id), dbId:Number(entry.id), date:p.date || String(entry.created_at || '').slice(0,10),
      category:p.category || entry.entry_type || 'General', note:p.note || p.text || '', createdAt:entry.created_at || '' };
  });
}
function verifyMigrationReadback(legacy, readback) {
  if (JSON.stringify(legacy.profile ?? null) !== JSON.stringify(readback.profile ?? null)) return false;
  const expected=sortJournalEntries(legacy.journal || []), actual=sortJournalEntries(readback.journal || []);
  if(expected.length!==actual.length)return false;
  return expected.every((x,i)=>{const y=actual[i];return String(x.id)===String(y.id)&&x.date===y.date&&(x.category||'General')===y.category&&x.note===y.note&&x.createdAt===y.createdAt;});
}
function legacyToSqliteBackup(v) {
  return { format:SQLITE_BACKUP_FORMAT, profile:v.profile, journal:sortJournalEntries(v.journal).map(x=>({
    created_at:x.createdAt, entry_type:'reflection', payload:{legacy_id:x.id,date:x.date,category:x.category||'General',note:x.note}
  })) };
}
function readLegacyJson(key,fallback) {
  const raw=localStorage.getItem(key); if(raw===null)return fallback;
  try{return JSON.parse(raw);}catch{throw new Error('Legacy browser data could not be parsed and has been left untouched.');}
}
function readLegacyData() {
  return validateLocalBackup({app:'My Luck Forecast',backupVersion:BACKUP_VERSION,
    profile:readLegacyJson(PROFILE_KEY,null),journal:readLegacyJson(JOURNAL_KEY,[])});
}
async function readSqliteStore() {
  const [p,j]=await Promise.all([localApi('/api/profile'),localApi('/api/journal')]);
  return {profile:p.profile??null,journal:mapSqliteJournal(j.entries||[])};
}
function showStorageNotice(message,actions=[]) {
  const node=$('storageMigrationNotice'); if(!node)return;
  node.hidden=!message; node.replaceChildren();
  if(message)node.appendChild(document.createTextNode(message));
  for(const a of actions){const b=document.createElement('button');b.type='button';b.className='text-btn';b.textContent=a.label;b.addEventListener('click',a.run);node.appendChild(b);}
}
function setStorageModeUI() {
  const readOnly=storageMode!=='sqlite';
  for(const id of ['profileForm','journalForm']){const f=$(id);if(f)f.querySelectorAll('input,select,textarea,button').forEach(x=>x.disabled=readOnly);}
  if($('clearProfile'))$('clearProfile').disabled=readOnly;
  document.querySelectorAll('.delete-entry').forEach(x=>x.disabled=readOnly);
  if($('exportBackup'))$('exportBackup').disabled=storageMode==='initializing';
  if($('importBackup'))$('importBackup').disabled=storageMode==='initializing';
}
async function readSqliteAndRender() {
  const d=await readSqliteStore();activeProfile=d.profile;activeJournal=d.journal;
  loadProfile();renderProfileStatus();renderJournal();
}
async function initializeLocalData() {
  let legacy=null,legacyError=null;
  try{legacy=readLegacyData();}catch(e){legacyError=e;}
  try{
    const status=await localApi('/api/storage/status'),db=await readSqliteStore();
    const hasDb=Boolean(status.profile_present||status.journal_count>0);
    const hasLegacy=Boolean(legacy&&(legacy.profile!==null||legacy.journal.length>0));
    if(status.legacy_browser_migration_complete){
      const verified=!legacyError&&(!hasLegacy||verifyMigrationReadback(legacy,db));
      if(!verified&&(hasLegacy||legacyError)){
        const useSqlite=window.confirm('The migration marker exists, but the browser copy could not be verified against SQLite. Nothing will be overwritten. Select OK to use SQLite and preserve the browser copy; select Cancel to keep browser data read-only.');
        if(useSqlite){
          storageMode='sqlite';activeProfile=db.profile;activeJournal=db.journal;
          showStorageNotice('SQLite selected after a migration verification mismatch. The original browser copy remains untouched.',
            [{label:'Export original browser/recovery copy',run:downloadLegacyBackup}]);
        }else{
          storageMode='legacy-readonly';
          const fallback=legacy||{profile:readJson(PROFILE_KEY,null),journal:safeJournalEntries(readJson(JOURNAL_KEY,[]))};
          activeProfile=fallback.profile;activeJournal=fallback.journal.map(x=>({...x,dbId:null}));
          showStorageNotice('Browser data is read-only recovery data because it does not match the completed SQLite migration. Neither copy was changed.',
            [{label:'Export browser/recovery copy',run:downloadLegacyBackup},{label:'Export SQLite copy',run:downloadSqliteBackup}]);
        }
      }else{
        storageMode='sqlite';activeProfile=db.profile;activeJournal=db.journal;
        showStorageNotice('Profile and journal now use local SQLite. The original browser copy has been left untouched as a recovery copy.',
          [{label:'Export original browser copy',run:downloadLegacyBackup}]);
      }
    }else if(legacyError){throw legacyError;}
    else if(!hasLegacy){
      if(!hasDb)await localApi('/api/migrate-browser-data',{method:'POST',body:{profile:null,journal:[]}});
      storageMode='sqlite';activeProfile=db.profile;activeJournal=db.journal;showStorageNotice('');
    }else if(!hasDb){
      await localApi('/api/migrate-browser-data',{method:'POST',body:legacy});
      const check=await readSqliteStore();
      if(!verifyMigrationReadback(legacy,check))throw new Error('SQLite read-back did not exactly match the browser data. The browser copy has been preserved.');
      storageMode='sqlite';activeProfile=check.profile;activeJournal=check.journal;
      showStorageNotice('Profile and journal were copied to SQLite and verified. The original browser data remains untouched.',
        [{label:'Export original browser copy',run:downloadLegacyBackup}]);
    }else{
      const useSqlite=window.confirm('Two local data sets were found. SQLite already contains records and browser storage also contains profile/journal data. Nothing will be overwritten. Select OK to use existing SQLite data and keep the browser copy untouched. Select Cancel to keep browser data read-only until you resolve the conflict.');
      if(useSqlite){
        storageMode='sqlite';activeProfile=db.profile;activeJournal=db.journal;
        showStorageNotice('Existing SQLite data selected. The older browser copy has not been changed.',
          [{label:'Export original browser copy',run:downloadLegacyBackup}]);
      }else{
        storageMode='legacy-readonly';activeProfile=legacy.profile;activeJournal=legacy.journal.map(x=>({...x,dbId:null}));
        showStorageNotice('Browser data is read-only recovery data. SQLite has not been changed. Export both copies before choosing which one to restore.',
          [{label:'Export browser copy',run:downloadLegacyBackup},{label:'Export SQLite copy',run:downloadSqliteBackup}]);
      }
    }
  }catch(error){
    storageMode='legacy-readonly';
    const fallback=legacy||{profile:readJson(PROFILE_KEY,null),journal:safeJournalEntries(readJson(JOURNAL_KEY,[]))};
    activeProfile=fallback.profile;activeJournal=fallback.journal.map(x=>({...x,dbId:null}));
    showStorageNotice('Local SQLite service is unavailable or migration could not be verified. Browser data was not changed and is read-only. '+error.message,
      [{label:'Export browser copy',run:downloadLegacyBackup}]);
  }
  setStorageModeUI();loadProfile();renderProfileStatus();renderJournal();
}
function downloadJsonFile(payload,name) {
  const blob=new Blob([JSON.stringify(payload,null,2)],{type:'application/json'}),url=URL.createObjectURL(blob),a=document.createElement('a');
  a.href=url;a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);
}
async function downloadLegacyBackup() {
  let payload, name='my-luck-forecast-browser-backup-'+localDate+'.json';
  try {
    const v=readLegacyData();
    payload={app:'My Luck Forecast',backupVersion:BACKUP_VERSION,createdAt:new Date().toISOString(),profile:v.profile,journal:v.journal};
  } catch(error) {
    payload={app:'My Luck Forecast',backupVersion:BACKUP_VERSION,createdAt:new Date().toISOString(),
      recoveryOnly:true,warning:error.message,legacyRaw:{profile:localStorage.getItem(PROFILE_KEY),journal:localStorage.getItem(JOURNAL_KEY)}};
    name='my-luck-forecast-browser-recovery-'+localDate+'.json';
  }
  downloadJsonFile(payload,name);
}
async function downloadSqliteBackup() {
  downloadJsonFile(await localApi('/api/backup'),'my-luck-forecast-backup-'+localDate+'.json');
}
async function importBackupFile(file) {
  if(file.size>16*1024*1024)throw new Error('Backup file exceeds the 16 MiB safety limit.');
  const data=JSON.parse(await file.text()),backup=data&&data.format===SQLITE_BACKUP_FORMAT?data:legacyToSqliteBackup(validateLocalBackup(data));
  if(!window.confirm('Restore this backup into local SQLite? It will replace the current SQLite profile and journal. Export current data first if you may need it.'))return;
  await localApi('/api/restore',{method:'POST',body:backup});storageMode='sqlite';await readSqliteAndRender();setStorageModeUI();
  showStorageNotice('Backup restored to SQLite. Existing browser localStorage records have not been deleted.');
}
"""
old_load="function loadProfile(){const p=readJson(PROFILE_KEY,null);if(!p)return;for(const [key,value] of Object.entries(p)){const el=$(key);if(el)el.value=value;}}"
new_load="function loadProfile(){if(!activeProfile){$('profileForm').reset();$('residence').value='Singapore (Asia/Singapore)';return;}for(const [key,value] of Object.entries(activeProfile)){const el=$(key);if(el)el.value=value;}}"
app=replace_once(app,old_load,new_load,"replace localStorage profile loader")
anchor="function saveJson(key, value){localStorage.setItem(key, JSON.stringify(value));}"
if "const SQLITE_BACKUP_FORMAT" not in app:
    if anchor not in app: raise SystemExit("Could not locate profile storage helper insertion point.")
    app=app.replace(anchor,anchor+"\n"+helpers,1)

profile_pattern=r"\$\('profileForm'\)\.addEventListener\('submit',e=>\{[\s\S]*?\n\}\);"
profile_new="""$('profileForm').addEventListener('submit',async e=>{
  e.preventDefault();if(storageMode!=='sqlite'){$('profileFeedback').textContent='Profile editing is disabled while local data is in recovery mode.';return;}
  if(!$('profileForm').reportValidity())return;
  const data={};new FormData(e.currentTarget).forEach((v,k)=>data[k]=v);
  try{await localApi('/api/profile',{method:'POST',body:{profile:data}});activeProfile=data;$('profileFeedback').textContent='Profile saved to this device.';renderProfileStatus();}
  catch(err){$('profileFeedback').textContent='Unable to save profile: '+err.message;}
});"""
app=replace_regex(app,profile_pattern,profile_new,"save profile in SQLite")

clear_pattern=r"\$\('clearProfile'\)\.addEventListener\('click',\(\)=>\{[\s\S]*?\}\);\s*function renderProfileStatus\(\)\{[^\n]*\}"
clear_new="""$('clearProfile').addEventListener('click',async()=>{
  if(storageMode!=='sqlite')return;
  if(!confirm('Clear the saved birth profile from this device? This will not clear journal entries.'))return;
  try{await localApi('/api/profile',{method:'DELETE'});activeProfile=null;loadProfile();$('profileFeedback').textContent='Saved profile cleared from this device.';renderProfileStatus();}
  catch(err){$('profileFeedback').textContent='Unable to clear profile: '+err.message;}
});
function renderProfileStatus(){const p=activeProfile;$('profileSummary').textContent=p?.birthDate?'Birth profile saved locally for '+(p.displayName||'your profile')+'.':'No birth profile saved yet.';}"""
app=replace_regex(app,clear_pattern,clear_new,"clear profile in SQLite")

journal_pattern=r"function safeJournalEntries\(value\)\{[^\n]*\}\nfunction sortJournalEntries\(entries\)\{[^\n]*\}\nfunction getJournal\(\)\{[^\n]*\}\nfunction renderJournal\(\)\{[^\n]*\}"
journal_new="""function safeJournalEntries(value){return Array.isArray(value)?value.filter(x=>x&&typeof x==='object'&&!Array.isArray(x)):[];}
function sortJournalEntries(entries){return [...entries].sort((a,b)=>{const ta=Date.parse(a?.createdAt??'');const tb=Date.parse(b?.createdAt??'');return (Number.isFinite(tb)?tb:0)-(Number.isFinite(ta)?ta:0);});}
function getJournal(){return activeJournal;}
function renderJournal(){
  const entries=sortJournalEntries(getJournal());
  $('journalList').innerHTML=entries.length?entries.map(item=>'<article class="journal-entry"><div><strong>'+escapeHtml(item.date)+'</strong><small>'+escapeHtml(item.category||'General')+'</small></div><p>'+escapeHtml(item.note)+'</p><button class="text-btn delete-entry" data-id="'+escapeHtml(item.dbId??'')+'" type="button" '+(storageMode!=='sqlite'?'disabled':'')+'>Delete</button></article>').join(''):'<p class="muted">No journal entries yet. Add a note after an important day or activity.</p>';
  document.querySelectorAll('.delete-entry').forEach(b=>b.addEventListener('click',()=>deleteJournalEntry(b.dataset.id)));
}"""
app=replace_regex(app,journal_pattern,journal_new,"render journal from SQLite")

journal_submit_pattern=r"\$\('journalForm'\)\.addEventListener\('submit',e=>\{[\s\S]*?\nfunction deleteJournalEntry\(id\)\{[^\n]*\}"
journal_submit_new="""$('journalForm').addEventListener('submit',async e=>{
  e.preventDefault();if(storageMode!=='sqlite'){$('journalFeedback').textContent='Journal editing is disabled while local data is in recovery mode.';return;}
  const note=$('journalNote').value.trim();if(!note)return;
  try{await localApi('/api/journal',{method:'POST',body:{entry_type:'reflection',payload:{date:$('journalDate').value,category:$('journalCategory').value,note}}});$('journalNote').value='';$('journalFeedback').textContent='Journal entry saved to this device.';await readSqliteAndRender();}
  catch(err){$('journalFeedback').textContent='Unable to save journal entry: '+err.message;}
});
async function deleteJournalEntry(id){
  if(storageMode!=='sqlite')return;const dbId=Number(id);if(!Number.isInteger(dbId)||dbId<1)return;
  try{await localApi('/api/journal/'+dbId,{method:'DELETE'});await readSqliteAndRender();}
  catch(err){$('journalFeedback').textContent='Unable to delete journal entry: '+err.message;}
}"""
app=replace_regex(app,journal_submit_pattern,journal_submit_new,"write and delete SQLite journal entries")

backup_pattern=r"function downloadBackup\(\)\{[^\n]*\}"
backup_new="""async function downloadBackup(){
  try{if(storageMode==='legacy-readonly')await downloadLegacyBackup();else await downloadSqliteBackup();$('backupFeedback').textContent='Backup file created. Keep it somewhere private and secure.';}
  catch(err){$('backupFeedback').textContent='Could not create backup: '+err.message;}
}"""
app=replace_regex(app,backup_pattern,backup_new,"export SQLite backup")

import_pattern=r"\$\('importBackup'\)\.addEventListener\('change', async e => \{[\s\S]*?\n\}\);"
import_new="""$('importBackup').addEventListener('change',async e=>{
  const file=e.target.files?.[0];if(!file)return;
  try{await importBackupFile(file);$('backupFeedback').textContent='Backup restored to the local SQLite store.';}
  catch(err){$('backupFeedback').textContent='Could not import backup: '+err.message;}
  finally{e.target.value='';}
});"""
app=replace_regex(app,import_pattern,import_new,"restore backup into SQLite")

app=replace_once(app,"loadProfile();renderProfileStatus();renderHours();renderJournal();$('journalDate').value=localDate;",
  "renderHours();$('journalDate').value=localDate;setStorageModeUI();initializeLocalData();","initialize SQLite before profile and journal render")
app=replace_once(app,"const profile=readJson(PROFILE_KEY,null);","const profile=activeProfile;","read BaZi profile from SQLite")
app=replace_once(app,"o=$('supportingResult'),p=readJson(PROFILE_KEY,null);","o=$('supportingResult'),p=activeProfile;","read supporting profile from SQLite")
app_path.write_text(app,encoding="utf-8")

html_path=root/"index.html"
html=html_path.read_text(encoding="utf-8")
html=replace_once(html,'<p id="profileSummary">No birth profile saved yet.</p>',
  '<p id="profileSummary">No birth profile saved yet.</p><div id="storageMigrationNotice" class="notice" hidden></div>',
  "add storage migration notice")
html_path.write_text(html,encoding="utf-8")

sw_path=root/"service-worker.js"
sw=sw_path.read_text(encoding="utf-8")
asset_digest=hashlib.sha256(
    app_path.read_bytes()+html_path.read_bytes()+(root/"styles.css").read_bytes()
).hexdigest()[:12]
sw, count = re.subn(
    r"const CACHE = ['\"]my-luck-forecast-[^'\"]+['\"];",
    "const CACHE = 'my-luck-forecast-" + asset_digest + "';",
    sw,
    count=1,
)
if count != 1:
    raise SystemExit("Could not safely version the service-worker cache key.")
sw_path.write_text(sw,encoding="utf-8")

desktop_path=root/"desktop_entry.py"
desktop=desktop_path.read_text(encoding="utf-8")
desktop=replace_once(
    desktop,
    "def open_embedded_window(url: str) -> bool:",
    "def open_embedded_window(url: str, storage_path: Path) -> bool:",
    "make embedded WebView2 storage location explicit",
)
desktop=replace_once(
    desktop,
    '        webview.start(gui="edgechromium", debug=False)',
    '        storage_path = Path(storage_path).resolve()\n        storage_path.mkdir(parents=True, exist_ok=True)\n        webview.start(gui="edgechromium", debug=False, private_mode=False, storage_path=str(storage_path))',
    "persist isolated WebView2 local storage across application sessions",
)
desktop=replace_once(
    desktop,
    "        embedded = open_embedded_window(url)",
    '        embedded = open_embedded_window(url, data_dir / "webview")',
    "use app-specific persistent WebView2 profile directory",
)
desktop_path.write_text(desktop,encoding="utf-8")

runtime_test_path=root/"tests"/"test_desktop_runtime.py"
runtime_tests=runtime_test_path.read_text(encoding="utf-8")
old_test = '''    def test_embedded_window_uses_webview_and_edgechromium(self):
        from unittest.mock import Mock, patch
        from desktop_entry import open_embedded_window

        fake = Mock()
        with patch('desktop_entry.importlib.import_module', return_value=fake):
            self.assertTrue(open_embedded_window('http://127.0.0.1:8766/index.html'))
        fake.create_window.assert_called_once_with(
            'My Luck Forecast', 'http://127.0.0.1:8766/index.html',
            width=1180, height=820, min_size=(760, 600), text_select=True,
        )
        fake.start.assert_called_once_with(gui='edgechromium', debug=False)
'''
new_test = '''    def test_embedded_window_uses_persistent_app_specific_webview_profile(self):
        from unittest.mock import Mock, patch
        from desktop_entry import open_embedded_window

        fake = Mock()
        with tempfile.TemporaryDirectory() as temp:
            storage_path = Path(temp) / "webview-profile"
            with patch('desktop_entry.importlib.import_module', return_value=fake):
                self.assertTrue(open_embedded_window('http://127.0.0.1:8766/index.html', storage_path))
            fake.create_window.assert_called_once_with(
                'My Luck Forecast', 'http://127.0.0.1:8766/index.html',
                width=1180, height=820, min_size=(760, 600), text_select=True,
            )
            fake.start.assert_called_once_with(
                gui='edgechromium', debug=False, private_mode=False,
                storage_path=str(storage_path.resolve()),
            )
            self.assertTrue(storage_path.is_dir())
'''
if old_test not in runtime_tests:
    raise Error("Embedded WebView test block not found in source patch")
runtime_tests=runtime_tests.replace(old_test,new_test)
missing_old="self.assertFalse(open_embedded_window('http://127.0.0.1:8766/index.html'))"
missing_new="self.assertFalse(open_embedded_window('http://127.0.0.1:8766/index.html', Path(tempfile.gettempdir()) / 'mlf-webview-test'))"
runtime_tests=runtime_tests.replace(missing_old,missing_new)
old_fail = '''        fake = Mock()
        fake.start.side_effect = RuntimeError('WebView2 unavailable')
        with patch('desktop_entry.importlib.import_module', return_value=fake):
            self.assertFalse(open_embedded_window('http://127.0.0.1:8766/index.html'))
'''
new_fail = '''        fake = Mock()
        fake.start.side_effect = RuntimeError('WebView2 unavailable')
        with tempfile.TemporaryDirectory() as temp:
            storage_path = Path(temp) / "webview-profile"
            with patch('desktop_entry.importlib.import_module', return_value=fake):
                self.assertFalse(open_embedded_window('http://127.0.0.1:8766/index.html', storage_path))
            self.assertTrue(storage_path.is_dir())
'''
if old_fail not in runtime_tests:
    throw new Error("Backend failure test block not found");
runtime_tests=runtime_tests.replace(old_fail,new_fail)
runtime_test_path.write_text(runtime_tests,encoding="utf-8")
runtime_test_path=root/"tests"/"test_desktop_runtime.py"
runtime_tests=runtime_test_path.read_text(encoding="utf-8")
old_test = '''    def test_embedded_window_uses_webview_and_edgechromium(self):
        from unittest.mock import Mock, patch
        from desktop_entry import open_embedded_window

        fake = Mock()
        with patch('desktop_entry.importlib.import_module', return_value=fake):
            self.assertTrue(open_embedded_window('http://127.0.0.1:8766/index.html'))
        fake.create_window.assert_called_once_with(
            'My Luck Forecast', 'http://127.0.0.1:8766/index.html',
            width=1180, height=820, min_size=(760, 600), text_select=True,
        )
        fake.start.assert_called_once_with(gui='edgechromium', debug=False)
'''
new_test = '''    def test_embedded_window_uses_persistent_app_specific_webview_profile(self):
        from unittest.mock import Mock, patch
        from desktop_entry import open_embedded_window

        fake = Mock()
        with tempfile.TemporaryDirectory() as temp:
            storage_path = Path(temp) / "webview-profile"
            with patch('desktop_entry.importlib.import_module', return_value=fake):
                self.assertTrue(open_embedded_window('http://127.0.0.1:8766/index.html', storage_path))
            fake.create_window.assert_called_once_with(
                'My Luck Forecast', 'http://127.0.0.1:8766/index.html',
                width=1180, height=820, min_size=(760, 600), text_select=True,
            )
            fake.start.assert_called_once_with(
                gui='edgechromium', debug=False, private_mode=False,
                storage_path=str(storage_path.resolve()),
            )
            self.assertTrue(storage_path.is_dir())
'''
if old_test not in runtime_tests:
    raise Error("Embedded WebView test block not found in patch test file")
runtime_tests=runtime_tests.replace(old_test,new_test)
runtime_tests=runtime_tests.replace(
    "self.assertFalse(open_embedded_window('http://127.0.0.1:8766/index.html'))",
    "self.assertFalse(open_embedded_window('http://127.0.0.1:8766/index.html', Path(tempfile.gettempdir()) / 'mlf-webview-test'))"
)
runtime_tests=runtime_tests.replace(
    "self.assertFalse(open_embedded_window('http://127.0.0.1:8766/index.html'))",
    "self.assertFalse(open_embedded_window('http://127.0.0.1:8766/index.html', Path(tempfile.gettempdir()) / 'mlf-webview-test'))"
)
runtime_test_path.write_text(runtime_tests,encoding="utf-8")


