# Git Advanced

## Rebasing

```bash
git rebase main
# Interactive rebase
git rebase -i HEAD~3
```

## Stashing

```bash
git stash
git stash list
git stash pop
```

## Cherry-picking

```bash
git cherry-pick abc123
```

## Submodules

```bash
git submodule add https://github.com/user/repo.git libs/repo
git submodule update --init --recursive
```


---

## Related: Linux Commands

# Linux Shell Scripting

## Variables and Loops

```bash
#!/bin/bash
NAME="World"
echo "Hello $NAME"

for file in *.md; do
    echo "Processing $file"
done

while read line; do
    echo "$line"
done <