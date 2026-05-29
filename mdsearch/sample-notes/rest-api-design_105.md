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

## Related: React Framework

# TypeScript Tips

## Type Guards

```typescript
function isString(value: unknown): value is string {
    return typeof value === 'string';
}
```

## Generic Types

```typescript
function identity<T>(