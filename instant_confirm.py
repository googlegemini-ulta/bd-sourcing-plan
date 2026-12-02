import argparse
import json
from datetime import datetime, timezone
from pathlib import Path


def load_active_partners(partners_path: Path) -> set[str]:
    if not partners_path.exists():
        return set()
    pdata = json.loads(partners_path.read_text(encoding="utf-8"))
    return {p["name"] for p in pdata.get("partners", []) if p.get("status") != "inactive"}


def instant_confirm_order(
    plan_path: Path,
    partners_path: Path,
    order_id: str,
    source: str,
    payment_ref: str,
    amount_bdt: float,
    payment_method: str = "24/7_online_or_mfs_or_bank",
    notes: str | None = None,
) -> dict:
    if not payment_ref or not payment_ref.strip():
        raise ValueError("Valid payment_ref (Bank/MFS/Gateway Transaction ID) is required to confirm payment.")
    if amount_bdt <= 0:
        raise ValueError("Paid amount_bdt must be greater than 0.")

    active_partners = load_active_partners(partners_path)
    if active_partners and source not in active_partners:
        raise ValueError(f"Source '{source}' is not in active partners list ({partners_path}).")

    data = json.loads(plan_path.read_text(encoding="utf-8"))
    target_item = None
    for item in data.get("items", []):
        if item.get("order_id") == order_id:
            target_item = item
            break

    if target_item is None:
        raise ValueError(f"Order ID not found: {order_id}")

    # Idempotency & double-payment guard
    if target_item.get("payment_status") == "paid":
        existing_ref = target_item.get("payment_ref")
        if existing_ref == payment_ref:
            return target_item
        raise RuntimeError(
            f"BLOCKED: {order_id} is ALREADY paid & confirmed with ref '{existing_ref}'. "
            f"Cannot overwrite with new ref '{payment_ref}'."
        )

    # Prevent duplicate transaction reference across different orders
    for item in data.get("items", []):
        if item.get("order_id") != order_id and item.get("payment_ref") == payment_ref:
            raise RuntimeError(
                f"BLOCKED: Payment reference '{payment_ref}' is already used on order {item.get('order_id')}."
            )

    now_iso = datetime.now(timezone.utc).isoformat()
    target_item["selected_source"] = source
    target_item["payment_method"] = payment_method
    target_item["amount_bdt"] = amount_bdt
    target_item["payment_status"] = "paid"
    target_item["payment_ref"] = payment_ref.strip()
    target_item["order_status"] = "confirmed"
    target_item["confirmed_at"] = now_iso
    target_item["updated_at"] = now_iso
    if notes:
        target_item["notes"] = notes

    plan_path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return target_item


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Instantly mark an order as PAID and CONFIRMED with 24/7 transaction verification."
    )
    parser.add_argument("--plan", type=Path, default=Path("sourcing_plan.json"))
    parser.add_argument("--partners", type=Path, default=Path("partners.json"))
    parser.add_argument("--order-id", required=True, help="Order ID (e.g., ORD-PHN-01)")
    parser.add_argument("--source", required=True, help="Partner name (e.g., Gadget & Gear, Pickaboo)")
    parser.add_argument("--payment-ref", required=True, help="Bank / MFS / Gateway Transaction ID")
    parser.add_argument("--amount", type=float, required=True, help="Paid amount in BDT")
    parser.add_argument("--method", default="24/7_online_or_mfs_or_bank", help="Payment channel used")
    parser.add_argument("--notes", help="Optional notes (e.g., 0%% EMI, invoice number)")
    args = parser.parse_args()

    result = instant_confirm_order(
        plan_path=args.plan,
        partners_path=args.partners,
        order_id=args.order_id,
        source=args.source,
        payment_ref=args.payment_ref,
        amount_bdt=args.amount,
        payment_method=args.method,
        notes=args.notes,
    )
    print("INSTANT ORDER CONFIRMED & PAID:")
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
