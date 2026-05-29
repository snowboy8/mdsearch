# REST API Design

## HTTP Methods

- `GET` — retrieve resources
- `POST` — create resources
- `PUT` — replace resources
- `PATCH` — partial update
- `DELETE` — remove resources

## Status Codes

- `200` OK
- `201` Created
- `400` Bad Request
- `401` Unauthorized
- `404` Not Found
- `500` Internal Server Error

## Example Endpoints

```
GET    /api/users
GET    /api/users/:id
POST   /api/users
PUT    /api/users/:id
DELETE /api/users/:id
```


---

## Related: Database Design

# SQL Basics

## SELECT queries

```sql
SELECT * FROM users WHERE age > 18;
SELECT name, COUNT(*) FROM orders GROUP BY name;
SELECT * FROM users ORDER BY created_at DESC LIMIT 10;
```

## JOINs

```sq