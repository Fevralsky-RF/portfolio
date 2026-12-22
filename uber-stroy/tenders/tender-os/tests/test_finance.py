import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from finance import evaluate

class UnderwritingTests(unittest.TestCase):
    def test_roofing_base_case(self):
        x = evaluate({"revenue_ex_vat":239484,"cost_items":[{"amount_ex_vat":95240},{"amount_ex_vat":49004}],"commission_percent":5,"extra_costs_ex_vat":15000,"peak_working_capital":171218,"cash_cycle_days":20})
        self.assertEqual(x["profit_before_tax"],68266)
        self.assertAlmostEqual(x["margin_percent"],28.51,places=1)
    def test_rzd_scenario(self):
        x = evaluate({"revenue_ex_vat":4405126,"cost_items":[{"amount_ex_vat":3246932}],"equipment_ex_vat":59017,"overhead_ex_vat":713506,"direct_saving_percent":10,"overhead_saving_percent":30,"commission_percent":5,"extra_costs_ex_vat":100000,"peak_working_capital":2000000,"cash_cycle_days":60})
        self.assertTrue(603000 < x["profit_before_tax"] < 606000)
    def test_discount_reduces_profit(self):
        base={"revenue_ex_vat":100000,"cost_items":[{"amount_ex_vat":50000}],"commission_percent":5}
        self.assertLess(evaluate({**base,"bid_discount_percent":10})["profit_before_tax"],evaluate(base)["profit_before_tax"])
    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            evaluate({"revenue_ex_vat":0})
        with self.assertRaises(ValueError):
            evaluate({"revenue_ex_vat":100,"cash_cycle_days":0})
if __name__ == "__main__":
    unittest.main()
