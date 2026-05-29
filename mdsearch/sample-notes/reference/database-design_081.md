# SQL Basics

## SELECT queries

```sql
SELECT * FROM users WHERE age > 18;
SELECT name, COUNT(*) FROM orders GROUP BY name;
SELECT * FROM users ORDER BY created_at DESC LIMIT 10;
```

## JOINs

```sql
SELECT u.name, o.total
FROM users u
JOIN orders o ON u.id = o.user_id
WHERE o.total > 100;
```

## Indexes

```sql
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_orders_date ON orders(created_at);
```


---

## Related: Machine Learning

# Deep Learning Notes

## Neural Network Architecture

```
Input Layer → Hidden Layers → Output Layer
```

## Activation Functions

- **ReLU**: f(x) = max(0, x)
- **Sigmoid**: f(x) = 1/(1+e^-x)
- **Ta