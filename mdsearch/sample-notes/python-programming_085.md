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

## Related: Data Structures

# Networking Basics

## OSI Model

| Layer | Name | Protocol Examples |
|-------|------|-------------------|
| 7 | Application | HTTP, FTP, SMTP |
| 6 | Presentation | SSL/TLS |
| 5 | Session | NetBIO