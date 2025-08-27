# Parent class
class Vehicle:
    def _init_(self, name, speed, fuel):
        self.name = name
        self.speed = speed
        self.fuel = fuel

    def move(self):
        print(f"{self.name} is moving...")

    def refuel(self, amount):
        self.fuel += amount
        print(f"{self.name} refueled. Fuel level: {self.fuel} liters")

    def stop(self):
        print(f"{self.name} has stopped.")


# Child classes
class Car(Vehicle):
    def move(self):
        print(f"{self.name} is Driving 🚗 at {self.speed} km/h with {self.fuel}L fuel left.")

class Plane(Vehicle):
    def move(self):
        print(f"{self.name} is Flying ✈ at {self.speed} km/h with {self.fuel}L fuel left.")

class Boat(Vehicle):
    def move(self):
        print(f"{self.name} is Sailing ⛵ at {self.speed} knots with {self.fuel}L fuel left.")


# Example usage
car = Car("Toyota", 120, 40)
plane = Plane("Boeing 747", 850, 5000)
boat = Boat("Yacht", 45, 200)

vehicles = [car, plane, boat]

# Each moves differently (polymorphism)
for v in vehicles:
    v.move()

print("\n--- Refueling Example ---")
car.refuel(20)   # Increase fuel
plane.stop()     # Stop plane