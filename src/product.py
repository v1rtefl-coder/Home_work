class Product:
    def __init__(self, name: str, description: str, price: float, quantity: int):
        """Инициализация продукта.

        Args:
            name (str): Название продукта
            description (str): Описание продукта
            price (float): Цена продукта (может быть с копейками)
            quantity (int): Количество в наличии (в штуках)
        """
        self.name = name
        self.description = description
        self.__price = price
        self.quantity = quantity

    @property
    def price(self):
        """Геттер для получения цены товара.

        Returns:
            float: Цена товара
        """
        return self.__price

    @price.setter
    def price(self, new_price: float):
        """Сеттер для установки цены товара с проверкой.

        Args:
            new_price (float): Новая цена товара

        Note:
            Если цена <= 0, выводит сообщение об ошибке и не меняет цену
        """
        if new_price <= 0:
            print("Цена не должна быть нулевая или отрицательная")
        else:
            self.__price = new_price

    @classmethod
    def new_product(cls, name: str, description: str, price: float, quantity: int):
        """Класс-метод для создания нового продукта"""
        return cls(name, description, price, quantity)

    def __str__(self):
        """Строковое представление продукта.

        Returns:
            str: В формате "Название продукта, X руб. Остаток: X шт."
        """
        return f"{self.name}, {self.price} руб. Остаток: {self.quantity} шт."

    def __add__(self, other):
        """Сложение продуктов для получения общей стоимости.

        Args:
            other: Другой объект Product

        Returns:
            float: Суммарная стоимость всех товаров на складе

        Raises:
            TypeError: Если other не является объектом Product
        """
        if type(self) != type(other):
            raise TypeError("Можно складывать только товары одного типа")

        return (self.price * self.quantity) + (other.price * other.quantity)


class Smartphone(Product):
    """Класс для смартфонов."""

    def __init__(self, name: str, description: str, price: float, quantity: int,
                 efficiency: float, model: str, memory: int, color: str):
        super().__init__(name, description, price, quantity)
        self.efficiency = efficiency  # Производительность
        self.model = model  # Модель
        self.memory = memory  # Объем памяти (в ГБ)
        self.color = color  # Цвет

    def __str__(self):
        """Строковое представление смартфона."""
        return f"{self.name} ({self.model}), {self.price} руб. Остаток: {self.quantity} шт."


class LawnGrass(Product):
    """Класс для газонной травы."""

    def __init__(self, name: str, description: str, price: float, quantity: int,
                 country: str, germination_period: int, color: str):
        super().__init__(name, description, price, quantity)
        self.country = country  # Страна-производитель
        self.germination_period = germination_period  # Срок прорастания (в днях)
        self.color = color  # Цвет

    def __str__(self):
        """Строковое представление газонной травы."""
        return f"{self.name} ({self.country}), {self.price} руб. Остаток: {self.quantity} шт."
