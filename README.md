# bd-sourcing-plan

Hybrid sourcing plan and order/payment state tracker for **Google TV**, **Refrigerator**, and **Smartphone** inventory across active dealer lines and online e-commerce platforms in Bangladesh.

## Active Sourcing Channels
- **Dealer Lines:** My One (Primary), Minister (Backup)
- **Online Platforms:** Pickaboo, Daraz Bangladesh, TechLand BD, Electronics Bangladesh

## Initial Batch (`SRC-20261129-20PCS`)
- **Total Target:** 20 pieces (7 Google TVs, 7 Refrigerators, 6 Smartphones)
- **Payment Capability:** 24/7 bank transfer / MFS / online payment tracking with idempotent `order_id` and `payment_ref` logging to prevent duplicate orders or duplicate payments.

## Usage
Update order and payment status safely from the command line:
```bash
python update_order.py --order-id ORD-GTV-01 --order-status ordered --payment-status paid --payment-ref TXN123456 --source Pickaboo
```
