# Serverless Architecture

## Benefits

- No server management
- Auto-scaling
- Pay per invocation
- High availability built-in

## AWS Lambda Example

```python
def handler(event, context):
    name = event.get('name', 'World')
    return {
        'statusCode': 200,
        'body': f'Hello {name}!'
    }
```

## Cold Starts

Lambda functions experience cold starts when:
- First invocation
- After period of inactivity
- After deployment

Mitigate with provisioned concurrency or keeping functions warm.


---

## Related: DevOps Practices

# DevOps Practices

## CI/CD Pipeline

1. **Code** → commit to repository
2. **Build** → compile and package
3. **Test** → automated testing
4. **Deploy** → staging/production
5. **Monitor** → observe