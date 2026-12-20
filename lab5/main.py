import argparse

from lab_python_oop import Bicycle, Car, Truck, Vehicle
from lab_python_oop.patterns import (
    VehicleFactory,
    AirConditionerDecorator,
    TrailerDecorator,
    EconomyRoute,
    FastRoute,
    BalancedRoute,
    RoutePlanner,
)

# Внешний пакет, установленный через pip install tabulate.
try:
    from tabulate import tabulate
except ImportError:
    tabulate = None
    print("[Внимание] Пакет 'tabulate' не установлен. "
          "Выполните:  pip install -r requirements.txt")

VARIANT = 1  # номер варианта задания


# =====================================================================
#  Часть 1. Иерархия классов «Средство передвижения»
# =====================================================================

def build_demo_objects() -> list:
    """Создать набор объектов для демонстрации."""
    return [
        Bicycle("Stels Navigator", 22.0, 1, has_electric_drive=False),
        Bicycle("Engwe EP-2 Pro", 28.0, 1, has_electric_drive=True),
        Car("Toyota Camry", 90.0, 4, fuel_efficiency=7.5),
        Truck("Kamaz-5490", 70.0, 2, fuel_efficiency=30.0, cargo_weight=15.0),
    ]


def print_object_demo(obj, distance: float) -> None:
    """Демонстрация всех методов одного объекта."""
    print("\n" + "=" * 60)
    print(f"Демонстрация объекта: {obj}")
    print("-" * 60)
    print(f"  Тип объекта            : {type(obj).__name__}")
    print(f"  Модель                 : {obj.model}")
    print(f"  Средняя скорость       : {obj.avg_speed} км/ч")
    print(f"  Число пассажиров       : {obj.passengers}")

    # Метод fuel_consumption (перегружается в наследниках).
    consumption = obj.fuel_consumption(distance)
    unit = getattr(obj, "energy_unit", lambda: "л")()
    print(f"  Расход на {distance} км   : {consumption:.3f} {unit}")

    # Метод travel_time (переопределяется в Truck).
    time = obj.travel_time(distance)
    print(f"  Время на {distance} км     : {time:.3f} ч")

    # Дополнительный метод грузовика.
    if isinstance(obj, Truck):
        loaded = obj.loaded_fuel_consumption(distance)
        print(f"  Расход с грузом        : {loaded:.3f} л "
              f"(масса груза {obj.cargo_weight} т)")

    print("=" * 60)


def print_summary_table(objects, distance: float) -> None:
    """Вывести сводную таблицу через внешний пакет tabulate."""
    if tabulate is None:
        print("Сводная таблица недоступна: не установлен пакет tabulate.")
        return

    rows = []
    for obj in objects:
        unit = getattr(obj, "energy_unit", lambda: "л")()
        rows.append([
            type(obj).__name__,
            obj.model,
            obj.avg_speed,
            obj.passengers,
            f"{obj.fuel_consumption(distance):.3f} {unit}",
            f"{obj.travel_time(distance):.3f} ч",
        ])

    headers = ["Класс", "Модель", "Скорость, км/ч",
               "Пассажиры", f"Расход на {distance} км", f"Время на {distance} км"]
    print("\nСводная таблица (пакет tabulate):")
    print(tabulate(rows, headers=headers, tablefmt="grid"))


# =====================================================================
#  Часть 2. Шаблоны проектирования (Лабораторная работа №5)
# =====================================================================

def demo_factory_method() -> list:
    """Порождающий шаблон Factory Method: создание транспорта через фабрику."""
    print("\n" + "#" * 60)
    print("# Шаблон 1. FACTORY METHOD (порождающий)")
    print("#" * 60)
    print("Создание объектов через VehicleFactory.create(type, **kwargs):")

    specs = [
        ("bicycle", dict(model="Stels Navigator", avg_speed=22.0, passengers=1,
                         has_electric_drive=False)),
        ("bicycle", dict(model="Engwe EP-2 Pro", avg_speed=28.0, passengers=1,
                         has_electric_drive=True)),
        ("car", dict(model="Toyota Camry", avg_speed=90.0, passengers=4,
                     fuel_efficiency=7.5)),
        ("truck", dict(model="Kamaz-5490", avg_speed=70.0, passengers=2,
                       fuel_efficiency=30.0, cargo_weight=15.0)),
    ]

    created = []
    for vtype, kwargs in specs:
        obj = VehicleFactory.create(vtype, **kwargs)
        created.append(obj)
        print(f"  create({vtype!r}, ...) -> {obj}")

    print(f"\nДоступные типы фабрики: {VehicleFactory.available_types()}")
    return created


def demo_decorator(distance: float = 100.0) -> None:
    """Структурный шаблон Decorator: кондиционер и прицеп."""
    print("\n" + "#" * 60)
    print("# Шаблон 2. DECORATOR (структурный)")
    print("#" * 60)

    car = VehicleFactory.create(
        "car", model="Toyota Camry", avg_speed=90.0, passengers=4,
        fuel_efficiency=10.0,
    )
    base_fuel = car.fuel_consumption(distance)
    base_time = car.travel_time(distance)
    print(f"Базовый автомобиль: {car}")
    print(f"  расход на {distance} км: {base_fuel:.3f} л, время: {base_time:.3f} ч")

    # Декорируем кондиционером.
    with_ac = AirConditionerDecorator(car)
    print(f"\n+ кондиционер: {with_ac}")
    print(f"  расход: {with_ac.fuel_consumption(distance):.3f} л "
          f"(+15%), время: {with_ac.travel_time(distance):.3f} ч")

    # Декорируем прицепом.
    with_trailer = TrailerDecorator(car, extra_seats=2)
    print(f"\n+ прицеп: {with_trailer}")
    print(f"  расход: {with_trailer.fuel_consumption(distance):.3f} л "
          f"(+20%), время: {with_trailer.travel_time(distance):.3f} ч "
          f"(скорость 90→80)")

    # Вложенные декораторы: кондиционер + прицеп.
    both = TrailerDecorator(AirConditionerDecorator(car), extra_seats=2)
    print(f"\n+ кондиционер + прицеп: {both}")
    print(f"  расход: {both.fuel_consumption(distance):.3f} л "
          f"({base_fuel:.3f} × 1.15 × 1.20 = {base_fuel*1.15*1.20:.3f})")

    # Демонстрация защиты: кондиционер на обычный велосипед.
    print("\nПопытка поставить кондиционер на обычный велосипед:")
    bike = VehicleFactory.create(
        "bicycle", model="Stels", avg_speed=22.0, passengers=1,
        has_electric_drive=False,
    )
    try:
        AirConditionerDecorator(bike)
    except ValueError as e:
        print(f"  Ожидаемая ошибка: {e}")


def demo_strategy(distance: float = 100.0) -> None:
    """Поведенческий шаблон Strategy: выбор маршрута."""
    print("\n" + "#" * 60)
    print("# Шаблон 3. STRATEGY (поведенческий)")
    print("#" * 60)

    car = VehicleFactory.create(
        "car", model="Toyota Camry", avg_speed=90.0, passengers=4,
        fuel_efficiency=10.0,
    )
    speeds = [40.0, 60.0, 80.0, 100.0]
    print(f"Транспорт: {car}")
    print(f"Расстояние: {distance} км, варианты скорости: {speeds}")

    strategies = [
        ("Эконом", EconomyRoute()),
        ("Скоростной", FastRoute()),
        ("Сбалансированный", BalancedRoute()),
    ]

    rows = []
    for name, strat in strategies:
        planner = RoutePlanner(strat)
        result = planner.build_route(car, distance, speeds)
        rows.append([name, result.chosen_speed,
                     f"{result.fuel:.3f}", f"{result.time:.3f}"])
        print(f"\n  [{name}] {result.note}")
        print(f"    скорость: {result.chosen_speed} км/ч, "
              f"расход: {result.fuel:.3f} л, время: {result.time:.3f} ч")

    if tabulate is not None:
        print("\nСравнение стратегий (пакет tabulate):")
        print(tabulate(rows,
                       headers=["Стратегия", "Скорость, км/ч", "Расход, л", "Время, ч"],
                       tablefmt="grid"))

    # Демонстрация смены стратегии во время выполнения.
    print("\nСмена стратегии во время выполнения (динамически):")
    planner = RoutePlanner(EconomyRoute())
    r1 = planner.build_route(car, distance, speeds)
    print(f"  Текущая стратегия: эконом → скорость {r1.chosen_speed} км/ч")
    planner.strategy = FastRoute()
    r2 = planner.build_route(car, distance, speeds)
    print(f"  После смены: скоростной → скорость {r2.chosen_speed} км/ч")


# =====================================================================
#  Интерактивное меню (только при запуске с флагом --menu)
# =====================================================================

def menu(objects) -> None:
    """Интерактивное меню выбора типа объекта для демонстрации."""
    distance = 250.0
    while True:
        print("\nМЕНЮ — выберите тип объекта для демонстрации:")
        print("  1. Велосипед (обычный)")
        print("  2. Велосипед (электро)")
        print("  3. Автомобиль")
        print("  4. Грузовик")
        print("  5. Показать ВСЕ объекты")
        print("  6. Изменить расстояние для расчётов "
              f"(сейчас {distance} км)")
        print("  7. Сводная таблица (внешний пакет tabulate)")
        print("  8. Демонстрация шаблона Factory Method")
        print("  9. Демонстрация шаблона Decorator")
        print(" 10. Демонстрация шаблона Strategy")
        print("  0. Выход")

        choice = input("Ваш выбор > ").strip()
        if choice == "0":
            print("Завершение работы.")
            break
        elif choice == "1":
            print_object_demo(objects[0], distance)
        elif choice == "2":
            print_object_demo(objects[1], distance)
        elif choice == "3":
            print_object_demo(objects[2], distance)
        elif choice == "4":
            print_object_demo(objects[3], distance)
        elif choice == "5":
            for obj in objects:
                print_object_demo(obj, distance)
        elif choice == "6":
            try:
                distance = float(input("Введите расстояние, км: "))
                if distance < 0:
                    raise ValueError
                print(f"Расстояние установлено: {distance} км")
            except ValueError:
                print("Некорректное значение, оставлено прежнее.")
        elif choice == "7":
            print_summary_table(objects, distance)
        elif choice == "8":
            demo_factory_method()
        elif choice == "9":
            demo_decorator(distance)
        elif choice == "10":
            demo_strategy(distance)
        else:
            print("Неизвестный пункт меню, повторите ввод.")


# =====================================================================
#  Точка входа
# =====================================================================

def main() -> None:
    parser = argparse.ArgumentParser(
        description="ЛР5: шаблоны проектирования (Factory Method, Decorator, Strategy)")
    parser.add_argument("--menu", action="store_true",
                        help="после демонстрации открыть интерактивное меню")
    args = parser.parse_args()

    print("=" * 60)
    print(" Лабораторная работа №5. Шаблоны проектирования в Python")
    print(" Вариант 1: «Средство передвижения»")
    print("=" * 60)

    # --- Часть 1. Иерархия классов ---
    print("\n>>> Часть 1. Иерархия классов «Средство передвижения»")
    objects = build_demo_objects()
    for obj in objects:
        print_object_demo(obj, 250.0)
    print_summary_table(objects, 250.0)

    # --- Часть 2. Шаблоны проектирования ---
    print("\n\n>>> Часть 2. Шаблоны проектирования")
    demo_factory_method()
    demo_decorator()
    demo_strategy()

    # --- Завершение или меню ---
    if args.menu:
        menu(objects)
    else:
        print("\n" + "=" * 60)
        print("Демонстрация завершена. Программа отработала успешно.")
        print("Подсказка: python main.py --menu  — запуск интерактивного меню.")
        print("=" * 60)


if __name__ == "__main__":
    main()
