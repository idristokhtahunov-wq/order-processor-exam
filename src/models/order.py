from dataclasses import dataclass


@dataclass
class OrderItem:
    price: float
    quantity: int


@dataclass
class Order:
    order_id: int
    customer: str
    items: list[OrderItem]
    total: float
    status: str = "NEW"
    discount: str = "NONE"


@dataclass
class Refund:
    order_id: int
    reason: str
    amount: float
    status: str = "PENDING"
