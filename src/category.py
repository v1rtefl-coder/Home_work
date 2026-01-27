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
        self.__products = []  # Список объектов класса Product

        # Увеличиваем счетчик категорий при создании новой категории
        Category.total_categories += 1

    def add_product(self, product: 'Product'):
        """Добавление товара в категорию.

        Args:
            product (Product): Объект класса Product для добавления
        """
        self.__products.append(product)
        # Увеличиваем счетчик уникальных товаров при добавлении нового товара
        Category.total_products += 1

    @property
    def products(self):
        """Геттер для получения списка товаров в виде строк."""
        if not self.__products:
            return "В категории нет товаров"

        # Оптимизация: используем __str__ каждого продукта
        return "\n".join(str(product) for product in self.__products)

    def __str__(self):
        """Строковое представление категории.

        Returns:
            str: В формате "Название категории, количество продуктов: X шт."
        """
        total_quantity = sum(product.quantity for product in self.__products)
        return f"{self.name}, количество продуктов: {total_quantity} шт."

    def get_products_count(self):
        """Метод для получения количества товаров в категории."""
        return len(self.__products)

    def __iter__(self):
        """Возвращает итератор для перебора товаров категории."""
        return CategoryIterator(self.__products)


class CategoryIterator:
    """Класс для итерации по товарам категории."""

    def __init__(self, products):
        self.products = products
        self.index = 0

    def __iter__(self):
        """Возвращает себя как итератор."""
        return self

    def __next__(self):
        """Возвращает следующий товар.

        Returns:
            Product: Следующий товар в категории

        Raises:
            StopIteration: Когда товары закончились
        """
        if self.index < len(self.products):
            product = self.products[self.index]
            self.index += 1
            return product
        else:
            raise StopIteration


class CategoryIterator:
    """Класс для итерации по товарам категории."""

    def __init__(self, products):
        self.products = products
        self.index = 0

    def __iter__(self):
        """Возвращает себя как итератор."""
        return self

    def __next__(self):
        """Возвращает следующий товар."""
        if self.index < len(self.products):
            product = self.products[self.index]
            self.index += 1
            return product
        else:
            raise StopIteration
