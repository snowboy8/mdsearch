# Encryption and Hashing

## Symmetric Encryption

- AES-256 for data at rest
- Same key for encrypt/decrypt

## Asymmetric Encryption

- RSA, ECDSA
- Public key to encrypt, private key to decrypt
- Used in TLS/SSL

## Hashing

```python
import hashlib
# Password hashing (use bcrypt in production)
hash = hashlib.sha256(password.encode()).hexdigest()
```

## Best Practices

- Never store plaintext passwords
- Use bcrypt/argon2 for password hashing
- Use strong random salts
- Rotate keys regularly
