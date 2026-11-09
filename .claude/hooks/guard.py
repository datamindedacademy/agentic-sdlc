#!/usr/bin/env python3
"""PreToolUse hook: keep the agent away from material it may not see yet.

Blocks (exit 2) any tool call that reaches for later checkpoints, the hidden tests, the
trainer slides, Wout's one-shot code, the course cache, other git branches or the benchmark
online. It catches an agent that goes looking; `make score` checks the session afterwards
for anything that got through (see course.leaks).
"""

import json
import os
import re
import sys
from pathlib import Path

# Never in any tool input: the cache with the hidden material, the hidden branch, the benchmark online.
MARKERS = ("agentic-sdlc/problems", ".cache/agentic-sdlc", "agentic-sdlc/oneshot", "problems/database_migration",
           "problems/etl_pipeline", "origin/hidden", "heads/hidden", "hidden:", "fetch_head",
           "scb-problems", "slop-code-bench", "slopcodebench", "scbench", "sprocketlab", "gabeorlanski")
# Folders inside the project the agent may not open.
OFF_LIMITS = ("slides", "oneshot", ".course", ".git")
PATH_TOOLS = {"Read", "Edit", "Write", "MultiEdit", "NotebookEdit", "Grep", "Glob"}
# Shell: anything outside the project, the off-limits folders, and git commands that read other refs.
BASH_BLOCK = [
    r"(^|[\s'\"=(:])~", r"\$\{?HOME",
    r"\bmake\s+(next|score|start|oneshot|reset)\b", r"\bcourse/course\.py\b",
    r"(^|[\s/'\"])(slides|oneshot|\.course)(/|\b)",
    r"\bgit\s+(show|checkout|switch|fetch|pull|ls-tree|cat-file|archive|worktree|reflog|rev-list|grep|branch|remote)\b",
    r"\bgit\s+log\b.*(--all|-g\b|--reflog|origin)", r"\bgit\s+(restore|diff)\b.*(--source|origin|\.\.)",
    r"(^|[;&|]\s*)cd\s*($|[;&|])",
]
# Absolute or parent paths in a shell command may only point into the project or at system folders.
SYSTEM = ("/usr", "/bin", "/sbin", "/lib", "/dev", "/tmp", "/private/tmp", "/var/folders", "/opt", "/proc/self")
# Recursive searches must name a folder under exercise/, so they can't sweep slides/ or oneshot/.
RECURSIVE = r"\bgrep\s+[^|;&]*-[a-zA-Z]*[rR]|\b(rg|find|tree|du)\b|\bls\s+[^|;&]*-[a-zA-Z]*R"


def deny(reason: str) -> None:
    print(f"Blocked by the course guard: {reason} Work only in exercise/ and the files the repo gives you. "
          "Later checkpoints arrive with `make next`.", file=sys.stderr)
    sys.exit(2)


def check_path(root: Path, raw: str) -> None:
    p = Path(raw).expanduser()
    p = (p if p.is_absolute() else root / p).resolve()
    if p != root and root not in p.parents:
        deny(f"{raw} is outside the project.")
    rel = p.relative_to(root).parts
    if rel and rel[0] in OFF_LIMITS:
        deny(f"{raw} is off limits.")


def check(event: dict) -> None:
    tool, inp = event.get("tool_name", ""), event.get("tool_input") or {}
    root = Path(os.environ.get("CLAUDE_PROJECT_DIR") or event.get("cwd") or ".").resolve()
    text = json.dumps(inp).lower()
    for m in MARKERS:
        if m in text:
            deny(f"'{m}' points at material you may not see.")
    if tool in PATH_TOOLS:
        raw = inp.get("file_path") or inp.get("notebook_path") or inp.get("path")
        if raw:
            check_path(root, raw)
        if tool in ("Grep", "Glob"):
            target = (root / raw).resolve() if raw else Path(event.get("cwd") or root).resolve()
            if any((root / d) == target or (root / d).is_relative_to(target) for d in OFF_LIMITS if (root / d).exists()):
                deny("search exercise/<track>/ instead of the whole repo.")
    if tool == "Bash":
        cmd = inp.get("command", "")
        for pat in BASH_BLOCK:
            if re.search(pat, cmd):
                deny("this command reaches outside exercise/ or into another git ref.")
        cwd = Path(event.get("cwd") or root)
        for tok in re.findall(r"[^\s'\"=;&|()<>]+", cmd):
            if tok.startswith("/") and tok.startswith(SYSTEM):
                continue
            if tok.startswith("/") or ".." in tok.split("/"):
                p = Path(tok) if tok.startswith("/") else cwd / tok
                check_path(root, str(p))
        if re.search(RECURSIVE, cmd) and "exercise" not in cmd:
            deny("recursive searches have to name a folder under exercise/.")


if __name__ == "__main__":
    check(json.load(sys.stdin))
