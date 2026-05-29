# Python Basics

Python is a high-level, interpreted programming language known for its readability.

## Variables and Types

```python
name = "Alice"
age = 30
height = 5.7
is_student = False
```

Python uses dynamic typing, meaning you don't need to declare variable types explicitly.

### Common Data Types

- `str` — strings like `"hello"`
- `int` — integers like `42`
- `float` — decimal numbers like `3.14`
- `bool` — `True` or `False`
- `list` — ordered mutable collections `[1, 2, 3]`
- `dict` — key-value pairs `{"name": "Alice"}`

## Control Flow

```python
if age >= 18:
    print("Adult")
elif age >= 13:
    print("Teenager")
else:
    print("Child")
```

### Loops

```python
for item in [1, 2, 3]:
    print(item)

while count > 0:
    count -= 1
```

## Functions

```python
def greet(name: str) -> str:
    return f"Hello, {name}!"
```

Functions are first-class objects in Python. You can pass them as arguments, return them
from other functions, and assign them to variables.

## List Comprehensions

One of Python's most powerful features:

```python
squares = [x ** 2 for x in range(10)]
even = [x for x in range(20) if x % 2 == 0]
```

## Error Handling

```python
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero")
finally:
    print("This always runs")
```

## Virtual Environments

Always use virtual environments for project isolation:

```bash
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\activate     # Windows
```

## Useful Libraries

| Library | Purpose |
|---------|---------|
| requests | HTTP client |
| pandas | Data analysis |
| flask | Web framework |
| pytest | Testing |
| textual | Terminal UIs |
