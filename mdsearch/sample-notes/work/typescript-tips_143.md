# JavaScript Notes

## Arrow Functions

```javascript
const add = (a, b) => a + b;
```

## Promises and Async/Await

```javascript
async function fetchData() {
    const response = await fetch(url);
    const data = await response.json();
    return data;
}
```

## Destructuring

```javascript
const { name, age } = person;
const [first, ...rest] = array;
```
