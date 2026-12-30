# Tong Shu Primary-Source Transcription Ledger — Phase 1

**Status:** Research ledger only. No historical selector values in this document are approved for production use.

## Primary-source candidate and catalogue cross-check

- Work: `欽定協紀辨方書36卷`, compiled under imperial order by 清允祿等奉敕撰; publisher recorded as `内府刊朱墨套印`; publication date 乾隆6 / 1741.
- NDL master bibliographic record: PID `2609626`, call number `さ-88`, extent 15 fascicles. [NDL master record](https://ndlsearch.ndl.go.jp/en/books/R100000002-I000007567664).
- NDL digital part PID `2574123` is catalogued as fascicle `[5]`, not as a standalone record titled “Volume 9”. The Commons mirror of that exact NDL item describes a 111-page PDF (9,883 × 9,268 pixels), DOI `10.11501/2574123`. [NDL item mirror and scan metadata](https://commons.wikimedia.org/wiki/File:NDL2574123_%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B836%E5%8D%B7.(5).pdf).
- Independent bibliographic breakdown: CiNii records Volume 9 as `立成`, Volume 10 as `宜忌`, and Volume 11 as `用事`. [CiNii bibliographic record](https://ci.nii.ac.jp/ncid/BA81953529).
- **Correction to earlier working note:** the 105-page extent and direct PID-to-Volume-9 label were not adequately supported. The verified mirror for PID 2574123 reports 111 PDF pages and fascicle [5]. The exact mapping of the Volume 9 opening/closing pages within that fascicle still requires visual confirmation against the scan. Do not cite PID 2574123 alone as proof that every frame in it belongs to Volume 9.
- Earlier working image references to frames 35–39 (previously noted as 3000 × 2813) remain provisional and must be reconciled to the NDL IIIF canvas/frame identifiers and the PDF page sequence before transcription. Until that reconciliation is complete, do not call these confirmed NDL frame numbers or assume the PDF and IIIF page indices are identical.
- NDL catalogue records for this work describe online access; the master record identifies the 1741 edition. The NDL rights metadata and the Commons public-domain scan assessment are useful evidence, but they do **not** replace a jurisdiction-specific review of redistribution, commercial bundling, OCR reuse, or any modern transcription/data source. Do not package scans or OCR until that review is recorded.

## Known structural observations (not transcribed values)

- Volume 9 contains selector/table material relevant to hourly selection.
- Preliminary table-family labels include T01 (day-stem family) and T02 (day-branch family); the full sequence and exact headings need a second reader.
- The visible NDL table includes a `天官貴人` column that is absent from the candidate NLC OCR text. The OCR candidate is therefore structurally incomplete and must not be treated as a complete transcription.
- No mapping cell values are approved in this ledger.
- No hourly recommendation or signal is enabled in the production app.
- The approved application selector-date convention for the Volume 9 prototype is BaZi effective date (Option A). This is an app convention for testing, not proof of historical source practice.

## Per-frame work ledger

| Candidate PDF/IIIF page (provisional) | Image/scan verified | Heading transcription | Table structure | Cell transcription | Second reader | Rights status | Production approval |
|---|---|---|---|---|---|---|---|
| 35 | Pending re-check | Pending | Pending | Not started | Pending | Pending | Not approved |
| 36 | Pending re-check | Pending | Pending | Not started | Pending | Pending | Not approved |
| 37 | Pending re-check | Pending | Pending | Not started | Pending | Pending | Not approved |
| 38 | Pending re-check | Pending | Pending | Not started | Pending | Pending | Not approved |
| 39 | Pending re-check | Pending | Pending | Not started | Pending | Pending | Not approved |

## Required transcription protocol

1. Preserve the original Chinese characters exactly as printed, including variants, traditional forms, punctuation and column order.
2. Record each source cell by NDL PID, frame number, image coordinates/crop identifier, table family, row key and column key.
3. Keep diplomatic transcription separate from normalized machine-readable values. Never overwrite the diplomatic form.
4. Mark uncertain/illegible characters explicitly; do not silently infer them from an OCR candidate or neighbouring table.
5. Record OCR as a discovery aid only, with engine/version and confidence if known. Compare every cell to the scan.
6. Have a second reader independently transcribe the same rows before reconciliation. Keep both readings and the adjudication record.
7. Check all cross-volume references (Volumes 9, 10 and 11) and document edition differences.
8. Obtain and record rights/permission status before distributing source-derived content or shipping it in the application.
9. Create deterministic fixtures only after transcription and independent verification. A fixture must include exact source locator and expected selector key/value.
10. Keep the production selector disabled until date semantics, rights, full table structure and tests are approved.

## Required cell-level schema

Every future cell record should include:

- `source_pid`, `frame_id`, `crop_id`, `volume`, `table_family`.
- `row_key_diplomatic`, `column_key_diplomatic`, `cell_text_diplomatic`.
- `normalized_row_key`, `normalized_column_key`, `normalized_value` (only after review).
- `transcriber_1`, `transcriber_2`, `adjudication_note`, `uncertainty`.
- `edition_or_variant_note`, `rights_status`, `approved_for_production`.

## Outstanding work

- Re-open frames 35–39 at full resolution and record precise frame-level citations/crops.
- Confirm table headings and all columns, including `天官貴人`.
- Collate relevant Volumes 10 and 11 and check cross-references/variant editions.
- Complete cell-by-cell transcription and independent second-reader verification.
- Resolve whether the historical source's selector basis is civil date, BaZi effective date or another stated key. Do not infer from the app's Option A convention.
- Complete rights review and deterministic selector fixtures.


## 30 December 2026 — dedicated Volume 9 scan identified

A more direct high-resolution scan has now been identified in the same NDL 1741 edition:

- NDL digital part PID 2574127, explicitly named 欽定協紀辨方書36卷.(9).pdf by the Commons mirror; 105 PDF pages; 10,014 × 9,093 pixels; DOI 10.11501/2574127.
- The adjacent dedicated scans are PID 2574128 for printed Volume 10 and PID 2574129 for printed Volume 11. These align with the separate Volume 10/11 scan references already recorded in the Volume 11 audit.
- Commons category metadata lists PIDs 2574119–2574133 as the numbered parts of the same NDL work. CiNii independently identifies Volume 9 as 立成, Volume 10 as 宜忌 and Volume 11 as 用事.

This improves source selection but does not yet prove the PDF page number for every internal table or its printed folio. Use NDL PID 2574127 as the direct Volume 9 scan candidate for the next visual collation. The older PID 2574123 is fascicle [5] (111 pages), not the dedicated Volume 9 scan. Earlier exploratory frames 35–39 and crops from PID 2574123 must not be silently relabelled as frames/pages from PID 2574127. Re-open the dedicated scan, create a new page/frame register and independently verify the table headings and columns before transcribing any cells.

Sources:
- NDL scan catalogue mirror: https://commons.wikimedia.org/wiki/Category:%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B8
- CiNii volume structure: https://ci.nii.ac.jp/ncid/BA81953529
- NDL master record: https://ndlsearch.ndl.go.jp/en/books/R100000002-I000007567664

No selector cell values are approved; no production hourly recommendations are enabled.


## 30 December 2026 — scan rights metadata located

The dedicated Volume 9 scan file page for NDL PID 2574127 explicitly records:
- Volume: [9]; Volume Transcription InfoField: 9.
- Publisher: 内府刊朱墨套印; publication date 1741 (乾隆6).
- Source DOI: 10.11501/2574127; NDLBibID 000007567664.
- Original PDF: 105 pages, 10,014 × 9,093 pixels, 273.19 MB.
- Wikimedia Commons applies PD-Japan and PD-scan (PD-Japan) tags and describes the file as a mechanical scan of a public-domain original.

This is strong evidence that the historical work and the scan are public domain under the source-country rationale used by Commons. It is not a blanket legal opinion for every target distribution jurisdiction. Before bundling any facsimile images in the product, record the applicable jurisdiction/licence review. The app may instead store only a newly transcribed rule dataset with source citations and provenance, subject to the same underlying public-domain assessment.

The Commons file metadata is at:
https://commons.wikimedia.org/wiki/File:NDL2574127_%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B836%E5%8D%B7.(9).pdf

The scan is now identified and its rights metadata is located; internal page/frame mapping and visual collation remain blocked because the full 273 MB PDF and subsequent page thumbnails are not accessible through the current research interface. Do not infer page numbers from the older PID 2574123 crop set.
