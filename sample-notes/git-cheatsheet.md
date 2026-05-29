# Git 速查表

日常使用 Git 的快速参考。

## 基础命令

```bash
git init                  # 初始化仓库
git clone <url>           # 克隆远程仓库
git status                # 查看状态
git add <file>            # 添加文件到暂存区
git commit -m "msg"       # 提交更改
git log --oneline         # 查看提交历史
```

## 分支操作

```bash
git branch                # 列出分支
git branch <name>         # 创建分支
git checkout <branch>     # 切换分支
git checkout -b <branch>  # 创建并切换分支
git merge <branch>        # 合并分支
git branch -d <branch>    # 删除分支
```

## 远程仓库

```bash
git remote -v                      # 查看远程仓库
git remote add origin <url>        # 添加远程仓库
git push origin <branch>           # 推送到远程
git pull origin <branch>           # 拉取更新
git fetch origin                   # 仅获取，不合并
```

## 撤销操作

> ⚠️ 这些命令有潜在风险，使用前请确认！

```bash
git checkout -- <file>             # 丢弃工作区修改
git reset HEAD <file>              # 取消暂存
git reset --soft HEAD~1            # 撤销提交，保留修改
git revert <commit>                # 创建反向提交
```

## 实用技巧

### 暂存当前工作

```bash
git stash                          # 保存当前工作
git stash pop                      # 恢复并删除
git stash list                     # 查看列表
git stash apply <id>               # 恢复指定
```

### 清理无用分支

```bash
git branch --merged | grep -v '\*' | xargs git branch -d
```

### 修改最近一次提交

```bash
git commit --amend                 # 修改提交信息
git commit --amend --no-edit       # 追加文件到上次提交
```

## .gitignore 示例

```
__pycache__/
*.pyc
.env
node_modules/
dist/
.idea/
.vscode/
*.swp
```
