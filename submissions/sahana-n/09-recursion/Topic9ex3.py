def power(base, exp):
    if exp < 0:
        raise ValueError("exp must be non-negative")

    if exp == 0:
        return 1

    half = power(base, exp // 2)

    if exp % 2 == 0:
        return half * half
    else:
        return half * half * base


def power_iter(base, exp):
    if exp < 0:
        raise ValueError("exp must be non-negative")

    result = 1

    while exp > 0:
        if exp % 2 == 1:
            result *= base

        base *= base
        exp //= 2

    return result


def gcd(a, b):
    if b == 0:
        return abs(a)

    return gcd(b, a % b)


def gcd_iter(a, b):
    a = abs(a)
    b = abs(b)

    while b:
        a, b = b, a % b

    return a


def sum_to(n):
    if n <= 0:
        return 0

    return n + sum_to(n - 1)


def sum_to_iter(n):
    total = 0

    for i in range(1, n + 1):
        total += i

    return total


print(power(2, 10), power(3, 0), power(2, 100))
print(power(7, 13) == power_iter(7, 13))
print(gcd(48, 18), gcd(17, 5), gcd(0, 9))
print(gcd(1071, 462) == gcd_iter(1071, 462))
print(sum_to(100), sum_to_iter(100))
print(sum_to_iter(5000))

try:
    sum_to(5000)
except RecursionError:
    print("RecursionError: too deep")