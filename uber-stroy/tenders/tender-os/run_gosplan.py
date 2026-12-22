"""Collect one publication day, persist only on complete API response, screen."""
import argparse
import json
from pathlib import Path
from gosplan_source import collect_day, PROD_BASE, TEST_BASE
from store import connect, ingest, daily_stats
from daily_pipeline import run

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--day",required=True)
    parser.add_argument("--db",default="tenders.sqlite3")
    parser.add_argument("--rules",default="examples/rules.json")
    parser.add_argument("--production",action="store_true")
    parser.add_argument("--report")
    args=parser.parse_args()
    base=PROD_BASE if args.production else TEST_BASE
    result=collect_day(args.day,base=base,request_interval=0.5 if args.production else 6.1)
    records=result["records"]
    rules=json.loads(Path(args.rules).read_text(encoding="utf-8"))
    with connect(args.db) as db:
        intake=ingest(db,records)
        report=run(records,rules,day=args.day)
        report["intake"]=intake
        report["database_daily_stats"]=daily_stats(db,args.day)
        report["coverage"]=result["coverage"]
        report["source_environment"]="production" if args.production else "test"
        report["warning"]="This report describes only GosPlan provider coverage; not all EIS procurement."
    text=json.dumps(report,ensure_ascii=False,indent=2)
    if args.report:
        target=Path(args.report)
        target.parent.mkdir(parents=True,exist_ok=True)
        target.write_text(text,encoding="utf-8")
    else:
        print(text)

if __name__=="__main__":
    main()
