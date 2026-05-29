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

## Related: Algorithm Notes

# Meeting Notes 2024-01-15

## Attendees
- Alice, Bob, Charlie

## Agenda
1. Sprint review
2. Backlog grooming
3. Architecture discussion

## Action Items
- [ ] Alice: Update API documentation by Frid