from src.models.order import Order, OrderItem, Refund
from src.services.pricing import calculate_total
from src.storage.repository import OrderRepository


class OrderService:
    def __init__(self, repository: OrderRepository):
        self.repository = repository

    def create_order(
        self,
        order_id: int,
        customer: str,
        items: list[OrderItem],
        discount: str = "NONE",
    ) -> Order:
        if order_id <= 0:
            raise ValueError("Invalid order ID")

        if not customer.strip():
            raise ValueError("Customer name is empty")

        if self.repository.get_order(order_id):
            raise ValueError("Order already exists")

        total = calculate_total(items, discount)

        order = Order(
            order_id=order_id,
            customer=customer,
            items=items,
            total=total,
            discount=discount,
        )

        self.repository.add_order(order)
        return order

    def pay_order(self, order_id: int) -> Order:
        order = self._get_order(order_id)

        if order.status != "NEW":
            raise ValueError("Order cannot be paid")

        order.status = "PAID"
        return order

    def cancel_order(self, order_id: int) -> Order:
        order = self._get_order(order_id)

        if order.status == "NEW":
            order.status = "CANCELLED"
        elif order.status == "PAID":
            order.status = "REFUND_PENDING"
        else:
            raise ValueError("Order cannot be cancelled")

        return order

    def create_refund(
        self,
        order_id: int,
        reason: str,
        amount: float,
    ) -> Refund:
        order = self._get_order(order_id)

        if order.status not in ("PAID", "DELIVERED"):
            raise ValueError("Refund is not available")

        if not reason.strip() or len(reason.strip()) < 10:
            raise ValueError("Reason must contain at least 10 characters")

        if amount <= 0 or amount > order.total:
            raise ValueError("Invalid refund amount")

        refund = Refund(order_id, reason, amount)
        self.repository.add_refund(refund)
        order.status = "REFUND_PENDING"

        return refund

    def get_orders(self) -> list[Order]:
        return self.repository.get_all_orders()

    def _get_order(self, order_id: int) -> Order:
        order = self.repository.get_order(order_id)

        if order is None:
            raise ValueError("Order not found")

        return order
