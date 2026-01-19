import pytest
from src.product import Product
from src.category import Category


@pytest.fixture
def sample_product():
    """Фикстура для создания тестового продукта"""
    return Product("Тестовый товар", "Описание тестового товара", 1000.0, 10)


@pytest.fixture
def sample_category():
    """Фикстура для создания тестовой категории"""
    return Category("Тестовая категория", "Описание тестовой категории")


@pytest.fixture
def sample_category_with_products():
    """Фикстура для создания категории с товарами"""
    category = Category("Электроника", "Технические устройства")

    # Создаем и добавляем товары
    products = [
        Product("Смартфон", "Мобильный телефон", 30000.0, 15),
        Product("Ноутбук", "Переносной компьютер", 80000.0, 8),
        Product("Наушники", "Беспроводные наушники", 5000.0, 25)
    ]

    for product in products:
        category.add_product(product)

    return category


@pytest.fixture
def reset_counters():
    """Фикстура для сброса счетчиков перед тестом"""
    # Сохраняем текущие значения
    old_categories = Category.total_categories
    old_products = Category.total_products

    # Сбрасываем счетчики
    Category.total_categories = 0
    Category.total_products = 0

    yield  # Выполняем тест

    # Восстанавливаем значения (опционально)
    Category.total_categories = old_categories
    Category.total_products = old_products


@pytest.fixture
def electronics_category():
    """Фикстура для категории электроники"""
    return Category("Электроника", "Все виды электронных устройств")


@pytest.fixture
def clothing_category():
    """Фикстура для категории одежды"""
    return Category("Одежда", "Мужская и женская одежда")


@pytest.fixture
def phone_product():
    """Фикстура для продукта 'телефон'"""
    return Product("iPhone 15", "Смартфон Apple", 99999.99, 5)


@pytest.fixture
def laptop_product():
    """Фикстура для продукта 'ноутбук'"""
    return Product("MacBook Pro", "Ноутбук Apple", 199999.99, 3)
