from .vehicle import Vehicle


class Car(Vehicle):
    """Автомобиль: расход топлива задаётся явно в л/100 км."""

    def __init__(self, model: str, avg_speed: float, passengers: int,
                 fuel_efficiency: float):
        super().__init__(model, avg_speed, passengers)
        self.fuel_efficiency = fuel_efficiency

    # ----- fuel_efficiency: расход топлива, л/100 км ------------------
    @property
    def fuel_efficiency(self) -> float:
        """Расход топлива, литров на 100 км."""
        return self.__fuel_efficiency

    @fuel_efficiency.setter
    def fuel_efficiency(self, value: float) -> None:
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise TypeError("Расход топлива должен быть числом.")
        if value <= 0:
            raise ValueError("Расход топлива должен быть положительным.")
        self.__fuel_efficiency = float(value)

    # ПЕРЕГРУЗКА метода родителя.
    def fuel_consumption(self, distance_km: float) -> float:
        """Вернуть расход топлива (л) на заданное расстояние (км)."""
        if distance_km < 0:
            raise ValueError("Расстояние не может быть отрицательным.")
        return distance_km / 100.0 * self.__fuel_efficiency

    def __str__(self) -> str:
        return (f"Автомобиль(модель={self.model!r}, скорость={self.avg_speed} км/ч, "
                f"пассажиров={self.passengers}, расход={self.__fuel_efficiency} л/100км)")
