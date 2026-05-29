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

## Related: Cybersecurity

# Cybersecurity Notes

## OWASP Top 10

1. Injection (SQL, NoSQL, OS)
2. Broken Authentication
3. Sensitive Data Exposure
4. XML External Entities (XXE)
5. Broken Access Control
6. Security Misconfigu