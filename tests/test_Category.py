from src.Classes import Product, Category
import pytest

def test_category_description():
    cat = Category("Телевизоры", "Современный телевизор", [])
    assert cat.description == "Современный телевизор"

def test_category_products_getter_format():
    p = Product("55\" QLED 4K", "Фоновая подсветка", 123000.0, 7)
    cat = Category("Телевизоры", "...", [p])
    assert "55\" QLED 4K, 123000.0 руб. Остаток: 7 шт.\n" in cat.products

def test_add_product_adds_to_list():
    cat = Category("C", "d", [])
    cat.add_product(Product("X", "d", 100, 5))
    assert "X" in cat.products

def test_add_product_returns_none():
    cat = Category("C", "d", [])
    assert cat.add_product(Product("X", "d", 100, 5)) is None

def test_category_products_private():
    cat = Category("C", "d", [])
    with pytest.raises(AttributeError):
        _ = cat.__products















