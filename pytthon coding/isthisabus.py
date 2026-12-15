class Vehicle:
    def __init__(self,name,max_speed,mileage):
        self.name=name
        self.max_speed=max_speed
        self.mileage=mileage
class Bus(Vehicle):
    pass
schoolbus=Bus("School Volvo",180,12)
print("Name is:", schoolbus.name,", Max speed is:", schoolbus.max_speed,", and Mileage is:",schoolbus.mileage)