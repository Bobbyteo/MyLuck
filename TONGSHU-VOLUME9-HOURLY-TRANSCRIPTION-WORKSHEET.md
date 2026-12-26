# Volume 9 hourly-selector diplomatic transcription worksheet

Status: **working template — no selector cells approved**  
Prepared: 26 December 2026  
Primary witness: 《欽定協紀辨方書》 printed 卷九《立成》, NDL PID `2574123`  
IIIF manifest: https://www.dl.ndl.go.jp/api/iiif/2574123/manifest.json  
Edition: 1741 Wuyingdian imprint  
Image artifact: workflow #16 https://github.com/Bobbyteo/MyLuck/actions/runs/51924680817  
Artifact ID: `17902822174`; SHA-256: `99e4eeea1d02a595ebc7d792c1f3ab573ce39644f5bbc38ea50b56e26e51e6a9`

## Source-image register

| NDL frame | Image file | Resolution | Visible section / locator | Printed folio |
|---|---|---:|---|---|
| R0000035 | R0000035-3000.jpg | 3000 × 2813 | Seasonal-day selectors; beginning of 時神從日干起者 | Not confidently legible |
| R0000036 | R0000036-3000.jpg | 3000 × 2813 | Day-stem and day-branch selector columns | Not confidently legible |
| R0000037 | R0000037-3000.jpg | 3000 × 2813 | Day-branch continuation; 月將 selectors; 四大吉時; 貴登天門時 | Not confidently legible |
| R0000038 | R0000038-3000.jpg | 3000 × 2813 | 九醜 table | Not confidently legible |
| R0000039 | R0000039-3000.jpg | 3000 × 2813 | 時神隨日六旬者; explanatory 宜忌 text | Not confidently legible |

**Numbering rule:** NDL frame numbers are image identifiers, not printed folio numbers. Leave the printed-folio field blank unless a folio is independently visible and verified on the original page.

## Selector-family register

| Table ID | Source heading / visible label | Primary frame(s) | Expected input family | Transcription status |
|---|---|---|---|---|
| V9-T01 | 時神從日干起者 | 35–36 | 日干 | Headings located; cells not transcribed |
| V9-T02 | 時神從日支起者 | 36–37 | 日支 | Headings located; cells not transcribed |
| V9-T03 | 時神隨月將者 / 四大吉時 | 37 | 月將 | Headings located; cells not transcribed |
| V9-T04 | 時神隨月將及日干支者 / 貴登天門時 | 37 | 月將 + 日干支 | Headings located; cells not transcribed |
| V9-T05 | 九醜 | 38 | To be established from full table and explanatory text | Section located; cells not transcribed |
| V9-T06 | 時神隨日六旬者 | 39 | 六旬 / sexagenary-cycle position | Heading located; cells not transcribed |

## Diplomatic transcription ledger

Create one row for **each individual source cell**. Do not combine multiple characters or cells into a derived rule. Preserve original traditional characters and punctuation/spacing where visible.

| Field | Required content |
|---|---|
| cell_id | Stable identifier, e.g. V9-T01-R01-C01 |
| table_id | One of V9-T01 … V9-T06 |
| source_heading | Exact printed heading |
| ndl_pid | 2574123 |
| iiif_frame | Exact frame, e.g. R0000036 |
| image_crop | Crop filename or coordinate rectangle |
| printed_folio | Only if independently legible; otherwise blank |
| row_header | Verbatim source row label |
| column_header | Verbatim source column label |
| cell_text | Verbatim characters in the cell; no normalisation |
| reading_direction | Describe observed row/column and reading order |
| uncertainty | Character-level uncertainty and alternative readings |
| siku_witness_text | Separate comparison reading; never overwrite primary reading |
| variant_note | Explain any disagreement between witnesses |
| transcriber | Person who made the first transcription |
| verifier | Independent second reader |
| verification_status | pending / agreed / disputed / illegible |
| evidence_note | Image crop and rationale supporting the reading |

## Transcription controls

1. Transcribe directly from the 1741 NDL scan first. The Siku Quanshu witness is a comparison aid, not a replacement for the primary reading.
2. Keep every source cell independent. Do not infer missing characters from a pattern or neighbouring row.
3. Record uncertain characters explicitly (for example, `[字?]`) and preserve alternate readings in the uncertainty field.
4. A second reader must compare each cell against the original image independently. Resolve disagreements in a separate note; do not silently overwrite.
5. Only after transcription and verification should a separate rules worksheet derive selector algorithms and test fixtures.
6. The historical date basis for the 日干 / 日支 inputs at 23:00–00:59 remains **unresolved**. Do not populate a date-basis field by assuming the BaZi effective day.
7. No hourly selector values, production rules, activity recommendations, auspicious-hour labels or forecast signals are approved by this worksheet.

## First transcription batch

Start with V9-T01 and V9-T02 on frames 35–37. Before entering cell values, create tightly bounded crops for each complete table, including all row/column headings and table borders. Record the crop coordinates in the ledger. Then proceed to V9-T03–V9-T06.

## Review status

- Primary scan identity: verified from printed title page, 卷九《立成》.
- Hourly selector page locations: visually located.
- High-resolution frames 35–39: retrieved and visually inspected.
- Printed folio numbers: not yet established.
- Cell transcription: not started / none approved.
- Independent verification: pending.
- Zi-hour selector date basis: unresolved.
- Production hourly rules/signals: disabled.
