from .base_container import BaseContainer
from .product import Product


class Category(BaseContainer):
    """Класс категории товаров."""

    total_categories = 0
    total_products = 0

    def __init__(self, name: str, description: str):
        super().__init__(name, description)
        self.__products = []  # Приватный список товаров
        Category.total_categories += 1

    def add_product(self, product):
        """Добавляет товар в категорию."""
        # Проверяем что объект является Product или его наследником
        if not isinstance(product, Product):
            raise TypeError("В категорию можно добавлять только объекты класса Product или его наследников")

        self.__products.append(product)
        Category.total_products += 1

    @property
    def products(self):
        """Геттер для получения списка товаров в виде строк."""
        if not self.__products:
            return "В категории нет товаров"

        return "\n".join(str(product) for product in self.__products)

    def __str__(self):
        """Строковое представление категории."""
        total_quantity = self.get_total_quantity()
        return f"{self.name}, количество продуктов: {total_quantity} шт."

    def get_total_quantity(self) -> int:
        """Получение общего количества товаров."""
        return sum(product.quantity for product in self.__products)

    def get_total_value(self) -> float:
        """Получение общей стоимости товаров в категории."""
        return sum(product.price * product.quantity for product in self.__products)

    def get_products_count(self):
        """Метод для получения количества товаров в категории."""
        return len(self.__products)

    def get_average_price(self) -> float:
        """Получение средней цены товаров в категории.

        Returns:
            float: Средняя цена товаров

        Note:
            Если в категории нет товаров, возвращает 0
            Если сумма всех товаров равна 0, возвращает 0
        """
        try:
            # Пытаемся вычислить среднюю цену
            total_value = self.get_total_value()
            total_quantity = self.get_total_quantity()

            if total_quantity == 0:
                return 0

            average_price = total_value / total_quantity
            return average_price

        except ZeroDivisionError:
            # Обрабатываем деление на ноль
            return 0

        except Exception:
            # На всякий случай обрабатываем любые другие исключения
            return 0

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
        """Возвращает следующий товар."""
        if self.index < len(self.products):
            product = self.products[self.index]
            self.index += 1
            return product
        else:
            raise StopIteration
