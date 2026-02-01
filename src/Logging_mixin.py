class LoggingMixin:
    """Миксин для логирования создания объектов."""

    def __init__(self, *args, **kwargs):
        """Инициализация с логированием."""
        # Сохраняем аргументы для логирования
        self._init_args = args
        self._init_kwargs = kwargs

        # Логируем создание объекта
        class_name = self.__class__.__name__
        print(f"Создан объект класса {class_name} с параметрами:")
        print(f"  args: {args}")
        print(f"  kwargs: {kwargs}")

        # Вызываем следующий __init__ в MRO
        super().__init__(*args, **kwargs)

    def __repr__(self):
        """Представление объекта для отладки."""
        class_name = self.__class__.__name__
        args_str = ", ".join([repr(arg) for arg in self._init_args])
        kwargs_str = ", ".join([f"{k}={repr(v)}" for k, v in self._init_kwargs.items()])

        if args_str and kwargs_str:
            params = f"{args_str}, {kwargs_str}"
        elif args_str:
            params = args_str
        elif kwargs_str:
            params = kwargs_str
        else:
            params = ""

        return f"{class_name}({params})"
