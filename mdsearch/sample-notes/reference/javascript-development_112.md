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

## Related: DevOps Practices

# DevOps Practices

## CI/CD Pipeline

1. **Code** → commit to repository
2. **Build** → compile and package
3. **Test** → automated testing
4. **Deploy** → staging/production
5. **Monitor** → observe