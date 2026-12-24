# NDL primary-source OCR research helper

This folder contains a **research-only** helper for locating and reviewing the National Diet Library (NDL) OCR associated with candidate scans of the 1741 《欽定協紀辨方書》.

## Candidate NDL PIDs

| PID | Catalogue volume | Historical section | Wikimedia scan file |
|---|---:|---|---|
| 2574127 | 9 | 《立成》 | NDL2574127 |
| 2574128 | 10 | 《宜忌》 | NDL2574128 |
| 2574129 | 11 | 《用事》 | NDL2574129 |

The PID-to-volume mapping and OCR API availability must be checked from the metadata response before using any returned text. The helper restricts requests to these three candidate PIDs, but it does not assume that the API will return OCR for all of them.

## Usage

Requires Python 3.10+ and internet access:

```powershell
python research/ndl_ocr_probe.py --pid 2574129 --output ndl_ocr_research --page 1 --page 2
```

It saves:
- NDL book metadata JSON;
- full-book OCR JSON, if available;
- a CSV review sheet with page identifiers, OCR text, coordinate JSON and raw record JSON;
- selected page-layout XML files, if available.

The `--page` values refer to the NDL API's page/frame index, **not** the PDF page number in the Wikimedia scan. Keep those identifiers separate in the transcription register.

## Mandatory research safeguards

1. OCR and inferred reading order are machine-generated and may be wrong. Confirm every character, selector and exception visually against the original scan.
2. The helper does not transcribe, import or enable any Tong Shu rule.
3. No rule becomes forecast-eligible until source edition, printed folio, scan page, rights/reuse status, second-person transcription review and independent fixtures are recorded.
4. The fixed My Luck Forecast Zi-hour convention remains mandatory: one continuous 子时 from 23:00 to 01:00, with the effective BaZi day rolling at 23:00. Any source that splits Zi or uses a midnight effective-day rollover is excluded.
5. NDL's terms say API use may be freely available without application except for commercial and continuous use; obtain NDL's permission/clarification before either. Do not integrate this helper or API calls into the product.
6. Record NDL as the source of the machine-generated OCR/layout and clearly document any corrections made to it.

Official NDL documentation:
- API specification: https://lab.ndl.go.jp/service/tsugidigi/apiinfo/
- English service and terms: https://lab.ndl.go.jp/service/tsugidigi/tsugidigi_en/
- Structured XML announcement (26 August 2025): https://lab.ndl.go.jp/news/2025/2025-08-26/

## Targeted discovery modes

Confirm each NDL PID independently without downloading a large OCR file:

```powershell
python research/ndl_ocr_probe.py --pid 2574127 --metadata-only
python research/ndl_ocr_probe.py --pid 2574128 --metadata-only
python research/ndl_ocr_probe.py --pid 2574129 --metadata-only
```

Search within a volume for likely headings or table terms before downloading the complete OCR:

```powershell
python research/ndl_ocr_probe.py --pid 2574127 --skip-ocr --search-term "貴登天門" --search-term "四大吉時"
python research/ndl_ocr_probe.py --pid 2574128 --skip-ocr --search-term "宜忌" --search-term "吉凶相抵"
python research/ndl_ocr_probe.py --pid 2574129 --skip-ocr --search-term "用事" --search-term "開市"
```

The page-search API returns candidate page/frame hits and snippets. Treat search hits as navigation aids only. Verify the original scan image and record NDL frame, Commons PDF page and printed folio as separate identifiers.

## NDL endpoint behaviour and test coverage

The official API specification documents Book metadata, full-text OCR JSON, and Page search separately. The helper mirrors those distinct endpoints. Page-layout XML is experimental and should not be treated as reliable reading order.

The repository's offline tests verify URL construction, JSON record normalization, metadata-only mode, targeted page-search mode and candidate-PID allowlisting. They do **not** make live network requests; live NDL API availability remains to be checked when the research helper is run manually.
