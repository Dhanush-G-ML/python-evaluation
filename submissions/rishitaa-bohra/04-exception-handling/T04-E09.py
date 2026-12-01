
import time
from functools import wraps


def retry(attempts=3, delay=1.0, backoff=2.0,
          exceptions=(Exception,), sleep=time.sleep):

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

    # Store sleep durations instead of actually sleeping
    sleeps = []

    def fake_sleep(duration):
        sleeps.append(duration)

    # DEMO 1: Fails twice, succeeds on third attempt
    service = make_flaky(2)

    @retry(attempts=4, delay=1.0, backoff=2.0, sleep=fake_sleep)
    def get_data():
        return service()

    result = get_data()

    print(f"Result: {result}")
    print(f"Sleeps: {sleeps}")


    # DEMO 2: Always fails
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


    # DEMO 3: ValueError should not be retried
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
