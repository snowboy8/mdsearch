# Rust vs Go: When to Use Which

Both are modern systems languages, but they solve different problems.

## Philosophy

**Rust**: "Zero-cost abstractions." You pay nothing at runtime for safety guarantees. The compiler is strict — it catches memory bugs, data races, and null pointer issues at compile time.

**Go**: "Simplicity and productivity." The language is intentionally small. You can learn it in a weekend. Compilation is fast, deployment is a single binary.

## Performance

Rust generally edges out Go in raw throughput benchmarks:

```rust
// Rust — zero-cost iterator chain
let sum: i64 = numbers.iter()
    .filter(|&&x| x > 0)
    .map(|&x| x * x)
    .sum();
```

```go
// Go — straightforward loop
var sum int64
for _, x := range numbers {
    if x > 0 {
        sum += x * x
    }
}
```

Both produce fast code. Rust's advantage shows in tight loops and memory-intensive workloads. Go is plenty fast for most web services.

## Concurrency

**Go** wins on ergonomics with goroutines and channels:

```go
ch := make(chan int)
go func() {
    ch <- expensiveComputation()
}()
result := <-ch
```

**Rust** has `async/await` and libraries like `tokio`, but the learning curve is steeper:

```rust
let result = tokio::spawn(async {
    expensive_computation().await
}).await?;
```

## Error Handling

Go uses explicit error returns:

```go
file, err := os.Open("data.txt")
if err != nil {
    return fmt.Errorf("opening file: %w", err)
}
```

Rust uses the `Result` type with the `?` operator:

```rust
let file = File::open("data.txt")
    .map_err(|e| anyhow!("opening file: {e}"))?;
```

## When to Choose

| Use Case | Rust | Go |
|----------|------|-----|
| Web APIs | Possible (Actix, Axum) | Excellent (stdlib is enough) |
| CLI tools | Great (clap, ratatui) | Great (cobra, bubbletea) |
| Systems programming | Ideal | Possible |
| Embedded/WASM | Excellent | Limited |
| Team onboarding | Steep curve | Very fast |
| Microservices | Good | Excellent |

## My Take

For a new web backend with a team: **Go**. For performance-critical infrastructure or anything touching unsafe memory: **Rust**. For CLI tools: flip a coin — both are excellent.

Python is still my go-to for quick scripts and data work though. Not everything needs to be fast.
