# Machine Learning Basics

## Supervised Learning

- **Classification**: predict category (spam/not spam)
- **Regression**: predict continuous value (house price)

## Model Training Pipeline

1. Collect and clean data
2. Feature engineering
3. Split into train/test sets
4. Train model
5. Evaluate metrics
6. Hyperparameter tuning
7. Deploy

## Common Algorithms

| Algorithm | Type | Use Case |
|-----------|------|----------|
| Linear Regression | Regression | Price prediction |
| Random Forest | Both | General purpose |
| SVM | Classification | Text classification |
| Neural Networks | Both | Complex patterns |


---

## Related: Rust Language

# Rust Programming

## Ownership and Borrowing

```rust
fn main() {
    let s1 = String::from("hello");
    let s2 = s1;  // s1 is moved to s2
    // println!("{}", s1);  // Error: s1 no longer valid
