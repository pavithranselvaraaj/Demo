from decimal import Decimal

import pytest


@pytest.mark.regression
@pytest.mark.smoke
def test_add_and_remove_product(inventory, shopping):
    product = shopping["product"]
    inventory.add_product(product["slug"])
    assert inventory.cart_count() == 1

    cart = inventory.open_cart()
    assert cart.heading() == "Your Cart"
    assert cart.item_names() == [product["name"]]
    assert cart.first_price() == Decimal(product["price"])

    cart.remove_product(product["slug"])
    assert cart.item_names() == []
    assert cart.cart_count() == 0
