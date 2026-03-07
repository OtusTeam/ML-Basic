import pytest
from homework_05.base import Vehicle
from homework_05.car import Car
from homework_05.engine import Engine
from homework_05.plane import Plane
from homework_05 import exceptions


def test_vehicle_start_success():
    v = Vehicle(fuel=10, fuel_consumption=1)
    v.start()
    assert v.started is True


def test_vehicle_start_no_fuel():
    v = Vehicle(fuel=0, fuel_consumption=1)
    with pytest.raises(exceptions.LowFuelError):
        v.start()


def test_vehicle_move_success():
    v = Vehicle(fuel=10, fuel_consumption=2)
    v.start()
    v.move(3)  # тратим 6 топлива
    assert v.fuel == 4


def test_vehicle_move_not_enough_fuel():
    v = Vehicle(fuel=5, fuel_consumption=2)
    v.start()
    with pytest.raises(exceptions.NotEnoughFuel):
        v.move(10)


def test_car_set_engine():
    car = Car(fuel=20, fuel_consumption=5)
    engine = Engine(volume=2.0, pistons=4)
    car.set_engine(engine)
    assert car.engine == engine


def test_plane_load_and_remove_cargo():
    plane = Plane(fuel=50, fuel_consumption=5, max_cargo=100)
    plane.load_cargo(40)
    assert plane.cargo == 40

    removed = plane.remove_all_cargo()
    assert removed == 40
    assert plane.cargo == 0


def test_plane_overload():
    plane = Plane(fuel=50, fuel_consumption=5, max_cargo=50)
    with pytest.raises(exceptions.CargoOverload):
        plane.load_cargo(100)