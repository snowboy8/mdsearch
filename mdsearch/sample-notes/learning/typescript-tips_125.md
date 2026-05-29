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

Create reusable logic with custom hooks:

```jsx
function useLocalStorage(key, initialValue) {
    const [value, setValue] = useState(() => {
        return JSON.parse(localStorage.getItem(key)) ?? initialValue;
    });
    return [value, setValue];
}
```


---

## Related: REST API Design

# API Authentication

## JWT Tokens

```json
{
    "header": {"alg": "HS256", "typ": "JWT"},
    "payload": {"sub": "1234567890", "name": "John"},
    "signature": "HMACSHA256(base64(header) + base64(