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

## Docker Compose

```yaml
version: '3.8'
services:
  web:
    build: .
    ports:
      - "8000:8000"
  db:
    image: postgres:15
    environment:
      POSTGRES_PASSWORD: secret
```

## Useful Commands

```bash
docker build -t myapp .
docker run -p 8000:8000 myapp
docker-compose up -d
```


---

## Related: REST API Design

# API Authentication

## JWT Tokens

```json
{
    "header": {"alg": "HS256", "typ": "JWT"},
    "payload": {"sub": "1234567890", "name": "John"},
    "signature": "HMACSHA256(base64(header) + base64(