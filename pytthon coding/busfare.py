class Vehicle:
    def __init__(self, name, mileage, capacity):
        self.name = name
        self.mileage = mileage
        self.capacity = capacity
    def fare(self):
        # Default fare = seating capacity * 100
        return self.capacity * 100
    def seating_capacity(self, capacity):
        return f"The seating capacity of a {self.name} is {capacity} passengers"
class Bus(Vehicle):
    def __init__(self, name, mileage, capacity=50):
        super().__init__(name, mileage, capacity)
    def fare(self):
        return super().fare() * 1.1
school_bus = Bus("School Volvo", 12, 50)
print("Total Bus fare is:", school_bus.fare())
print(school_bus.seating_capacity(50))
