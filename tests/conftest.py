import pytest
from src.product import Product
from src.category import Category


@pytest.fixture
def sample_category():
    """Фикстура для создания тестовой категории."""
    Category.total_categories = 0
    Category.total_products = 0
    return Category("Электроника", "Техника и гаджеты")


@pytest.fixture
def sample_product():
    """Фикстура для создания тестового товара."""
    return Product("Тестовый товар", "Описание товара", 100, 5)


@pytest.fixture
def sample_products():
    """Фикстура для создания нескольких тестовых товаров."""
    return [
        Product("Ноутбук", "Мощный ноутбук для работы", 50000, 10),
        Product("Смартфон", "Современный смартфон", 30000, 15),
        Product("Планшет", "Легкий планшет для чтения", 25000, 8)
    ]


@pytest.fixture
def category_with_products(sample_category, sample_products):
    """Фикстура для категории с добавленными товарами."""
    category = sample_category
    for product in sample_products:
        category.add_product(product)
    return category


@pytest.fixture(autouse=True)
def reset_counters():
    """Автоматически сбрасываем счетчики перед каждым тестом."""
    Category.total_categories = 0
    Category.total_products = 0
    yield
    Category.total_categories = 0
    Category.total_products = 0
