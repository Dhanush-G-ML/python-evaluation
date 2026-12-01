from functools import update_wrapper

REGISTRY = {}


def register(cls):
  REGISTRY[cls.__name__] = cls
  return cls


def add_repr(cls):
  def __repr__(self):
    attrs = ", ".join(f"{k}={v!r}" for k, v in vars(self).items())
    return f"{type(self).__name__}({attrs})"

  cls.__repr__ = __repr__
  return cls


class CountCalls:

  def __init__(self, func):
    self.func = func
    self.count = 0
    update_wrapper(self, func)

  def __call__(self, *args, **kwargs):
    self.count += 1
    return self.func(*args, **kwargs)

  def reset(self):
    self.count = 0


@register
class Dog:

  def __init__(self, name):
    self.name = name


@register
@add_repr
class Point:

  def __init__(self, x, y):
    self.x = x
    self.y = y


@CountCalls
def greet(name):
  """Say hi."""
  return f"hi {name}"


# Driver code
print(sorted(REGISTRY))
print(REGISTRY["Dog"] is Dog)
print(Point(1, 2))
print(repr(Point(x="a", y=None)))
print(greet("Ana"), greet("Ben"))
print(greet.count, greet.__name__, greet.__doc__)
greet.reset()
print(greet.count)
