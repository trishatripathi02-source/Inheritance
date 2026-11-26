class Vehicle:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed

    def show_info(self):
        print(f"Brand: {self.brand}")
        print(f"Speed: {self.speed} km/h")

    def vehicle_type(self):
        print("This is a general vehicle.")

class Car(Vehicle):
    def __init__(self, brand, speed, model):
        # Call parent constructor
        super().__init__(brand, speed)
        self.model = model

    def vehicle_type(self):
        print("This is a car.")

    def show_car_info(self):
        print(f"Brand: {self.brand}")
        print(f"Model: {self.model}")
        print(f"Speed: {self.speed} km/h")

my_car = Car("Toyota", 180, "Corolla")

my_car.show_info()
my_car.vehicle_type()
my_car.show_car_info()

print("\nIs Car a subclass of Vehicle?")
print(issubclass(Car, Vehicle))
