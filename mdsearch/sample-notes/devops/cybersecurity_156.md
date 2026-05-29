# Cybersecurity Notes

## OWASP Top 10

1. Injection (SQL, NoSQL, OS)
2. Broken Authentication
3. Sensitive Data Exposure
4. XML External Entities (XXE)
5. Broken Access Control
6. Security Misconfiguration
7. Cross-Site Scripting (XSS)
8. Insecure Deserialization
9. Using Components with Known Vulnerabilities
10. Insufficient Logging

## Security Best Practices

- Input validation and sanitization
- Parameterized queries (prevent SQL injection)
- HTTPS everywhere
- Content Security Policy headers
- Regular dependency updates
- Principle of least privilege


---

## Related: Git Version Control

# Git Advanced

## Rebasing

```bash
git rebase main
# Interactive rebase
git rebase -i HEAD~3
```

## Stashing

```bash
git stash
git stash list
git stash pop
```

## Cherry-picking

```bash
git cher