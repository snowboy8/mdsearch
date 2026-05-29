# Python Decorators

Decorators are a powerful feature in Python that allow you to modify the behavior of a function or class.

## Basic Syntax

```python
@my_decorator
def my_function():
    pass
```

## Common Use Cases

- Logging function calls
- Measuring execution time
- Caching results (memoization)
- Access control and authentication
- Input validation

## Example: Timer Decorator

```python
import time
from functools import wraps

def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"{func.__name__} took {elapsed:.4f}s")
        return result
    return wrapper
```

## Decorators with Arguments

```python
def repeat(n):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for _ in range(n):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(3)
def say_hello():
    print("Hello!")
```
