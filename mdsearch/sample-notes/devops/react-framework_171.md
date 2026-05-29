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

## Related: Cybersecurity

# Cybersecurity Notes

## OWASP Top 10

1. Injection (SQL, NoSQL, OS)
2. Broken Authentication
3. Sensitive Data Exposure
4. XML External Entities (XXE)
5. Broken Access Control
6. Security Misconfigu