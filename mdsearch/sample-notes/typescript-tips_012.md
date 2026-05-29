# TypeScript Tips

## Type Guards

```typescript
function isString(value: unknown): value is string {
    return typeof value === 'string';
}
```

## Generic Types

```typescript
function identity<T>(arg: T): T {
    return arg;
}
```

## Utility Types

- `Partial<T>` — all properties optional
- `Required<T>` — all properties required
- `Pick<T, K>` — pick specific properties
- `Omit<T, K>` — omit specific properties


---

## Related: Kubernetes Orchestration

# Kubernetes Notes

## Core Concepts

- **Pod**: Smallest deployable unit
- **Service**: Stable network endpoint
- **Deployment**: Manages pod replicas
- **ConfigMap/Secret**: Configuration data
- **I