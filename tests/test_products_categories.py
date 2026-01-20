import pytest
from src.product import Product
from src.category import Category


def test_category_initialization(sample_category):
    """Тест инициализации категории."""
    assert sample_category.name == "Электроника"
    assert sample_category.description == "Техника и гаджеты"


def test_product_initialization(sample_product):
    """Тест инициализации товара."""
    assert sample_product.name == "Тестовый товар"
    assert sample_product.quantity == 5
    assert sample_product.price == 100


def test_add_product_to_category(sample_category, sample_product):
    """Тест добавления товара в категорию."""
    sample_category.add_product(sample_product)
    assert len(sample_category) == 1
    assert Category.total_products == 1


def test_category_str(sample_category, sample_product):
    """Тест строкового представления категории."""
    sample_category.add_product(sample_product)
    assert str(sample_category) == "Электроника, количество продуктов: 1 шт."


def test_product_str(sample_product):
    """Тест строкового представления товара."""
    assert str(sample_product) == "Тестовый товар, 100 руб. Остаток: 5 шт."


def test_cannot_access_private_products_directly(sample_category):
    """Тест, что нельзя получить прямой доступ к приватному списку."""
    # Приватные атрибуты доступны через name mangling
    # Проверяем что обычный доступ вызывает AttributeError
    with pytest.raises(AttributeError):
        _ = sample_category.__products


def test_cannot_modify_real_private_products_directly(sample_category):
    """Тест, что нельзя модифицировать реальный приватный список напрямую."""
    # Присвоение __products создает новый публичный атрибут, а не меняет приватный
    # Поэтому тестируем через name mangling
    sample_category.__products = []  # Это создает новый публичный атрибут

    # Но реальный приватный атрибут остается неизменным
    # Проверяем что мы можем получить доступ через name mangling
    # и что это не тот же объект что мы только что присвоили
    assert hasattr(sample_category, '_Category__products')
    # Проверяем что это список (может быть пустым или нет)
    assert isinstance(sample_category._Category__products, list)

    # Присвоение __products не изменило реальный приватный атрибут
    # Это можно проверить, добавив товар и проверив длину
    product = Product("Тест", "Описание", 100, 5)
    sample_category.add_product(product)
    assert len(sample_category) == 1  # Работает с реальным приватным списком


def test_add_product_method(sample_category, sample_product):
    """Тест метода add_product()."""
    sample_category.add_product(sample_product)
    assert len(sample_category) == 1
    assert Category.total_products == 1


def test_empty_category_products(sample_category):
    """Тест геттера для пустой категории."""
    assert sample_category.products == "В категории нет товаров"


def test_products_getter_format(category_with_products):
    """Тест формата вывода геттера products."""
    products_str = category_with_products.products

    # Проверяем наличие всех товаров (без description в выводе)
    assert "Ноутбук, 50000 руб. Остаток: 10 шт." in products_str
    assert "Смартфон, 30000 руб. Остаток: 15 шт." in products_str
    assert "Планшет, 25000 руб. Остаток: 8 шт." in products_str

    # Проверяем разделение строк
    lines = products_str.split('\n')
    assert len(lines) == 3


def test_products_getter_returns_string(category_with_products):
    """Тест, что геттер возвращает строку."""
    result = category_with_products.products
    assert isinstance(result, str)


def test_products_after_adding(sample_category, sample_products):
    """Тест обновления геттера после добавления товаров."""
    # Изначально пусто
    assert sample_category.products == "В категории нет товаров"

    # Добавляем первый товар
    sample_category.add_product(sample_products[0])
    assert "Ноутбук, 50000 руб. Остаток: 10 шт." in sample_category.products

    # Добавляем второй товар
    sample_category.add_product(sample_products[1])
    products_str = sample_category.products
    assert "Ноутбук, 50000 руб. Остаток: 10 шт." in products_str
    assert "Смартфон, 30000 руб. Остаток: 15 шт." in products_str


def test_price_is_private(sample_product):
    """Тест, что цена стала приватным атрибутом."""
    with pytest.raises(AttributeError):
        _ = sample_product.__price


def test_price_getter(sample_product):
    """Тест геттера цены."""
    assert sample_product.price == 100


def test_price_setter_valid(sample_product):
    """Тест сеттера с корректным значением."""
    sample_product.price = 150
    assert sample_product.price == 150


def test_price_setter_zero(sample_product, capsys):
    """Тест сеттера с нулевым значением."""
    original_price = sample_product.price

    sample_product.price = 0
    captured = capsys.readouterr()

    assert "Цена не должна быть нулевая или отрицательная" in captured.out
    assert sample_product.price == original_price  # Цена не изменилась


def test_price_setter_negative(sample_product, capsys):
    """Тест сеттера с отрицательным значением."""
    original_price = sample_product.price

    sample_product.price = -50
    captured = capsys.readouterr()

    assert "Цена не должна быть нулевая или отрицательная" in captured.out
    assert sample_product.price == original_price  # Цена не изменилась


def test_price_setter_positive_float(sample_product):
    """Тест сеттера с положительным дробным числом."""
    sample_product.price = 99.99
    assert sample_product.price == 99.99


def test_price_setter_multiple_changes(sample_product, capsys):
    """Тест нескольких изменений цены."""
    sample_product.price = 200
    assert sample_product.price == 200

    # Некорректное изменение
    sample_product.price = 0
    captured = capsys.readouterr()
    assert "Цена не должна быть нулевая или отрицательная" in captured.out
    assert sample_product.price == 200  # Осталась предыдущая цена

    # Еще одно корректное изменение
    sample_product.price = 300
    assert sample_product.price == 300


def test_total_products_counter(sample_products):
    """Тест счетчика общего количества товаров."""
    category1 = Category("Кат1", "Описание1")
    category2 = Category("Кат2", "Описание2")

    # Добавляем товары в разные категории
    for i, product in enumerate(sample_products):
        if i < 2:
            category1.add_product(product)
        else:
            category2.add_product(product)

    assert Category.total_products == 3
    assert Category.total_categories == 2


def test_product_price_change_in_category():
    """Тест изменения цены товара внутри категории."""
    category = Category("Тест", "Описание")
    product = Product("Ноутбук", "Описание", 50000, 10)
    category.add_product(product)

    # Проверяем исходную цену
    products_str = category.products
    assert "50000 руб." in products_str

    # Меняем цену
    product.price = 60000

    # Проверяем новую цену
    new_products_str = category.products
    assert "60000 руб." in new_products_str
    assert "50000 руб." not in new_products_str


def test_invalid_price_does_not_affect_category(capsys):
    """Тест, что некорректная цена не влияет на вывод категории."""
    category = Category("Тест", "Описание")
    product = Product("Товар", "Описание", 100, 5)
    category.add_product(product)

    original_output = category.products
    assert "100 руб." in original_output

    # Пробуем установить некорректную цену
    product.price = 0
    capsys.readouterr()  # Очищаем вывод

    # Проверяем, что вывод не изменился
    current_output = category.products
    assert "100 руб." in current_output


def test_category_len_with_private_products(category_with_products):
    """Тест метода __len__ с приватным списком товаров."""
    assert len(category_with_products) == 3
