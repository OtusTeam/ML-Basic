"""
Создайте класс `Plane`, наследник `Vehicle`
"""
from homework_05.base import Vehicle
from homework_05 import exceptions


class Plane(Vehicle):
    cargo: float = 0
    max_cargo: float

    def __init__(self, weight: int = 1500, fuel: float = 0, fuel_consumption: float = 0, max_cargo: float = 0):
        super().__init__(weight, fuel, fuel_consumption)
        self.max_cargo = max_cargo
        self.cargo = 0

    def load_cargo(self, cargo: float):
        """Добавляем груз, проверяя перегруз"""
        if self.cargo + cargo <= self.max_cargo:
            self.cargo += cargo
        else:
            raise exceptions.CargoOverload("Превышен лимит груза")

    def remove_all_cargo(self) -> float:
        """Возвращает старый груз и очищает трюм"""
        old_cargo = self.cargo
        self.cargo = 0
        return old_cargo