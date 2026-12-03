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
    paid_qty = 0

    for item in items:
        qty = int(item.get("target_qty", 0))
        cat = item.get("category", "unknown")
        o_stat = item.get("order_status", "pending")
        p_stat = item.get("payment_status", "pending")

        total_qty += qty
        by_category[cat] += qty
        by_order_status[o_stat] += 1
        by_payment_status[p_stat] += 1
        if p_stat == "paid":
            paid_qty += qty

    print(f"Plan ID: {data.get('plan_id')} | Date: {data.get('date')}")
    print(f"Total Target Qty: {total_qty} | Paid Qty: {paid_qty}")
    print("By Category:", dict(by_category))
    print("Order Status Counts:", dict(by_order_status))
    print("Payment Status Counts:", dict(by_payment_status))


if __name__ == "__main__":
    main()
