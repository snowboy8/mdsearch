# Git Workflow Cheat Sheet

Quick reference for common and not-so-common git operations.

## Daily Workflow

```bash
# Start a new feature
git checkout -b feature/my-feature main
git push -u origin feature/my-feature

# Commit changes
git add -p                    # Stage hunks interactively
git commit -m "feat: add user search"

# Keep up to date with main
git fetch origin
git rebase origin/main
```

## Undoing Things

```bash
# Unstage a file
git restore --staged file.txt

# Discard local changes to a file
git restore file.txt

# Undo the last commit but keep changes
git reset --soft HEAD~1

# Completely undo the last commit
git reset --hard HEAD~1       # DANGEROUS: loses changes!
```

## Investigating History

```bash
# Find who changed a line
git blame file.txt

# Search commit messages
git log --grep="fix login"

# Search code changes (pickaxe)
git log -S "functionName" --oneline

# Show what changed in a file over time
git log --follow -p -- path/to/file.txt
```

## Advanced Operations

### Interactive Rebase

Clean up commits before merging:

```bash
git rebase -i HEAD~3
```

In the editor, you can:
- `pick` — keep the commit as-is
- `squash` — combine with previous commit
- `reword` — change the commit message
- `drop` — remove the commit entirely

### Cherry-Pick

Apply a specific commit to the current branch:

```bash
git cherry-pick abc123
```

### Bisect

Find which commit introduced a bug:

```bash
git bisect start
git bisect bad          # Current commit has the bug
git bisect good v1.0    # This version was fine
# Git checks out a middle commit — test it, then:
git bisect good         # or git bisect bad
# Repeat until git finds the exact commit
git bisect reset        # Clean up
```

## Conventional Commits

Format: `type(scope): description`

Types:
- `feat` — new feature
- `fix` — bug fix
- `docs` — documentation
- `refactor` — code change that neither fixes nor adds
- `test` — adding or updating tests
- `chore` — maintenance tasks

## Branch Naming

- `feature/description` — new features
- `fix/description` — bug fixes
- `refactor/description` — refactoring
- `docs/description` — documentation updates
