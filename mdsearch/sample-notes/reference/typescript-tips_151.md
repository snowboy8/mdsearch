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


---

## Related: Rust Language

# Rust Programming

## Ownership and Borrowing

```rust
fn main() {
    let s1 = String::from("hello");
    let s2 = s1;  // s1 is moved to s2
    // println!("{}", s1);  // Error: s1 no longer valid
