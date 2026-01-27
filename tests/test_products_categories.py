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


def test_product_str():
    """Тест строкового представления продукта."""
    product = Product("Ноутбук", "Мощный ноутбук", 50000, 10)

    # Проверяем точный формат
    assert str(product) == "Ноутбук, 50000 руб. Остаток: 10 шт."

    # Проверяем что price используется через геттер
    product.price = 55000
    assert str(product) == "Ноутбук, 55000 руб. Остаток: 10 шт."


def test_product_str_format():
    """Тест разных форматов для Product.__str__."""
    # Разные цены
    product1 = Product("Товар1", "Описание", 100, 5)
    assert str(product1) == "Товар1, 100 руб. Остаток: 5 шт."

    # Дробная цена
    product2 = Product("Товар2", "Описание", 99.99, 3)
    assert str(product2) == "Товар2, 99.99 руб. Остаток: 3 шт."

    # Большое количество
    product3 = Product("Товар3", "Описание", 50, 1000)
    assert str(product3) == "Товар3, 50 руб. Остаток: 1000 шт."


def test_category_str():
    """Тест строкового представления категории."""
    category = Category("Электроника", "Техника")

    # Пустая категория
    assert str(category) == "Электроника, количество продуктов: 0 шт."

    # Добавляем товары
    product1 = Product("Ноутбук", "Описание", 50000, 10)
    product2 = Product("Смартфон", "Описание", 30000, 15)

    category.add_product(product1)
    category.add_product(product2)

    # Сумма quantity = 10 + 15 = 25
    assert str(category) == "Электроника, количество продуктов: 25 шт."

    # Добавляем еще товар
    product3 = Product("Планшет", "Описание", 25000, 8)
    category.add_product(product3)

    # Сумма quantity = 10 + 15 + 8 = 33
    assert str(category) == "Электроника, количество продуктов: 33 шт."


def test_category_str_with_zero_quantity():
    """Тест Category.__str__ с товарами нулевого количества."""
    category = Category("Тест", "Описание")

    # Товар с нулевым количеством
    product = Product("Товар", "Описание", 100, 0)
    category.add_product(product)

    assert str(category) == "Тест, количество продуктов: 0 шт."


def test_product_addition():
    """Тест сложения продуктов."""
    product1 = Product("Ноутбук", "Описание", 50000, 10)  # 50000 * 10 = 500000
    product2 = Product("Смартфон", "Описание", 30000, 15)  # 30000 * 15 = 450000

    # Сумма: 500000 + 450000 = 950000
    total = product1 + product2
    assert total == 950000

    # Проверяем коммутативность
    total2 = product2 + product1
    assert total2 == 950000


def test_product_addition_with_fractions():
    """Тест сложения продуктов с дробными ценами."""
    product1 = Product("Товар1", "Описание", 99.99, 5)  # 99.99 * 5 = 499.95
    product2 = Product("Товар2", "Описание", 50.50, 2)  # 50.50 * 2 = 101.0

    total = product1 + product2
    # 499.95 + 101.0 = 600.95
    assert total == 600.95


def test_product_addition_with_zero():
    """Тест сложения продуктов с нулевым количеством."""
    product1 = Product("Товар1", "Описание", 100, 0)  # 100 * 0 = 0
    product2 = Product("Товар2", "Описание", 200, 5)  # 200 * 5 = 1000

    total = product1 + product2
    assert total == 1000

    total2 = product2 + product1
    assert total2 == 1000


def test_product_addition_type_error():
    """Тест ошибки при сложении с не-Product."""
    product = Product("Товар", "Описание", 100, 5)

    with pytest.raises(TypeError, match="Можно складывать только объекты класса Product"):
        _ = product + "не продукт"

    with pytest.raises(TypeError, match="Можно складывать только объекты класса Product"):
        _ = product + 100


def test_category_iterator():
    """Тест итератора категории."""
    category = Category("Электроника", "Техника")

    # Создаем товары
    product1 = Product("Ноутбук", "Описание1", 50000, 10)
    product2 = Product("Смартфон", "Описание2", 30000, 15)
    product3 = Product("Планшет", "Описание3", 25000, 8)

    # Добавляем товары
    category.add_product(product1)
    category.add_product(product2)
    category.add_product(product3)

    # Используем цикл for
    products_from_iteration = []
    for product in category:
        products_from_iteration.append(product)

    # Проверяем что все товары перебрались
    assert len(products_from_iteration) == 3
    assert products_from_iteration[0] == product1
    assert products_from_iteration[1] == product2
    assert products_from_iteration[2] == product3


def test_category_iterator_empty():
    """Тест итератора пустой категории."""
    category = Category("Пустая", "Описание")

    # Цикл for не должен выполнять итерации
    products = []
    for product in category:
        products.append(product)

    assert len(products) == 0


def test_category_iterator_direct():
    """Тест прямого использования итератора."""
    category = Category("Тест", "Описание")

    product1 = Product("Товар1", "Описание", 100, 5)
    product2 = Product("Товар2", "Описание", 200, 3)

    category.add_product(product1)
    category.add_product(product2)

    # Получаем итератор
    iterator = iter(category)

    # Используем next()
    first_product = next(iterator)
    assert first_product == product1

    second_product = next(iterator)
    assert second_product == product2

    # Должны получить StopIteration
    with pytest.raises(StopIteration):
        next(iterator)


def test_category_iterator_multiple_loops():
    """Тест нескольких циклов по одной категории."""
    category = Category("Тест", "Описание")

    product1 = Product("Товар1", "Описание", 100, 5)
    product2 = Product("Товар2", "Описание", 200, 3)

    category.add_product(product1)
    category.add_product(product2)

    # Первый цикл
    count1 = 0
    for product in category:
        count1 += 1

    # Второй цикл (должен начаться сначала)
    count2 = 0
    for product in category:
        count2 += 1

    assert count1 == 2
    assert count2 == 2


def test_category_iterator_products_generator():
    """Тест что итератор использует тот же список продуктов."""
    category = Category("Тест", "Описание")

    product1 = Product("Товар1", "Описание", 100, 5)
    category.add_product(product1)

    # Меняем товар после добавления
    product1.price = 150

    # Итератор должен вернуть обновленный товар
    for product in category:
        assert product.price == 150


def test_full_workflow():
    """Тест полного рабочего процесса со всеми новыми функциями."""
    # Создаем категорию
    electronics = Category("Электроника", "Техника")

    # Создаем товары через new_product
    laptop = Product.new_product("Ноутбук", "Игровой", 50000, 3)
    phone = Product.new_product("Смартфон", "Флагман", 30000, 5)
    tablet = Product.new_product("Планшет", "Графический", 25000, 2)

    # Добавляем товары
    electronics.add_product(laptop)
    electronics.add_product(phone)
    electronics.add_product(tablet)

    # 1. Проверяем __str__ категории (сумма quantity = 3+5+2=10)
    assert str(electronics) == "Электроника, количество продуктов: 10 шт."

    # 2. Проверяем геттер products (использует Product.__str__)
    products_str = electronics.products
    assert "Ноутбук, 50000 руб. Остаток: 3 шт." in products_str
    assert "Смартфон, 30000 руб. Остаток: 5 шт." in products_str
    assert "Планшет, 25000 руб. Остаток: 2 шт." in products_str

    # 3. Проверяем Product.__str__
    assert str(laptop) == "Ноутбук, 50000 руб. Остаток: 3 шт."

    # 4. Проверяем Product.__add__
    # Ноутбук: 50000 * 3 = 150000
    # Смартфон: 30000 * 5 = 150000
    # Сумма: 300000
    total_value = laptop + phone
    assert total_value == 300000

    # 5. Проверяем итератор
    product_names = [p.name for p in electronics]
    assert product_names == ["Ноутбук", "Смартфон", "Планшет"]

    # 6. Проверяем сеттер цены
    laptop.price = 55000
    assert str(laptop) == "Ноутбук, 55000 руб. Остаток: 3 шт."
    assert laptop.price == 55000
