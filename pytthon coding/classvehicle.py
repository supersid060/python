class Vehicle:
    def __init__(self,max_speed,mileage):
        self.max_speed=max_speed
        self.mileage=mileage
modelX=Vehicle(240,18)
print("The car's max speed is:",modelX.max_speed)
print("The car's mileage is:",modelX.mileage)