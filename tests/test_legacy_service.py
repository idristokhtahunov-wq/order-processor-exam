from src.legacy_service import process_order


def test_valid_order():
    result = process_order(
        1,
        "Alex",
        [{"price": 100, "quantity": 2}],
        "NONE",
    )

    assert result is True


def test_invalid_order_id():
    result = process_order(
        0,
        "Alex",
        [{"price": 100, "quantity": 2}],
    )

    assert result is False


def test_empty_customer():
    result = process_order(
        1,
        "",
        [{"price": 100, "quantity": 2}],
    )

    assert result is False


def test_empty_items():
    result = process_order(1, "Alex", [])

    assert result is False
