# T02-E09 - Challenge: Roman numerals both ways
#
# Write `to_roman(n)` for 1 to 3999 (raise `ValueError` outside this range) and `from_roman(text)` that returns the number, or `None` when the text is not a correct Roman numeral (so `IIII`, `IC`, `VX` and `ABC` are rejected). Reading is case-insensitive. Read lines until the input ends, skip blank lines and print `<token> -> <result>`: a whole number is converted to Roman (`out of range (1-3999)` if outside the range), anything else is converted from Roman (`invalid` if it is not correct).

import sys


_ROMAN_VALUES = [
    (1000, "M"),
    (900, "CM"),
    (500, "D"),
    (400, "CD"),
    (100, "C"),
    (90, "XC"),
    (50, "L"),
    (40, "XL"),
    (10, "X"),
    (9, "IX"),
    (5, "V"),
    (4, "IV"),
    (1, "I"),
]
_VALUE_BY_SYMBOL = {symbol: value for value, symbol in _ROMAN_VALUES if len(symbol) == 1}


def to_roman(n):
    if not isinstance(n, int) or isinstance(n, bool) or not 1 <= n <= 3999:
        raise ValueError("n must be an integer from 1 to 3999")

    result = []
    for value, symbol in _ROMAN_VALUES:
        while n >= value:
            result.append(symbol)
            n -= value
    return "".join(result)


def from_roman(text):
    if not isinstance(text, str) or not text:
        return None

    normalized = text.upper()
    if any(symbol not in _VALUE_BY_SYMBOL for symbol in normalized):
        return None

    total = 0
    for index, symbol in enumerate(normalized):
        value = _VALUE_BY_SYMBOL[symbol]
        if index + 1 < len(normalized) and value < _VALUE_BY_SYMBOL[normalized[index + 1]]:
            total -= value
        else:
            total += value

    try:
        if to_roman(total) != normalized:
            return None
    except ValueError:
        return None
    return total


def main():
    for raw_line in sys.stdin:
        token = raw_line.strip()
        if not token:
            continue

        try:
            number = int(token)
        except ValueError:
            number = None

        if number is not None:
            if 1 <= number <= 3999:
                result = to_roman(number)
            else:
                result = "out of range (1-3999)"
        else:
            converted = from_roman(token)
            result = converted if converted is not None else "invalid"

        print(f"{token} -> {result}")


if __name__ == "__main__":
    main()
