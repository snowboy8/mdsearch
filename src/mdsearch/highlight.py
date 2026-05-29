"""Markdown rendering with highlighted search match support."""

import re

from rich.text import Text


def highlight_matches(text: Text, query: str) -> Text:
    """Highlight all matches of the query in a Rich Text object.

    Args:
        text: The Rich Text object containing the content.
        query: The search query string.

    Returns:
        The same Text object with highlighting applied in-place.
    """
    if not query or not query.strip():
        return text

    # Extract search tokens (same logic as db.build_fts_query)
    tokens = re.findall(r"[\w一-鿿]+", query.lower())
    if not tokens:
        return text

    plain_text = text.plain.lower()

    # Find all match positions
    for token in tokens:
        start = 0
        while True:
            idx = plain_text.find(token, start)
            if idx == -1:
                break
            end = idx + len(token)
            text.stylize("bold yellow underline", idx, end)
            start = idx + 1

    return text


def markdown_to_rich(md_content: str, query: str = "") -> Text:
    """Convert markdown content to rich Text with syntax highlighting and
    query match highlighting.

    Args:
        md_content: The markdown source content.
        query: Optional search query for highlighting matches.

    Returns:
        A Rich Text object with markdown styling and search highlights.
    """
    result = Text()
    lines = md_content.split("\n")
    in_code_block = False
    code_lang = ""

    for line_num, line in enumerate(lines):
        original_line = line

        # Detect code block fences
        stripped = line.lstrip()
        if stripped.startswith("```"):
            if not in_code_block:
                in_code_block = True
                code_lang = stripped[3:].strip()
                result.append(line + "\n", style="dim cyan")
                continue
            else:
                in_code_block = False
                code_lang = ""
                result.append(line + "\n", style="dim cyan")
                continue

        if in_code_block:
            result.append(line + "\n", style="cyan")
            continue

        # H1
        if stripped.startswith("# ") and not stripped.startswith("## "):
            indent = len(line) - len(stripped)
            result.append(" " * indent, style="")
            result.append("# ", style="bold magenta")
            result.append(stripped[2:] + "\n", style="bold white")
            continue

        # H2
        if stripped.startswith("## ") and not stripped.startswith("### "):
            indent = len(line) - len(stripped)
            result.append(" " * indent, style="")
            result.append("## ", style="bold magenta")
            result.append(stripped[3:] + "\n", style="bold white")
            continue

        # H3-H6
        h_match = re.match(r"^(#{3,6})\s*(.*)$", stripped)
        if h_match:
            level = len(h_match.group(1))
            indent = len(line) - len(stripped)
            result.append(" " * indent, style="")
            result.append(f"{'#' * level} ", style="bold cyan")
            result.append(h_match.group(2) + "\n", style="bold cyan")
            continue

        # List items (- or *)
        list_match = re.match(r"^(\s*)([-*+])\s+(.*)$", line)
        if list_match:
            indent, bullet, content = list_match.groups()
            result.append(indent, style="")
            result.append(bullet + " ", style="yellow")
            _append_inline(text=result, content=content)
            result.append("\n")
            continue

        # Numbered list
        num_match = re.match(r"^(\s*)(\d+\.)\s+(.*)$", line)
        if num_match:
            indent, num, content = num_match.groups()
            result.append(indent, style="")
            result.append(num + " ", style="yellow")
            _append_inline(text=result, content=content)
            result.append("\n")
            continue

        # Blockquote
        if stripped.startswith("> "):
            indent = len(line) - len(stripped)
            result.append(" " * indent, style="")
            result.append("> ", style="dim green")
            result.append(stripped[2:] + "\n", style="dim green italic")
            continue

        # Horizontal rule
        if re.match(r"^(\-{3,}|\*{3,}|_{3,})$", stripped):
            result.append(line + "\n", style="dim")
            continue

        # Empty or plain line
        _append_inline(text=result, content=line)
        result.append("\n")

    # Apply search highlighting
    if query:
        highlight_matches(result, query)

    return result


def _append_inline(text: Text, content: str) -> None:
    """Append a line with inline markdown styling (bold, italic, code, links).

    Args:
        text: The Rich Text object to append to.
        content: The line content to parse.
    """
    # Pattern for inline elements: **bold**, *italic*, `code`, [text](url)
    inline_re = re.compile(
        r"(\*\*(?!\s)(.+?)(?<!\s)\*\*)"   # **bold**
        r"|(\*(?!\s)(.+?)(?<!\s)\*)"       # *italic*
        r"|(`[^`]+`)"                       # `code`
        r"|(\[([^\]]+)\]\([^\)]+\))"       # [link](url)
    )

    pos = 0
    for match in inline_re.finditer(content):
        start, end = match.span()
        # Append text before this element
        if start > pos:
            text.append(content[pos:start])

        if match.group(1):  # bold
            text.append(match.group(2), style="bold")
        elif match.group(3):  # italic
            text.append(match.group(4), style="italic")
        elif match.group(5):  # code
            code_text = match.group(5)[1:-1]  # strip backticks
            text.append(code_text, style="cyan on black")
        elif match.group(6):  # link
            text.append(match.group(7), style="blue underline")

        pos = end

    # Append remaining text
    if pos < len(content):
        text.append(content[pos:])
