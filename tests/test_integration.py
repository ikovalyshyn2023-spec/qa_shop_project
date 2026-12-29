import pytest
from shop.shopping_cart import ShoppingCart
from shop.order_service import OrderService


def test_it01_create_and_confirm():
    cart = ShoppingCart()
    cart.add_item("Mouse", 30_000, 2)
    order = OrderService()
    order.create_order(cart, "Lviv, 1")
    assert order.status() == "CREATED"
    assert order.total() == 68_000
    order.confirm()
    assert order.status() == "CONFIRMED"


def test_it02_discount_and_delivery():
    cart = ShoppingCart()
    cart.add_item("Laptop", 110_000, 1)
    cart.apply_discount(20)
    # Expected cart total: 110000 * 0.8 = 88000
    order = OrderService()
    order.create_order(cart, "Kyiv")
    # Delivery should be 8000 (not free)
    assert order.total() == 96_000


def test_it03_empty_cart():
    cart = ShoppingCart()
    order = OrderService()
    with pytest.raises(ValueError):
        order.create_order(cart, "Lviv")
    assert order.status() == "NEW"
    assert order.total() == 0
