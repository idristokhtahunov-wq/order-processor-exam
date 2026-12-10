from src.models.order import Order, Refund


class OrderRepository:
    def __init__(self):
        self.orders: dict[int, Order] = {}
        self.refunds: list[Refund] = []

    def add_order(self, order: Order) -> None:
        self.orders[order.order_id] = order

    def get_order(self, order_id: int) -> Order | None:
        return self.orders.get(order_id)

    def get_all_orders(self) -> list[Order]:
        return list(self.orders.values())

    def add_refund(self, refund: Refund) -> None:
        self.refunds.append(refund)
