from src.product import Product


class Category:
    # Атрибуты класса (общие для всех объектов)
    total_categories = 0  # Общее количество категорий
    total_products = 0  # Общее количество уникальных товаров

    def __init__(self, name: str, description: str):
        """Инициализация категории.

        Args:
            name (str): Название категории
            description (str): Описание категории
        """
        self.name = name
        self.description = description
        self.products = []  # Список объектов класса Product

        # Увеличиваем счетчик категорий при создании новой категории
        Category.total_categories += 1

    def add_product(self, product: Product):
        """Добавление товара в категорию.

        Args:
            product (Product): Объект класса Product для добавления
        """
        self.products.append(product)
        # Увеличиваем счетчик уникальных товаров при добавлении нового товара
        Category.total_products += 1
