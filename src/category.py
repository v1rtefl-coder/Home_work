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
        """Геттер для получения списка товаров в виде строк.

        Returns:
            str: Строка с товарами в формате:
                 Название продукта, X руб. Остаток: X шт.
                 Каждый товар с новой строки
        """
        if not self.__products:
            return "В категории нет товаров"

        result_lines = []
        for product in self.__products:
            # Форматируем каждую строку как требуется
            line = f"{product.name}, {product.price} руб. Остаток: {product.quantity} шт."
            result_lines.append(line)

        return "\n".join(result_lines)

    def get_products_count(self):
        """Метод для получения количества товаров в категории."""
        return len(self.__products)
