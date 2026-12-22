"""Deterministic tender underwriting. Python 3.10+, standard library only."""
import json
import sys
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

D = lambda x: Decimal(str(x))
def rub(x):
    return int(D(x).quantize(D("1"), rounding=ROUND_HALF_UP))

def evaluate(data):
    """All monetary amounts are EXCLUDING VAT. No double-counting overhead/profit."""
    revenue = D(data["revenue_ex_vat"])
    if revenue <= 0:
        raise ValueError("revenue_ex_vat must be positive")
    discount = D(data.get("bid_discount_percent", 0))
    fee = D(data.get("commission_percent", 0))
    if not 0 <= discount < 100 or not 0 <= fee <= 100:
        raise ValueError("invalid discount or commission percent")
    contract = revenue * (1 - discount / 100)
    items = data.get("cost_items", [])
    if not isinstance(items, list):
        raise ValueError("cost_items must be a list")
    direct = sum((D(x["amount_ex_vat"]) for x in items), D(0))
    if direct < 0 or any(D(x["amount_ex_vat"]) < 0 for x in items):
        raise ValueError("negative cost item")
    direct_saving = D(data.get("direct_saving_percent", 0))
    overhead_saving = D(data.get("overhead_saving_percent", 0))
    if not 0 <= direct_saving <= 100 or not 0 <= overhead_saving <= 100:
        raise ValueError("invalid saving percent")
    overhead = D(data.get("overhead_ex_vat", 0))
    equipment = D(data.get("equipment_ex_vat", 0))
    extra = D(data.get("extra_costs_ex_vat", 0))
    if min(overhead, equipment, extra) < 0:
        raise ValueError("negative cost")
    direct_after = direct * (1 - direct_saving / 100)
    overhead_after = overhead * (1 - overhead_saving / 100)
    commission = contract * fee / 100
    costs = direct_after + overhead_after + equipment + extra + commission
    profit = contract - costs
    days = D(data.get("cash_cycle_days", 30))
    capital = D(data.get("peak_working_capital", costs))
    if days <= 0 or capital <= 0:
        raise ValueError("cash cycle and capital must be positive")
    break_even = (direct_after + overhead_after + equipment + extra) / (1 - fee / 100) if fee < 100 else None
    return {
        "contract_ex_vat": rub(contract),
        "direct_costs_ex_vat": rub(direct_after),
        "overhead_ex_vat": rub(overhead_after),
        "equipment_ex_vat": rub(equipment),
        "extra_costs_ex_vat": rub(extra),
        "commission_ex_vat": rub(commission),
        "total_costs_ex_vat": rub(costs),
        "profit_before_tax": rub(profit),
        "margin_percent": round(float(profit / contract * 100), 2),
        "roi_cycle_percent": round(float(profit / capital * 100), 2),
        "roi_30d_linear_percent": round(float(profit / capital * 30 / days * 100), 2),
        "break_even_contract_ex_vat": rub(break_even) if break_even is not None else None,
        "cash_cycle_days": float(days),
        "peak_working_capital": rub(capital),
        "status": "SCENARIO_NOT_VERIFIED",
    }

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python finance.py path/to/scenario.json")
    print(json.dumps(evaluate(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))), ensure_ascii=False, indent=2))
