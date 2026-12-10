from src.models.order import OrderItem

DISCOUNTS: dict[str, float] = {
    "VIP": 0.20,
    "STUDENT": 0.10,
    "NONE": 0.0,
    "SPECIAL": 0.15,
}

SHIPPING_RULES: list[tuple[float, float]] = [
    (500, 0),
    (200, 10),
    (100, 20),
]

LARGE_ORDER_DISCOUNT = 50


def calculate_total(items: list[OrderItem], discount: str) -> float:
    if not items:
        raise ValueError("Order must contain items")

    if discount not in DISCOUNTS:
        raise ValueError("Unknown discount")

    total = 0.0

    for item in items:
        if item.price <= 0 or item.quantity <= 0:
            raise ValueError("Invalid item")

        total += item.price * item.quantity

    total -= total * DISCOUNTS[discount]

    if total > 1000:
        total -= LARGE_ORDER_DISCOUNT

    shipping = 30.0

    for minimum, cost in SHIPPING_RULES:
        if total > minimum:
            shipping = cost
            break

    return total + shipping
