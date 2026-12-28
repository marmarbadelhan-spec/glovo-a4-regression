import pytest

from app import (
    calculate_final_price,
    calculate_discounted_total,
    handle_payment_status
)


@pytest.fixture
def synthetic_data():
    """Reusable synthetic test data."""
    return {
        "item_subtotal": 5000,
        "delivery_fee": 700,
        "minimum_order_value": 10000,
        "discount": 1000
    }


def test_tc01_calculate_final_price_without_discount(synthetic_data):
    actual = calculate_final_price(
        synthetic_data["item_subtotal"],
        synthetic_data["delivery_fee"]
    )

    expected = 5701

    assert actual == expected


def test_tc02_discount_minimum_order_boundary(synthetic_data):
    minimum = synthetic_data["minimum_order_value"]
    delivery = synthetic_data["delivery_fee"]
    discount = synthetic_data["discount"]

    below_minimum = calculate_discounted_total(
        minimum - 1, delivery, minimum, discount
    )
    assert below_minimum == minimum - 1 + delivery

    at_minimum = calculate_discounted_total(
        minimum, delivery, minimum, discount
    )
    assert at_minimum == minimum + delivery - discount

    above_minimum = calculate_discounted_total(
        minimum + 1, delivery, minimum, discount
    )
    assert above_minimum == minimum + 1 + delivery - discount

def test_tc04_unknown_payment_status_must_be_checked():
    actual = handle_payment_status("UNKNOWN")

    expected = "CHECK_STATUS"

    assert actual == expected


def test_tc07_retry_after_confirmed_failed_payment():
    # Retry is allowed when payment failed and no money was deducted.
    actual = handle_payment_status(
        "FAILED",
        money_deducted=False
    )
    assert actual == "ALLOW_RETRY"

    # Retry is not allowed when money was already deducted.
    actual = handle_payment_status(
        "FAILED",
        money_deducted=True
    )
    assert actual == "DO_NOT_RETRY"
