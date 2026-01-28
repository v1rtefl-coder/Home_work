from src.base_product import BaseProduct
from src.Logging_mixin import LoggingMixin


class Product(LoggingMixin, BaseProduct):
    """Класс продукта с миксином логирования."""

    def __init__(self, name: str, description: str, price: float, quantity: int):
        # Проверяем что количество не равно нулю
        if quantity == 0:
            raise ValueError("Товар с нулевым количеством не может быть добавлен")

        # Вызываем __init__ миксина, который вызовет super().__init__
        super().__init__(name, description, price, quantity)

        # Инициализируем атрибуты
        self.name = name
        self.description = description
        self._BaseProduct__price = price
        self.quantity = quantity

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
        # Проверяем что other того же самого класса (не родительского)
        if type(self) is not type(other):
            raise TypeError("Можно складывать только товары одного типа")

        return (self.price * self.quantity) + (other.price * other.quantity)


class Smartphone(Product):
    """Класс для смартфонов."""

    def __init__(self, name: str, description: str, price: float, quantity: int,
                 efficiency: float, model: str, memory: int, color: str):
        # Вызываем родительский __init__ с базовыми параметрами
        super().__init__(name, description, price, quantity)

        # Инициализируем дополнительные атрибуты
        self.efficiency = efficiency
        self.model = model
        self.memory = memory
        self.color = color

    def __str__(self):
        """Строковое представление смартфона."""
        return f"{self.name} ({self.model}), {self.price} руб. Остаток: {self.quantity} шт."


class LawnGrass(Product):
    """Класс для газонной травы."""

    def __init__(self, name: str, description: str, price: float, quantity: int,
                 country: str, germination_period: int, color: str):
        # Вызываем родительский __init__ с базовыми параметрами
        super().__init__(name, description, price, quantity)

        # Инициализируем дополнительные атрибуты
        self.country = country
        self.germination_period = germination_period
        self.color = color

    def __str__(self):
        """Строковое представление газонной травы."""
        return f"{self.name} ({self.country}), {self.price} руб. Остаток: {self.quantity} шт."
