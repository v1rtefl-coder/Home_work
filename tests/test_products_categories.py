import pytest
from src.product import Product, Smartphone, LawnGrass
from src.category import Category


def test_category_creation():
    """Тест создания категории."""
    category = Category("Электроника", "Техника и гаджеты")
    assert category.name == "Электроника"
    assert category.description == "Техника и гаджеты"
    assert Category.total_categories > 0


def test_private_products_list():
    """Тест что список товаров приватный."""
    category = Category("Тест", "Описание")

    # Нельзя получить доступ напрямую
    with pytest.raises(AttributeError):
        _ = category.__products


def test_add_product():
    """Тест добавления товара в категорию."""
    category = Category("Тест", "Описание")
    product = Product("Товар", "Описание товара", 100, 5)

    category.add_product(product)
    assert category.get_products_count() == 1
    assert Category.total_products == 1


def test_products_getter_empty():
    """Тест геттера products для пустой категории."""
    category = Category("Пустая", "Описание")
    assert category.products == "В категории нет товаров"


def test_products_getter_format():
    """Тест формата геттера products."""
    category = Category("Тест", "Описание")

    # Создаем и добавляем товары
    product1 = Product("Ноутбук", "Мощный ноутбук", 50000, 10)
    product2 = Product("Смартфон", "Новый смартфон", 30000, 15)

    category.add_product(product1)
    category.add_product(product2)

    # Получаем строку с товарами
    result = category.products

    # Проверяем формат
    assert "Ноутбук, 50000 руб. Остаток: 10 шт." in result
    assert "Смартфон, 30000 руб. Остаток: 15 шт." in result

    # Проверяем разделение строк
    lines = result.split('\n')
    assert len(lines) == 2


def test_product_creation():
    """Тест создания товара."""
    product = Product("Товар", "Описание товара", 100, 5)
    assert product.name == "Товар"
    assert product.description == "Описание товара"
    assert product.quantity == 5


def test_private_price():
    """Тест что цена приватная."""
    product = Product("Товар", "Описание", 100, 5)

    # Нельзя получить доступ напрямую
    with pytest.raises(AttributeError):
        _ = product.__price


def test_price_getter():
    """Тест геттера цены."""
    product = Product("Товар", "Описание", 100, 5)
    assert product.price == 100


def test_price_setter_valid():
    """Тест сеттера с корректной ценой."""
    product = Product("Товар", "Описание", 100, 5)
    product.price = 150
    assert product.price == 150


def test_price_setter_zero(capsys):
    """Тест сеттера с нулевой ценой."""
    product = Product("Товар", "Описание", 100, 5)

    product.price = 0
    captured = capsys.readouterr()

    assert "Цена не должна быть нулевая или отрицательная" in captured.out
    assert product.price == 100  # Цена не изменилась


def test_price_setter_negative(capsys):
    """Тест сеттера с отрицательной ценой."""
    product = Product("Товар", "Описание", 100, 5)

    product.price = -50
    captured = capsys.readouterr()

    assert "Цена не должна быть нулевая или отрицательная" in captured.out
    assert product.price == 100  # Цена не изменилась


def test_new_product_class_method():
    """Тест класс-метода new_product."""
    # Создаем товар через класс-метод
    product = Product.new_product(
        name="Новый товар",
        description="Описание нового товара",
        price=1000,
        quantity=5
    )

    # Проверяем что это объект Product
    assert isinstance(product, Product)

    # Проверяем атрибуты
    assert product.name == "Новый товар"
    assert product.description == "Описание нового товара"
    assert product.price == 1000
    assert product.quantity == 5


def test_new_product_multiple():
    """Тест создания нескольких товаров через new_product."""
    product1 = Product.new_product("Товар1", "Описание1", 100, 10)
    product2 = Product.new_product("Товар2", "Описание2", 200, 20)

    # Проверяем что это разные объекты
    assert product1 is not product2
    assert product1.name == "Товар1"
    assert product2.name == "Товар2"
    assert product1.price == 100
    assert product2.price == 200


def test_category_counters():
    """Тест счетчиков категорий и товаров."""
    # Сбрасываем счетчики (если нужно)
    Category.total_categories = 0
    Category.total_products = 0

    # Создаем категории
    cat1 = Category("Кат1", "Описание1")
    cat2 = Category("Кат2", "Описание2")

    # Создаем товары
    prod1 = Product.new_product("Товар1", "Описание1", 100, 5)
    prod2 = Product.new_product("Товар2", "Описание2", 200, 3)
    prod3 = Product.new_product("Товар3", "Описание3", 300, 2)

    # Добавляем товары
    cat1.add_product(prod1)
    cat1.add_product(prod2)
    cat2.add_product(prod3)

    # Проверяем счетчики
    assert Category.total_categories == 2
    assert Category.total_products == 3


def test_product_str():
    """Тест строкового представления продукта."""
    product = Product("Ноутбук", "Мощный ноутбук", 50000, 10)

    # Проверяем точный формат
    assert str(product) == "Ноутбук, 50000 руб. Остаток: 10 шт."

    # Проверяем что price используется через геттер
    product.price = 55000
    assert str(product) == "Ноутбук, 55000 руб. Остаток: 10 шт."


def test_product_str_format():
    """Тест разных форматов для Product.__str__."""
    # Разные цены
    product1 = Product("Товар1", "Описание", 100, 5)
    assert str(product1) == "Товар1, 100 руб. Остаток: 5 шт."

    # Дробная цена
    product2 = Product("Товар2", "Описание", 99.99, 3)
    assert str(product2) == "Товар2, 99.99 руб. Остаток: 3 шт."

    # Большое количество
    product3 = Product("Товар3", "Описание", 50, 1000)
    assert str(product3) == "Товар3, 50 руб. Остаток: 1000 шт."


def test_category_str():
    """Тест строкового представления категории."""
    category = Category("Электроника", "Техника")

    # Пустая категория
    assert str(category) == "Электроника, количество продуктов: 0 шт."

    # Добавляем товары
    product1 = Product("Ноутбук", "Описание", 50000, 10)
    product2 = Product("Смартфон", "Описание", 30000, 15)

    category.add_product(product1)
    category.add_product(product2)

    # Сумма quantity = 10 + 15 = 25
    assert str(category) == "Электроника, количество продуктов: 25 шт."

    # Добавляем еще товар
    product3 = Product("Планшет", "Описание", 25000, 8)
    category.add_product(product3)

    # Сумма quantity = 10 + 15 + 8 = 33
    assert str(category) == "Электроника, количество продуктов: 33 шт."


def test_category_str_with_zero_quantity():
    """Тест Category.__str__ с товарами нулевого количества."""
    category = Category("Тест", "Описание")

    # Товар с нулевым количеством
    product = Product("Товар", "Описание", 100, 0)
    category.add_product(product)

    assert str(category) == "Тест, количество продуктов: 0 шт."


def test_product_addition():
    """Тест сложения продуктов."""
    product1 = Product("Ноутбук", "Описание", 50000, 10)  # 50000 * 10 = 500000
    product2 = Product("Смартфон", "Описание", 30000, 15)  # 30000 * 15 = 450000

    # Сумма: 500000 + 450000 = 950000
    total = product1 + product2
    assert total == 950000

    # Проверяем коммутативность
    total2 = product2 + product1
    assert total2 == 950000


def test_product_addition_with_fractions():
    """Тест сложения продуктов с дробными ценами."""
    product1 = Product("Товар1", "Описание", 99.99, 5)  # 99.99 * 5 = 499.95
    product2 = Product("Товар2", "Описание", 50.50, 2)  # 50.50 * 2 = 101.0

    total = product1 + product2
    # 499.95 + 101.0 = 600.95
    assert total == 600.95


def test_product_addition_with_zero():
    """Тест сложения продуктов с нулевым количеством."""
    product1 = Product("Товар1", "Описание", 100, 0)  # 100 * 0 = 0
    product2 = Product("Товар2", "Описание", 200, 5)  # 200 * 5 = 1000

    total = product1 + product2
    assert total == 1000

    total2 = product2 + product1
    assert total2 == 1000


def test_category_iterator():
    """Тест итератора категории."""
    category = Category("Электроника", "Техника")

    # Создаем товары
    product1 = Product("Ноутбук", "Описание1", 50000, 10)
    product2 = Product("Смартфон", "Описание2", 30000, 15)
    product3 = Product("Планшет", "Описание3", 25000, 8)

    # Добавляем товары
    category.add_product(product1)
    category.add_product(product2)
    category.add_product(product3)

    # Используем цикл for
    products_from_iteration = []
    for product in category:
        products_from_iteration.append(product)

    # Проверяем что все товары перебрались
    assert len(products_from_iteration) == 3
    assert products_from_iteration[0] == product1
    assert products_from_iteration[1] == product2
    assert products_from_iteration[2] == product3


def test_category_iterator_empty():
    """Тест итератора пустой категории."""
    category = Category("Пустая", "Описание")

    # Цикл for не должен выполнять итерации
    products = []
    for product in category:
        products.append(product)

    assert len(products) == 0


def test_category_iterator_direct():
    """Тест прямого использования итератора."""
    category = Category("Тест", "Описание")

    product1 = Product("Товар1", "Описание", 100, 5)
    product2 = Product("Товар2", "Описание", 200, 3)

    category.add_product(product1)
    category.add_product(product2)

    # Получаем итератор
    iterator = iter(category)

    # Используем next()
    first_product = next(iterator)
    assert first_product == product1

    second_product = next(iterator)
    assert second_product == product2

    # Должны получить StopIteration
    with pytest.raises(StopIteration):
        next(iterator)


def test_category_iterator_multiple_loops():
    """Тест нескольких циклов по одной категории."""
    category = Category("Тест", "Описание")

    product1 = Product("Товар1", "Описание", 100, 5)
    product2 = Product("Товар2", "Описание", 200, 3)

    category.add_product(product1)
    category.add_product(product2)

    # Первый цикл
    count1 = 0
    for product in category:
        count1 += 1

    # Второй цикл (должен начаться сначала)
    count2 = 0
    for product in category:
        count2 += 1

    assert count1 == 2
    assert count2 == 2


def test_category_iterator_products_generator():
    """Тест что итератор использует тот же список продуктов."""
    category = Category("Тест", "Описание")

    product1 = Product("Товар1", "Описание", 100, 5)
    category.add_product(product1)

    # Меняем товар после добавления
    product1.price = 150

    # Итератор должен вернуть обновленный товар
    for product in category:
        assert product.price == 150


def test_full_workflow():
    """Тест полного рабочего процесса со всеми новыми функциями."""
    # Создаем категорию
    electronics = Category("Электроника", "Техника")

    # Создаем товары через new_product
    laptop = Product.new_product("Ноутбук", "Игровой", 50000, 3)
    phone = Product.new_product("Смартфон", "Флагман", 30000, 5)
    tablet = Product.new_product("Планшет", "Графический", 25000, 2)

    # Добавляем товары
    electronics.add_product(laptop)
    electronics.add_product(phone)
    electronics.add_product(tablet)

    # 1. Проверяем __str__ категории (сумма quantity = 3+5+2=10)
    assert str(electronics) == "Электроника, количество продуктов: 10 шт."

    # 2. Проверяем геттер products (использует Product.__str__)
    products_str = electronics.products
    assert "Ноутбук, 50000 руб. Остаток: 3 шт." in products_str
    assert "Смартфон, 30000 руб. Остаток: 5 шт." in products_str
    assert "Планшет, 25000 руб. Остаток: 2 шт." in products_str

    # 3. Проверяем Product.__str__
    assert str(laptop) == "Ноутбук, 50000 руб. Остаток: 3 шт."

    # 4. Проверяем Product.__add__
    # Ноутбук: 50000 * 3 = 150000
    # Смартфон: 30000 * 5 = 150000
    # Сумма: 300000
    total_value = laptop + phone
    assert total_value == 300000

    # 5. Проверяем итератор
    product_names = [p.name for p in electronics]
    assert product_names == ["Ноутбук", "Смартфон", "Планшет"]

    # 6. Проверяем сеттер цены
    laptop.price = 55000
    assert str(laptop) == "Ноутбук, 55000 руб. Остаток: 3 шт."
    assert laptop.price == 55000


#
def test_smartphone_creation():
    """Тест создания смартфона."""
    phone = Smartphone(
        name="iPhone 15",
        description="Новый iPhone",
        price=100000,
        quantity=5,
        efficiency=3.5,
        model="15 Pro",
        memory=256,
        color="Black"
    )

    # Проверяем наследование
    assert isinstance(phone, Product)
    assert isinstance(phone, Smartphone)

    # Проверяем базовые атрибуты
    assert phone.name == "iPhone 15"
    assert phone.price == 100000
    assert phone.quantity == 5

    # Проверяем специфичные атрибуты
    assert phone.efficiency == 3.5
    assert phone.model == "15 Pro"
    assert phone.memory == 256
    assert phone.color == "Black"


def test_lawn_grass_creation():
    """Тест создания газонной травы."""
    grass = LawnGrass(
        name="Газонная трава Премиум",
        description="Мягкая трава для газона",
        price=500,
        quantity=100,
        country="Германия",
        germination_period=14,
        color="Зеленый"
    )

    # Проверяем наследование
    assert isinstance(grass, Product)
    assert isinstance(grass, LawnGrass)

    # Проверяем базовые атрибуты
    assert grass.name == "Газонная трава Премиум"
    assert grass.price == 500
    assert grass.quantity == 100

    # Проверяем специфичные атрибуты
    assert grass.country == "Германия"
    assert grass.germination_period == 14
    assert grass.color == "Зеленый"


def test_inheritance_methods():
    """Тест что методы родительского класса работают у наследников."""
    phone = Smartphone(
        name="Test Phone",
        description="Test",
        price=100,
        quantity=10,
        efficiency=2.5,
        model="Test",
        memory=128,
        color="White"
    )

    # Проверяем что работают методы Product
    assert phone.price == 100
    phone.price = 150
    assert phone.price == 150

    # Проверяем __str__
    assert str(phone) == "Test Phone (Test), 150 руб. Остаток: 10 шт."

    grass = LawnGrass(
        name="Test Grass",
        description="Test",
        price=50,
        quantity=20,
        country="USA",
        germination_period=10,
        color="Green"
    )

    assert str(grass) == "Test Grass (USA), 50 руб. Остаток: 20 шт."


def test_new_product_with_inheritance():
    """Тест new_product с наследниками."""
    # Product.new_product создает Product, а не наследников
    product = Product.new_product("Товар", "Описание", 100, 5)
    assert isinstance(product, Product)
    assert not isinstance(product, Smartphone)
    assert not isinstance(product, LawnGrass)


def test_addition_same_type():
    """Тест сложения товаров одного типа."""
    # Product + Product
    product1 = Product("Товар1", "Описание", 100, 2)
    product2 = Product("Товар2", "Описание", 200, 3)

    total = product1 + product2
    assert total == 100 * 2 + 200 * 3

    # Smartphone + Smartphone
    phone1 = Smartphone("Phone1", "Описание", 50000, 2, 3.0, "Model1", 128, "Black")
    phone2 = Smartphone("Phone2", "Описание", 60000, 1, 3.5, "Model2", 256, "White")

    total_phones = phone1 + phone2
    assert total_phones == 50000 * 2 + 60000 * 1

    # LawnGrass + LawnGrass
    grass1 = LawnGrass("Grass1", "Описание", 500, 10, "Германия", 14, "Зеленый")
    grass2 = LawnGrass("Grass2", "Описание", 600, 5, "Франция", 10, "Темно-зеленый")

    total_grass = grass1 + grass2
    assert total_grass == 500 * 10 + 600 * 5


def test_add_product_with_inheritance():
    """Тест добавления наследников в категорию."""
    category = Category("Техника", "Описание")

    # Можно добавлять Product
    product = Product("Товар", "Описание", 100, 5)
    category.add_product(product)
    assert category.get_products_count() == 1

    # Можно добавлять Smartphone (наследник Product)
    phone = Smartphone("Phone", "Описание", 50000, 2, 3.0, "Model", 128, "Black")
    category.add_product(phone)
    assert category.get_products_count() == 2

    # Можно добавлять LawnGrass (наследник Product)
    grass = LawnGrass("Grass", "Описание", 500, 10, "Германия", 14, "Зеленый")
    category.add_product(grass)
    assert category.get_products_count() == 3


def test_add_product_isinstance_issubclass():
    """Тест что add_product использует isinstance и issubclass."""
    category = Category("Тест", "Описание")

    # Создаем наследника Product
    class CustomProduct(Product):
        def __init__(self, name, description, price, quantity, extra_param):
            super().__init__(name, description, price, quantity)
            self.extra_param = extra_param

    custom = CustomProduct("Кастом", "Описание", 100, 5, "extra")

    # Должно работать
    category.add_product(custom)
    assert category.get_products_count() == 1

    # Проверяем что isinstance и issubclass работают
    assert isinstance(custom, Product)  # True
    assert issubclass(CustomProduct, Product)  # True


def test_mixed_category():
    """Тест категории с разными типами товаров."""
    category = Category("Разные товары", "Разные типы товаров")

    # Добавляем разные типы товаров
    product = Product("Обычный товар", "Описание", 100, 10)
    phone = Smartphone(
        name="Samsung Galaxy",
        description="Android смартфон",
        price=50000,
        quantity=3,
        efficiency=3.2,
        model="S23",
        memory=256,
        color="Blue"
    )
    grass = LawnGrass(
        name="Газонная трава Люкс",
        description="Мягкая трава",
        price=800,
        quantity=50,
        country="Италия",
        germination_period=12,
        color="Ярко-зеленый"
    )

    category.add_product(product)
    category.add_product(phone)
    category.add_product(grass)

    # Проверяем количество
    assert category.get_products_count() == 3

    # Проверяем __str__ категории (сумма quantity)
    total_quantity = 10 + 3 + 50
    assert str(category) == f"Разные товары, количество продуктов: {total_quantity} шт."

    # Проверяем итерацию
    products = list(category)
    assert len(products) == 3
    assert isinstance(products[0], Product)
    assert isinstance(products[1], Smartphone)
    assert isinstance(products[2], LawnGrass)


def test_category_str_with_inheritance():
    """Тест __str__ категории с наследниками."""
    category = Category("Тест", "Описание")

    phone = Smartphone("Phone", "Описание", 50000, 2, 3.0, "Model", 128, "Black")
    grass = LawnGrass("Grass", "Описание", 500, 10, "Германия", 14, "Зеленый")

    category.add_product(phone)
    category.add_product(grass)

    # Сумма quantity = 2 + 10 = 12
    assert str(category) == "Тест, количество продуктов: 12 шт."


def test_old_functionality_still_works():
    """Тест что старая функциональность продолжает работать."""
    # 1. Создание обычного товара
    product = Product("Товар", "Описание", 100, 5)
    assert product.name == "Товар"
    assert product.price == 100

    # 2. Создание категории
    category = Category("Категория", "Описание")
    assert category.name == "Категория"

    # 3. Добавление товара
    category.add_product(product)
    assert category.get_products_count() == 1

    # 4. Геттер products
    assert "Товар, 100 руб. Остаток: 5 шт." in category.products

    # 5. Сложение одинаковых товаров
    product2 = Product("Товар2", "Описание", 200, 3)
    total = product + product2
    assert total == 100 * 5 + 200 * 3

    # 6. Итерация
    for p in category:
        assert isinstance(p, Product)

    # 7. Приватные атрибуты
    with pytest.raises(AttributeError):
        _ = category.__products
    with pytest.raises(AttributeError):
        _ = product.__price


def test_price_validation_still_works(capsys):
    """Тест что валидация цены продолжает работать у наследников."""
    phone = Smartphone("Phone", "Описание", 100, 5, 3.0, "Model", 128, "Black")

    # Некорректная цена
    phone.price = 0
    captured = capsys.readouterr()
    assert "Цена не должна быть нулевая или отрицательная" in captured.out
    assert phone.price == 100  # Цена не изменилась


def test_new_product_class_method_still_works():
    """Тест что new_product продолжает работать."""
    product = Product.new_product("Товар", "Описание", 100, 5)
    assert isinstance(product, Product)
    assert product.name == "Товар"
    assert product.price == 100


def test_str_methods():
    """Тест строковых представлений."""
    # Product
    product = Product("Товар", "Описание товара", 100, 5)
    assert str(product) == "Товар, 100 руб. Остаток: 5 шт."

    # Smartphone (переопределен)
    phone = Smartphone("iPhone", "Смартфон", 100000, 3, 3.5, "15 Pro", 256, "Black")
    assert str(phone) == "iPhone (15 Pro), 100000 руб. Остаток: 3 шт."

    # LawnGrass (переопределен)
    grass = LawnGrass("Трава", "Газонная трава", 500, 20, "Германия", 14, "Зеленый")
    assert str(grass) == "Трава (Германия), 500 руб. Остаток: 20 шт."


def test_category_products_getter_with_inheritance():
    """Тест что геттер products работает с наследниками."""
    category = Category("Тест", "Описание")

    product = Product("Товар", "Описание", 100, 5)
    phone = Smartphone("Phone", "Описание", 50000, 2, 3.0, "Model", 128, "Black")

    category.add_product(product)
    category.add_product(phone)

    result = category.products
    lines = result.split('\n')

    assert len(lines) == 2
    assert lines[0] == "Товар, 100 руб. Остаток: 5 шт."
    assert lines[1] == "Phone (Model), 50000 руб. Остаток: 2 шт."


def test_class_hierarchy():
    """Тест иерархии классов."""
    # Проверяем наследование
    assert issubclass(Smartphone, Product)
    assert issubclass(LawnGrass, Product)

    # Проверяем что Smartphone и LawnGrass не связаны между собой
    assert not issubclass(Smartphone, LawnGrass)
    assert not issubclass(LawnGrass, Smartphone)

    # Проверяем создание объектов
    phone = Smartphone("Test", "Test", 100, 1, 2.5, "M", 64, "Black")
    assert type(phone) is Smartphone

    grass = LawnGrass("Test", "Test", 50, 10, "USA", 10, "Green")
    assert type(grass) is LawnGrass


def test_counters_with_inheritance():
    """Тест счетчиков с наследниками."""
    # Сбрасываем счетчики
    Category.total_categories = 0
    Category.total_products = 0

    # Создаем категории
    cat1 = Category("Электроника", "Техника")
    cat2 = Category("Сад", "Для сада")

    # Создаем разные типы товаров
    product = Product("Обычный", "Описание", 100, 5)
    phone = Smartphone("Phone", "Описание", 50000, 2, 3.0, "Model", 128, "Black")
    grass = LawnGrass("Grass", "Описание", 500, 10, "Германия", 14, "Зеленый")

    # Добавляем товары
    cat1.add_product(product)
    cat1.add_product(phone)
    cat2.add_product(grass)

    assert Category.total_categories == 2
    assert Category.total_products == 3


def test_product_price_getter_setter():
    """Тест геттера и сеттера цены."""
    product = Product("Товар", "Описание", 100, 5)

    # Геттер
    assert product.price == 100

    # Сеттер с корректным значением
    product.price = 150
    assert product.price == 150

    # Сеттер с некорректным значением (проверка через capsys)
    import io
    import sys
    old_stdout = sys.stdout
    sys.stdout = buffer = io.StringIO()

    product.price = 0

    sys.stdout = old_stdout
    output = buffer.getvalue()
    assert "Цена не должна быть нулевая или отрицательная" in output
    assert product.price == 150  # Цена не изменилась


def test_new_product_with_different_values():
    """Тест new_product с разными значениями."""
    # Разные типы цен
    product1 = Product.new_product("Товар1", "Описание1", 100.50, 10)
    assert product1.price == 100.50
    assert product1.quantity == 10

    # Цена 0 (можно создать, но нельзя изменить)
    product2 = Product.new_product("Товар2", "Описание2", 0, 5)
    assert product2.price == 0

    # Большие значения
    product3 = Product.new_product("Товар3", "Описание3", 1000000, 1000)
    assert product3.price == 1000000
    assert product3.quantity == 1000


def test_smartphone_specific_attributes():
    """Тест специфичных атрибутов Smartphone."""
    phone = Smartphone(
        name="Samsung",
        description="Android phone",
        price=50000,
        quantity=3,
        efficiency=3.2,
        model="Galaxy S23",
        memory=512,
        color="Phantom Black"
    )

    # Проверяем все атрибуты
    assert phone.efficiency == 3.2
    assert phone.model == "Galaxy S23"
    assert phone.memory == 512
    assert phone.color == "Phantom Black"

    # Проверяем строковое представление
    assert str(phone) == "Samsung (Galaxy S23), 50000 руб. Остаток: 3 шт."


def test_lawn_grass_specific_attributes():
    """Тест специфичных атрибутов LawnGrass."""
    grass = LawnGrass(
        name="Premium Grass",
        description="Soft lawn grass",
        price=800,
        quantity=50,
        country="Italy",
        germination_period=12,
        color="Bright Green"
    )

    # Проверяем все атрибуты
    assert grass.country == "Italy"
    assert grass.germination_period == 12
    assert grass.color == "Bright Green"

    # Проверяем строковое представление
    assert str(grass) == "Premium Grass (Italy), 800 руб. Остаток: 50 шт."


def test_category_total_counters():
    """Тест счетчиков категорий и товаров."""
    # Сбрасываем счетчики
    Category.total_categories = 0
    Category.total_products = 0

    # Создаем категории
    cat1 = Category("Категория 1", "Описание 1")
    cat2 = Category("Категория 2", "Описание 2")

    assert Category.total_categories == 2
    assert Category.total_products == 0

    # Добавляем товары
    product1 = Product("Товар 1", "Описание", 100, 5)
    product2 = Product("Товар 2", "Описание", 200, 3)
    product3 = Smartphone("Phone", "Описание", 50000, 2, 3.0, "Model", 128, "Black")

    cat1.add_product(product1)
    cat1.add_product(product2)
    cat2.add_product(product3)

    assert Category.total_products == 3

    # Добавляем еще товар
    product4 = LawnGrass("Grass", "Описание", 500, 10, "Germany", 14, "Green")
    cat1.add_product(product4)

    assert Category.total_products == 4


def test_category_iteration_with_empty():
    """Тест итерации по пустой категории."""
    category = Category("Пустая", "Описание")

    # Цикл for не должен выполниться
    count = 0
    for _ in category:
        count += 1

    assert count == 0

    # Итератор должен вызывать StopIteration
    iterator = iter(category)
    with pytest.raises(StopIteration):
        next(iterator)


def test_category_iterator_reset():
    """Тест сброса итератора."""
    category = Category("Тест", "Описание")
    product1 = Product("Товар1", "Описание", 100, 5)
    product2 = Product("Товар2", "Описание", 200, 3)

    category.add_product(product1)
    category.add_product(product2)

    # Первая итерация
    products1 = []
    for product in category:
        products1.append(product)

    # Вторая итерация (должна начаться сначала)
    products2 = []
    for product in category:
        products2.append(product)

    assert len(products1) == 2
    assert len(products2) == 2
    assert products1 == products2


def test_product_addition_with_same_object():
    """Тест сложения объекта с самим собой."""
    product = Product("Товар", "Описание", 100, 5)

    # product + product
    total = product + product
    assert total == 100 * 5 * 2  # 100 * 5 + 100 * 5 = 1000


def test_product_str_with_special_characters():
    """Тест строкового представления с особыми символами."""
    # Русские буквы
    product1 = Product("Товар с русскими буквами", "Описание", 100, 5)
    assert "Товар с русскими буквами" in str(product1)

    # Специальные символы
    product2 = Product("Товар-Спец!", "Описание", 99.99, 1)
    assert "Товар-Спец!" in str(product2)

    # Длинное название
    product3 = Product("Очень длинное название товара для тестирования", "Описание", 1000, 10)
    assert "Очень длинное название товара для тестирования" in str(product3)


def test_category_str_empty():
    """Тест строкового представления пустой категории."""
    category = Category("Пустая категория", "Описание")
    assert str(category) == "Пустая категория, количество продуктов: 0 шт."


def test_category_products_getter_empty():
    """Тест геттера products для пустой категории."""
    category = Category("Пустая", "Описание")
    assert category.products == "В категории нет товаров"


def test_category_products_getter_single():
    """Тест геттера products для категории с одним товаром."""
    category = Category("Одна категория", "Описание")
    product = Product("Единственный товар", "Описание", 100, 5)

    category.add_product(product)

    result = category.products
    assert result == "Единственный товар, 100 руб. Остаток: 5 шт."


def test_product_price_setter_decimal():
    """Тест сеттера цены с дробными числами."""
    product = Product("Товар", "Описание", 100, 5)

    # Десятичные дроби
    product.price = 99.99
    assert product.price == 99.99

    product.price = 0.01
    assert product.price == 0.01

    # Отрицательное дробное (должно быть отклонено)
    import io
    import sys
    old_stdout = sys.stdout
    sys.stdout = buffer = io.StringIO()

    product.price = -0.01

    sys.stdout = old_stdout
    output = buffer.getvalue()
    assert "Цена не должна быть нулевая или отрицательная" in output
    assert product.price == 0.01  # Цена не изменилась


def test_inheritance_hierarchy():
    """Тест иерархии наследования."""
    # Проверяем наследование
    assert issubclass(Smartphone, Product)
    assert issubclass(LawnGrass, Product)

    # Проверяем что Smartphone и LawnGrass не связаны
    assert not issubclass(Smartphone, LawnGrass)
    assert not issubclass(LawnGrass, Smartphone)

    # Проверяем создание объектов
    phone = Smartphone("Phone", "Desc", 100, 1, 2.5, "M", 64, "Black")
    assert isinstance(phone, Smartphone)
    assert isinstance(phone, Product)
    assert not isinstance(phone, LawnGrass)

    grass = LawnGrass("Grass", "Desc", 50, 10, "USA", 10, "Green")
    assert isinstance(grass, LawnGrass)
    assert isinstance(grass, Product)
    assert not isinstance(grass, Smartphone)


# def test_add_product_with_mock():
#     """Тест add_product с mock-объектами."""
#     category = Category("Тест", "Описание")
#
#     # Создаем mock-объект, похожий на Product
#     class MockProduct:
#         def __init__(self):
#             self.name = "Mock"
#             self.description = "Mock desc"
#             self.price = 100
#             self.quantity = 5
#
#     mock = MockProduct()
#
#     # Должна быть ошибка, так как не является Product
#     with pytest.raises(TypeError):
#         category.add_product(mock)


def test_category_len():
    """Тест длины категории через итерацию."""
    category = Category("Тест", "Описание")

    # Пустая категория
    assert category.get_products_count() == 0

    # Добавляем товары
    product1 = Product("Товар1", "Описание", 100, 5)
    product2 = Product("Товар2", "Описание", 200, 3)

    category.add_product(product1)
    assert category.get_products_count() == 1

    category.add_product(product2)
    assert category.get_products_count() == 2


def test_product_equality():
    """Тест равенства продуктов."""
    product1 = Product("Товар", "Описание", 100, 5)
    product2 = Product("Товар", "Описание", 100, 5)
    product3 = Product("Другой товар", "Описание", 100, 5)

    # Разные объекты (даже с одинаковыми атрибутами)
    assert product1 is not product2
    assert product1 != product2  # По умолчанию сравниваются по id

    # Проверяем атрибуты
    assert product1.name == product2.name
    assert product1.price == product2.price
    assert product1.quantity == product2.quantity

    assert product1.name != product3.name


# ==================== ТЕСТЫ ДЛЯ КРАЙНИХ СЛУЧАЕВ ====================

def test_edge_case_zero_quantity():
    """Тест краевого случая с нулевым количеством."""
    product = Product("Товар", "Описание", 100, 0)
    assert product.quantity == 0
    assert str(product) == "Товар, 100 руб. Остаток: 0 шт."

    # Сложение с нулевым количеством
    product2 = Product("Товар2", "Описание", 200, 5)
    total = product + product2  # 0 + 1000 = 1000
    assert total == 200 * 5

    # Оба с нулевым количеством
    product3 = Product("Товар3", "Описание", 300, 0)
    total_zero = product + product3  # 0 + 0 = 0
    assert total_zero == 0


def test_edge_case_large_numbers():
    """Тест с большими числами."""
    product = Product("Дорогой товар", "Описание", 1000000, 1000)
    assert product.price == 1000000
    assert product.quantity == 1000

    # Сложение больших чисел
    product2 = Product("Еще дороже", "Описание", 2000000, 500)
    total = product + product2
    expected = (1000000 * 1000) + (2000000 * 500)
    assert total == expected


def test_category_with_many_products_performance():
    """Тест производительности с большим количеством товаров."""
    category = Category("Большая категория", "Описание")

    # Добавляем 100 товаров
    for i in range(100):
        product = Product(f"Товар {i}", f"Описание {i}", i * 100, i)
        category.add_product(product)

    assert category.get_products_count() == 100

    # Проверяем __str__ (сумма quantity от 0 до 99 = 4950)
    assert str(category) == "Большая категория, количество продуктов: 4950 шт."

    # Проверяем итерацию
    count = 0
    for product in category:
        count += 1
        assert isinstance(product, Product)

    assert count == 100
