from decimal import Decimal

import pytest

pytestmark = pytest.mark.regression


@pytest.mark.smoke
@pytest.mark.e2e
def test_complete_checkout(cart_with_product, shopping):
    checkout = cart_with_product.start_checkout()
    overview = checkout.continue_to_overview(shopping["customer"])

    product = shopping["product"]
    assert overview.heading() == "Checkout: Overview"
    assert overview.item_name() == product["name"]
    assert overview.subtotal() == Decimal(product["price"])
    assert overview.total() == overview.subtotal() + overview.tax()

    confirmation = overview.finish()
    assert confirmation.message() == "Thank you for your order!"


@pytest.mark.negative
def test_missing_postal_code(cart_with_product, shopping):
    checkout = cart_with_product.start_checkout()
    customer = shopping["customer"]
    checkout.submit(customer["first_name"], customer["last_name"], "")

    assert checkout.error_message() == "Error: Postal Code is required"
    assert checkout.path == "/checkout-step-one.html"
