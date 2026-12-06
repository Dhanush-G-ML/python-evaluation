# T04-E09 - Challenge: retry decorator with backoff
#
# Write a decorator factory `retry(attempts=3, delay=1.0, backoff=2.0, exceptions=(Exception,), sleep=time.sleep)`. The decorated function is called; if it raises one of `exceptions`, wait with `sleep(wait)` and try again. The first wait is `delay`, and each following wait is multiplied by `backoff`. If the last attempt also fails, re-raise that exception (no sleep after the last attempt). Exceptions that are not in `exceptions` must propagate immediately without retrying. Keep the function name and docstring (`functools.wraps`).
#
# Also write `make_flaky(failures)` returning a function that raises `ConnectionError("temporary failure on call <n>")` for its first `failures` calls and then returns `data after <n> calls`.
#
# Main program (never really sleep: pass a `sleep` function that records the waits in a list):
# 1. `attempts=4, delay=1.0, backoff=2.0` on a service that fails twice: print the result and the recorded sleeps.
# 2. `attempts=3, delay=0.5` on a service that always fails: print `Gave up: <message>` and the sleeps.
# 3. A function raising `ValueError` decorated to retry only on `ConnectionError`: print the error, the number of calls and the sleeps, then the function's `__name__`.

import time
from functools import wraps

def retry(attempts=3, delay=1.0, backoff=2.0, exceptions=(Exception,), sleep=time.sleep):

    def decorator(func):

        @wraps(func)
        def wrapper(*args, **kwargs):
            wait = delay

            for attempt in range(1, attempts + 1):
                try:
                    return func(*args, **kwargs)

                except exceptions:
                    if attempt == attempts:
                        raise

                    sleep(wait)
                    wait *= backoff

        return wrapper

    return decorator


def make_flaky(failures):
    calls = 0

    def service():
        nonlocal calls
        calls += 1

        if calls <= failures:
            raise ConnectionError(
                f"temporary failure on call {calls}"
            )

        return f"data after {calls} calls"

    return service


if __name__ == "__main__":
    
    sleeps = []

    def fake_sleep(duration):
        sleeps.append(duration)

    service = make_flaky(2)

    @retry(attempts=4, delay=1.0, backoff=2.0, sleep=fake_sleep)
    def get_data():
        return service()

    result = get_data()

    print(f"Result: {result}")
    print(f"Sleeps: {sleeps}")


    sleeps = []

    service = make_flaky(100)

    @retry(attempts=3, delay=0.5, sleep=fake_sleep)
    def get_data_again():
        return service()

    try:
        get_data_again()

    except ConnectionError as exc:
        print(f"Gave up: {exc}")
        print(f"Sleeps: {sleeps}")


    sleeps = []
    calls = 0

    @retry(
        attempts=3,
        delay=1.0,
        exceptions=(ConnectionError,),
        sleep=fake_sleep
    )
    def broken():
        nonlocal_dummy = None
        global calls
        calls += 1
        raise ValueError("bad input, retrying will not help")

    try:
        broken()

    except ValueError as exc:
        print(
            f"Not retried: {exc} | calls: {calls} | sleeps: {sleeps}"
        )

    print(f"Name kept: {broken.__name__}")
