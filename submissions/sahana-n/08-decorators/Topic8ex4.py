from functools import wraps
import logging
import sys

logger = logging.getLogger("calls")


def log_calls(func):

  @wraps(func)
  def wrapper(*args, **kwargs):
    formatted_args = ", ".join(
        [repr(a) for a in args] + [f"{k}={v!r}" for k, v in kwargs.items()]
    )
    logger.info("Calling %s(%s)", func.__name__, formatted_args)
    try:
      result = func(*args, **kwargs)
    except Exception as exc:
      logger.error("%s raised %s: %s", func.__name__, type(exc).__name__, exc)
      raise
    logger.info("%s returned %r", func.__name__, result)
    return result

  return wrapper


@log_calls
def add(a, b):
  """Add two numbers."""
  return a + b


@log_calls
def fail():
  raise ZeroDivisionError("nope")


# Driver code
logging.basicConfig(
    stream=sys.stdout, level=logging.INFO, format="%(levelname)s %(message)s"
)
add(2, 3)
add(a=1, b=2)
print(add.__name__, "-", add.__doc__)
print(add.__wrapped__(10, 20))
try:
  fail()
except ZeroDivisionError:
  print("caught")
