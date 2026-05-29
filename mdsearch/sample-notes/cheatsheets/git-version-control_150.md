# Git Commands

## Basic Workflow

```bash
git init
git add .
git commit -m "Initial commit"
git push -u origin main
```

## Branching

```bash
git branch feature
git checkout feature
git merge feature
git branch -d feature
```

## Undo Changes

```bash
git checkout -- file.txt       # undo working dir changes
git reset HEAD file.txt        # unstage
git revert HEAD                # create undo commit
git reset --soft HEAD~1        # undo commit, keep changes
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
