# Docker Compose 配置指南

Docker Compose 是用来定义和运行多容器 Docker 应用的工具。

## 基本命令

```bash
docker-compose up                  # 启动所有服务
docker-compose up -d               # 后台启动
docker-compose down                # 停止并移除容器
docker-compose logs -f             # 查看日志
docker-compose ps                  # 查看状态
docker-compose exec <svc> bash     # 进入容器
docker-compose build               # 重新构建镜像
```

## 最小示例

```yaml
version: "3.9"

services:
  web:
    build: .
    ports:
      - "8000:8000"
    volumes:
      - ./src:/app/src
    environment:
      - DEBUG=1

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
```

## 常用配置项

### 环境变量

```yaml
services:
  app:
    environment:
      - NODE_ENV=production
      - DATABASE_URL=postgres://user:pass@db:5432/mydb
    env_file:
      - .env
      - .env.local
```

### 数据卷 (Volumes)

```yaml
volumes:
  db_data:
    driver: local

services:
  db:
    image: postgres:15
    volumes:
      - db_data:/var/lib/postgresql/data
```

### 网络

```yaml
networks:
  backend:
    driver: bridge

services:
  api:
    networks:
      - backend
  db:
    networks:
      - backend
```

### 健康检查

```yaml
services:
  db:
    image: postgres:15
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres"]
      interval: 10s
      timeout: 5s
      retries: 5
```

## 调试技巧

1. 进入容器的 shell：
   ```bash
   docker-compose exec web /bin/sh
   ```

2. 查看日志：
   ```bash
   docker-compose logs -f web
   docker-compose logs --tail=50 web
   ```

3. 重建并启动：
   ```bash
   docker-compose up -d --build
   ```

## 常见问题

### 端口冲突

> 如果端口已被占用，修改 `ports` 映射中的宿主机端口。

### 容器启动顺序

使用 `depends_on` 配合 `condition` 来确保依赖服务就绪：

```yaml
services:
  web:
    depends_on:
      db:
        condition: service_healthy
```
