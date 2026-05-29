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

## Related: Git Version Control

# Git Commands

## Basic Workflow

```bash
git init
git add .
git commit -m "Initial commit"
git push -u origin main
```

## Branching

```bash
git branch feature
git checkout feature
git merge featur