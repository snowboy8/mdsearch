# API Authentication

## JWT Tokens

```json
{
    "header": {"alg": "HS256", "typ": "JWT"},
    "payload": {"sub": "1234567890", "name": "John"},
    "signature": "HMACSHA256(base64(header) + base64(payload), secret)"
}
```

## OAuth 2.0 Flow

1. Client requests authorization
2. User grants permission
3. Client receives authorization code
4. Client exchanges code for access token
5. Client uses token to access resources

## API Keys

Simple but less secure than OAuth. Pass in header:
```
Authorization: Bearer your-api-key-here
```
