from functools import lru_cache, wraps


calls = {
    "plain": 0,
    "memo": 0,
    "lru": 0
}


def memoize(func):
    cache = {}

    @wraps(func)
    def wrapper(*args):
        if args not in cache:
            cache[args] = func(*args)
        return cache[args]

    wrapper.cache = cache
    return wrapper


def fib_plain(n):
    calls["plain"] += 1

    if n <= 1:
        return n

    return fib_plain(n - 1) + fib_plain(n - 2)


@memoize
def fib_memo(n):
    calls["memo"] += 1

    if n <= 1:
        return n

    return fib_memo(n - 1) + fib_memo(n - 2)


@lru_cache(maxsize=None)
def fib_lru(n):
    calls["lru"] += 1

    if n <= 1:
        return n

    return fib_lru(n - 1) + fib_lru(n - 2)


@lru_cache(maxsize=2)
def square(n):
    return n * n


print(fib_plain(20), calls["plain"])
print(fib_memo(20), calls["memo"], len(fib_memo.cache))
print(fib_lru(20), calls["lru"])
print(fib_lru.cache_info())

fib_lru.cache_clear()
print(fib_lru.cache_info().currsize)

for n in (1, 2, 1, 3, 2):
    square(n)

print(square.cache_info())