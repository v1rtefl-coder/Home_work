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
        """Геттер для получения строкового представления списка товаров.

        Returns:
            str: Строка с перечислением всех товаров в формате:
                 Название продукта, 80 руб. Остаток: 15 шт.
                 Каждый товар с новой строки
        """
        result = []
        for product in self.__products:
            result.append(str(product))
        return "\n".join(result) if result else "В категории нет товаров"

    def __str__(self):
        """Строковое представление категории с количеством товаров."""
        return f"{self.name}, количество продуктов: {len(self.__products)} шт."

    def __len__(self):
        """Возвращает количество товаров в категории."""
        return len(self.__products)
