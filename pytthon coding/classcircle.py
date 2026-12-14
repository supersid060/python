import math
class Circle:
    def __init__(self, radius):
        if not isinstance(radius, (int, float)):
            raise TypeError("Radius must be a number.")
        if radius < 0:
            raise ValueError("Radius cannot be negative.")
        self.radius = radius
    def area(self):
        return math.pi * (self.radius ** 2)

    def perimeter(self):
        return 2 * math.pi * self.radius
if __name__ == "__main__":
    try:
        radius_input = float(input("Enter the radius of the circle: "))
        circle = Circle(radius_input)
        print(f"Radius: {circle.radius}")
        print(f"Area: {circle.area():.2f}")
        print(f"Perimeter: {circle.perimeter():.2f}")