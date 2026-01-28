from .base_container import BaseContainer
from .product import Product


class Order(BaseContainer):
    """Класс заказа."""

    total_orders = 0

    def __init__(self, name: str, description: str, product: Product, quantity: int):
        """
        Инициализация заказа.

        Args:
            name: Название заказа
            description: Описание заказа
            product: Товар для заказа
            quantity: Количество товара
        """
        super().__init__(name, description)

        if not isinstance(product, Product):
            raise TypeError("Заказ может содержать только объекты класса Product или его наследников")

        if quantity <= 0:
            raise ValueError("Количество товара должно быть положительным")

        self.product = product
        self.quantity = quantity
        self.total_cost = product.price * quantity

        Order.total_orders += 1

    def __str__(self):
        """Строковое представление заказа."""
        return (f"Заказ: {self.name}\n"
                f"Товар: {self.product.name}\n"
                f"Количество: {self.quantity} шт.\n"
                f"Цена за единицу: {self.product.price} руб.\n"
                f"Итого: {self.total_cost} руб.")

    def get_total_quantity(self) -> int:
        """Получение общего количества товаров."""
        return self.quantity

    def get_total_value(self) -> float:
        """Получение общей стоимости."""
        return self.total_cost

    def __repr__(self):
        """Представление заказа для отладки."""
        return (f"Order(name={repr(self.name)}, "
                f"description={repr(self.description)}, "
                f"product={repr(self.product)}, "
                f"quantity={self.quantity})")
