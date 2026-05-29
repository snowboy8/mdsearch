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
