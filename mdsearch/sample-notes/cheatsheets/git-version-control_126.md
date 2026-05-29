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

## Related: Networking Basics

# Data Structures

## Arrays vs Linked Lists

| Operation | Array | Linked List |
|-----------|-------|-------------|
| Access | O(1) | O(n) |
| Insert head | O(n) | O(1) |
| Insert tail | O(1)* | O(1