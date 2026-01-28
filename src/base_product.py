from abc import ABC, abstractmethod


class BaseProduct(ABC):
    """Абстрактный базовый класс для всех продуктов."""

    @abstractmethod
    def __init__(self, name: str, description: str, price: float, quantity: int):
        self.name = name
        self.description = description
        self.__price = price
        self.quantity = quantity

    @property
    @abstractmethod
    def price(self):
        """Геттер для получения цены."""
        pass

    @price.setter
    @abstractmethod
    def price(self, new_price: float):
        """Сеттер для установки цены."""
        pass

    @abstractmethod
    def __str__(self):
        """Строковое представление продукта."""
        pass

    @abstractmethod
    def __add__(self, other):
        """Сложение продуктов."""
        pass

    @classmethod
    @abstractmethod
    def new_product(cls, name: str, description: str, price: float, quantity: int):
        """Создание нового продукта."""
        pass
