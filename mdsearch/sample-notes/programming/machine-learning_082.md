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

## Related: React Framework

# TypeScript Tips

## Type Guards

```typescript
function isString(value: unknown): value is string {
    return typeof value === 'string';
}
```

## Generic Types

```typescript
function identity<T>(