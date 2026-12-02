import json
from collections import Counter
from pathlib import Path


def main() -> None:
    plan_path = Path("sourcing_plan.json")
    data = json.loads(plan_path.read_text(encoding="utf-8"))
    items = data.get("items", [])

    by_category = Counter()
    by_order_status = Counter()
    by_payment_status = Counter()
    total_qty = 0
    confirmed_qty = 0
    total_paid_bdt = 0.0

    for item in items:
        qty = int(item.get("target_qty", 0))
        cat = item.get("category", "unknown")
        o_stat = item.get("order_status", "pending")
        p_stat = item.get("payment_status", "pending")
        amt = float(item.get("amount_bdt", 0) or 0)

        total_qty += qty
        by_category[cat] += qty
        by_order_status[o_stat] += 1
        by_payment_status[p_stat] += 1
        if p_stat == "paid" and o_stat == "confirmed":
            confirmed_qty += qty
            total_paid_bdt += amt

    print(f"Plan ID: {data.get('plan_id')} | Date: {data.get('date')}")
    print(f"Total Target Qty: {total_qty} | Confirmed & Paid Qty: {confirmed_qty} | Total Paid: {total_paid_bdt:,.2f} BDT")
    print("By Category:", dict(by_category))
    print("Order Status Counts:", dict(by_order_status))
    print("Payment Status Counts:", dict(by_payment_status))


if __name__ == "__main__":
    main()
