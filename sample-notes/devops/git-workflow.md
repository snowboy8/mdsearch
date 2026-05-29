# Git Workflow

## Branching Strategy

We follow a trunk-based development workflow:

- `main` — production-ready code
- `feature/*` — short-lived feature branches
- `hotfix/*` — urgent fixes

## Common Commands

```bash
git checkout -b feature/new-login
git add -p
git commit -m "feat: add login page"
git push -u origin feature/new-login
```

## Commit Messages

Follow Conventional Commits:

- `feat:` new feature
- `fix:` bug fix
- `docs:` documentation change
- `refactor:` code restructuring
- `test:` adding tests

## Rebasing vs Merging

Prefer rebasing for local branches to keep history linear:

```bash
git fetch origin
git rebase origin/main
```

Use merge for integrating feature branches into main to preserve context.

## Undoing Mistakes

```bash
# Undo last commit, keep changes staged
git reset --soft HEAD~1

# Amend last commit message
git commit --amend -m "better message"

# Discard uncommitted changes in a file
git checkout -- file.py
```
