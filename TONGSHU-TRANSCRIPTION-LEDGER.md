# Tong Shu Primary-Source Transcription Ledger — Phase 1

**Status:** Research ledger only. No historical selector values in this document are approved for production use.

## Primary-source candidate

- Collection: National Diet Library (NDL) digital collection.
- PID: `2574123`.
- Title/catalogue label: `欽定協紀辨方書卷九` / `立成`.
- Extent: 105 digital pages/frames in the currently reviewed item.
- Working high-resolution source frames: 35–39 (3000 × 2813).
- Printed folio numbering: not yet confidently legible; use NDL frame identifiers until independently confirmed.
- Source identity is recorded for research. Rights/permission for reproduction, OCR reuse, transcription, distribution and commercial use remain to be checked separately.

## Known structural observations (not transcribed values)

- Volume 9 contains selector/table material relevant to hourly selection.
- Preliminary table-family labels include T01 (day-stem family) and T02 (day-branch family); the full sequence and exact headings need a second reader.
- The visible NDL table includes a `天官貴人` column that is absent from the candidate NLC OCR text. The OCR candidate is therefore structurally incomplete and must not be treated as a complete transcription.
- No mapping cell values are approved in this ledger.
- No hourly recommendation or signal is enabled in the production app.
- The approved application selector-date convention for the Volume 9 prototype is BaZi effective date (Option A). This is an app convention for testing, not proof of historical source practice.

## Per-frame work ledger

| NDL frame | Image/scan verified | Heading transcription | Table structure | Cell transcription | Second reader | Rights status | Production approval |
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
