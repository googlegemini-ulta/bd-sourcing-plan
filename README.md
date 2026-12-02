# bd-sourcing-plan

Hybrid sourcing plan, partner directory, and **Instant Order Paid & Confirm** tracker for **Google TV**, **Refrigerator**, and **Smartphone** inventory in Bangladesh.

## Features
- **`partners.json`**: Master directory of active dealers (`My One`, `Minister`) and 16+ online retail/tech partners (`Pickaboo`, `Daraz Bangladesh`, `TechLand BD`, `Electronics Bangladesh`, `Gadget & Gear`, `Apple Gadgets BD`, `Star Tech`, `Walton e-Plaza`, `Transcom Digital`, `Rangs eMart`, `Sumash Tech`, etc.).
- **`instant_confirm.py`**: One-step command to record 24/7 payment (`paid` + `payment_ref` + `amount_bdt`) and immediately lock the order status as `confirmed`, with built-in guards against duplicate payments or reused transaction IDs.
- **`summary.py`**: Live overview of confirmed pieces and total BDT paid.

## Instant Order Paid & Confirm Usage
Run a single command right after completing your 24/7 bank, MFS, card, or 0% EMI payment:
```bash
python instant_confirm.py \
  --order-id ORD-PHN-01 \
  --source "Gadget & Gear" \
  --payment-ref TXN987654321 \
  --amount 360000 \
  --method "24/7_online_card" \
  --notes "iPhone 17 Pro Max 2 pcs confirmed"
```
