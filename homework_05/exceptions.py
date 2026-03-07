"""
Объявите следующие исключения:
- LowFuelError
- NotEnoughFuel
- CargoOverload
"""
class LowFuelError(Exception):
    """Выбрасывается, если топлива недостаточно для запуска"""
    pass


class NotEnoughFuel(Exception):
    """Выбрасывается, если топлива недостаточно для движения"""
    pass


class CargoOverload(Exception):
    """Выбрасывается, если перегружен самолёт"""
    pass