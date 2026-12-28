# MyLuck — Checkpoint Transfer Manifest

Checkpoint date: 2026-12-24
Repository: https://github.com/Bobbyteo/MyLuck
Source branch: `codex/fix-zi-hour-double-hour-grouping`
Checkpoint commit: `0659d1d3250534217a03264002f014c25c709057`
Pull request: https://github.com/Bobbyteo/MyLuck/pull/3
Main branch at checkpoint: `966d4f202e16bbbad6a98e6e87148db0983cc35c`
Status: complete source tree, patch, tests, data and research records are saved on the source branch. PR #3 remains open and unmerged.

## Transfer instructions
1. Continue from exact commit `0659d1d3250534217a03264002f014c25c709057` / branch `codex/fix-zi-hour-double-hour-grouping`, not main.
2. Do not merge PR #3 without explicit user approval.
3. Phase 1 scope: BaZi + Tong Shu only. Zi Wei Dou Shu is Phase 3.
4. Preserve BaZi fixed Zi interval 23:00–01:00 with effective day rollover at 23:00. For effective BaZi day D, 子 comprises D-1 23:00 and D 00:00; D 23:00 belongs to D+1.
5. Keep Tong Shu civil almanac date separate from BaZi effective date. Historical Volume 9 selector-date basis at Zi remains unresolved. No hourly production rules/signals until primary-source evidence and independent review establish it.
6. Original checkpoint ZIP is unchanged. Build-time changes are applied by `patches/apply_ci_fixes.py`.
7. Latest successful Windows CI Build #96 tested code at `dd4bc7227bed7151c2c87dd00beedd04fb2117a7`; later checkpoint commits update research docs/CSV only. Build #96 passed 304 app tests + 260 subtests, 5 research-helper tests, executable and installer build/install/launch/uninstall. Development build only, not release acceptance.
8. Windows standalone installer first; iOS follows after Phase 1 Windows is usable.
9. Next source task: locate exact hourly-table PDF pages and printed folios in NDL Volume 9 PID 2574127 and collate against 1741 Wuyingdian witness. OCR is discovery only; visually proof every cell.

## Research state
- 1741 NDL Volume 9 scan identified: PID 2574127, 105 pages, 10,014 × 9,093 px.
- Siku Quanshu comparison witness identifies selector families based on day stem, day branch, monthly general, monthly general + day stem/branch, and 60-cycle.
- Exact table pages/folios and full visual collation in the 1741 witness remain outstanding.
- Secondary transcriptions are comparison witnesses only; do not import into product data.
- Do not assume historical Tong Shu selector-date basis equals BaZi effective date.
- No production hourly signal enabled.

## Complete repository file inventory at checkpoint
- `.github/workflows/windows-build.yml` (6367 bytes)
- `BAZI-VALIDATION-BASELINE.md` (16483 bytes)
- `PHASE1-WINDOWS-RELEASE-PLAN.md` (58062 bytes)
- `README.md` (23 bytes)
- `TONGSHU-ACTIVITY-PRECEDENCE-POLICY.md` (16467 bytes)
- `TONGSHU-ACTIVITY-TAXONOMY.md` (8530 bytes)
- `TONGSHU-EXTERNAL-REFERENCE-AUDIT.md` (10251 bytes)
- `TONGSHU-EXTERNAL-REFERENCE-COMPARISON.md` (16989 bytes)
- `TONGSHU-IMPLEMENTATION-PLAN.md` (26076 bytes)
- `TONGSHU-METHOD-SELECTION-RECORD.md` (8071 bytes)
- `TONGSHU-RULESET-IMPORT-CONTRACT.md` (50219 bytes)
- `TONGSHU-VOLUME11-RULE-SELECTOR-AUDIT.md` (14768 bytes)
- `TONGSHU-VOLUME7-HOURLY-METHOD-AUDIT.md` (19315 bytes)
- `TONGSHU-VOLUME9-HOURLY-SIGNAL-AUDIT.md` (8671 bytes)
- `TONGSHU-VOLUME9-HOURLY-TRANSCRIPTION-DRAFT.md` (3780 bytes)
- `data/tongshu/activity_category_crosswalk.csv` (2636 bytes)
- `data/tongshu/alternate_witnesses.csv` (2846 bytes)
- `data/tongshu/hourly_selector_inventory.csv` (10362 bytes)
- `data/tongshu/reference_admission_matrix.csv` (2143 bytes)
- `data/tongshu/scan_page_observations.csv` (7858 bytes)
- `data/tongshu/selector_computation_inventory.csv` (4084 bytes)
- `data/tongshu/source_scan_concordance.csv` (5365 bytes)
- `data/tongshu/volume11_opening_evidence.csv` (792 bytes)
- `data/tongshu/volume_structure_evidence.csv` (3789 bytes)
- `my-luck-forecast-checkpoint-42.zip` (394841 bytes)
- `patches/apply_ci_fixes.py` (209535 bytes)
- `research/README.md` (4134 bytes)
- `research/ndl_ocr_probe.py` (7058 bytes)
- `tests/test_ndl_ocr_probe.py` (2828 bytes)

## CI evidence
Build #96: https://github.com/Bobbyteo/MyLuck/actions/runs/51591035135
Development artifact ID: 17769837096
SHA-256: `9ad76597307f8e798b9b9c3901947d1c9e59f2e8d7d4774f944874551915ab3b`
Artifact expiry at checkpoint: 2027-01-07T13:07:31Z

## Open PRs at checkpoint
- #1 CI workflow path filter: https://github.com/Bobbyteo/MyLuck/pull/1
- #2 six-site Tong Shu reference admission review: https://github.com/Bobbyteo/MyLuck/pull/2
- #3 Zi-hour grouping and Tong Shu selector-date separation: https://github.com/Bobbyteo/MyLuck/pull/3

This manifest indexes the exact code, patch, tests, source data, research records, workflow and original checkpoint ZIP already stored in this GitHub branch.


## Continuation update — 24 December 2026

Latest branch head after the first continuation pass: `82a81f588c3a9464f89aefc1d82902dd6f602a1c` (commit: "Clarify Volume 9 OCR draft scan provenance"). The original checkpoint commit and inventory above remain valid as the transfer baseline; this later commit adds a research clarification only.

The preliminary OCR worksheet `TONGSHU-VOLUME9-HOURLY-TRANSCRIPTION-DRAFT.md` cites the Tianjin Library scan `NLC892-GBZX0301011955-284829`, fascicle 6, PDF page 97. This is a separate digital copy from the selected NDL Volume 9 scan PID `2574127`. Both are catalogued as 1741 Wuyingdian-edition material, but PDF page numbers and scan-frame identifiers are not interchangeable. The OCR candidate remains unverified and is not production data. Locate the corresponding table directly in NDL PID 2574127 and collate images/printed folios cell by cell before accepting any value.

Current PR snapshot: PRs #1, #2 and #3 remain open and unmerged. PR #3 head is `82a81f588c3a9464f89aefc1d82902dd6f602a1c`; GitHub's latest PR snapshot reported `mergeable=false`, while commit comparison showed the branch 18 commits ahead of main and 0 behind. Recheck mergeability before any review/merge decision. No PR has been merged.

Next research task: run the existing research-only NDL helper against PID 2574127 in an internet-enabled environment (metadata-only first, then targeted page searches for 時神從日干起者, 時神從日支起者, 四大吉時 and 貴登天門時). Treat OCR/page-search results only as locators; visually inspect original NDL page images and record PDF page, NDL frame and printed folio independently. If API access is unavailable, manually inspect the NDL scan. Keep Volume 9 selector-date basis at Zi unresolved and all hourly rules disabled.


## Continuation update — NDL API research, 24 December 2026

The official NDL Next Digital Library API documentation has now been checked. It documents book metadata, whole-book OCR JSON, page-level search, page layout XML and IIIF image retrieval. The NDL API documentation warns that automatically inferred layout/reading order may be erroneous; all OCR/layout results must remain discovery aids and be checked against the original scan image.

For PID `2574127` (Volume [9] in the NDL backup inventory), the planned OCR searches are `時神從日干起者`, `時神從日支起者`, `四大吉時`, `貴登天門時`, `時神隨日六旬者`, and fallback terms `日祿` / `五不遇時`. Each hit must be tied separately to its NDL frame, any PDF page number, and the printed folio.

The current research access channel could retrieve the official API documentation and catalogue landing page but not the live API JSON or IIIF manifest. Consequently, this continuation has **not** verified any NDL page/frame/folio and has not accepted any table value. The next action is to run the existing research-only helper in an internet-enabled environment or manually inspect the NDL collection. No hourly rules or selector-date basis are enabled.

Latest branch head before this manifest update: `1049772582d5d95abff75512647046704f2441c5`. PR #3 remains open and unmerged; no merge was attempted.


### Manifest head-pointer correction

The preceding NDL API continuation note named `1049772582d5d95abff75512647046704f2441c5` as the head immediately before the manifest update. The audit file was committed after that point, so the correct branch head immediately before that manifest update was `2f9b248dd9a686028cd99fa00370ec2f6db3b82e`. The current manifest correction itself creates a new branch head; verify the live branch SHA from GitHub rather than treating any self-reported manifest SHA as current.

## Main-branch consolidation — 24 December 2026

**This section supersedes the earlier PR-state and merge-instruction notes above.** Those entries are retained as historical checkpoint snapshots and must not be treated as the current repository state.

All three approved pull requests have now been merged into `main`:
- PR #1 — Windows CI test-trigger fix. Merge commit: `1faa684e8b8c16d9c17492bafb5ce9aa68d17e19`.
- PR #2 — six-site Tong Shu reference-admission audit. Merge commit: `e93c790b41ddc8a7191f1d103ebb8e252abf27d5`.
- PR #3 — continuous Zi double-hour grouping and separation of Tong Shu selector date from BaZi effective date. Merge commit: `3e610056de0b928215240863c4acb7b78d0d74f8`.

Verified current `main` head after the three merges: `3e610056de0b928215240863c4acb7b78d0d74f8` (PR #3 merge commit). GitHub reports PRs #1, #2 and #3 closed and merged. No PR remains open from this consolidation.

The PR #3 mergeability flag had reported false before the merge, but GitHub accepted the merge operation using the exact reviewed head SHA. The final main branch was then read back and confirmed at the merge commit above.

**Validation boundary:** the merge itself does not constitute a new Windows CI run or final release acceptance. The previously recorded Build #96 remains the latest verified development build evidence at the time of this manifest update. Check Actions for a post-merge run on main before treating the merged tree as freshly validated. Existing source-methodology safeguards remain unchanged: BaZi Zi is continuous 23:00–01:00 with effective-day rollover at 23:00; Tong Shu selector-date basis at Zi remains unresolved; no hourly production rules/signals or auspicious recommendations are enabled.

**Next continuation:** start from `main` at `3e610056de0b928215240863c4acb7b78d0d74f8`, not from the former PR branch. Continue NDL Volume 9 primary-source collation and keep this manifest current. Windows Phase 1 remains BaZi + Tong Shu only; iOS remains deferred until the Windows Phase 1 release is usable.

### Post-merge CI and manifest pointer — 24 December 2026

After the consolidation note above, the manifest was committed to `main` in commit `6d67d272b331e7e91507b9fccfbe7a1ebae1af60`. This is the current `main` head for continuation. The three PR merge commits remain in its ancestry; the manifest update itself changes documentation only.

A fresh Windows workflow was triggered by the PR #3 merge:
- Run #98: https://github.com/Bobbyteo/MyLuck/actions/runs/51594034583
- Head commit tested: `3e610056de0b928215240863c4acb7b78d0d74f8`
- Event: push to `main`
- Status at this manifest update: **in progress**. Setup, checkout, source extraction, patch application, frontend syntax check and Python setup had completed; dependency installation was still running. Automated tests and Windows packaging had not yet completed.
- Do not report this run as passed until GitHub records a successful conclusion. Build #96 remains the last completed successful Windows development build until then.

### Verified post-merge Windows CI and NDL research workflow — 25 December 2026

**Windows CI Run #98 is complete and successful** on the PR #3 merge commit `3e610056de0b928215240863c4acb7b78d0d74f8`:
- Run: https://github.com/Bobbyteo/MyLuck/actions/runs/51594034583
- 304 application tests passed; 260 additional subtests passed.
- 5 NDL research-helper tests passed.
- Browser backup validation and restore tests passed.
- Frontend syntax checks, Python compilation, standalone executable build and frozen self-test passed.
- Inno Setup installer compiled; automated install, launch self-test and uninstall passed.
- Development artifact ID: `17770453372`; size 37,908,191 bytes; artifact ZIP SHA-256: `4b50d10d2557c9cb89d1bd4986ee1e2e06506933e7741942259c56942c7db647`.
- Installer SHA-256 from the build log: `14E2D3543219BA6EC789B1832DCD2C04D8AF79C6BFDA4517B52D5A1D7D395973`.
- Artifact expires 2027-01-07T13:25:32Z.
- This remains a development artifact, not final release acceptance. CI's automated restore checks do not replace a clean-machine/manual backup-and-restore test.

A separate one-shot research workflow was added at `.github/workflows/ndl-volume9-research.yml` in commit `5681f7524ccf960244b7369269a2fc204aeb3ff4`. It runs the existing research-only helper for NDL PID 2574127, fetches metadata and seven targeted page-search terms, skips full-book OCR, and uploads results as a short-lived research artifact. No secrets are used and no results are imported into production data.

NDL research workflow run #1:
- https://github.com/Bobbyteo/MyLuck/actions/runs/51681109808
- Head: `5681f7524ccf960244b7369269a2fc204aeb3ff4`
- Status at this update: in progress; the limited metadata/page-search request step is still running. No page hits, NDL frame numbers, PDF page numbers, printed folios or selector values have yet been verified from this run.
- Treat any returned OCR/search hits only as navigation aids; original scan images must be visually checked.

Latest main branch commit at this update is expected to be the NDL workflow addition `5681f7524ccf960244b7369269a2fc204aeb3ff4`; verify live main head before continuation. The manifest update itself will create a new main commit.

### NDL live retrieval and frame-inspection continuation — 25 December 2026

This continuation supersedes the earlier note that live NDL JSON/IIIF endpoints could not be retrieved.

**Verified NDL metadata for PID 2574127:** title `欽定協紀辨方書36卷`, Volume `[9]`, responsibility `清允祿等奉敕撰`, publisher `内府刊朱墨套印`, publication year 1741 (乾隆6). Metadata reports `autoTOCFlag=false`, `index=[]` and `autoTOCindex=[]`.

**Verified IIIF manifest:** successfully retrieved from NDL. It contains 105 canvases labelled 1–105. Canvas N maps to image identifier `R{N padded to seven digits}`; e.g. canvas 97 maps to `R0000097`. Canvas/frame index is not the printed folio.

**OCR search/layout results:** all seven targeted searches returned zero hits; layout requests for frames 1, 50, 100 and 105 returned HTTP 500. These are service/index outcomes, not evidence that the tables are absent. No page-search hit, layout text or printed folio has been verified.

**Frame image retrieval:** a research-only step is attempting reduced-size IIIF image downloads for frames 85–105. This range is a navigation lead only, because a different Tianjin Library scan of the same 1741 work has an OCR candidate near its PDF page 97. That PDF page is not an NDL frame or folio. Do not transfer its numbering or OCR values to PID 2574127.

Relevant research workflows:
- Metadata + seven page searches, successful: https://github.com/Bobbyteo/MyLuck/actions/runs/51681109808 (artifact 17805898891).
- Page-layout tests, successful workflow but four HTTP 500 responses: https://github.com/Bobbyteo/MyLuck/actions/runs/51681339672 (artifact 17806589869).
- IIIF manifest and 105-canvas map, successfully retrieved: https://github.com/Bobbyteo/MyLuck/actions/runs/51681460179 (artifact 17805604659).
- Reduced-size NDL frame-image retrieval: https://github.com/Bobbyteo/MyLuck/actions/runs/51681579683; at manifest update, frame-download step remains in progress. Verify final job status and artifact before relying on it.

Research audit updated in `TONGSHU-VOLUME9-HOURLY-SIGNAL-AUDIT.md` to record these facts. No production selector values, rules or date-basis decisions have been accepted. Volume 9 selector-date basis at Zi remains unresolved and hourly production signals remain disabled.

**Windows CI:** Run #98 passed on the merged PR #3 commit; detailed test/build/artifact evidence is recorded above. It remains a development build, not final release acceptance.

Latest main branch head immediately before this manifest update: `32cfabe9a9a453cba6b69c8452511fe12bf156b6`. This manifest update will create the new head; verify live `main` SHA on the next continuation.


### NDL printed-fascicle identity correction — 25 December 2026

The reduced-size image download for PID 2574127 completed successfully: 21 images, NDL IIIF canvases 85–105, workflow #4 https://github.com/Bobbyteo/MyLuck/actions/runs/51681579683, artifact 17805949197. Visual inspection shows the printed inner-margin marking on canvas 85 appears to read `卷十九`. The NDL Search parent record states 15 册; child item [9] (PID 2574127) is a physical catalogue item, not a guarantee that the scan is printed fascicle 卷九. **Do not use PID 2574127 as the Volume 9/fascicle 9 primary scan.**

A research-only branch `research/ndl-volume9-fascicle-check` is checking another child item (PID 2574121, item [3]) as a candidate. The first run failed on the helper's PID allow-list; the list was extended on the branch and retry workflow #6 (run 51682351573) is in progress. Candidate identity remains unverified until original scan images show the printed fascicle heading. No transcription or production selector rules have been approved.

NDL parent catalogue: https://ndlsearch.ndl.go.jp/books/R100000002-I000007567664. Child item [3]: https://ndlsearch.ndl.go.jp/books/R100000039-I2574121. Child item [9]: https://ndlsearch.ndl.go.jp/books/R100000039-I2574127.


### NDL candidate item [3] rejected; item [11] under test — 26 December 2026

PID 2574121 (catalogue item [3]) scan retrieval succeeded: workflow #6 https://github.com/Bobbyteo/MyLuck/actions/runs/51682351573, artifact 17807458216, SHA-256 `4f9e2bbfa4402b9ae5d93700ca35c42b7ff6ef0d93f957979b176b4c516f8732`. Visual inspection of IIIF canvas 2 / frame R0000002 shows the printed title `欽定協紀辨方書卷五`; OCR footer also identifies `卷五·義例三`. Reject PID 2574121 as printed Volume 9 source.

Next candidate: PID 2574129 (catalogue item [11]); research workflow #7 run 51892673686 is queued/running on branch `research/ndl-volume9-fascicle-check`. Candidate identity must be verified from its scan title page and printed running headings. The catalogue's 15 physical items do not map directly to the work's 36 printed fascicles. No production hourly selectors or Zi-hour date basis accepted.


### NDL candidate item [11] rejected; item [12] next — 26 December 2026

PID 2574129 (catalogue item [11]) limited scan retrieval completed successfully: workflow #7 https://github.com/Bobbyteo/MyLuck/actions/runs/51892673686, artifact ID 17890256970, SHA-256 `92cef218ae47005a158bf24d85d4f5e414aff37543180397c2c22d69c11e4715`. Visual inspection of IIIF canvas 2 / frame R0000002 shows the printed title `欽定協紀辨方書卷二十三` and heading `月表四`. Reject PID 2574129 as printed Volume 9 source.

The three directly inspected candidates are now: PID 2574127 / item [9] = printed 卷十九; PID 2574121 / item [3] = printed 卷五; PID 2574129 / item [11] = printed 卷二十三. These findings confirm that NDL physical-item numbering is not the printed fascicle numbering.

Next research-only probe: PID 2574130 / catalogue item [12]. Verify its original title page and printed running headings; do not infer the fascicle from catalogue item number. No hourly tables, selector values, or Zi-hour selector-date basis have been approved. Continue to keep Tong Shu selector date separate from the fixed BaZi effective date.


### NDL candidate item [12] rejected; next candidate PID 2574128 — 26 December 2026

PID 2574130 / NDL catalogue item [12] scan probe succeeded: workflow #9 https://github.com/Bobbyteo/MyLuck/actions/runs/51893379341, artifact ID 17891260060, SHA-256 `217cb7a5e5a5ccd6ec97618c9176fdebbfadcdb1c2f40f6e13d0163ac4e76c2a`. Visual inspection of original IIIF canvas 2 / frame R0000002 shows printed title `欽定協紀辨方書卷二十六` and adjacent heading `月表七`. Reject as printed Volume 9.

The three previous candidates remain rejected: PID 2574127 = printed 卷十九; PID 2574121 = printed 卷五; PID 2574129 = printed 卷二十三. The next candidate to inspect is PID 2574128 (already included in the research helper's approved candidate allow-list). Verify its public child-record identity and inspect the original title page before accepting it. No table values or Tong Shu selector rules have been approved; Zi-hour selector-date basis remains unresolved and hourly signals disabled.


## Continuation checkpoint — NDL candidate PID 2574128 rejected (26 December 2026)

Latest research-only workflow #10 completed successfully: https://github.com/Bobbyteo/MyLuck/actions/runs/51918721460. Artifact ID 17900227544; SHA-256 `4dffeef717512a9d89cf613067556c5adc8495cc931e779bd70c03eb1211f2b7`. Original IIIF canvas 2 / frame R0000002 was visually inspected; its title page reads `欽定協紀辨方書卷二十` with adjacent heading `月表一`. PID 2574128 is therefore printed 卷二十, not 卷九, and is rejected.

Directly inspected NDL candidates rejected to date:
- PID 2574127 / catalogue item [9] = printed 卷十九.
- PID 2574121 / catalogue item [3] = printed 卷五.
- PID 2574129 / catalogue item [11] = printed 卷二十三.
- PID 2574130 / catalogue item [12] = printed 卷二十六.
- PID 2574128 = printed 卷二十.

The NDL parent record has 15 physical catalogue items, which do not map one-to-one to the 36 printed fascicles. Continue with remaining NDL child items; inspect original title pages/running headings and never infer printed fascicle from item number. Research branch remains separate and must not be merged without explicit user approval.

Audit updated on main immediately before this checkpoint note: see `TONGSHU-VOLUME9-HOURLY-SIGNAL-AUDIT.md`. No hourly selector values/rules or selector-date basis have been approved. BaZi Zi remains continuously 23:00–01:00 with effective-day rollover at 23:00; Tong Shu selector-date basis at Zi remains unresolved and hourly production signals remain disabled. Phase 1 remains BaZi + Tong Shu only; Windows release first, iOS deferred. Latest app CI evidence remains development Build #98, not final release acceptance.


## Continuation checkpoint — NDL candidate PID 2574122 rejected (26 December 2026)

Workflow #11 completed successfully: https://github.com/Bobbyteo/MyLuck/actions/runs/51919837784. Artifact ID 17901262060; SHA-256 `999b712689e9c04f8f266b51d004f37605144776938508e1b130aa17798748b0`. Metadata identifies PID 2574122 as catalogue item [4]. Original IIIF canvas 2 / frame R0000002 was visually inspected; the title page clearly reads `欽定協紀辨方書卷七`, with adjacent heading `義例五`. Reject PID 2574122 as printed 卷九.

Six directly inspected candidates rejected: PID 2574127/item [9] = printed 卷十九; PID 2574121/item [3] = printed 卷五; PID 2574129/item [11] = printed 卷二十三; PID 2574130/item [12] = printed 卷二十六; PID 2574128 = printed 卷二十; PID 2574122/item [4] = printed 卷七. Continue remaining catalogue items using original scan title pages and running headings. Do not infer fascicle from item number.

Research branch remains unmerged. Phase 1 scope and all fixed BaZi Zi-hour conventions unchanged. No Tong Shu hourly selector rules/date basis approved; production hourly signals disabled. Latest Windows evidence remains development CI Build #98, not final release acceptance.


## Continuation update — printed 卷九 scan positively identified (26 December 2026)

The correct NDL scan for printed fascicle 卷九 《立成》 has been located and visually verified.

- NDL PID: `2574123`
- Workflow #12: https://github.com/Bobbyteo/MyLuck/actions/runs/51921198849 (success)
- Artifact ID: `17901207749`; SHA-256: `829e459df3beab9d32ff71d7900312d4e65191ddf0f2fb2ea5611cb6ffc1f00c`
- Original IIIF canvas 2 / frame `R0000002` visibly reads `欽定協紀辨方書卷九` and `立成`.
- Original canvases 3–21 were also inspected. They show annual/monthly table material; hourly selector tables have not yet been located in these first 21 canvases.

The scan identity is confirmed from the printed title page, not inferred from NDL catalogue item numbering. The six previously rejected candidates remain rejected as detailed in the audit.

**Next research task:** retrieve and inspect the remaining NDL canvases 22–105 for the hourly selector headings and tables. Record NDL canvas/frame and printed folio separately. OCR/search hits are navigation aids only; visually inspect the original scan before transcription. No selector cells have been transcribed or accepted yet.

A temporary workflow edit at commit `b35f8a4d45c3eacb5a95bf319c50571585ce1cf9` triggered run #13 with an incomplete workflow definition; it omitted the IIIF manifest retrieval step and is not a valid scan result. The workflow was restored in commit `72ac439989381c62e9a79232139882eafe0a2de4`, triggering run #14. The successful run #12 artifact is the valid evidence for PID 2574123. Check run #14 independently; do not use run #13's result.

Latest audit update is recorded in `TONGSHU-VOLUME9-HOURLY-SIGNAL-AUDIT.md`. Main-branch documentation update is in progress; verify the live main SHA after both documentation commits.

Methodology remains unchanged: Volume 9 scan identity is confirmed, but the hourly selector tables, cell values, historical Zi selector-date basis, rights review and independent verification remain outstanding. No Tong Shu hourly rules or signals are enabled. BaZi's fixed continuous 23:00–01:00 Zi convention remains unchanged. Phase 1 remains BaZi + Tong Shu only; Windows first, iOS deferred. Windows Build #98 remains a development build, not final release acceptance.


### Follow-up workflow verification — 26 December 2026

Workflow #14 on the restored complete workflow definition completed successfully: https://github.com/Bobbyteo/MyLuck/actions/runs/51921848402. Artifact ID `17901224550`, SHA-256 `737dd393446afe9f24aa51b393dd3a0b7b989f9a183fc8f67136da0fe3b9349e`. This independently confirms the corrected PID 2574123 retrieval workflow runs end-to-end. Workflow #13 (temporary incomplete definition) failed as expected and is excluded from source evidence.

A new research-only workflow #15 has now been triggered to retrieve the remaining canvases 22–105 for the confirmed PID 2574123 scan: https://github.com/Bobbyteo/MyLuck/actions/runs/51922251352. It is in progress; no output from this run has yet been inspected. The research branch remains unmerged.


## Primary-scan hourly table locations identified — 26 December 2026

The full reduced-size IIIF scan retrieval for NDL PID `2574123` completed successfully.

- Research workflow #15: https://github.com/Bobbyteo/MyLuck/actions/runs/51922251352 (success)
- Artifact ID: `17902485913`
- Artifact SHA-256: `766427ceb1c179154bbaecd950be8b910adaa9eb32ab74c9ef180d391f3cf422`
- Retrieved original IIIF canvases 22–105 (84 images); together with the earlier canvases 1–21, the 105-canvas Volume 9 scan has now been visually navigated.
- Image dimensions in this retrieval are 1200 px wide. Use the NDL original IIIF service for larger crops when preparing diplomatic transcription.

### Visually located selector headings and tables

The following are direct visual observations from original NDL images, not OCR-only hits:

| NDL canvas / frame | Visible content |
|---|---|
| 35 / `R0000035` | Heading `時神從日干起者`; adjacent material includes `日神按節氣取日數者`, `四離`, `四絕` and `氣往亡`. |
| 36 / `R0000036` | Day-stem columns visibly include `日祿`, `天乙貴人`, `喜神`, `天官貴人`, `福星貴人`, `五不遇時`, `路空`; the facing page begins/continues the day-branch group with `日建`, `日合`, `日馬`, `日破`, `日害`, `日刑`. |
| 37 / `R0000037` | Continuation of day-branch time-god columns, including `天刑`, `朱雀`, `金匱`, `寶光`, `白虎`, `玉堂`, `天牢`, `元武`, `司命`; also visible are headings `時神隨月將者`, `四大吉時`, `時神隨月將及日干支者`, and `貴登天門時`. |
| 38 / `R0000038` | Continuation of table material, including the section labelled `九醜`; inspect at full resolution to establish exact table boundaries and column continuities. |
| 39 / `R0000039` | Heading `時神隨日六旬者` and its associated 60-cycle table. |

**Important numbering rule:** these are NDL IIIF canvas/frame references. They are not asserted to be printed folio numbers. The printed folio must be transcribed from the original page markings independently; do not equate frame 35 with printed folio 35.

### What this establishes

The primary 1741 Wuyingdian scan has now been positively identified as printed 卷九 《立成》, and the original images for the expected hourly selector families have been located. This resolves the source-location blocker and provides the first primary-witness page map for the hour-selector transcription.

### What remains unapproved

No individual selector cell has yet been transcribed, double-entered, or independently checked. The headings and table layout do not establish the historical selector-date basis at the Zi boundary. No hourly selector values/rules, activity recommendations, favourable-hour labels, or forecast signals are enabled. Continue to keep Tong Shu civil almanac date separate from BaZi effective date; BaZi's fixed continuous 23:00–01:00 convention and 23:00 effective-day rollover remain unchanged.

### Next source-collation work

1. Retrieve full-resolution/cropped originals for canvases 35–39 and capture all table boundaries, row/column headings and any printed folio markings.
2. Make a diplomatic transcription worksheet with one source cell per row, preserving original characters, table coordinates, NDL frame, printed folio (only once visually established), and uncertainty notes.
3. Collate the 1741 scan against the Siku comparison witness, recording variants rather than silently normalising them.
4. Obtain independent second-person verification and create test fixtures before any rules are accepted.
5. Investigate the source's explanatory text and other primary evidence for the selector date at 23:00–00:59. Keep this question unresolved until evidence is sufficient.


## Continuation update — high-resolution Volume 9 hourly tables (26 December 2026)

### Research workflow #16 completed

The high-resolution retrieval workflow succeeded on the research-only branch `research/ndl-volume9-fascicle-check`:
- Workflow: https://github.com/Bobbyteo/MyLuck/actions/runs/51924680817
- Workflow commit: `5162331b16a086fe5cd83fb15daa0d24b98e9f2f`
- Artifact ID: `17902822174`, name `ndl-volume9-page-search-research`
- Artifact SHA-256: `99e4eeea1d02a595ebc7d792c1f3ab573ce39644f5bbc38ea50b56e26e51e6a9`
- Artifact expiry: 2027-01-02T08:58:25Z
- Retrieved five original NDL PID 2574123 images: frames 35–39, 3000 × 2813 px each.

All five images were individually inspected. The table layout is now more clearly confirmed: frame 35 includes the seasonal-day selectors and the beginning of `時神從日干起者`; frame 36 contains the day-stem and day-branch selector columns; frame 37 continues the day-branch selectors and shows `時神隨月將者` / `四大吉時` and `時神隨月將及日干支者` / `貴登天門時`; frame 38 shows `九醜`; frame 39 shows `時神隨日六旬者` and explanatory 宜忌 text.

A printed folio numeral could not be read confidently from these spreads. Continue to use NDL canvas/frame identifiers only; never equate them with printed folio numbers. No individual cell has been transcribed or approved, and the historical Tong Shu selector-date basis at Zi remains unresolved. Hourly production rules/signals remain disabled.

### Current repository and next work

Main was verified at `64d9b4ada0a157c59848613a7ec98b7d3997bb89` before this documentation update. The high-resolution workflow and its artifact are on the research branch; that branch remains unmerged and must not be merged without explicit user approval. This continuation changes research documentation only, not application code.

Next: create a diplomatic one-cell-per-row transcription worksheet for frames 35–39, record coordinates and uncertainties, collate the 1741 witness against Siku without normalising variants, then arrange independent second-person verification. Keep the selector-date question unresolved until primary evidence and independent review settle it.


### Transcription worksheet added — 26 December 2026

A diplomatic transcription worksheet has been added: [TONGSHU-VOLUME9-HOURLY-TRANSCRIPTION-WORKSHEET.md](https://github.com/Bobbyteo/MyLuck/blob/main/TONGSHU-VOLUME9-HOURLY-TRANSCRIPTION-WORKSHEET.md). It records the verified source-image register, selector-family headings, required one-cell-per-row transcription fields, uncertainty/variant handling and independent-review controls. It deliberately contains no transcribed selector values. Printed folio remains blank where not confidently legible; NDL frame numbers are not folio numbers. The worksheet explicitly preserves the unresolved Zi-hour selector-date basis and keeps all hourly production signals disabled.

Main-branch documentation commits in this continuation:
- Audit update: `8a28e28d7ca2fd7b116b9a163066df18104e889b`.
- Checkpoint update: `e6ff604c0839310ed18ad7d20fb4eceb1864297e`.
- Transcription worksheet: `fc83278b11716df5526223dd94e3b1fbd9914f72`.

The live main branch head is verified at `fc83278b11716df5526223dd94e3b1fbd9914f72`. These are research/documentation changes only; no app code was changed and no further PR was merged. Research branch `research/ndl-volume9-fascicle-check` remains separate and unmerged.


### Preliminary Volume 9 transcription batch — 26 December 2026

The first transcription pass is recorded in [TONGSHU-VOLUME9-HOURLY-TRANSCRIPTION-WORKSHEET.md](https://github.com/Bobbyteo/MyLuck/blob/main/TONGSHU-VOLUME9-HOURLY-TRANSCRIPTION-WORKSHEET.md). Using the 3000 × 2813 source images for frames `R0000036` and `R0000037`, the input headings and key sequences were transcribed:
- `時神從日干起者`: input key `日干`, sequence `甲乙丙丁戊己庚辛壬癸`; visible columns `日祿`、`天乙貴人`、`喜神`、`天官貴人`、`福星貴人`、`五不遇時`、`路空`.
- `時神從日支起者`: input key `日支`, sequence `子丑寅卯辰巳午未申酉戌亥`; visible columns on frame 36 `日建`、`日合`、`日馬`、`日破`、`日害`、`日刑`、`青龍`、`明堂`, with continuation headings on frame 37 `天刑`、`朱雀`、`金匱`、`寶光`、`白虎`、`玉堂`、`天牢`、`元武`.

This is only a preliminary transcription of headings and input-key labels. Mapping cells have not yet been transcribed, and independent verification is pending. In particular, the red-ink `天乙貴人` heading and the continuity of all day-branch columns across the spread must be independently checked. No selector algorithms or production rules have been enabled. The historical selector-date basis at Zi remains unresolved.

Documentation commit for this worksheet update: `e5345399772226eb40d474120adff57e111dba80`. No application code changed and no PR was merged.


### Volume 9 table-boundary reinspection — 26 December 2026

A second visual inspection of the 3000 × 2813 original NDL frames `R0000036` and `R0000037` corrected the preliminary day-branch selector heading inventory. The first pass had stopped at `元武`; frame `R0000037` (left-hand page) also visibly carries `司命` and `勾陳` immediately before the separate `時神隨月將者` table. The T02 inventory is now recorded as 18 selector columns: six day-relation columns (`日建`、`日合`、`日馬`、`日破`、`日害`、`日刑`) plus twelve named time-god columns (`青龍`、`明堂`、`天刑`、`朱雀`、`金匱`、`寶光`、`白虎`、`玉堂`、`天牢`、`元武`、`司命`、`勾陳`). This is a heading/layout correction only; no mapping-cell values were transcribed or inferred.

The worksheet was updated in commit `0f44fbe93aeed33bb0282f4ccff242fac863f59a`:
- [TONGSHU-VOLUME9-HOURLY-TRANSCRIPTION-WORKSHEET.md](https://github.com/Bobbyteo/MyLuck/blob/main/TONGSHU-VOLUME9-HOURLY-TRANSCRIPTION-WORKSHEET.md)

The full 18-column boundary has been visually traced across frames 36–37, including the transition to the separate 月將 table. Independent second-person verification remains pending. Printed folio remains unverified. The historical selector-date basis at Zi remains unresolved; hourly production rules/signals remain disabled. No application code changed.


## Continuation handoff — Volume 9 high-resolution transcription review (26 December 2026)

The correct primary scan remains NDL PID `2574123`, positively identified from the printed title page as `欽定協紀辨方書卷九` / `立成`. High-resolution original frames 35–39 were retrieved by research workflow #16 (success): https://github.com/Bobbyteo/MyLuck/actions/runs/51924680817. Artifact ID `17902822174`; SHA-256 `99e4eeea1d02a595ebc7d792c1f3ab573ce39644f5bbc38ea50b56e26e51e6a9`. The five image files are 3000 × 2813 px.

The latest high-resolution visual review focused on frame `R0000036`. It reconfirmed the ruled layout of the T01 day-stem table and the adjacent T02 day-branch material, but the initial crop attempts did not reliably isolate every individual cell from adjacent entries. No mapping-cell character has therefore been accepted or added to the transcription ledger. The worksheet records this conservative result and the required next procedure: map the full table borders and all row/column rules first, then create one context-preserving crop per cell, with uncertainty and cell-assignment ambiguity explicitly marked.

Current research status:
- T01 headings and day-stem row-key sequence: preliminary visual transcription only.
- T02 headings and day-branch row-key sequence: preliminary visual transcription only; 18 selector headings are recorded across frames 36–37.
- T01/T02 mapping cells: **not transcribed / none approved**.
- Siku witness collation: pending.
- Independent second-person verification: pending.
- Printed folio: not confidently legible; continue to cite NDL frame IDs, not folio numbers.
- Historical Tong Shu selector-date basis at Zi: unresolved.
- Hourly production rules, favourable-hour labels, activity recommendations and forecast signals: disabled.
- No application code or production data changed in this continuation.

Updated worksheet: [TONGSHU-VOLUME9-HOURLY-TRANSCRIPTION-WORKSHEET.md](https://github.com/Bobbyteo/MyLuck/blob/main/TONGSHU-VOLUME9-HOURLY-TRANSCRIPTION-WORKSHEET.md). The worksheet update was committed as `853b2d8f99345af476c5cf2683195a4e970a7e30`. The research branch `research/ndl-volume9-fascicle-check` remains separate and unmerged; no PR was merged.

**Verified main head immediately before this manifest update:** `853b2d8f99345af476c5cf2683195a4e970a7e30`. The manifest update itself will create a new main commit; verify the live main SHA after the write.

Next task: establish the precise T01/T02 grid geometry from the original full-resolution spreads, create and label context-preserving single-cell crops, then transcribe only visually unambiguous cells. Keep all existing BaZi/Tong Shu date-separation safeguards unchanged.


### Frame 36 crop and heading review — 26 December 2026

A further visual review of the original 3000 × 2813 NDL frame `R0000036` and enlarged crops confirms the table orientation and ink treatment. The right-hand `時神從日干起者` table uses the `日干` key sequence; the red-ink selector heading is legible as `天乙貴人`. The facing `時神從日支起者` table's day-relation and opening time-god headings are also visible. The page edge and binding gutter must not be mistaken for table borders when mapping crop coordinates.

This resolves the preliminary visual reading of the red heading, but it does not validate any selector body value. Existing column zooms are not yet a complete one-cell-per-record evidence set with exact row/column assignment. No mapping cells were transcribed or approved, and independent second-reader confirmation remains pending. The updated worksheet is [TONGSHU-VOLUME9-HOURLY-TRANSCRIPTION-WORKSHEET.md](https://github.com/Bobbyteo/MyLuck/blob/main/TONGSHU-VOLUME9-HOURLY-TRANSCRIPTION-WORKSHEET.md), commit `d8c64e841f01f45b762b056a5faa8e2542f23ff9`.

Next: map exact ruled-grid pixel coordinates on frame 36, then create linked cell/context crops that preserve both row and column headings. Do not infer body values from familiar formulas. Zi-hour selector-date basis remains unresolved; hourly production signals remain disabled. No app code changed.


### Frame 36 T01 coordinate-mapping continuation — 26 December 2026

The original frame R0000036 (3000 × 2813) was re-extracted from the verified workflow #16 artifact and examined with source-pixel overlays. A first exploratory crop set was generated for the seven T01 selector headings across the ten 日干 keys, with separate key/header context. Review of its contact sheet showed that the approximate equal-height row bands and column boundaries do not yet isolate every entry unambiguously; the body layout cannot yet be treated as a simple ten-row ruled grid. These crops are exploratory only. **No selector mapping value was transcribed, inferred, or approved.**

The detailed worksheet records the approximate T01 table envelope, the exploratory crop result, and the corrected next procedure: refine actual text lanes/baselines against the 日干 key column, preserve row-key and selector-heading context, and mark any ambiguous assignment as disputed. Worksheet update commit: 3f6fb6c45456b99ecd3bdb68e635e05c2704e029.

No app code or production data changed. No PR was merged. Research branch remains separate and unmerged. The historical Volume 9 selector-date basis at Zi remains unresolved; all hourly production signals remain disabled. Verify the live main head after this checkpoint update.


### Frame 36 T01 provisional ruled-grid mapping — 26 December 2026

The original NDL frame R0000036 (3000 × 2813) was inspected at source-pixel level. A repeatable provisional crop grid was established: eight lanes (seven selector lanes plus the 日干 key lane) using approximate x boundaries 1560, 1690, 1810, 1940, 2070, 2195, 2325, 2450, 2585; ten row bands using y boundaries 1208 + 100n for n=0…10. An 80-crop contact sheet was visually reviewed. The rightmost key lane aligns with the ten stems 甲乙丙丁戊己庚辛壬癸, giving a usable row anchor. Some selector entries contain paired branch characters within a band. The grid and crops remain provisional; edge fragments and glyph-to-cell assignment still require refinement. No selector mapping values have been transcribed, inferred or approved.

Detailed coordinates and the crop-review qualification are recorded in TONGSHU-VOLUME9-HOURLY-TRANSCRIPTION-WORKSHEET.md, update commit c97adc5f2853957679f3dfaa9d0d70df1fe1b857. No application code or production data changed. No PR was merged. Research branch remains separate and unmerged. The historical Volume 9 selector-date basis at Zi remains unresolved; all hourly production signals remain disabled.


### T01/T02 crop-grid continuation — 26 December 2026

The high-resolution T01/T02 continuation generated and visually inspected an exploratory crop-probing set from NDL PID 2574123 frames 36–37: T01 has 70 selector crops plus 10 key-lane crops; T02 has 96 frame-36 crops and 120 frame-37 crops (including row-key crops). A CSV index records provisional source-pixel bounds and labels. These crops remain in the active research runtime only (/home/oai/v9_t01_t02_crops/) and are not committed to the repository.

T01's seven physical selector lanes and ten 日干 row-key anchors remain provisionally aligned. Some entries contain paired branch characters, and crop boundaries still need refinement. T02 frame 36 needs a better 日支 key-lane boundary; frame 37 has a more complex spread transition, with 司命 / 勾陳 near the binding and the remaining continuation headings on the facing page. The initial T02 frame-37 lane model is not accepted as a continuous grid. No T01/T02 mapping value has been transcribed, inferred or approved; independent second-reader review is pending.

Worksheet: https://github.com/Bobbyteo/MyLuck/blob/main/TONGSHU-VOLUME9-HOURLY-TRANSCRIPTION-WORKSHEET.md. This is research documentation only; no app code, production data, selector algorithm or production signal changed. No PR was merged. Historical Volume 9 selector-date basis at Zi remains unresolved.


### T01/T02 row-context crop pass — 28 December 2026

Reloaded and re-inspected the original 3000 × 2813 NDL PID 2574123 frames 36–37. Generated a 46-strip row-context crop set: 10 T01 stem-key rows; 12 T02 frame-36 branch-key rows; 12 T02 frame-37 right-page continuation rows; and 12 T02 frame-37 gutter-side 司命／勾陳 rows. Each strip pairs the heading band with its working row band; a CSV index records source-pixel coordinates. Sample strips were checked against the original full-spread images. The full-width strips supersede the earlier narrow exploratory cell crops for reading/navigation.

All crop row boundaries remain provisional evenly spaced divisions, not verified printed horizontal rules. Frame-37 司命／勾陳 key association is cross-frame and unconfirmed. The crop ZIP and CSV remain in the current research runtime and are not committed to GitHub. No selector values have been transcribed, inferred, or approved; independent second-reader review remains pending. No app code, production data, or selector algorithms changed. Historical Volume 9 selector-date basis at Zi remains unresolved; hourly production signals remain disabled.

Updated worksheet: https://github.com/Bobbyteo/MyLuck/blob/main/TONGSHU-VOLUME9-HOURLY-TRANSCRIPTION-WORKSHEET.md


### T01/T02 linked-cell evidence update — 28 December 2026

Generated a revised 286-card linked cell-evidence package from NDL PID 2574123 frames 36–37. Each card pairs selector heading, candidate body cell and row-key crop; a CSV index records source-pixel coordinates. Breakdown: T01 70; T02 frame 36 96; T02 frame 37 right-page 96; frame-37 gutter-side 司命／勾陳 24. The package is currently in the research runtime and is not committed to GitHub.

A frame-36 T02 coordinate error in the earlier 46-strip row-context package was found and corrected: the 日支 key lane is x=1308–1428, immediately to the right of 日建; the eight selector lanes occupy x=466–1308. The previous crop set placed the key crop one lane too far right. Use the revised 286-card package for cell-level review, not the earlier T02 frame-36 row-context key crops. Frame-37 gutter-side 司命／勾陳 key linkage remains cross-frame and unconfirmed.

A separate NLC OCR candidate table lists six T01 selector columns and omits the visibly printed NDL 天官貴人 column. It is structurally incomplete and cannot be aligned one-to-one with the NDL T01 layout; do not import its values. No selector mapping values have been approved or added to production. No application code or production data changed, no selector algorithm or fixture was created, and no PR was merged. Historical Volume 9 selector-date basis at Zi remains unresolved; hourly production signals remain disabled.

Updated worksheet: https://github.com/Bobbyteo/MyLuck/blob/main/TONGSHU-VOLUME9-HOURLY-TRANSCRIPTION-WORKSHEET.md


### T02 frame-36 linked-card coordinate correction — 28 December 2026

A second inspection found that the first linked-card draft omitted the leftmost T02 frame-36 selector lane. Correct source-pixel layout: eight selector lanes x=346–1308 (boundaries 346, 466, 586, 707, 828, 948, 1068, 1188, 1308), followed by the 日支 key lane x=1308–1428. The first selector is 明堂; the eighth is 日建. The prior linked-card draft starting at x=466 omitted 明堂 and shifted the headings; it is superseded.

The 286-card linked evidence ZIP has been regenerated with corrected coordinates. SHA-256: 83714ba86463f501785d9e617688b3190e8a2bfb2b7d2c5ac44ab298060fd9be. Breakdown: T01 70; T02 frame 36 96; T02 frame 37 right page 96; frame-37 gutter-side 司命／勾陳 24. This is a runtime-only research aid, not a GitHub artifact or approved transcription. Frame-37 gutter row-key association remains unconfirmed. The separate NLC OCR candidate omits the visible NDL 天官貴人 T01 column and must not be used as a complete transcription candidate. No selector values, algorithms or production data were approved or changed. No app code changed; no PR was merged. Historical selector-date basis at Zi remains unresolved.

Updated worksheet: https://github.com/Bobbyteo/MyLuck/blob/main/TONGSHU-VOLUME9-HOURLY-TRANSCRIPTION-WORKSHEET.md


### Frame-37 gutter linkage clarification — 28 December 2026

The T02 frame-37 gutter-side 司命／勾陳 candidate columns and the 日支 key lane are all in the same NDL frame R0000037, on opposite leaves of one photographed spread. Describe this as same-frame, cross-leaf/cross-gutter, not cross-frame. The row-key association remains provisional pending verification of row baselines/rules across the binding shadow. Latest regenerated 286-card ZIP SHA-256: bdc233bcc15fe5ffc6fcc1394bbfb1df00648614ad8f6e304b0c606749348ade; this supersedes earlier package hashes. No selector cell values were accepted.


## 28 December 2026 — Zi-hour selector-date decision and parallel research continuation

- User explicitly approved Option A: Volume 9 day-stem/day-branch hourly selectors use the BaZi effective date.
- Fixed convention: Zi is continuous 23:00–01:00; effective date changes at 23:00; 23:00–23:59 and 00:00–00:59 share one effective date and selector key.
- Preserve separate `civil_almanac_date` and `bazi_effective_date` fields. This is a MyLuck application decision, not a claim that the historical 1741 text has been proven to prescribe this modern mapping.
- The prior worksheet statements that selector-date basis is “unresolved” are superseded by the new dated decision section. No selector cell values have been approved; hourly production recommendations/signals remain disabled pending transcription and independent review.
- Parallel visual inspection reconfirmed the original NDL frame 36 T01/T02 spread and frame 37 T02 continuation plus adjacent T03/T04 material. The frame-37 gutter-side 司命／勾陳 columns remain provisional for row-key alignment; no mapping values were accepted.
- No application code or production data changed. No PR was merged. This work is on branch `research/zi-hour-selector-date-convention` pending review; main remains unchanged.
- Latest known main base before this branch: `efca510e555ee9621626a6192d43152e2d67c604`.


### Additional research progress — 28 December 2026

- Inspected the corrected linked-cell card for T01 row 甲 / selector 天官貴人. Candidate glyph is 酉 (high visual glyph confidence); row/cell assignment remains provisional and independent verification is pending. This is one candidate only; no production value accepted. The neighbouring 甲／日祿 crop was not transcribed due to glyph uncertainty.
- Re-inspected frame 37 in parallel: T03/T04 headings and their location beside T02 continuation are reconfirmed; no T03/T04 body entries transcribed. The frame-37 T02 gutter-side 勾陳／司命 row association remains provisional pending continuous baseline/rule confirmation across the binding shadow.
- User-approved selector-date convention is Option A: T01/T02 use the BaZi effective date. Historical notes saying “unresolved” are superseded by the dated decision, but must remain identifiable as prior status rather than silently rewritten.
- No application code, production dataset, or forecast logic changed. No hourly recommendation/signal enabled. No PR merged.


### Follow-up source-image review — 28 December 2026

- Re-opened the original 3000 × 2813 NDL frame R0000036 and visually reviewed the full T01 row 甲 across all seven selector lanes. The only cell recorded as a provisional candidate is 甲／天官貴人 = 酉 (frame R0000036, x=1925–2045, y=1208–1308). The remaining six row cells were inspected but not transcribed because their glyphs/assignments need more comparison; do not infer values.
- Re-opened frame R0000037 around gutter-side 勾陳／司命. Their entries are visible, but the day-branch key lane is on the far leaf and the binding shadow/leaf curvature prevents reliable horizontal row association. All 24 gutter cards remain provisional; no mapping values accepted.
- Reconfirmed adjacent Volume 9 headings 時神隨月將者, 四大吉時, 時神隨月將及日干支者, 貴登天門時. Heading inventory only; no body transcription or algorithm derived.
- The user's approved Option A remains fixed: T01/T02 selector keys use bazi_effective_date with Zi 23:00–01:00 continuous. No production hourly signals enabled.
- No app code or production data changed; no PR merged.


### Parallel research continuation — 28 December 2026 (later session)

- Reopened the revised linked evidence card for T01 row 甲 / 天官貴人: the glyph remains visually consistent with 酉, but is still a provisional first-reader candidate only; no accepted transcription. Reopened row 甲 / 路空: the mark is uncertain/multi-part and was not transcribed. The remaining five row-甲 cells also remain untranscribed.
- Located the adjacent NDL 1741 fascicle record [6], PID 2574124, with IIIF manifest https://dl.ndl.go.jp/api/iiif/2574124/manifest.json and PDM metadata. It is the next scan candidate for locating printed Volume 10 《宜忌》 and Volume 11 《用事》, but its printed juan contents and folio boundaries have **not** been visually confirmed. Do not equate fascicle [6] with printed 卷六 or assume which juan it contains.
- Secondary Siku Quanshu chapter text confirms the chapter labels 卷十《宜忌》 and 卷十一《用事》 and helps frame the research questions only. It is not a substitute for the selected 1741 Wuyingdian image witness; no rules were imported.
- Next: inspect PID 2574124's IIIF canvases, identify the printed title leaves and record NDL frame indices separately from printed folios; then begin Volume 10/11 page-level extraction and independent verification.
- No application code or production data changed; no PR merged; no hourly signals/recommendations enabled. Research remains on this branch.


### T01 row-甲 linked-card review extension — 28 December 2026

- Opened individual evidence cards for 五不遇時, 福星貴人, 喜神, 天乙貴人 and 日祿 in addition to the earlier 天官貴人 and 路空 reviews.
- The five additional marks are visible but were not read with sufficient certainty from the linked crops; all remain untranscribed. The 路空 mark also remains unresolved.
- The only candidate retained is 天官貴人 = 酉, still provisional and awaiting an independent second reader. No T01 row is considered transcribed or approved.
