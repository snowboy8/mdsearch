# Rust 入门笔记

Rust 是一门专注于安全性和性能的系统编程语言。

## 为什么选择 Rust

- **内存安全**: Rust 的所有权系统在编译时就能防止内存错误
- **并发性**: 零成本抽象让并发编程更安全
- **性能**: 与 C/C++ 相当的运行速度
- **工具链**: `cargo` 是优秀的包管理器和构建工具

## 核心概念

### 所有权 (Ownership)

每个值在 Rust 中都有一个唯一的"拥有者"：

```rust
let s1 = String::from("hello");
let s2 = s1;  // s1 的所有权移动给 s2
// println!("{s1}");  // 编译错误！s1 已经无效
```

### 借用与引用 (Borrowing)

使用 `&` 创建引用，不转移所有权：

```rust
fn calculate_length(s: &String) -> usize {
    s.len()
}

let s = String::from("hello");
let len = calculate_length(&s);
println!("length: {len}, string: {s}");  // s 仍然有效
```

### 生命周期 (Lifetimes)

生命周期是 Rust 引用的作用域，编译器用它来确保引用有效：

```rust
fn longest<'a>(a: &'a str, b: &'a str) -> &'a str {
    if a.len() > b.len() { a } else { b }
}
```

## Cargo 常用命令

| 命令 | 描述 |
|------|------|
| `cargo new myapp` | 创建新项目 |
| `cargo build` | 编译 |
| `cargo run` | 编译并运行 |
| `cargo test` | 运行测试 |
| `cargo clippy` | 代码风格检查 |
| `cargo fmt` | 代码格式化 |

## 错误处理

Rust 使用 `Result` 类型来处理错误，没有异常：

```rust
use std::fs;

fn read_username() -> Result<String, std::io::Error> {
    let content = fs::read_to_string("username.txt")?;  // ? 自动传播错误
    Ok(content.trim().to_string())
}
```

## 后续学习

- [The Rust Book](https://doc.rust-lang.org/book/)
- [Rust by Example](https://doc.rust-lang.org/rust-by-example/)
- [Rustlings Exercises](https://github.com/rust-lang/rustlings)
