from functools import wraps
import time


def timer(func):
  @wraps(func)
  def wrapper(*args, **kwargs):
    start = time.perf_counter()
    try:
      return func(*args, **kwargs)
    finally:
      duration = time.perf_counter() - start
      wrapper.calls += 1
      wrapper.last_duration = duration
      wrapper.total_time += duration

  wrapper.calls = 0
  wrapper.last_duration = 0.0
  wrapper.total_time = 0.0
  return wrapper


@timer
def slow(n):
  time.sleep(0.05)
  return n * 2


@timer
def boom():
  raise RuntimeError("failed")


# Driver code
print(slow(4))
print(slow(5))
print(slow.calls)
print(slow.last_duration >= 0.04)
print(slow.total_time >= 0.08)
print(slow.total_time < 1)
try:
  boom()
except RuntimeError:
  print(boom.calls)
print(slow.__name__)
