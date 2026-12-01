import time
from functools import wraps


def retry(
    attempts=3,
    delay=1.0,
    backoff=2.0,
    exceptions=(Exception,),
    sleep=time.sleep,
):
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
    calls = {"count": 0}

    def service():
        calls["count"] += 1

        if calls["count"] <= failures:
            raise ConnectionError(
                f"temporary failure on call {calls['count']}"
            )

        return f"data after {calls['count']} calls"

    return service


def main():
    # ----------------------------------
    # Demo 1
    # ----------------------------------
    sleeps = []

    def fake_sleep(seconds):
        sleeps.append(seconds)

    flaky = make_flaky(2)

    wrapped = retry(
        attempts=4,
        delay=1.0,
        backoff=2.0,
        exceptions=(ConnectionError,),
        sleep=fake_sleep,
    )(flaky)

    result = wrapped()

    print(f"Result: {result}")
    print(f"Sleeps: {sleeps}")

    # ----------------------------------
    # Demo 2
    # ----------------------------------
    sleeps = []

    def fake_sleep(seconds):
        sleeps.append(seconds)

    always_fails = make_flaky(100)

    wrapped = retry(
        attempts=3,
        delay=0.5,
        backoff=2.0,
        exceptions=(ConnectionError,),
        sleep=fake_sleep,
    )(always_fails)

    try:
        wrapped()

    except ConnectionError as exc:
        print(f"Gave up: {exc}")
        print(f"Sleeps: {sleeps}")

    # ----------------------------------
    # Demo 3
    # ----------------------------------
    sleeps = []
    calls = {"count": 0}

    def fake_sleep(seconds):
        sleeps.append(seconds)

    @retry(
        attempts=5,
        exceptions=(ConnectionError,),
        sleep=fake_sleep,
    )
    def broken():
        """Always raises ValueError."""
        calls["count"] += 1
        raise ValueError(
            "bad input, retrying will not help"
        )

    try:
        broken()

    except ValueError as exc:
        print(
            f"Not retried: {exc} | "
            f"calls: {calls['count']} | "
            f"sleeps: {sleeps}"
        )

    print(f"Name kept: {broken.__name__}")


if __name__ == "__main__":
    main()