from functools import wraps


def bold(func):
  @wraps(func)
  def wrapper(*args, **kwargs):
    return f"<b>{func(*args, **kwargs)}</b>"

  return wrapper


def italic(func):
  @wraps(func)
  def wrapper(*args, **kwargs):
    return f"<i>{func(*args, **kwargs)}</i>"

  return wrapper


def trace(label):
  def decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
      print(f"enter {label}")
      result = func(*args, **kwargs)
      print(f"exit {label}")
      return result

    return wrapper

  return decorator


@bold
@italic
def hello():
  return "hello"


@italic
@bold
def hello_reversed():
  return "hello"


@trace("A")
@trace("B")
@trace("C")
def work():
  print("working")
  return "done"


# Driver code
print(hello())
print(hello_reversed())
print(work())
# The stacked syntax is shorthand for nested calls
manual = bold(italic(lambda: "hello"))
print(manual())
