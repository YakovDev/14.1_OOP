import pytest

from src.Classes import Product, Category





@pytest.fixture(autouse=True)
def reset_counters():
    Category.product_count = 0
    Category.category_count = 0
    yield

def test_category_description():
    cat = Category("Телевизоры", "Современный телевизор", [])
    assert cat.description == "Современный телевизор"

def test_category_products_getter_format():
    p = Product("55\" QLED 4K", "Фоновая подсветка", 123000.0, 7)
    cat = Category("Телевизоры", "...", [p])
    assert "55\" QLED 4K, 123000.0 руб. Остаток: 7 шт.\n" == cat.products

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


def test_add_product_product_count():
    cat = Category("C", "d", [])
    cat.add_product(Product("X", "d", 100, 5))
    assert cat.product_count == 1
    cat.add_product(Product("B", "L", 100, 5))
    assert cat.product_count == 2

def test_getter_category_multiple():
    cat = Category("C",
                   "d",
                   [Product("A", "d", 10, 1), Product("B", "d", 20, 2)]
                   )
    assert cat.products == (
        "A, 10 руб. Остаток: 1 шт.\n"
        "B, 20 руб. Остаток: 2 шт.\n"
    )


def test_price_getter():
    p = Product("Товар", "d", 100, 1)
    assert p.price == 100


def test_price_is_private():
    p = Product("Товар", "d", 100, 1)
    with pytest.raises(AttributeError):
        _ = p.__price

def test_price_setter_zero(capsys):
    p = Product("Товар", "d", 100, 1)
    p.price = 0
    assert p.price == 100
    assert "Цена не должна быть нулевая или отрицательная" in capsys.readouterr().out

def test_price_setter_negative_price(capsys):
    p = Product("Товар", "d", 100, 1)
    p.price = -20
    assert p.price == 100
    assert "Цена не должна быть нулевая или отрицательная" in capsys.readouterr().out




from src.Classes import Product, Category, CategoryIterator


def test_iterator_returns_products_in_order():
    p1 = Product("A", "d", 10, 1)
    p2 = Product("B", "d", 20, 2)
    p3 = Product("C", "d", 30, 3)
    cat = Category("C", "d", [p1, p2, p3])

    iterator = CategoryIterator(cat)

    assert list(iterator) == [p1, p2, p3]


def test_iterator_empty_category():
    cat = Category("C", "d", [])
    iterator = CategoryIterator(cat)

    assert list(iterator) == []


def test_iterator_for_loop():
    p1 = Product("A", "d", 10, 1)
    p2 = Product("B", "d", 20, 2)
    cat = Category("C", "d", [p1, p2])

    collected = []
    for product in CategoryIterator(cat):
        collected.append(product)

    assert collected == [p1, p2]


def test_iterator_raises_stop_iteration():
    cat = Category("C", "d", [Product("A", "d", 10, 1)])
    iterator = CategoryIterator(cat)

    next(iterator)  # первый товар

    with pytest.raises(StopIteration):
        next(iterator)  # товары закончились


def test_iterator_returns_self_from_iter():
    cat = Category("C", "d", [Product("A", "d", 10, 1)])
    iterator = CategoryIterator(cat)

    assert iter(iterator) is iterator

















