"""
Доработайте класс `Vehicle`
"""

from homework_05 import exceptions


class Vehicle:
    weight: int = 1500
    started: bool = False

    fuel: float = 0
    fuel_consumption: float = 0

    def __init__(self, weight: int = 1500, fuel: float = 0, fuel_consumption: float = 0):
        self.weight = weight
        self.fuel = fuel
        self.fuel_consumption = fuel_consumption
        self.started = False

    def start(self):
        """Запуск двигателя: проверяем топливо и меняем состояние"""
        if not self.started:
            if self.fuel > 0:
                self.started = True
            else:
                raise exceptions.LowFuelError("Невозможно запустить двигатель — нет топлива")

    def move(self, distance: float):
        """Проверка топлива и движение"""
        fuel_needed = distance * self.fuel_consumption
        if self.fuel >= fuel_needed:
            self.fuel -= fuel_needed
        else:
            raise exceptions.NotEnoughFuel("Недостаточно топлива для движения")