class Dog:
    species = "Canine"
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed
    def __str__(self):
        return f"{self.name} ({self.breed})"
dog1 = Dog("Buddy", "Labrador")
dog2 = Dog("Max", "Beagle")
print("Dog 1 details:")
print(f"Name: {dog1.name}")
print(f"Breed: {dog1.breed}")
print(f"Species: {Dog.species}")
print()
print("Dog 2 details:")
print(f"Name: {dog2.name}")
print(f"Breed: {dog2.breed}")
print(f"Species: {Dog.species}")
print("\nUsing __str__ method:")
print(dog1)
print(dog2)