from dataclasses import dataclass, field, asdict, replace


@dataclass
class Product:
    name: str
    price: float
    quantity: int = 0
    tags: list = field(default_factory=list)

    def __post_init__(self):
        if self.price < 0:
            raise ValueError("price cannot be negative")

    def total_value(self):
        return round(self.price * self.quantity, 2)


@dataclass(frozen=True, order=True)
class Version:
    major: int
    minor: int = 0
    patch: int = 0

    def __str__(self):
        return f"{self.major}.{self.minor}.{self.patch}"


p1 = Product("Pen", 1.5, 10)
p2 = Product("Pen", 1.5, 10)
p3 = Product("Notebook", 3.25)

print(p1)
print(p1 == p2, p1 is p2)
print(p1.total_value(), p3.total_value())

p1.tags.append("office")
print(p2.tags)

print(asdict(p1))
print(replace(p3, quantity=4))

try:
    Product("Broken", -1)
except ValueError as err:
    print("Error:", err)

versions = [Version(1, 2, 3), Version(1, 10), Version(0, 9, 9)]
print([str(v) for v in sorted(versions)])

try:
    versions[0].major = 2
except Exception as err:
    print(type(err).__name__)