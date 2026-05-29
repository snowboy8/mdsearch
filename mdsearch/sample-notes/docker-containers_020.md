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

## Related: Database Design

# Database Design

## Normalization

- **1NF**: Atomic values, no repeating groups
- **2NF**: 1NF + no partial dependencies
- **3NF**: 2NF + no transitive dependencies

## Schema Design Example

```sq