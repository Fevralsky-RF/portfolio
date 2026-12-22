"""Tender discovery screening. Conservative, deterministic, no AI calls."""
import json
import re
import sys
from pathlib import Path

DEFAULT = {
    "min_price_rub": 100000,
    "max_price_rub": 5000000,
    "regions": ["нижегородская", "нижний новгород", "бор", "дзержинск"],
    "include": ["ремонт", "кровл", "фасад", "уборк", "снег", "монтаж", "мебел", "обслуживан", "герметизац", "пол"],
    "exclude": ["строительство атомной", "вооружени", "лицензия фсб"],
}

def screen(tender, rules=None):
    rules = {**DEFAULT, **(rules or {})}
    required = ("id", "title", "price_rub", "region", "source_url")
    missing = [k for k in required if k not in tender or tender[k] in (None, "")]
    if missing:
        return {"id": tender.get("id"), "decision": "REVIEW", "reasons": ["missing:" + ",".join(missing)]}
    try:
        price = float(tender["price_rub"])
    except (ValueError, TypeError):
        return {"id": tender["id"], "decision": "REVIEW", "reasons": ["invalid_price"]}
    if price <= 0:
        return {"id": tender["id"], "decision": "REVIEW", "reasons": ["invalid_price"]}
    title = re.sub(r"\\s+", " ", str(tender["title"]).lower())
    region = str(tender["region"]).lower()
    reasons = []
    if not rules["min_price_rub"] <= price <= rules["max_price_rub"]:
        reasons.append("price_outside_target")
    if rules["regions"] and not any(r in region for r in rules["regions"]):
        reasons.append("region_outside_target")
    if any(w in title for w in rules["exclude"]):
        reasons.append("excluded_keyword")
    if not any(w in title for w in rules["include"]):
        reasons.append("no_target_keyword")
    if tender.get("deadline") in (None, ""):
        reasons.append("deadline_unverified")
    return {"id": tender["id"], "decision": "REVIEW" if "deadline_unverified" in reasons and len(reasons)==1 else ("NO_GO" if reasons else "SHORTLIST"), "reasons": reasons, "price_rub": price}

def deduplicate(tenders):
    """Deduplicate by source+id; last version wins, stable ordering."""
    out = {}
    for t in tenders:
        key = (t.get("source", "unknown"), t.get("id"))
        if key[1] is None:
            continue
        out[key] = t
    return list(out.values())

def process(tenders, rules=None):
    return [{"tender": t, "screening": screen(t, rules)} for t in deduplicate(tenders)]

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python screener.py examples/tenders.json")
    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    print(json.dumps(process(data), ensure_ascii=False, indent=2))
