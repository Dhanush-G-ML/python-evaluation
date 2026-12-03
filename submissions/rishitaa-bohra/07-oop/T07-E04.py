import math
from numbers import Real
 
 
class Vector2D:
    def __init__(self, x, y):
        self.x = x
        self.y = y
 
    def __repr__(self):
        return f"Vector2D({self.x!r}, {self.y!r})"
 
    def __str__(self):
        return f"({self.x}, {self.y})"
 
    def __add__(self, other):
        if isinstance(other, Vector2D):
            return Vector2D(self.x + other.x, self.y + other.y)
        return NotImplemented
 
    def __sub__(self, other):
        if isinstance(other, Vector2D):
            return Vector2D(self.x - other.x, self.y - other.y)
        return NotImplemented
 
    def __mul__(self, scalar):
        if isinstance(scalar, Real):
            return Vector2D(self.x * scalar, self.y * scalar)
        return NotImplemented
 
    def __rmul__(self, scalar):
        return self.__mul__(scalar)
 
    def __eq__(self, other):
        if isinstance(other, Vector2D):
            return self.x == other.x and self.y == other.y
        return NotImplemented
 
    def __abs__(self):
        return math.hypot(self.x, self.y)
 
    def __bool__(self):
        return bool(self.x or self.y)
 
    def __iter__(self):
        yield self.x
        yield self.y
 
 
a = Vector2D(3, 4)
b = Vector2D(1, 2)
 
print(repr(a))
print(a)
print(a + b)
print(a - b)
print(a * 3)
print(3 * a)
print(abs(a))
print(a == Vector2D(3, 4))
print(a == b)
print(bool(Vector2D(0, 0)))
print(bool(a))
 
x, y = a
print(x, y)
 
try:
    a + 5
except TypeError as err:
    print("Type error:", err)