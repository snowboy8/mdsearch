# mdsearch

把本地 markdown 笔记目录变成可搜索的 TUI 工具。

## 特性

- **全文搜索**: 基于 SQLite FTS5 的高性能全文索引，不只是文件名，内容里的每个词都能搜
- **实时搜索**: 输入关键字立即出结果，带 120ms 防抖
- **Markdown 预览**: 右侧预览支持标题、列表、代码块、粗体/斜体、链接等语法高亮
- **命中高亮**: 预览区会用黄色高亮显示所有匹配的位置
- **一键打开**: 按 Enter 在 `$EDITOR` 里打开当前选中文件（Windows 默认用 VS Code 或 notepad）
- **键盘友好**: `j`/`k` 上下移动，`Esc` / `Ctrl+C` 退出

## 安装

```powershell
# 进入项目目录
cd mdsearch

# 创建虚拟环境（推荐）
python -m venv .venv
.venv\Scripts\activate

# 安装（开发模式）
pip install -e .
```

## 使用

```powershell
# 指定笔记目录
mdsearch D:\my-notes

# 或者在当前目录（会递归搜索 .md 文件）
mdsearch .

# sample-notes 是自带的测试数据
mdsearch sample-notes
```

## 快捷键

| 按键 | 功能 |
|------|------|
| 输入文字 | 全文搜索 |
| `↑` / `j` | 下一条结果 |
| `↓` / `k` | 上一条结果 |
| `Enter` | 在编辑器中打开文件 |
| `Esc` | 退出 |
| `Ctrl+C` | 退出 |

## 工作原理

1. 启动时扫描指定目录下所有 `.md` 文件
2. 用 MD5 哈希对比文件修改时间，只重新索引有变化的文件（增量索引）
3. 索引存到目录下的 `.mdsearch.db`（SQLite FTS5 虚拟表），下次启动秒开
4. 搜索时 FTS5 用 prefix 匹配（`"token"*`）+ rank 排序，中文和英文都能搜
5. 预览用 rich 渲染 Markdown，再用正则高亮所有查询 token

## 项目结构

```
mdsearch/
├── pyproject.toml           # 依赖和入口
├── src/mdsearch/
│   ├── __init__.py
│   ├── cli.py               # CLI 入口，参数解析
│   ├── db.py                # SQLite + FTS5 索引和搜索
│   ├── editor.py            # 检测并调用 $EDITOR
│   ├── highlight.py         # Markdown 渲染 + 搜索结果高亮
│   ├── app.py               # Textual TUI 应用
│   └── app.tcss             # TUI 样式
└── sample-notes/            # 测试数据（12 个 .md 文件）
```
