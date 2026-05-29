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

## Related: Kubernetes Orchestration

# Kubernetes Notes

## Core Concepts

- **Pod**: Smallest deployable unit
- **Service**: Stable network endpoint
- **Deployment**: Manages pod replicas
- **ConfigMap/Secret**: Configuration data
- **I