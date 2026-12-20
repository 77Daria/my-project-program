from .vehicle import Vehicle


class Bicycle(Vehicle):
    """Велосипед: мускульный транспорт, расход «топлива» не применяется."""

    def __init__(self, model: str, avg_speed: float, passengers: int,
                 has_electric_drive: bool = False):
        # Вызываем конструктор суперкласса.
        super().__init__(model, avg_speed, passengers)
        # Приватный атрибут, специфичный для велосипеда.
        self.__has_electric_drive = has_electric_drive

    @property
    def has_electric_drive(self) -> bool:
        """Признак наличия электропривода (электровелосипед)."""
        return self.__has_electric_drive

    @has_electric_drive.setter
    def has_electric_drive(self, value: bool) -> None:
        if not isinstance(value, bool):
            raise TypeError("Признак электропривода должен быть bool.")
        self.__has_electric_drive = value

    # ПЕРЕГРУЗКА метода родителя: для велосипеда «топливо» — это
    # энергозатраты седока, у электровелосипеда — заряд батареи.
    def fuel_consumption(self, distance_km: float) -> float:
        """Вернуть условный «расход» велосипеда на заданное расстояние.

        Обычный велосипед: 35 ккал на 1 км (энергозатраты седока).
        Электровелосипед: 0.012 кВт·ч на 1 км (заряд батареи).
        Единица измерения зависит от типа, поэтому возвращается просто
        число, а единица указана в __str__.
        """
        if distance_km < 0:
            raise ValueError("Расстояние не может быть отрицательным.")
        if self.__has_electric_drive:
            return 0.012 * distance_km  # кВт·ч
        return 35.0 * distance_km       # ккал

    def energy_unit(self) -> str:
        """Текстовое название единицы измерения «расхода»."""
        return "кВт·ч" if self.__has_electric_drive else "ккал"

    def __str__(self) -> str:
        drive = "электро" if self.__has_electric_drive else "muscular"
        return (f"Велосипед(модель={self.model!r}, скорость={self.avg_speed} км/ч, "
                f"пассажиров={self.passengers}, привод={drive})")
