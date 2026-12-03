import math


class Shape:
    def __init__(self, name):
        self.name = name

    def area(self):
        raise NotImplementedError("Subclasses must implement area()")

    def describe(self):
        return f"{self.name} with area {self.area():.2f}"


class Circle(Shape):
    def __init__(self, radius):
        super().__init__("Circle")
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2


class Rectangle(Shape):
    def __init__(self, width, height, name="Rectangle"):
        super().__init__(name)
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Square(Rectangle):
    def __init__(self, side):
        super().__init__(side, side, name="Square")


# Driver code
shapes = [Circle(1.5), Rectangle(3, 4), Square(2)]

for shape in shapes:
    print(shape.describe())

biggest = max(shapes, key=lambda s: s.area())
print("Biggest:", biggest.name)

print([s.name for s in sorted(shapes, key=lambda s: s.area())])

print(isinstance(shapes[2], Rectangle), isinstance(shapes[2], Shape))

print(issubclass(Circle, Rectangle))

try:
    Shape("Blob").describe()
except NotImplementedError as err:
    print("NotImplementedError:", err)