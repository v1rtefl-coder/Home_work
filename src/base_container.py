from abc import ABC, abstractmethod


class BaseContainer(ABC):
    """Абстрактный базовый класс для контейнеров (категории, заказы)."""

    @abstractmethod
    def __init__(self, name: str, description: str):
        self.name = name
        self.description = description

    @abstractmethod
    def __str__(self):
        """Строковое представление контейнера."""
        pass

    @abstractmethod
    def get_total_quantity(self) -> int:
        """Получение общего количества товаров."""
        pass

    @abstractmethod
    def get_total_value(self) -> float:
        """Получение общей стоимости."""
        pass
