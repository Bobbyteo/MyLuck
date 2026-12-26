#!/usr/bin/env python3
"""Probe NDL Next Digital Library metadata/OCR for a reviewed candidate PID.

Research aid only. OCR and inferred reading order are fallible; verify every
candidate character and selector against the corresponding original scan.
No OCR result is a My Luck Forecast rule until separately transcribed,
reuse-reviewed, and independently checked.
"""
from __future__ import annotations

import argparse
import csv
import json
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

BASE = "https://lab.ndl.go.jp/dl/api"
CANDIDATE_PIDS = {"2574121", "2574122", "2574123", "2574127", "2574128", "2574129", "2574130"}


def fetch_bytes(url: str) -> bytes:
    request = Request(url, headers={"User-Agent": "MyLuckForecast-Research/1.0"})
    with urlopen(request, timeout=90) as response:
        return response.read()


def save_json(url: str, destination: Path) -> object:
    payload = json.loads(fetch_bytes(url).decode("utf-8"))
    destination.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return payload


def extract_records(payload: object) -> list[dict]:
    if isinstance(payload, list):
        return [item if isinstance(item, dict) else {"value": item} for item in payload]
    if isinstance(payload, dict):
        for key in ("list", "pages", "items", "data"):
            value = payload.get(key)
            if isinstance(value, list):
                return [item if isinstance(item, dict) else {"value": item} for item in value]
        return [payload]
    return [{"value": payload}]


def build_page_search_url(pid: str, term: str, size: int = 100) -> str:
    from urllib.parse import urlencode

    query = urlencode({"f-book": pid, "q-contents": term, "size": size})
    return f"{BASE}/page/search?{query}"


def probe(pid: str, output: Path, pages: list[int], search_terms: list[str], metadata_only: bool, skip_ocr: bool) -> None:
    if pid not in CANDIDATE_PIDS:
        raise SystemExit(
            f"PID {pid} is not in the reviewed candidate set: {sorted(CANDIDATE_PIDS)}"
        )
    output.mkdir(parents=True, exist_ok=True)
    print(
        "RESEARCH USE ONLY: confirm NDL terms before commercial or continuous "
        "API use; do not integrate this probe into the app."
    )
    print(f"Fetching NDL metadata for PID {pid}...")
    metadata = save_json(f"{BASE}/book/{pid}", output / f"{pid}-metadata.json")
    print(f"Saved metadata response to {output / f'{pid}-metadata.json'}")
    if metadata_only:
        print("Metadata-only mode: skipping OCR and page requests.")
        return

    for index, term in enumerate(search_terms, start=1):
        time.sleep(1.0)
        search_url = build_page_search_url(pid, term)
        try:
            save_json(search_url, output / f"{pid}-search-{index}.json")
            print(f"Saved page-search results for {term!r}.")
        except (HTTPError, URLError, TimeoutError, json.JSONDecodeError) as exc:
            (output / f"{pid}-search-{index}-unavailable.txt").write_text(
                f"Page search failed: {type(exc).__name__}: {exc}\\n",
                encoding="utf-8",
            )
            print(f"Page search unavailable for {term!r}: {exc}")

    payload = None
    if not skip_ocr:
        time.sleep(1.0)
        print(f"Fetching NDL OCR JSON for PID {pid}...")
        try:
            payload = save_json(
                f"{BASE}/book/fulltext-json/{pid}",
                output / f"{pid}-fulltext.json",
            )
        except (HTTPError, URLError, TimeoutError, json.JSONDecodeError) as exc:
            (output / f"{pid}-fulltext-unavailable.txt").write_text(
                f"OCR retrieval failed: {type(exc).__name__}: {exc}\\n"
                "Check NDL API eligibility, PID mapping and current service status.\\n",
                encoding="utf-8",
            )
            print(f"OCR unavailable for {pid}: {exc}")
    if payload is not None:
        records = extract_records(payload)
        csv_path = output / f"{pid}-ocr-review.csv"
        with csv_path.open("w", encoding="utf-8-sig", newline="") as stream:
            writer = csv.DictWriter(
                stream,
                fieldnames=[
                    "record_index",
                    "page_number",
                    "contents",
                    "coordjson_json",
                    "raw_record_json",
                ],
            )
            writer.writeheader()
            for index, record in enumerate(records, start=1):
                writer.writerow(
                    {
                        "record_index": index,
                        "page_number": (
                            record.get("page")
                            or record.get("page_number")
                            or record.get("frame")
                            or ""
                        ),
                        "contents": record.get("contents") or record.get("text") or "",
                        "coordjson_json": (
                            json.dumps(record.get("coordjson"), ensure_ascii=False)
                            if record.get("coordjson") is not None
                            else ""
                        ),
                        "raw_record_json": json.dumps(record, ensure_ascii=False),
                    }
                )
        print(f"Wrote {len(records)} OCR records to {csv_path}")

    for page in pages:
        if page < 1:
            raise SystemExit("Page numbers must be positive integers.")
        time.sleep(1.0)
        url = f"{BASE}/page/layout/{pid}_{page}"
        try:
            layout_bytes = fetch_bytes(url)
            (output / f"{pid}-page-{page}-layout.xml").write_bytes(layout_bytes)
            print(f"Saved structured OCR layout for page {page}")
        except (HTTPError, URLError, TimeoutError) as exc:
            (output / f"{pid}-page-{page}-layout-unavailable.txt").write_text(
                f"Page layout retrieval failed: {type(exc).__name__}: {exc}\n",
                encoding="utf-8",
            )
            print(f"Page layout unavailable for page {page}: {exc}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pid", required=True, choices=sorted(CANDIDATE_PIDS))
    parser.add_argument("--output", type=Path, default=Path("ndl_ocr_research"))
    parser.add_argument("--page", type=int, action="append", default=[])
    parser.add_argument("--search-term", action="append", default=[], help="Search OCR within the selected book; repeat for multiple terms.")
    parser.add_argument("--metadata-only", action="store_true", help="Fetch only catalogue metadata to confirm PID/title/volume.")
    parser.add_argument("--skip-ocr", action="store_true", help="Skip full-book OCR; page search/layout requests may still run.")
    args = parser.parse_args()
    probe(args.pid, args.output, args.page, args.search_term, args.metadata_only, args.skip_ocr)


if __name__ == "__main__":
    main()
