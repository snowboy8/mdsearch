# Python Tips

Python is a versatile programming language. Here are some tips:

## List Comprehensions

```python
squares = [x**2 for x in range(10)]
```

## Dictionary Methods

```python
d = {'a': 1, 'b': 2}
d.get('c', 'default')  # Returns 'default'
```

## Decorators

Decorators in Python allow you to modify function behavior:

```python
def my_decorator(func):
    def wrapper():
        print('Before')
        func()
        print('After')
    return wrapper
```


---

## Related: Docker Containers

# Docker Essentials

## Building Images

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "app.py"]
```

## Docker C