import sys
import unittest
from datetime import date
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from gosplan_source import collect_day, normalize_purchase, CoverageError, SourceError, TEST_BASE

def record(n):
    return {"purchase_number":str(n),"name":"Ремонт","max_price":200000,
            "region_name":"Нижегородская область","collecting_finished_at":"2027-01-01"}

class GosPlanTests(unittest.TestCase):
    def test_normalization(self):
        r=normalize_purchase(record(123))
        self.assertEqual(r["law"],"44-ФЗ")
        self.assertEqual(r["registry_number"],"123")
    def test_two_pages_and_dedup(self):
        calls=[]
        def fetch(base,key,day,skip):
            calls.append(skip)
            return [record(i) for i in range(100)] if skip==0 else [record(99),record(100)]
        r=collect_day(date(2026,12,22),fetcher=fetch,request_interval=0)
        self.assertEqual(r["coverage"]["unique"],101)
        self.assertEqual(calls,[0,100])
    def test_page_ceiling_is_not_success(self):
        def fetch(base,key,day,skip):
            return [record(skip+i) for i in range(100)]
        with self.assertRaises(CoverageError):
            collect_day("2026-12-22",fetcher=fetch,request_interval=0)
    def test_missing_number_rejected(self):
        with self.assertRaises(SourceError):
            normalize_purchase({"name":"bad"})
    def test_no_production_without_key(self):
        from gosplan_source import PROD_BASE
        import os
        previous=os.environ.pop("GOSPLAN_API_KEY",None)
        try:
            with self.assertRaises(SourceError):
                collect_day("2026-12-22",base=PROD_BASE,request_interval=0)
        finally:
            if previous is not None: os.environ["GOSPLAN_API_KEY"]=previous

if __name__=="__main__":
    unittest.main()
