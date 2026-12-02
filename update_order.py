import argparse
import json
from datetime import datetime, timezone
from pathlib import Path


def update_order(
    plan_path: Path,
    order_id: str,
    order_status: str | None = None,
    payment_status: str | None = None,
    payment_ref: str | None = None,
    selected_source: str | None = None,
    notes: str | None = None,
) -> dict:
    data = json.loads(plan_path.read_text(encoding="utf-8"))
    target_item = None

    for item in data.get("items", []):
        if item.get("order_id") == order_id:
            target_item = item
            break

    if target_item is None:
        raise ValueError(f"Order ID not found: {order_id}")

    # Guard against accidental duplicate payment once already paid
    if (
        payment_status == "paid"
        and target_item.get("payment_status") == "paid"
        and target_item.get("payment_ref")
        and payment_ref
        and target_item.get("payment_ref") != payment_ref
    ):
        raise RuntimeError(
            f"Order {order_id} is already marked paid with ref {target_item.get('payment_ref')}. "
            "Refusing conflicting payment_ref to prevent double payment."
        )

    if order_status is not None:
        target_item["order_status"] = order_status
    if payment_status is not None:
        target_item["payment_status"] = payment_status
    if payment_ref is not None:
        target_item["payment_ref"] = payment_ref
    if selected_source is not None:
        target_item["selected_source"] = selected_source
    if notes is not None:
        target_item["notes"] = notes

    target_item["updated_at"] = datetime.now(timezone.utc).isoformat()
    plan_path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return target_item


def main() -> None:
    parser = argparse.ArgumentParser(description="Update sourcing order and 24/7 payment status.")
    parser.add_argument("--plan", type=Path, default=Path("sourcing_plan.json"), help="Path to sourcing_plan.json")
    parser.add_argument("--order-id", required=True, help="Target order_id (e.g., ORD-GTV-01)")
    parser.add_argument("--order-status", choices=["pending", "ordered", "shipped", "delivered", "cancelled"])
    parser.add_argument("--payment-status", choices=["pending", "initiated", "paid", "failed"])
    parser.add_argument("--payment-ref", help="Bank / MFS / gateway transaction reference")
    parser.add_argument("--source", help="Actual source used (e.g., Pickaboo, Daraz Bangladesh, My One)")
    parser.add_argument("--notes", help="Optional note")
    args = parser.parse_args()

    updated = update_order(
        plan_path=args.plan,
        order_id=args.order_id,
        order_status=args.order_status,
        payment_status=args.payment_status,
        payment_ref=args.payment_ref,
        selected_source=args.source,
        notes=args.notes,
    )
    print(json.dumps(updated, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
