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