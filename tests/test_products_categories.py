from src.product import Product
from src.category import Category


# Тесты для класса Product
def test_product_initialization():
    """Тест корректности инициализации объекта Product"""
    product = Product(
        name="Телефон",
        description="Смартфон",
        price=50000.99,
        quantity=10
    )

    assert product.name == "Телефон"
    assert product.description == "Смартфон"
    assert product.price == 50000.99
    assert product.quantity == 10


def test_product_with_different_data():
    """Тест создания продукта с разными данными"""
    product = Product(
        name="Ноутбук",
        description="Игровой ноутбук",
        price=150000.50,
        quantity=5
    )

    assert product.name == "Ноутбук"
    assert product.description == "Игровой ноутбук"
    assert product.price == 150000.50
    assert product.quantity == 5


def test_product_price_type():
    """Тест типа данных цены"""
    product = Product("Тест", "Тест", 100.50, 1)
    assert isinstance(product.price, float)


def test_product_quantity_type():
    """Тест типа данных количества"""
    product = Product("Тест", "Тест", 100.0, 5)
    assert isinstance(product.quantity, int)


# Тесты для класса Category
def test_category_initialization():
    """Тест корректности инициализации объекта Category"""
    category = Category(
        name="Электроника",
        description="Электронные устройства"
    )

    assert category.name == "Электроника"
    assert category.description == "Электронные устройства"
    assert category.products == []


def test_category_with_different_data():
    """Тест создания категории с разными данными"""
    category = Category(
        name="Одежда",
        description="Мужская и женская одежда"
    )

    assert category.name == "Одежда"
    assert category.description == "Мужская и женская одежда"
    assert len(category.products) == 0


def test_add_product_to_category():
    """Тест добавления продукта в категорию"""
    category = Category("Тест", "Тест")
    product = Product("Товар", "Описание", 100.0, 5)

    category.add_product(product)

    assert len(category.products) == 1
    assert category.products[0] == product
    assert category.products[0].name == "Товар"


def test_add_multiple_products():
    """Тест добавления нескольких продуктов в категорию"""
    category = Category("Тест", "Тест")
    product1 = Product("Товар1", "Описание1", 100.0, 1)
    product2 = Product("Товар2", "Описание2", 200.0, 2)
    product3 = Product("Товар3", "Описание3", 300.0, 3)

    category.add_product(product1)
    category.add_product(product2)
    category.add_product(product3)

    assert len(category.products) == 3
    assert category.products[0] == product1
    assert category.products[1] == product2
    assert category.products[2] == product3


# Тесты для счетчиков
def test_category_counter_initial():
    """Тест начального значения счетчика категорий"""
    # Сброс счетчиков
    Category.total_categories = 0
    Category.total_products = 0

    assert Category.total_categories == 0


def test_product_counter_initial():
    """Тест начального значения счетчика товаров"""
    # Сброс счетчиков
    Category.total_categories = 0
    Category.total_products = 0

    assert Category.total_products == 0


def test_category_counter_increments():
    """Тест увеличения счетчика категорий"""
    # Сброс счетчиков
    Category.total_categories = 0
    Category.total_products = 0

    initial_count = Category.total_categories

    Category("Категория 1", "Описание 1")
    Category("Категория 2", "Описание 2")
    Category("Категория 3", "Описание 3")

    assert Category.total_categories == initial_count + 3
    assert Category.total_categories == 3


def test_product_counter_increments():
    """Тест увеличения счетчика товаров"""
    # Сброс счетчиков
    Category.total_categories = 0
    Category.total_products = 0

    category = Category("Тест", "Тест")
    initial_count = Category.total_products

    category.add_product(Product("Товар1", "Описание", 100.0, 1))
    category.add_product(Product("Товар2", "Описание", 200.0, 2))

    assert Category.total_products == initial_count + 2
    assert Category.total_products == 2


def test_counters_work_together():
    """Тест совместной работы счетчиков категорий и товаров"""
    # Сброс счетчиков
    Category.total_categories = 0
    Category.total_products = 0

    cat1 = Category("Электроника", "Техника")
    cat2 = Category("Одежда", "Одежда")

    cat1.add_product(Product("Телефон", "Смартфон", 50000.0, 10))
    cat1.add_product(Product("Ноутбук", "Игровой", 150000.0, 5))

    cat2.add_product(Product("Футболка", "Хлопок", 1500.0, 50))
    cat2.add_product(Product("Джинсы", "Деним", 3000.0, 30))
    cat2.add_product(Product("Куртка", "Зимняя", 7000.0, 15))

    assert Category.total_categories == 2
    assert Category.total_products == 5
    assert len(cat1.products) == 2
    assert len(cat2.products) == 3


def test_product_counter_with_multiple_categories():
    """Тест счетчика товаров при работе с несколькими категориями"""
    # Сброс счетчиков
    Category.total_categories = 0
    Category.total_products = 0

    cat1 = Category("Кат1", "Описание")
    cat2 = Category("Кат2", "Описание")

    product1 = Product("Товар1", "Описание", 100.0, 1)
    product2 = Product("Товар2", "Описание", 200.0, 2)
    product3 = Product("Товар3", "Описание", 300.0, 3)

    cat1.add_product(product1)
    cat1.add_product(product2)
    cat2.add_product(product3)

    assert Category.total_categories == 2
    assert Category.total_products == 3
    assert len(cat1.products) == 2
    assert len(cat2.products) == 1


def test_category_attributes_access():
    """Тест доступа к атрибутам класса через объект"""
    # Сброс счетчиков
    Category.total_categories = 0
    Category.total_products = 0

    # Создание категории
    category = Category("Тест", "Тест")

    # Проверка доступа через объект
    assert category.total_categories == 1
    assert category.total_products == 0

    # Добавление товара
    category.add_product(Product("Товар", "Описание", 100.0, 5))

    # Проверка после добавления
    assert category.total_products == 1
    assert Category.total_products == 1

    # Дополнительные проверки
    assert category.name == "Тест"
    assert len(category.products) == 1
    assert category.products[0].name == "Товар"
