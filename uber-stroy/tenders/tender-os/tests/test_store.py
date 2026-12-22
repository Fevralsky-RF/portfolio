import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from store import connect, ingest, daily_stats, records_for_day
from daily_pipeline import run

def tender(id="1", law="44-ФЗ", title="Ремонт кровли"):
    return {"id":id,"registry_number":id,"source":"demo","law":law,"title":title,
            "region":"Нижегородская область","price_rub":239484,
            "deadline":"2027-01-20","source_url":"https://zakupki.gov.ru/"}

class StoreTests(unittest.TestCase):
    def setUp(self):
        self.db = connect(":memory:")
        self.when = "2026-12-23T09:00:00+03:00"
    def tearDown(self):
        self.db.close()
    def test_new_and_unchanged(self):
        self.assertEqual(ingest(self.db,[tender()],self.when)["new"],1)
        self.assertEqual(ingest(self.db,[tender()],self.when)["unchanged"],1)
        self.assertEqual(daily_stats(self.db,"2026-12-23")["new_unique"],1)
    def test_change_is_not_new(self):
        ingest(self.db,[tender()],self.when)
        c=ingest(self.db,[tender(title="Ремонт пола")],self.when)
        self.assertEqual(c["updated"],1)
        self.assertEqual(daily_stats(self.db,"2026-12-23")["changed_events"],1)
        self.assertEqual(len(records_for_day(self.db,"2026-12-23")),1)
    def test_law_filter_after_ingestion(self):
        ingest(self.db,[tender("1","44-ФЗ"),tender("2","223-ФЗ")],self.when)
        result=run(records_for_day(self.db,"2026-12-23"),{"allowed_laws":["44-ФЗ"],"regions":[]})
        self.assertEqual(result["unique_records"],2)
        self.assertEqual(result["matched"],1)
        self.assertEqual(result["rejected"],1)
        self.assertEqual(result["laws_in_intake"]["223-ФЗ"],1)
    def test_missing_id(self):
        self.assertEqual(ingest(self.db,[{"title":"Unknown"}],self.when)["missing_id"],1)

if __name__=="__main__":
    unittest.main()
