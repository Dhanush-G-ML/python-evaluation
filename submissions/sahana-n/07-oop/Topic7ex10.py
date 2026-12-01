from functools import total_ordering


@total_ordering
class Money:
  __slots__ = ("_cents", "_currency")

  def __init__(self, cents, currency="EUR"):
    if not isinstance(cents, int) or isinstance(cents, bool):
      raise TypeError("cents must be an integer")
    self._cents = cents
    self._currency = currency

  @property
  def cents(self):
    return self._cents

  @property
  def currency(self):
    return self._currency

  @classmethod
  def from_str(cls, text, currency="EUR"):
    s = text.strip()
    sign = -1 if s.startswith("-") else 1
    if s.startswith(("-", "+")):
      s = s[1:]

    if "." in s:
      whole_str, frac_str = s.split(".", 1)
      whole = int(whole_str) if whole_str else 0
      frac = int(frac_str.ljust(2, "0")[:2])
    else:
      whole = int(s)
      frac = 0

    return cls(sign * (whole * 100 + frac), currency)

  def _check_currency(self, other):
    if self._currency != other._currency:
      raise ValueError(
          f"Currency mismatch: {self._currency} vs {other._currency}"
      )

  def __repr__(self):
    return f"Money({self._cents!r}, {self._currency!r})"

  def __str__(self):
    sign = "-" if self._cents < 0 else ""
    whole, frac = divmod(abs(self._cents), 100)
    return f"{sign}{whole}.{frac:02d} {self._currency}"

  def __add__(self, other):
    if not isinstance(other, Money):
      return NotImplemented
    self._check_currency(other)
    return Money(self._cents + other._cents, self._currency)

  def __radd__(self, other):
    if other == 0:
      return self
    return self.__add__(other)

  def __sub__(self, other):
    if not isinstance(other, Money):
      return NotImplemented
    self._check_currency(other)
    return Money(self._cents - other._cents, self._currency)

  def __mul__(self, factor):
    if not isinstance(factor, int) or isinstance(factor, bool):
      return NotImplemented
    return Money(self._cents * factor, self._currency)

  def __rmul__(self, factor):
    return self.__mul__(factor)

  def __neg__(self):
    return Money(-self._cents, self._currency)

  def __bool__(self):
    return self._cents != 0

  def __eq__(self, other):
    if not isinstance(other, Money):
      return NotImplemented
    return self._cents == other._cents and self._currency == other._currency

  def __lt__(self, other):
    if not isinstance(other, Money):
      return NotImplemented
    self._check_currency(other)
    return self._cents < other._cents

  def __hash__(self):
    return hash((self._cents, self._currency))

  def split(self, parts):
    if parts <= 0:
      raise ValueError("parts must be positive")
    base, remainder = divmod(self._cents, parts)
    return [
        Money(base + (1 if i < remainder else 0), self._currency)
        for i in range(parts)
    ]


# Driver code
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
