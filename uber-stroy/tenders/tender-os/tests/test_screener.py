import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from screener import screen, deduplicate, process

T = {"id":"123","source":"demo","title":"Ремонт кровли","region":"Нижегородская область","price_rub":239484,"deadline":"2027-01-01","source_url":"https://zakupki.gov.ru/"}
class ScreenerTests(unittest.TestCase):
    def test_shortlist(self):
        self.assertEqual(screen(T)["decision"],"SHORTLIST")
    def test_missing_deadline_requires_review(self):
        self.assertEqual(screen({**T,"deadline":None})["decision"],"REVIEW")
    def test_excluded_region(self):
        self.assertEqual(screen({**T,"region":"Москва"})["decision"],"NO_GO")
    def test_missing_data_requires_review(self):
        self.assertEqual(screen({"id":"1"})["decision"],"REVIEW")
    def test_deduplicate_last_wins(self):
        a=deduplicate([T,{**T,"title":"Ремонт пола"}])
        self.assertEqual(len(a),1)
        self.assertEqual(a[0]["title"],"Ремонт пола")
    def test_process(self):
        self.assertEqual(len(process([T,T])),1)
if __name__=="__main__":
    unittest.main()
