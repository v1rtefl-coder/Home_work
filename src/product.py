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
        self.price = price
        self.quantity = quantity
