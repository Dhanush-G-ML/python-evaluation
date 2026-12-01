from functools import wraps


def repeat(times):
    if times < 1:
        raise ValueError("times must be at least 1")

    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            results = []
            for _ in range(times):
                results.append(func(*args, **kwargs))
            return results

        return wrapper

    return decorator


def clamp_result(low, high):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            result = func(*args, **kwargs)
            return max(low, min(high, result))

        return wrapper

    return decorator


@repeat(3)
def hello(name):
    print(f"Hello, {name}")
    return name.upper()


@clamp_result(0, 100)
def score(raw):
    return raw * 2


print(hello("Ana"))
print(score(10), score(70), score(-5))
print(score.__name__)

try:
    repeat(0)
except ValueError as err:
    print("Error:", err)