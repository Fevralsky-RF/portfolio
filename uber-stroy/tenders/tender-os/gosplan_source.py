"""Independently authored GosPlan v2 adapter. Standard library only.

Requires a live network environment. No claim of complete market coverage:
API page ceiling may truncate dense days; incomplete slices fail closed.
"""
import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import date, timedelta

TEST_BASE = "https://v2test.gosplan.info"
PROD_BASE = "https://v2.gosplan.info"

class SourceError(RuntimeError):
    pass

class CoverageError(SourceError):
    pass

def normalize_purchase(row):
    number = str(row.get("purchase_number") or "").strip()
    if not number:
        raise SourceError("purchase_number missing")
    amount = row.get("max_price")
    if amount is None:
        amount = row.get("price")
    return {
        "id": number, "registry_number": number, "source": "gosplan_v2",
        "law": "44-ФЗ", "title": row.get("name") or row.get("purchase_name") or row.get("subject") or "",
        "price_rub": amount, "region": str(row.get("region_name") or row.get("region") or ""),
        "deadline": row.get("collecting_finished_at") or row.get("collecting_end"),
        "published_at": row.get("published_at"),
        "source_url": "https://zakupki.gov.ru/epz/order/notice/ea20/view/common-info.html?regNumber=" + urllib.parse.quote(number),
        "provider_payload": row,
    }

def fetch_page(base, api_key, day, skip, limit=100, timeout=30, opener=None):
    if base not in (TEST_BASE, PROD_BASE):
        raise SourceError("Unknown API host")
    if not 0 <= skip <= 1000 or not 1 <= limit <= 100:
        raise ValueError("Invalid GosPlan pagination")
    params = urllib.parse.urlencode({
        "published_after": day.isoformat(),
        "published_before": (day + timedelta(days=1)).isoformat(),
        "sort": "published_at_desc", "limit": limit, "skip": skip,
    })
    url = base + "/fz44/purchases?" + params
    headers = {"Accept": "application/json", "User-Agent": "UberStroyTenderOS/0.1"}
    if api_key:
        headers["apikey"] = api_key
    req = urllib.request.Request(url, headers=headers)
    opener = opener or urllib.request.urlopen
    try:
        with opener(req, timeout=timeout) as response:
            data = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        raise SourceError("GosPlan HTTP " + str(e.code)) from e
    except (urllib.error.URLError, TimeoutError, ValueError) as e:
        raise SourceError("GosPlan request or JSON failure: " + str(e)) from e
    if not isinstance(data, list):
        raise SourceError("Unexpected GosPlan response shape: expected list")
    return data

def collect_day(day, base=TEST_BASE, api_key=None, request_interval=6.1, fetcher=fetch_page):
    """Fetch one Moscow publication day. Fail closed if max skip may truncate results."""
    if isinstance(day, str):
        day = date.fromisoformat(day)
    if base == PROD_BASE and not (api_key or os.getenv("GOSPLAN_API_KEY")):
        raise SourceError("Production requires GOSPLAN_API_KEY")
    api_key = api_key or os.getenv("GOSPLAN_API_KEY")
    records, seen = [], set()
    for skip in range(0, 1001, 100):
        if skip and request_interval:
            time.sleep(request_interval)
        page = fetcher(base, api_key, day, skip)
        for raw in page:
            record = normalize_purchase(raw)
            if record["id"] not in seen:
                records.append(record)
                seen.add(record["id"])
        if len(page) < 100:
            return {"records": records, "coverage": {"status": "page_complete", "pages": skip // 100 + 1,
                    "unique": len(records), "publication_day": day.isoformat()}}
    raise CoverageError("Reached GosPlan skip=1000 ceiling: day may be truncated; partition by region or another axis")

if __name__ == "__main__":
    import argparse
    from pathlib import Path
    p = argparse.ArgumentParser()
    p.add_argument("--day", required=True, help="YYYY-MM-DD")
    p.add_argument("--output", required=True)
    p.add_argument("--production", action="store_true")
    args = p.parse_args()
    result = collect_day(args.day, base=PROD_BASE if args.production else TEST_BASE,
                         request_interval=0.5 if args.production else 6.1)
    Path(args.output).write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(result["coverage"], ensure_ascii=False))
