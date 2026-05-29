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

## Related: Linux Commands

# Linux Commands

## File Operations

```bash
ls -la              # list all files with details
find . -name "*.md" # find markdown files
grep -r "pattern" . # recursive search
chmod 755 script.sh # c