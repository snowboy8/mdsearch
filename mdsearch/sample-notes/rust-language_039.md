# Rust Programming

## Ownership and Borrowing

```rust
fn main() {
    let s1 = String::from("hello");
    let s2 = s1;  // s1 is moved to s2
    // println!("{}", s1);  // Error: s1 no longer valid

    let s3 = String::from("world");
    let len = calculate_length(&s3);  // borrow
    println!("{} is {} chars", s3, len);  // s3 still valid
}

fn calculate_length(s: &String) -> usize {
    s.len()
}
```

## Pattern Matching

```rust
match value {
    1 => println!("one"),
    2 | 3 => println!("two or three"),
    4..=10 => println!("four to ten"),
    _ => println!("other"),
}
```

## Error Handling

```rust
fn divide(a: f64, b: f64) -> Result<f64, String> {
    if b == 0.0 {
        Err(String::from("division by zero"))
    } else {
        Ok(a / b)
    }
}
```


---

## Related: REST API Design

# REST API Design

## HTTP Methods

- `GET` — retrieve resources
- `POST` — create resources
- `PUT` — replace resources
- `PATCH` — partial update
- `DELETE` — remove resources

## Status Codes

- `2