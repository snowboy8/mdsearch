# Vim 常用快捷键

在终端编辑器里高效编辑文本，这些快捷键最常用。

## 模式切换

- `i` - 进入插入模式 (Insert)
- `a` - 在光标后插入 (Append)
- `o` - 在下方新行插入 (Open)
- `Esc` / `Ctrl+[` - 回到普通模式
- `:` - 进入命令行模式
- `/` - 搜索

## 移动 (普通模式)

- `h/j/k/l` - 左/下/上/右
- `w` - 下一个词首
- `b` - 上一个词首
- `e` - 下一个词尾
- `0` - 行首
- `$` - 行尾
- `gg` - 文件开头
- `G` - 文件末尾
- `{` / `}` - 上一个/下一个段落

## 编辑

- `x` - 删除字符
- `dd` - 删除当前行
- `dw` - 删除一个单词
- `yy` (或 `Y`) - 复制当前行
- `p` - 粘贴
- `u` - 撤销
- `Ctrl+r` - 重做
- `.` - 重复上一次操作

## 可视模式

- `v` - 字符选择
- `V` - 行选择
- `Ctrl+v` - 块选择

## 查找与替换

```vim
/foo              " 向下查找 foo
?foo              " 向上查找 foo
n                 " 下一个匹配
N                 " 上一个匹配
:%s/old/new/g     " 全文替换
:%s/old/new/gc    " 全文替换（带确认）
```

## 分屏

- `:split` (或 `:sp`) - 水平分屏
- `:vsplit` (或 `:vs`) - 垂直分屏
- `Ctrl+w` + `h/j/k/l` - 在分屏间移动
- `Ctrl+w` + `q` - 关闭当前分屏
- `:close` - 关闭分屏

## 保存退出

- `:w` - 保存
- `:q` - 退出
- `:wq` 或 `:x` - 保存并退出
- `:q!` - 强制退出不保存

## 配置 (~/.vimrc)

```vim
set number              " 显示行号
set relativenumber      " 相对行号
set expandtab           " Tab 转为空格
set tabstop=4           " Tab 宽度 4 空格
set shiftwidth=4        " 自动缩进 4 空格
set smartindent         " 智能缩进
set incsearch           " 增量搜索
set hlsearch            " 高亮搜索结果
set wrap                " 自动换行
set clipboard=unnamed   " 使用系统剪贴板
syntax on               " 开启语法高亮
```
