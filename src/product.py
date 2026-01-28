from src.base_product import BaseProduct
from src.Logging_mixin import LoggingMixin


class Product(LoggingMixin, BaseProduct):
    """Класс продукта с миксином логирования."""

    def __init__(self, name: str, description: str, price: float, quantity: int):
        # Вызовем __init__ миксина, который вызовет super().__init__
        super().__init__(name, description, price, quantity)

    @property
    def price(self):
        """Геттер для получения цены."""
        return self._BaseProduct__price

    @price.setter
    def price(self, new_price: float):
        """Сеттер для установки цены с проверкой."""
        if new_price <= 0:
            print("Цена не должна быть нулевая или отрицательная")
        else:
            self._BaseProduct__price = new_price

    @classmethod
    def new_product(cls, name: str, description: str, price: float, quantity: int):
        """Класс-метод для создания нового продукта."""
        return cls(name, description, price, quantity)

    def __str__(self):
        """Строковое представление продукта."""
        return f"{self.name}, {self.price} руб. Остаток: {self.quantity} шт."

    def __add__(self, other):
        """Сложение продуктов для получения общей стоимости."""
        # Проверяем что other того же класса
        if not isinstance(other, self.__class__):
            raise TypeError("Можно складывать только товары одного типа")

        return (self.price * self.quantity) + (other.price * other.quantity)


class Smartphone(Product):
    """Класс для смартфонов."""

    def __init__(self, name: str, description: str, price: float, quantity: int,
                 efficiency: float, model: str, memory: int, color: str):
        # Сохраняем дополнительные параметры для логирования
        self.efficiency = efficiency
        self.model = model
        self.memory = memory
        self.color = color

        # Вызываем __init__ родителя с базовыми параметрами
        super().__init__(name, description, price, quantity)

    def __str__(self):
        """Строковое представление смартфона."""
        return f"{self.name} ({self.model}), {self.price} руб. Остаток: {self.quantity} шт."


class LawnGrass(Product):
    """Класс для газонной травы."""

    def __init__(self, name: str, description: str, price: float, quantity: int,
                 country: str, germination_period: int, color: str):
        # Сохраняем дополнительные параметры для логирования
        self.country = country
        self.germination_period = germination_period
        self.color = color

        # Вызываем __init__ родителя с базовыми параметрами
        super().__init__(name, description, price, quantity)

    def __str__(self):
        """Строковое представление газонной травы."""
        return f"{self.name} ({self.country}), {self.price} руб. Остаток: {self.quantity} шт."
