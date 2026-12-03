import time
from functools import wraps


def retry(attempts=3, delay=0.0, backoff=1.0,
          exceptions=(Exception,), on_retry=None):
    if attempts < 1:
        raise ValueError("attempts must be at least 1")

    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            wait = delay

            for attempt in range(1, attempts + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions as exc:
                    if attempt == attempts:
                        raise

                    if on_retry is not None:
                        on_retry(attempt, exc)

                    if wait:
                        time.sleep(wait)
                        wait *= backoff

        return wrapper

    return decorator


state = {"fetch": 0, "other": 0}


def log_retry(attempt_number, exception):
    print(f"retry {attempt_number}: {exception}")


@retry(
    attempts=3,
    delay=0,
    exceptions=(ConnectionError,),
    on_retry=log_retry
)
def fetch():
    state["fetch"] += 1
    n = state["fetch"]

    if n <= 2:
        raise ConnectionError(f"attempt {n} failed")

    return "payload"


@retry(attempts=2)
def always_fails():
    raise ValueError("bad input")


@retry(attempts=3, exceptions=(ConnectionError,))
def wrong_error():
    state["other"] += 1
    raise KeyError("not retried")


print(fetch(), state["fetch"])

try:
    always_fails()
except ValueError as err:
    print("gave up:", err)

try:
    wrong_error()
except KeyError:
    print("KeyError raised after", state["other"], "call")

try:
    retry(attempts=0)
except ValueError as err:
    print("Error:", err)