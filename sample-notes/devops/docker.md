# Docker Essentials

Docker containers package applications with their dependencies for consistent deployment.

## Key Concepts

- **Image**: Read-only template with instructions for creating a container
- **Container**: Running instance of an image
- **Dockerfile**: Blueprint for building images
- **Volume**: Persistent storage for containers

## Common Commands

```bash
docker build -t myapp .
docker run -d -p 8080:80 myapp
docker ps
docker logs <container_id>
docker exec -it <container_id> /bin/bash
docker-compose up -d
```

## Dockerfile Best Practices

1. Use multi-stage builds to reduce image size
2. Pin base image versions for reproducibility
3. Order instructions from least to most frequently changing
4. Use `.dockerignore` to exclude unnecessary files
5. Don't run as root — add a non-root user

## Example Dockerfile

```dockerfile
FROM python:3.11-slim AS builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

FROM python:3.11-slim
WORKDIR /app
COPY --from=builder /usr/local/lib/python3.11/site-packages /usr/local/lib/python3.11/site-packages
COPY . .
CMD ["python", "main.py"]
```

## Docker Compose

```yaml
version: "3.8"
services:
  web:
    build: .
    ports:
      - "8080:80"
    depends_on:
      - db
  db:
    image: postgres:15
    environment:
      POSTGRES_PASSWORD: secret
```
