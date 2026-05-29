# Database Design

## Normalization

- **1NF**: Atomic values, no repeating groups
- **2NF**: 1NF + no partial dependencies
- **3NF**: 2NF + no transitive dependencies

## Schema Design Example

```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    email TEXT UNIQUE NOT NULL,
    name TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE posts (
    id INTEGER PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    title TEXT NOT NULL,
    content TEXT,
    published BOOLEAN DEFAULT FALSE
);
```

## Performance Tips

- Add indexes on frequently queried columns
- Use EXPLAIN QUERY PLAN to check query performance
- Denormalize only when performance demands it


---

## Related: TypeScript Tips

# React Hooks

## useState

```jsx
const [count, setCount] = useState(0);
```

## useEffect

```jsx
useEffect(() => {
    document.title = `Count: ${count}`;
}, [count]);
```

## Custom Hooks

Create 