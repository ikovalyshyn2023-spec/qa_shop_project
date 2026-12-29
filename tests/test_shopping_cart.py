import pytest
from shop.shopping_cart import ShoppingCart


@pytest.fixture
def cart():
    return ShoppingCart()


def test_add_item(cart):
    cart.add_item("Mouse", 30_000, 2)
    assert cart.item_count() == 2
    assert cart.subtotal() == 60_000


def test_remove_missing_item(cart):
    with pytest.raises(ValueError):
        cart.remove_item("Mouse")


@pytest.mark.parametrize("price", [0, -1, 2.5, True])
def test_invalid_price(cart, price):
    with pytest.raises(ValueError):
        cart.add_item("Mouse", price)
    assert cart.item_count() == 0


def test_discount_calculation(cart):
    cart.add_item("Keyboard", 100_000, 1)
    cart.apply_discount(20)
    # Expected: 100000 - 20000 = 80000 (FR-08)
    assert cart.total() == 80_000


def test_clear(cart):
    cart.add_item("Mouse", 30_000)
    cart.apply_discount(10)
    cart.clear()
    assert cart.item_count() == 0
    assert cart.total() == 0
