# mdsearch

把本地 markdown 笔记目录变成可搜索的 TUI 工具。

## 安装

```powershell
pip install -e .
```

## 使用

```powershell
mdsearch <笔记目录>
```

示例：

```powershell
mdsearch sample-notes/
mdsearch D:\my-notes
mdsearch ~/notes --reindex   # 强制重建索引
```

## 操作

| 按键 | 功能 |
|------|------|
| 输入文字 | 实时全文搜索 |
| `↑` / `↓` | 在结果列表中切换 |
| `Enter` | 在搜索框中按 → 跳到结果列表；在结果列表中按 → 打开文件 |
| `Esc` | 在结果列表中按 → 回到搜索框；在搜索框中按 → 退出 |
| `Ctrl+C` | 退出 |

## 技术栈

- Python 3.11+
- [Textual](https://textual.textualize.io/) — TUI 框架
- SQLite FTS5 — 全文搜索索引

索引文件 `.mdsearch.db` 会存在笔记目录下，启动时自动增量更新（只重新索引有变化的文件）。
