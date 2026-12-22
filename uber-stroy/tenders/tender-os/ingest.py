"""Import provider JSON export into SQLite and print business-filtered daily report."""
import argparse
import json
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
from daily_pipeline import run
from store import connect, ingest, records_for_day, daily_stats

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="JSON array from a licensed provider")
    parser.add_argument("--rules", default="examples/rules.json")
    parser.add_argument("--db", default="tenders.sqlite3")
    parser.add_argument("--day", help="YYYY-MM-DD, Moscow date; default today")
    parser.add_argument("--output", help="Optional report JSON file")
    args = parser.parse_args()
    day = args.day or datetime.now(ZoneInfo("Europe/Moscow")).date().isoformat()
    records = json.loads(Path(args.input).read_text(encoding="utf-8"))
    if not isinstance(records, list):
        parser.error("--input must contain a JSON array")
    rules = json.loads(Path(args.rules).read_text(encoding="utf-8"))
    with connect(args.db) as db:
        counts = ingest(db, records)
        report = run(records_for_day(db, day), rules, day=day)
        report["ingest"] = counts
        report["database_daily_stats"] = daily_stats(db, day)
    output = json.dumps(report, ensure_ascii=False, indent=2)
    if args.output:
        Path(args.output).write_text(output, encoding="utf-8")
    else:
        print(output)

if __name__ == "__main__":
    main()
