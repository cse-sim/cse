"""Convert a Claude Code session transcript (.jsonl) to readable Markdown.

Usage: python jsonl2md.py <transcript.jsonl> <output.md>

Keeps user messages, assistant replies, and tool calls/results.
Drops bookkeeping records, thinking blocks, and injected <system-reminder> context.
"""

import json
import re
import sys
from datetime import datetime

MAX_RESULT_LINES = 40
MAX_INPUT_CHARS = 4000

REMINDER_RE = re.compile(r"<system-reminder>.*?</system-reminder>", re.S)
TAG_BLOCK_RE = re.compile(r"<(ide_selection|ide_opened_file|command-[a-z-]+|local-command-[a-z-]+)>.*?</\1>", re.S)


def clean(text):
    text = REMINDER_RE.sub("", text)
    text = TAG_BLOCK_RE.sub("", text)
    return text.strip()


def fence(text, lang=""):
    longest = max((len(m) for m in re.findall(r"`+", text)), default=0)
    ticks = "`" * max(3, longest + 1)
    return f"{ticks}{lang}\n{text}\n{ticks}"


def truncate_lines(text, n=MAX_RESULT_LINES):
    lines = text.splitlines()
    if len(lines) <= n:
        return text
    return "\n".join(lines[:n]) + f"\n... ({len(lines) - n} more lines)"


def result_text(content):
    if isinstance(content, str):
        return content
    parts = []
    for c in content or []:
        if c.get("type") == "text":
            parts.append(c.get("text", ""))
        elif c.get("type") == "image":
            parts.append("[image]")
    return "\n".join(parts)


def tool_call_md(block):
    name = block.get("name", "?")
    inp = block.get("input", {}) or {}
    desc = inp.get("description")
    head = f"**Tool: {name}**" + (f" - {desc}" if desc else "")
    if "command" in inp:
        lang = "powershell" if name == "PowerShell" else "bash"
        body = fence(inp["command"][:MAX_INPUT_CHARS], lang)
    elif name in ("Edit",):
        body = (
            f"`{inp.get('file_path', '')}`\n\n"
            + fence(inp.get("old_string", "")[:MAX_INPUT_CHARS], "diff-old")
            + "\n\n"
            + fence(inp.get("new_string", "")[:MAX_INPUT_CHARS], "diff-new")
        )
    elif name in ("Write",):
        body = f"`{inp.get('file_path', '')}`\n\n" + fence(truncate_lines(inp.get("content", ""), 80))
    elif name in ("Read",):
        extra = {k: v for k, v in inp.items() if k != "file_path"}
        body = f"`{inp.get('file_path', '')}`" + (f" {extra}" if extra else "")
    else:
        s = json.dumps(inp, indent=2, ensure_ascii=False)
        body = fence(s[:MAX_INPUT_CHARS], "json")
    return f"{head}\n\n{body}"


def tool_result_md(block):
    text = clean(result_text(block.get("content")))
    label = "Error" if block.get("is_error") else "Result"
    if not text:
        return f"*{label}: (no output)*"
    return f"<details><summary>{label}</summary>\n\n" + fence(truncate_lines(text)) + "\n\n</details>"


def block_md(role, block):
    """Markdown for one content block, or None for blocks that are omitted (e.g. thinking)."""
    kind = (role, block.get("type"))
    if kind == ("user", "tool_result"):
        return tool_result_md(block)
    if kind == ("assistant", "tool_use"):
        return tool_call_md(block)
    if kind == ("user", "text"):
        text = clean(block.get("text", ""))
        return "---\n\n## User\n\n" + text if text else None
    if kind == ("assistant", "text"):
        text = block.get("text", "").strip()
        return "## Claude\n\n" + text if text else None
    return None


def main(src, dst):
    out = []
    title = None
    first_ts = None
    for line in open(src, encoding="utf-8"):
        try:
            r = json.loads(line)
        except json.JSONDecodeError:
            continue
        t = r.get("type")
        if t == "ai-title" and r.get("aiTitle"):
            title = r["aiTitle"]
        if t not in ("user", "assistant") or r.get("isSidechain"):
            continue
        if first_ts is None and r.get("timestamp"):
            first_ts = r["timestamp"]
        msg = r.get("message") or {}
        content = msg.get("content")
        if isinstance(content, str):
            content = [{"type": "text", "text": content}]
        for block in content or []:
            entry = block_md(t, block)
            if entry:
                out.append(entry)

    date = ""
    if first_ts:
        try:
            date = datetime.fromisoformat(first_ts.replace("Z", "+00:00")).strftime("%Y-%m-%d")
        except ValueError:
            pass
    header = f"# Claude Code session{': ' + title if title else ''}\n\n"
    header += f"Date: {date}  \nSource: `{src}`\n\n"
    header += (
        "Thinking blocks and injected system context are omitted; "
        f"tool results are shortened to {MAX_RESULT_LINES} lines.\n"
    )
    with open(dst, "w", encoding="utf-8", newline="\n") as f:
        f.write(header + "\n" + "\n\n".join(out) + "\n")
    print(f"wrote {dst}: {len(out)} entries")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
