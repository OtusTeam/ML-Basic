from homework_05.car import Car
from homework_05.engine import Engine
from homework_05.plane import Plane

car = Car(fuel=50, fuel_consumption=5)
car.start()
car.move(5)
print(car.fuel)  # остаток топлива

engine = Engine(volume=2.0, pistons=4)
car.set_engine(engine)
print(car.engine)

plane = Plane(fuel=100, fuel_consumption=10, max_cargo=200)
plane.load_cargo(100)
print(plane.cargo)
print(plane.remove_all_cargo())