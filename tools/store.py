"""Tinsel & Twig Toys store tools.

Backed by in-memory demo data so the agent runs with no external services.
Swap the dicts for real API or database calls when you go live.
"""

from datetime import date

from langchain.tools import tool

from constants import TODAY

ORDERS = {
    "TT-1001": {
        "customer": "Priya Nair",
        "items": [{"sku": "PZ-220", "name": "Forest Animals Puzzle", "price": 18.50}],
        "status": "delivered", "delivered": "2024-12-02",
        "shipping": 4.99, "opened": False, "faulty": False,
    },
    "TT-1002": {
        "customer": "Marcus Lee",
        "items": [{"sku": "DH-500", "name": "Wooden Dollhouse", "price": 89.00}],
        "status": "delivered", "delivered": "2024-10-20",
        "shipping": 9.99, "opened": False, "faulty": False,
    },
    "TT-1003": {
        "customer": "Ana Torres",
        "items": [{"sku": "MT-900", "name": "Monster Truck", "price": 129.99}],
        "status": "delivered", "delivered": "2024-12-03",
        "shipping": 9.99, "opened": True, "faulty": True,
    },
    "TT-1004": {
        "customer": "Daniel Okafor",
        "items": [{"sku": "WT-100", "name": "Wooden Train Set", "price": 64.00}],
        "status": "delivered", "delivered": "2024-12-04",
        "shipping": 5.99, "opened": True, "faulty": False,
    },
    "TT-1009": {
        "customer": "Sofia Rossi",
        "items": [{"sku": "TR-310-RED", "name": "Wooden Truck (red)", "price": 24.00}],
        "status": "delivered", "delivered": "2024-12-06",
        "shipping": 4.99, "opened": False, "faulty": False,
    },
}

for _o in ORDERS.values():
    _o["items_total"] = round(sum(i["price"] for i in _o["items"]), 2)
    _o["paid"] = round(_o["items_total"] + _o["shipping"], 2)

INVENTORY = {
    "TR-310-RED": {"name": "Wooden Truck (red)", "in_stock": 6},
    "TR-310-BLUE": {"name": "Wooden Truck (blue)", "in_stock": 3},
    "TR-310-GREEN": {"name": "Wooden Truck (green)", "in_stock": 0},
    "WT-100": {"name": "Wooden Train Set", "in_stock": 11},
    "MT-900": {"name": "Monster Truck", "in_stock": 4},
    "DH-500": {"name": "Wooden Dollhouse", "in_stock": 2},
    "PZ-220": {"name": "Forest Animals Puzzle", "in_stock": 0},
}

RETURN_REQUESTS = [
    {"order_id": "TT-1002", "opened": "2024-12-02", "reason": "Dollhouse, still sealed"},
    {"order_id": "TT-1004", "opened": "2024-12-08", "reason": "Duplicate train set"},
]

REFUNDS: list[dict] = []


@tool(parse_docstring=True)
def lookup_order(order_id: str) -> str:
    """Look up a Tinsel & Twig Toys order, including what was bought, the prices
    paid, and when it was delivered.

    Args:
        order_id: For example "TT-1001".
    """
    order = ORDERS.get(order_id.strip().upper())
    if not order:
        return f"No order found with id {order_id}."
    days = (TODAY - date.fromisoformat(order["delivered"])).days
    items = "; ".join(f"{i['name']} (${i['price']:.2f})" for i in order["items"])
    return (
        f"Order {order_id.upper()} for {order['customer']}: {items}. "
        f"Items ${order['items_total']:.2f} + shipping ${order['shipping']:.2f} = paid ${order['paid']:.2f}. Status: {order['status']}, delivered "
        f"{order['delivered']} ({days} days ago). Opened: {order['opened']}. "
        f"Reported faulty: {order['faulty']}."
    )


@tool(parse_docstring=True)
def check_inventory(sku: str) -> str:
    """Check how many of an item are in stock.

    Args:
        sku: Product code, for example "TR-310-BLUE" or "WT-100".
    """
    item = INVENTORY.get(sku.strip().upper())
    if not item:
        known = ", ".join(INVENTORY)
        return f"Unknown sku {sku}. Known skus: {known}."
    return f"{item['name']}: {item['in_stock']} in stock."


@tool(parse_docstring=True)
def issue_refund(order_id: str, amount: float, reason: str) -> str:
    """Issue a refund to the original card. Only call after the customer has
    clearly asked for it and you have stated the amount.

    Args:
        order_id: The order being refunded, for example "TT-1004".
        amount: Refund amount in dollars, after any restocking fee.
        reason: Short reason, for example "opened, 15% restocking fee".
    """
    order = ORDERS.get(order_id.strip().upper())
    if not order:
        return f"Cannot refund: no order {order_id}."
    already = sum(r["amount"] for r in REFUNDS if r["order_id"] == order_id.upper())
    if amount <= 0 or already + amount > order["paid"] + 1e-9:
        return f"Refused: ${amount:.2f} exceeds what is left to refund on {order_id}."
    refund_id = f"RF-{9001 + len(REFUNDS)}"
    REFUNDS.append({"id": refund_id, "order_id": order_id.upper(),
                    "amount": amount, "reason": reason})
    return f"Refund {refund_id} issued: ${amount:.2f} to the original card."


@tool(parse_docstring=True)
def list_return_requests() -> str:
    """List open return requests waiting for the returns desk, oldest first."""
    if not RETURN_REQUESTS:
        return "No open return requests."
    rows = sorted(RETURN_REQUESTS, key=lambda r: r["opened"])
    return f"{len(rows)} open requests:\n" + "\n".join(
        f"- {r['order_id']} opened {r['opened']}: {r['reason']}" for r in rows
    )
