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

## Related: Docker Containers

# Docker Networking

Docker containers communicate through networks:

- **bridge** — default network for standalone containers
- **host** — share host's network stack
- **overlay** — for swarm service