# Dynamic Programming

Dynamic programming solves problems by breaking them into overlapping subproblems and storing results to avoid redundant computation.

## Key Patterns

1. **Top-down (Memoization)**: Recursive with caching
2. **Bottom-up (Tabulation)**: Iterative, fill table from base cases

## Fibonacci Example

### Naive Recursion — O(2^n)

```python
def fib(n):
    if n <= 1:
        return n
    return fib(n-1) + fib(n-2)
```

### Memoized — O(n)

```python
from functools import lru_cache

@lru_cache(maxsize=None)
def fib(n):
    if n <= 1:
        return n
    return fib(n-1) + fib(n-2)
```

### Tabulation — O(n), O(1) space

```python
def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a
```

## Classic DP Problems

- **Knapsack**: Select items with max value within weight limit
- **Longest Common Subsequence**: Find longest shared subsequence
- **Edit Distance**: Minimum operations to transform one string to another
- **Coin Change**: Minimum coins to make an amount

## Tips

- Start by identifying the recurrence relation
- Draw the state transition diagram
- Check if greedy works first — DP is overkill for some problems
