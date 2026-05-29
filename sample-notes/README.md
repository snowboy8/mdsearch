# Python 学习笔记

Python 是一门广泛使用的高级编程语言，以其简洁易读的语法著称。

## 基本语法

### 变量与数据类型

Python 支持多种内置数据类型：

- **整数** (`int`): 例如 `42`、`-7`
- **浮点数** (`float`): 例如 `3.14`、`0.001`
- **字符串** (`str`): 例如 `"hello"`、`'world'`
- **布尔值** (`bool`): `True` 或 `False`
- **列表** (`list`): 有序可变序列
- **字典** (`dict`): 键值对集合
- **元组** (`tuple`): 有序不可变序列

### 控制流

```python
# 条件判断
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
else:
    grade = "C"

# 循环
for item in items:
    print(item)

while condition:
    do_something()
```

### 函数定义

```python
def greet(name: str) -> str:
    """返回一句问候语。"""
    return f"你好，{name}！"
```

## 常用标准库

- `os`: 操作系统接口
- `sys`: 系统相关功能
- `re`: 正则表达式
- `json`: JSON 编解码
- `datetime`: 日期时间处理
- `collections`: 额外的数据结构 (Counter, defaultdict, deque)
- `itertools`: 迭代器工具
- `pathlib`: 文件系统路径操作

## 虚拟环境

推荐使用 `venv` 或 `uv` 来管理项目依赖：

```bash
python -m venv .venv
source .venv/bin/activate  # Linux/macOS
.venv\Scripts\activate     # Windows
```

## 相关资源

1. [Python 官方文档](https://docs.python.org/3/)
2. [PEP 8 风格指南](https://peps.python.org/pep-0008/)
3. [Type Hints 指南](https://mypy.readthedocs.io/)
