import pytest


@pytest.mark.regression
@pytest.mark.parametrize(
    "option, descending",
    [
        pytest.param("Price (low to high)", False, id="low_to_high"),
        pytest.param("Price (high to low)", True, id="high_to_low"),
    ],
)
def test_sort_prices(inventory, option, descending):
    original = inventory.prices()
    assert len(set(original)) >= 2, "Need at least two distinct prices."

    inventory.sort_by(option)
    assert inventory.prices() == sorted(original, reverse=descending)
