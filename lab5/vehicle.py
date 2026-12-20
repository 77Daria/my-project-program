class Vehicle:
    """Базовый класс «Средство передвижения».

    Атрибуты экземпляра — приватные, доступ к ним организован через
    свойства (property). Сеттеры проверяют, что значения имеют смысл
    (скорость и число пассажиров неотрицательны, название — непустая строка).
    """

    # Конструктор.
    def __init__(self, model: str, avg_speed: float, passengers: int):
        # Инициализируем через свойства, чтобы сразу сработали проверки.
        self.model = model
        self.avg_speed = avg_speed
        self.passengers = passengers

    # ----- model: название модели -------------------------------------
    @property
    def model(self) -> str:
        """Название модели средства передвижения."""
        return self.__model

    @model.setter
    def model(self, value: str) -> None:
        # Название не может быть пустым или состоять только из пробелов.
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Название модели должно быть непустой строкой.")
        self.__model = value.strip()

    # ----- avg_speed: средняя скорость (км/ч) -------------------------
    @property
    def avg_speed(self) -> float:
        """Средняя скорость движения, км/ч."""
        return self.__avg_speed

    @avg_speed.setter
    def avg_speed(self, value: float) -> None:
        # Скорость обязана быть положительным числом.
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise TypeError("Средняя скорость должна быть числом.")
        if value <= 0:
            raise ValueError("Средняя скорость должна быть положительной.")
        self.__avg_speed = float(value)

    # ----- passengers: число пассажиров -------------------------------
    @property
    def passengers(self) -> int:
        """Число пассажиров (включая водителя)."""
        return self.__passengers

    @passengers.setter
    def passengers(self, value: int) -> None:
        # Число пассажиров — целое неотрицательное.
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError("Число пассажиров должно быть целым числом.")
        if value < 0:
            raise ValueError("Число пассажиров не может быть отрицательным.")
        self.__passengers = value

    # ----- методы расчётов --------------------------------------------
    def fuel_consumption(self, distance_km: float) -> float:
        """Вернуть расход топлива (л) на заданное расстояние (км).

        Базовая модель: расход пропорционален расстоянию и числу пассажиров
        (каждый пассажир добавляет 3 % к базовому расходу 8 л/100 км).
        """
        if distance_km < 0:
            raise ValueError("Расстояние не может быть отрицательным.")
        base_per_100km = 8.0
        load_factor = 1.0 + 0.03 * self.__passengers
        return distance_km / 100.0 * base_per_100km * load_factor

    def travel_time(self, distance_km: float) -> float:
        """Вернуть время движения (ч) на заданное расстояние (км)."""
        if distance_km < 0:
            raise ValueError("Расстояние не может быть отрицательным.")
        return distance_km / self.__avg_speed

    # ----- строковое представление ------------------------------------
    def __str__(self) -> str:
        return (f"{type(self).__name__}(модель={self.__model!r}, "
                f"скорость={self.__avg_speed} км/ч, "
                f"пассажиров={self.__passengers})")
