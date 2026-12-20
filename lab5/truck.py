from .car import Car


class Truck(Car):
    """Грузовик: возит груз, из-за чего снижается средняя скорость."""

    def __init__(self, model: str, avg_speed: float, passengers: int,
                 fuel_efficiency: float, cargo_weight: float):
        super().__init__(model, avg_speed, passengers, fuel_efficiency)
        self.cargo_weight = cargo_weight

    # ----- cargo_weight: масса груза, тонн ----------------------------
    @property
    def cargo_weight(self) -> float:
        """Масса перевозимого груза, тонн."""
        return self.__cargo_weight

    @cargo_weight.setter
    def cargo_weight(self, value: float) -> None:
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise TypeError("Масса груза должна быть числом.")
        if value < 0:
            raise ValueError("Масса груза не может быть отрицательной.")
        self.__cargo_weight = float(value)

    # ПЕРЕОПРЕДЕЛЕНИЕ travel_time: гружёный грузовик едет медленнее.
    # Каждый тонна груза снижает эффективную скорость на 2 % (не ниже 40 %).
    def travel_time(self, distance_km: float) -> float:
        """Вернуть время движения (ч) с учётом груза."""
        if distance_km < 0:
            raise ValueError("Расстояние не может быть отрицательным.")
        slowdown = max(0.4, 1.0 - 0.02 * self.__cargo_weight)
        effective_speed = self.avg_speed * slowdown
        return distance_km / effective_speed

    # Дополнительный метод: расход топлива с учётом груза.
    def loaded_fuel_consumption(self, distance_km: float) -> float:
        """Расход топлива (л) с поправкой на массу груза (+4 % за тонну)."""
        base = super().fuel_consumption(distance_km)
        return base * (1.0 + 0.04 * self.__cargo_weight)

    def __str__(self) -> str:
        return (f"Грузовик(модель={self.model!r}, скорость={self.avg_speed} км/ч, "
                f"пассажиров={self.passengers}, расход={self.fuel_efficiency} л/100км, "
                f"груз={self.__cargo_weight} т)")
