import pytest
from shop.shopping_cart import ShoppingCart
from shop.order_service import OrderService


@pytest.fixture
def order():
    return OrderService()


@pytest.fixture
def filled_cart():
    c = ShoppingCart()
    c.add_item("Mouse", 30_000, 2)
    return c


def test_create_order(order, filled_cart):
    order.create_order(filled_cart, "Lviv, 1")
    assert order.status() == "CREATED"
    assert order.total() == 68_000


def test_empty_cart(order):
    cart = ShoppingCart()
    with pytest.raises(ValueError):
        order.create_order(cart, "Lviv")
    assert order.status() == "NEW"


def test_free_delivery_boundary():
    order = OrderService()
    # FR-14: >= 100_000 should be free
    assert order.is_free_delivery(100_000) is True
    assert order.is_free_delivery(99_999) is False


def test_confirm_and_cancel():
    order = OrderService()
    cart = ShoppingCart()
    cart.add_item("Item", 10_000)
    order.create_order(cart, "Addr")
    order.confirm()
    assert order.status() == "CONFIRMED"
    # FR-18: cannot cancel CONFIRMED
    with pytest.raises(ValueError):
        order.cancel()
