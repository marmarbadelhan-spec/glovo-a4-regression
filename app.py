def calculate_final_price(item_subtotal, delivery_fee, discount=0):
    """Calculate the final order price."""
    return item_subtotal + delivery_fee - discount


def calculate_discounted_total(
    item_subtotal,
    delivery_fee,
    minimum_order_value,
    discount
):
    """Apply a discount only when the minimum order value is reached."""
    if item_subtotal >= minimum_order_value:
        applied_discount = discount
    else:
        applied_discount = 0

    return calculate_final_price(
        item_subtotal,
        delivery_fee,
        applied_discount
    )


def handle_payment_status(status, money_deducted=False):
    """Decide what to do based on the payment status."""
    if status == "SUCCESS":
        return "DO_NOT_RETRY"

    if status == "UNKNOWN":
        return "CHECK_STATUS"

    if status == "FAILED" and not money_deducted:
        return "ALLOW_RETRY"

    return "DO_NOT_RETRY"