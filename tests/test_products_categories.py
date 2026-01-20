import pytest
from src.product import Product
from src.category import Category


def test_category_creation():
    """Тест создания категории."""
    category = Category("Электроника", "Техника и гаджеты")
    assert category.name == "Электроника"
    assert category.description == "Техника и гаджеты"
    assert Category.total_categories > 0


def test_private_products_list():
    """Тест что список товаров приватный."""
    category = Category("Тест", "Описание")

    # Нельзя получить доступ напрямую
    with pytest.raises(AttributeError):
        _ = category.__products


def test_add_product():
    """Тест добавления товара в категорию."""
    category = Category("Тест", "Описание")
    product = Product("Товар", "Описание товара", 100, 5)

    category.add_product(product)
    assert category.get_products_count() == 1
    assert Category.total_products == 1


def test_products_getter_empty():
    """Тест геттера products для пустой категории."""
    category = Category("Пустая", "Описание")
    assert category.products == "В категории нет товаров"


def test_products_getter_format():
    """Тест формата геттера products."""
    category = Category("Тест", "Описание")

    # Создаем и добавляем товары
    product1 = Product("Ноутбук", "Мощный ноутбук", 50000, 10)
    product2 = Product("Смартфон", "Новый смартфон", 30000, 15)

    category.add_product(product1)
    category.add_product(product2)

    # Получаем строку с товарами
    result = category.products

    # Проверяем формат
    assert "Ноутбук, 50000 руб. Остаток: 10 шт." in result
    assert "Смартфон, 30000 руб. Остаток: 15 шт." in result

    # Проверяем разделение строк
    lines = result.split('\n')
    assert len(lines) == 2


def test_product_creation():
    """Тест создания товара."""
    product = Product("Товар", "Описание товара", 100, 5)
    assert product.name == "Товар"
    assert product.description == "Описание товара"
    assert product.quantity == 5


def test_private_price():
    """Тест что цена приватная."""
    product = Product("Товар", "Описание", 100, 5)

    # Нельзя получить доступ напрямую
    with pytest.raises(AttributeError):
        _ = product.__price


def test_price_getter():
    """Тест геттера цены."""
    product = Product("Товар", "Описание", 100, 5)
    assert product.price == 100


def test_price_setter_valid():
    """Тест сеттера с корректной ценой."""
    product = Product("Товар", "Описание", 100, 5)
    product.price = 150
    assert product.price == 150


def test_price_setter_zero(capsys):
    """Тест сеттера с нулевой ценой."""
    product = Product("Товар", "Описание", 100, 5)

    product.price = 0
    captured = capsys.readouterr()

    assert "Цена не должна быть нулевая или отрицательная" in captured.out
    assert product.price == 100  # Цена не изменилась


def test_price_setter_negative(capsys):
    """Тест сеттера с отрицательной ценой."""
    product = Product("Товар", "Описание", 100, 5)

    product.price = -50
    captured = capsys.readouterr()

    assert "Цена не должна быть нулевая или отрицательная" in captured.out
    assert product.price == 100  # Цена не изменилась


def test_new_product_class_method():
    """Тест класс-метода new_product."""
    # Создаем товар через класс-метод
    product = Product.new_product(
        name="Новый товар",
        description="Описание нового товара",
        price=1000,
        quantity=5
    )

    # Проверяем что это объект Product
    assert isinstance(product, Product)

    # Проверяем атрибуты
    assert product.name == "Новый товар"
    assert product.description == "Описание нового товара"
    assert product.price == 1000
    assert product.quantity == 5


def test_new_product_multiple():
    """Тест создания нескольких товаров через new_product."""
    product1 = Product.new_product("Товар1", "Описание1", 100, 10)
    product2 = Product.new_product("Товар2", "Описание2", 200, 20)

    # Проверяем что это разные объекты
    assert product1 is not product2
    assert product1.name == "Товар1"
    assert product2.name == "Товар2"
    assert product1.price == 100
    assert product2.price == 200


def test_full_workflow():
    """Тест полного рабочего процесса."""
    # Создаем категорию
    electronics = Category("Электроника", "Техника")

    # Создаем товары через new_product
    laptop = Product.new_product("Ноутбук", "Игровой ноутбук", 50000, 3)
    phone = Product.new_product("Смартфон", "Флагман", 30000, 5)

    # Добавляем товары в категорию
    electronics.add_product(laptop)
    electronics.add_product(phone)

    # Проверяем количество товаров
    assert electronics.get_products_count() == 2

    # Проверяем вывод через геттер products
    result = electronics.products
    assert "Ноутбук, 50000 руб. Остаток: 3 шт." in result
    assert "Смартфон, 30000 руб. Остаток: 5 шт." in result

    # Меняем цену товара
    laptop.price = 55000
    assert laptop.price == 55000

    # Проверяем что изменение цены отразилось в выводе
    new_result = electronics.products
    assert "Ноутбук, 55000 руб. Остаток: 3 шт." in new_result

    # Пробуем установить некорректную цену
    laptop.price = -100
    # Цена должна остаться прежней
    assert laptop.price == 55000


def test_category_counters():
    """Тест счетчиков категорий и товаров."""
    # Сбрасываем счетчики (если нужно)
    Category.total_categories = 0
    Category.total_products = 0

    # Создаем категории
    cat1 = Category("Кат1", "Описание1")
    cat2 = Category("Кат2", "Описание2")

    # Создаем товары
    prod1 = Product.new_product("Товар1", "Описание1", 100, 5)
    prod2 = Product.new_product("Товар2", "Описание2", 200, 3)
    prod3 = Product.new_product("Товар3", "Описание3", 300, 2)

    # Добавляем товары
    cat1.add_product(prod1)
    cat1.add_product(prod2)
    cat2.add_product(prod3)

    # Проверяем счетчики
    assert Category.total_categories == 2
    assert Category.total_products == 3
