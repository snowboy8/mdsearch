# Cloud Computing

## AWS Services

- **EC2**: Virtual servers
- **S3**: Object storage
- **Lambda**: Serverless functions
- **RDS**: Managed databases
- **ECS/EKS**: Container orchestration

## Cost Optimization

1. Use Reserved Instances for predictable workloads
2. Auto-scaling to match demand
3. S3 lifecycle policies
4. Right-size instances
5. Use Spot Instances for fault-tolerant workloads


---

## Related: Data Structures

# Algorithm Patterns

## Sliding Window

```python
def max_sum_subarray(arr, k):
    window_sum = sum(arr[:k])
    max_sum = window_sum
    for i in range(k, len(arr)):
        window_sum += arr[i] - 