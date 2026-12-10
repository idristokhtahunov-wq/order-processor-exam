import pytest

from src.models.order import OrderItem
from src.services.order_service import OrderService
from src.storage.repository import OrderRepository


@pytest.fixture
def service():
    return OrderService(OrderRepository())


def test_create_order(service):
    order = service.create_order(1, "Alex", [OrderItem(100, 2)])
    assert order.customer == "Alex"
    assert order.status == "NEW"


def test_invalid_order_id(service):
    with pytest.raises(ValueError):
        service.create_order(0, "Alex", [OrderItem(100, 1)])


def test_empty_customer(service):
    with pytest.raises(ValueError):
        service.create_order(1, " ", [OrderItem(100, 1)])


def test_empty_items(service):
    with pytest.raises(ValueError):
        service.create_order(1, "Alex", [])


def test_pay_order(service):
    service.create_order(1, "Alex", [OrderItem(100, 1)])
    order = service.pay_order(1)
    assert order.status == "PAID"


def test_cancel_new_order(service):
    service.create_order(1, "Alex", [OrderItem(100, 1)])
    order = service.cancel_order(1)
    assert order.status == "CANCELLED"


def test_create_refund(service):
    service.create_order(1, "Alex", [OrderItem(100, 2)])
    service.pay_order(1)
    refund = service.create_refund(1, "Customer changed mind", 50)
    assert refund.amount == 50


def test_order_not_found(service):
    with pytest.raises(ValueError):
        service.pay_order(999)


def test_duplicate_order_id(service):
    service.create_order(1, "Alex", [OrderItem(100, 1)])

    with pytest.raises(ValueError):
        service.create_order(1, "Bob", [OrderItem(200, 1)])


def test_invalid_item_price(service):
    with pytest.raises(ValueError):
        service.create_order(1, "Alex", [OrderItem(-100, 1)])


def test_invalid_discount(service):
    with pytest.raises(ValueError):
        service.create_order(1, "Alex", [OrderItem(100, 1)], "UNKNOWN")


def test_cannot_pay_twice(service):
    service.create_order(1, "Alex", [OrderItem(100, 1)])
    service.pay_order(1)

    with pytest.raises(ValueError):
        service.pay_order(1)
