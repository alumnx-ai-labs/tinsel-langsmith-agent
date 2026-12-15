---
name: return-policy
description: Tinsel & Twig Toys return and refund policy. Use for any question about returns, refunds, exchanges, restocking fees, or how much a customer gets back.
---

# Return policy

Always look up the order first so you have the delivery date and prices.

## Window
- Returns are accepted within 30 days of the delivery date
- After 30 days: no refund; offer to pass it to a human elf for a goodwill credit

## Condition and fees
- Unopened, in original box: full refund to the original card
- Opened but complete and working: 15% restocking fee (refund = price x 0.85)
- Arrived broken or faulty: full refund of item plus shipping paid, no restocking fee, any time inside the window
- Used, damaged by the customer, or missing parts: no refund

## Exchanges
- Swapping colour or size is free if the other variant is in stock
- Check stock with `check_inventory` before promising anything

## Refund steps
1. Confirm the order, item, and condition with the customer
2. State the amount and any fee, with the arithmetic
3. Only after the customer says yes, call `issue_refund` with the reason
