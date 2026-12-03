from functools import total_ordering


@total_ordering
class Money:
    __slots__ = ("_cents", "_currency")

    def __init__(self, cents, currency="EUR"):
        self._cents = int(cents)
        self._currency = currency

    @property
    def cents(self):
        return self._cents

    @property
    def currency(self):
        return self._currency

    @classmethod
    def from_str(cls, value, currency="EUR"):
        value = value.strip()

        negative = value.startswith("-")
        if negative:
            value = value[1:]

        if "." in value:
            whole, frac = value.split(".", 1)
            frac = (frac + "00")[:2]
        else:
            whole = value
            frac = "00"

        cents = int(whole) * 100 + int(frac)

        if negative:
            cents = -cents

        return cls(cents, currency)

    def __repr__(self):
        return f"Money({self.cents}, '{self.currency}')"

    def __str__(self):
        sign = "-" if self.cents < 0 else ""
        amount = abs(self.cents)
        return (
            f"{sign}{amount // 100}.{amount % 100:02d} "
            f"{self.currency}"
        )

    def _check_currency(self, other):
        if self.currency != other.currency:
            raise ValueError(
                f"Currency mismatch: "
                f"{self.currency} vs {other.currency}"
            )

    def __add__(self, other):
        if isinstance(other, Money):
            self._check_currency(other)
            return Money(
                self.cents + other.cents,
                self.currency
            )
        return NotImplemented

    def __radd__(self, other):
        if other == 0:
            return self
        return self.__add__(other)

    def __sub__(self, other):
        if isinstance(other, Money):
            self._check_currency(other)
            return Money(
                self.cents - other.cents,
                self.currency
            )
        return NotImplemented

    def __mul__(self, value):
        if isinstance(value, int):
            return Money(
                self.cents * value,
                self.currency
            )
        return NotImplemented

    def __rmul__(self, value):
        return self.__mul__(value)

    def __neg__(self):
        return Money(-self.cents, self.currency)

    def __eq__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        return (
            self.cents == other.cents
            and self.currency == other.currency
        )

    def __lt__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        self._check_currency(other)
        return self.cents < other.cents

    def __hash__(self):
        return hash((self.cents, self.currency))

    def __bool__(self):
        return self.cents != 0

    def split(self, parts):
        if parts <= 0:
            raise ValueError("parts must be positive")

        base = self.cents // parts
        remainder = self.cents % parts

        result = []

        for i in range(parts):
            extra = 1 if i < remainder else 0
            result.append(
                Money(base + extra, self.currency)
            )

        return result


price = Money.from_str("12.50")
tip = Money.from_str("2.5")

print(price, repr(tip))
print(price + tip)
print(price - tip * 2)
print(3 * price)
print(sum([price, tip, Money(99)]))
print(sorted([price, tip, Money(99)]))
print(max(price, tip), price >= tip, price == Money(1250))
print(len({price, Money(1250), tip}))
print([str(m) for m in Money.from_str("10.00").split(3)])
print(-price, bool(Money(0)))

try:
    price + Money(100, "USD")
except ValueError as err:
    print("Error:", err)