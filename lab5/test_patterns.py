    import pytest
    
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
    
    
    # ===================== FACTORY METHOD =====================
    class TestVehicleFactory:
        """Порождающий паттерн Factory Method."""
    
        def test_create_bicycle(self):
            v = VehicleFactory.create(
                "bicycle", model="Stels", avg_speed=22.0, passengers=1
            )
            assert isinstance(v, Bicycle)
    
        def test_create_car(self):
            v = VehicleFactory.create(
                "car", model="Camry", avg_speed=90.0, passengers=4, fuel_efficiency=7.5
            )
            assert isinstance(v, Car)
    
        def test_create_truck(self):
            v = VehicleFactory.create(
                "truck", model="Kamaz", avg_speed=70.0, passengers=2,
                fuel_efficiency=30.0, cargo_weight=15.0,
            )
            assert isinstance(v, Truck)
    
        def test_all_created_are_vehicles(self):
            for vtype, kwargs in [
                ("bicycle", dict(model="A", avg_speed=20, passengers=1)),
                ("car", dict(model="B", avg_speed=80, passengers=2, fuel_efficiency=8)),
                ("truck", dict(model="C", avg_speed=60, passengers=2,
                               fuel_efficiency=30, cargo_weight=10)),
            ]:
                assert isinstance(VehicleFactory.create(vtype, **kwargs), Vehicle)
    
        def test_unknown_type_raises(self):
            with pytest.raises(ValueError):
                VehicleFactory.create("airplane", model="X", avg_speed=100, passengers=1)
    
        def test_case_insensitive(self):
            v = VehicleFactory.create("BICYCLE", model="X", avg_speed=20, passengers=1)
            assert isinstance(v, Bicycle)
    
        def test_register_new_type(self):
            class CustomVehicle(Vehicle):
                pass
            VehicleFactory.register("custom", CustomVehicle)
            assert "custom" in VehicleFactory.available_types()
    
        def test_register_non_vehicle_raises(self):
            with pytest.raises(TypeError):
                VehicleFactory.register("bad", object)
    
        def test_available_types_sorted(self):
            types = VehicleFactory.available_types()
            assert types == sorted(types)
    
    
    # ===================== DECORATOR =====================
    class TestDecorator:
        """Структурный паттерн Decorator."""
    
        def test_ac_increases_fuel_consumption(self):
            car = Car("Camry", 90.0, 4, fuel_efficiency=10.0)
            base = car.fuel_consumption(100.0)  # 10 л
            decorated = AirConditionerDecorator(car)
            assert decorated.fuel_consumption(100.0) == pytest.approx(base * 1.15)
    
        def test_ac_preserves_travel_time(self):
            car = Car("Camry", 90.0, 4, fuel_efficiency=10.0)
            decorated = AirConditionerDecorator(car)
            assert decorated.travel_time(180.0) == pytest.approx(2.0)
    
        def test_ac_on_muscular_bicycle_raises(self):
            bike = Bicycle("Stels", 22.0, 1, has_electric_drive=False)
            with pytest.raises(ValueError):
                AirConditionerDecorator(bike)
    
        def test_ac_on_electric_bicycle_ok(self):
            ebike = Bicycle("Engwe", 28.0, 1, has_electric_drive=True)
            decorated = AirConditionerDecorator(ebike)
            assert decorated.fuel_consumption(100.0) > 0
    
        def test_trailer_increases_fuel(self):
            car = Car("Camry", 90.0, 4, fuel_efficiency=10.0)
            base = car.fuel_consumption(100.0)
            decorated = TrailerDecorator(car, extra_seats=2)
            assert decorated.fuel_consumption(100.0) == pytest.approx(base * 1.20)
    
        def test_trailer_decreases_speed(self):
            car = Car("Camry", 90.0, 4, fuel_efficiency=10.0)
            decorated = TrailerDecorator(car)
            # speed 90 -> 80, time on 160 km = 2.0 ч
            assert decorated.travel_time(160.0) == pytest.approx(2.0)
    
        def test_trailer_floor_speed(self):
            bike = Bicycle("Stels", 22.0, 1)  # 22 - 10 = 12, но не ниже 20
            decorated = TrailerDecorator(bike)
            assert decorated.travel_time(20.0) == pytest.approx(1.0)
    
        def test_trailer_extra_seats_stored(self):
            car = Car("Camry", 90.0, 4, fuel_efficiency=10.0)
            decorated = TrailerDecorator(car, extra_seats=3)
            assert decorated.extra_seats == 3
    
        def test_nested_decorators(self):
            car = Car("Camry", 90.0, 4, fuel_efficiency=10.0)
            base = car.fuel_consumption(100.0)
            decorated = TrailerDecorator(AirConditionerDecorator(car))
            # 10 * 1.15 * 1.20 = 13.8
            assert decorated.fuel_consumption(100.0) == pytest.approx(base * 1.15 * 1.20)
    
        def test_decorator_delegates_model(self):
            car = Car("Camry", 90.0, 4, fuel_efficiency=10.0)
            decorated = AirConditionerDecorator(car)
            assert decorated.model == "Camry"
            assert decorated.passengers == 4
    
        def test_trailer_negative_seats_raises(self):
            car = Car("Camry", 90.0, 4, fuel_efficiency=10.0)
            with pytest.raises(ValueError):
                TrailerDecorator(car, extra_seats=-1)
    
    
    # ===================== STRATEGY =====================
    class TestStrategy:
        """Поведенческий паттерн Strategy."""
    
        @pytest.fixture
        def car(self):
            return Car("Camry", 90.0, 4, fuel_efficiency=10.0)
    
        @pytest.fixture
        def speeds(self):
            return [40.0, 60.0, 80.0, 100.0]
    
        def test_economy_chooses_min_speed(self, car, speeds):
            result = EconomyRoute().build_route(car, 100.0, speeds)
            assert result.chosen_speed == 40.0
    
        def test_fast_chooses_max_speed(self, car, speeds):
            result = FastRoute().build_route(car, 100.0, speeds)
            assert result.chosen_speed == 100.0
    
        def test_balanced_chooses_median(self, car, speeds):
            result = BalancedRoute().build_route(car, 100.0, speeds)
            # sorted [40,60,80,100], n=4, index 2 -> 80
            assert result.chosen_speed == 80.0
    
        def test_fast_minimizes_time(self, car, speeds):
            fast_time = FastRoute().build_route(car, 100.0, speeds).time
            eco_time = EconomyRoute().build_route(car, 100.0, speeds).time
            assert fast_time < eco_time
    
        def test_economy_minimizes_or_equal_fuel(self, car, speeds):
            # В нашей модели расход не зависит от скорости (для Car),
            # поэтому расход одинаковый; проверяем корректность расчёта.
            eco = EconomyRoute().build_route(car, 100.0, speeds)
            assert eco.fuel == pytest.approx(10.0)
    
        def test_planner_strategy_switching(self, car, speeds):
            planner = RoutePlanner(EconomyRoute())
            assert isinstance(planner.strategy, EconomyRoute)
            planner.strategy = FastRoute()
            assert isinstance(planner.strategy, FastRoute)
            result = planner.build_route(car, 100.0, speeds)
            assert result.chosen_speed == 100.0
    
        def test_planner_rejects_non_strategy(self):
            planner = RoutePlanner(EconomyRoute())
            with pytest.raises(TypeError):
                planner.strategy = "not a strategy"
    
        def test_strategy_restores_original_speed(self, car, speeds):
            original = car.avg_speed
            EconomyRoute().build_route(car, 100.0, speeds)
            assert car.avg_speed == original
    
        def test_strategy_empty_speeds_raises(self, car):
            with pytest.raises(ValueError):
                EconomyRoute().build_route(car, 100.0, [])

    def test_strategy_result_has_note(self, car, speeds):
        result = BalancedRoute().build_route(car, 100.0, speeds)
        assert "Сбалансированный" in result.note

    def test_strategy_result_distance(self, car, speeds):
        result = FastRoute().build_route(car, 250.0, speeds)
        assert result.distance == 250.0
