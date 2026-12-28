# MyLuck continuation checkpoint — 28 December 2026

Repository: https://github.com/Bobbyteo/MyLuck  
Research branch: `research/zi-hour-selector-date-convention`

## New Volume 10/11 scan-access lead

The NDL catalogue record for PID `2574124` confirms this is the 1741 (乾隆6) NDL digital item [6] of 欽定協紀辨方書36卷. The record identifies the IIIF manifest as:

`https://dl.ndl.go.jp/api/iiif/2574124/manifest.json`

It reports internet-public access and PDM rights metadata. Catalogue item [6] is a physical fascicle identifier, not a printed juan number. The printed contents of this scan have **not** yet been visually confirmed.

A Wikimedia Commons file page was located for a PDF copy of this same NDL item:
- File page: https://commons.wikimedia.org/wiki/File:NDL2574124_%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B836%E5%8D%B7.(6).pdf
- Commons page metadata identifies NDL DOI `10.11501/2574124`, 1741 publication date, 101 PDF pages, 9,860 × 9,225 px original PDF, and public-domain scan status.
- The Commons file page is a promising alternate access route, but the original PDF endpoint could not be opened by the current web viewer or downloaded into the current runtime. No PDF page has been visually inspected from this copy.

Official references:
- NDL catalogue: https://ndlsearch.ndl.go.jp/books/R100000039-I2574124
- NDL IIIF manifest: https://dl.ndl.go.jp/api/iiif/2574124/manifest.json
- NDL IIIF interface documentation: https://dl.ndl.go.jp/static/files/IIIF_interface_En.pdf

## Evidence status and next steps

1. Treat PID 2574124 as the next scan candidate only. Do not label any page as printed Volume 10 《宜忌》 or Volume 11 《用事》 until the title leaves and boundaries are visually inspected.
2. Keep NDL canvas/frame index, PDF page number, printed juan and printed folio as separate identifiers.
3. Retry retrieval through an IIIF-capable client or an accessible Commons page-rendering route. If successful, inspect the full 101-page PDF for printed juan title leaves, then map the exact opening/ending pages for Volumes 10 and 11.
4. Keep the Siku Quanshu text as a comparison witness only; do not import its rules or values into the 1741 image transcription.
5. Continue Volume 9 T01/T02 work independently. The sole row-甲 T01 candidate remains 天官貴人=酉, provisional and pending independent verification. The other six row-甲 cells remain untranscribed. T02 frame-37 gutter key alignment remains unconfirmed.
6. User-approved Volume 9 selector-date rule remains Option A: day-stem/day-branch hourly selector lookups use `bazi_effective_date`; retain `civil_almanac_date` separately. This is a MyLuck implementation convention, not a historical-source claim.
7. No mapping values, production hourly signals, scores or recommendations are enabled. No app code or production data changed in this continuation.

## Phase 1 release boundary

Phase 1 remains BaZi + Tong Shu only. Windows installable release first; iOS follows after Windows Phase 1 is usable. Zi Wei Dou Shu remains Phase 3. Existing Windows CI #98 is a successful development build, not final release acceptance. No PR merge is authorised by this note.
