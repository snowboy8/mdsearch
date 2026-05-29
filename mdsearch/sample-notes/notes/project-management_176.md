# Algorithm Patterns

## Sliding Window

```python
def max_sum_subarray(arr, k):
    window_sum = sum(arr[:k])
    max_sum = window_sum
    for i in range(k, len(arr)):
        window_sum += arr[i] - arr[i-k]
        max_sum = max(max_sum, window_sum)
    return max_sum
```

## Two Pointers

```python
def two_sum_sorted(arr, target):
    left, right = 0, len(arr) - 1
    while left < right:
        s = arr[left] + arr[right]
        if s == target:
            return [left, right]
        elif s < target:
            left += 1
        else:
            right -= 1
```

## BFS/DFS

- **BFS**: Queue, finds shortest path in unweighted graph
- **DFS**: Stack/recursion, explores deep first


---

## Related: Cloud Computing

# Serverless Architecture

## Benefits

- No server management
- Auto-scaling
- Pay per invocation
- High availability built-in

## AWS Lambda Example

```python
def handler(event, context):
    name 