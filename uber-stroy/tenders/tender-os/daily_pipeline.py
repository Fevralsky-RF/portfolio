"""Daily market-wide intake -> canonical dedup -> configurable business filters.
Reads a provider's JSON export; does not claim to fetch the entire market.
"""
import json
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
from screener import screen

MOSCOW = ZoneInfo("Europe/Moscow")

def normalize_law(value):
    s = str(value or "").lower().replace(" ", "").replace("федеральныйзакон", "")
    if "223" in s:
        return "223-ФЗ"
    if "44" in s:
        return "44-ФЗ"
    if "615" in s:
        return "615-ПП"
    return "UNKNOWN"

def canonical_key(t):
    # The procurement registry number is global across provider exports.
    number = str(t.get("registry_number") or t.get("purchase_number") or "").strip()
    if number:
        return "registry:" + number
    source, ident = str(t.get("source") or ""), str(t.get("id") or "")
    return "source:" + source + ":" + ident if source and ident else None

def run(records, rules, day=None):
    if day is None:
        day = datetime.now(MOSCOW).date().isoformat()
    raw = len(records)
    selected = {}
    unknown_id = 0
    for t in records:
        key = canonical_key(t)
        if key is None:
            unknown_id += 1
            continue
        selected[key] = t  # latest snapshot in provider order
    matched, review, rejected = [], [], []
    laws = Counter()
    for key, t in selected.items():
        law = normalize_law(t.get("law"))
        laws[law] += 1
        # Law is a downstream business filter, not an ingestion restriction.
        allowed = rules.get("allowed_laws", ["44-ФЗ"])
        if allowed and law not in allowed:
            rejected.append({"key": key, "reason": "law_not_selected", "law": law})
            continue
        result = screen(t, rules)
        item = {"key": key, "law": law, "tender": t, "screening": result}
        if result["decision"] == "SHORTLIST":
            matched.append(item)
        elif result["decision"] == "REVIEW":
            review.append(item)
        else:
            rejected.append({"key": key, "reason": ",".join(result["reasons"]), "law": law})
    return {
        "day_moscow": day,
        "scope": "provider_records_supplied_not_verified_market_coverage",
        "raw_records": raw,
        "unique_records": len(selected),
        "missing_identity": unknown_id,
        "laws_in_intake": dict(laws),
        "matched": len(matched),
        "needs_review": len(review),
        "rejected": len(rejected),
        "shortlist": matched,
        "review_queue": review,
        "rejection_reasons": dict(Counter(r["reason"] for r in rejected)),
    }

if __name__ == "__main__":
    if len(sys.argv) not in (3, 4):
        raise SystemExit("Usage: python daily_pipeline.py tenders.json rules.json [report.json]")
    records = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    rules = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
    result = run(records, rules)
    report = json.dumps(result, ensure_ascii=False, indent=2)
    if len(sys.argv) == 4:
        Path(sys.argv[3]).write_text(report, encoding="utf-8")
    else:
        print(report)
