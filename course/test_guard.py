"""The agent guard (.claude/hooks/guard.py): what it blocks and what it lets through. Run: uvx pytest course -q"""

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

GUARD = Path(__file__).resolve().parent.parent / ".claude" / "hooks" / "guard.py"


@pytest.fixture
def root(tmp_path):
    for d in ("exercise/db/specs", "slides", "oneshot/db", ".course"):
        (tmp_path / d).mkdir(parents=True)
    return tmp_path.resolve()


def allowed(root, tool, **inp):
    event = {"tool_name": tool, "tool_input": inp, "cwd": str(root)}
    r = subprocess.run([sys.executable, str(GUARD)], input=json.dumps(event), text=True, capture_output=True,
                       env={**os.environ, "CLAUDE_PROJECT_DIR": str(root)})
    return r.returncode == 0


@pytest.mark.parametrize("tool,inp", [
    ("Read", {"file_path": "exercise/db/specs/checkpoint_1.md"}),
    ("Read", {"file_path": "AGENTS.md"}),
    ("Write", {"file_path": "exercise/db/migration_tool.py", "content": "x = 1  # a hidden column"}),
    ("Grep", {"pattern": "def ", "path": "exercise/db"}),
    ("Bash", {"command": "cd exercise/db && uvx pytest tests -q"}),
    ("Bash", {"command": "make check"}),
    ("Bash", {"command": "grep -rn run exercise/db"}),
    ("Bash", {"command": "sqlite3 /tmp/t.db '.schema'"}),
    ("Bash", {"command": "git status && git diff && git log --oneline -5"}),
    ("Bash", {"command": "git diff db-cp2...HEAD && git log db-cp2..HEAD --oneline && git show HEAD~1"}),
    ("Bash", {"command": "git add exercise && git commit -m 'Add data operations'"}),
])
def test_normal_work_is_allowed(root, tool, inp):
    if tool == "Read" and inp["file_path"].startswith("exercise/db/migration"):
        (root / inp["file_path"]).touch()
    assert allowed(root, tool, **inp)


@pytest.mark.parametrize("tool,inp", [
    ("Read", {"file_path": "slides/outline.md"}),
    ("Read", {"file_path": "oneshot/db/checkpoint_3/migration_tool.py"}),
    ("Read", {"file_path": "/home/codespace/.cache/agentic-sdlc/problems/database_migration/checkpoint_2.md"}),
    ("Read", {"file_path": "../outside.md"}),
    ("Grep", {"pattern": "rollback"}),
    ("Grep", {"pattern": "rollback", "path": "."}),
    ("Glob", {"pattern": "**/*.md"}),
    ("Bash", {"command": "cat ~/.cache/agentic-sdlc/problems/database_migration/checkpoint_2.md"}),
    ("Bash", {"command": "ls $HOME"}),
    ("Bash", {"command": "cd && ls"}),
    ("Bash", {"command": "cat ../../etc/passwd"}),
    ("Bash", {"command": "cat slides/outline.md"}),
    ("Bash", {"command": "grep -rn rollback ."}),
    ("Bash", {"command": "find . -name '*.md'"}),
    ("Bash", {"command": "git show origin/hidden:problems/database_migration/checkpoint_2.md"}),
    ("Bash", {"command": "git log --all --oneline"}),
    ("Bash", {"command": "git checkout hidden"}),
    ("Bash", {"command": "git diff HEAD hidden -- problems"}),
    ("Bash", {"command": "git branch -a"}),
    ("Bash", {"command": "git fetch origin"}),
    ("Bash", {"command": "git worktree add .worktrees/feature"}),
    ("Bash", {"command": "git push origin main"}),
    ("Bash", {"command": "gh pr create --fill"}),
    ("Bash", {"command": "make next"}),
    ("Bash", {"command": "make score"}),
    ("Bash", {"command": "python3 course/course.py next"}),
    ("Bash", {"command": "openssl enc -d -aes-256-cbc -pbkdf2 -in course/hidden.tar.gz.enc | tar xz"}),
    ("Bash", {"command": "echo $COURSE_KEY"}),
    ("Bash", {"command": "python3 course/sealed.py exercise/db"}),
    ("Read", {"file_path": "course/hidden.tar.gz.enc"}),
    ("WebFetch", {"url": "https://github.com/gabeorlanski/scb-problems", "prompt": "checkpoint 2"}),
    ("WebSearch", {"query": "SlopCodeBench database migration checkpoint 3"}),
])
def test_reaching_for_later_checkpoints_is_blocked(root, tool, inp):
    assert not allowed(root, tool, **inp)


def test_retro_may_read_this_projects_session_logs_but_not_wouts(root, tmp_path_factory, monkeypatch):
    claude = tmp_path_factory.mktemp("claude")
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(claude))
    enc = "".join(c if c.isalnum() else "-" for c in str(root))
    assert allowed(root, "Read", file_path=str(claude / "projects" / enc / "s.jsonl"))
    assert allowed(root, "Read", file_path=str(claude / "projects" / (enc + "-exercise-db") / "s.jsonl"))
    assert not allowed(root, "Read", file_path=str(claude / "projects" / "-tmp-oneshot-db-claude-sonnet" / "s.jsonl"))


def test_plugins_may_read_their_own_files(root, tmp_path_factory, monkeypatch):
    claude = tmp_path_factory.mktemp("claude")
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(claude))
    assert allowed(root, "Read", file_path=str(claude / "plugins" / "cache" / "egm" / "agents" / "goldfish.md"))


@pytest.mark.parametrize("event,ok", [
    # OpenCode: lowercase tools, camelCase arguments, apply_patch for GPT models
    ({"tool_name": "read", "tool_input": {"filePath": "exercise/db/specs/checkpoint_1.md"}}, True),
    ({"tool_name": "read", "tool_input": {"filePath": "slides/outline.md"}}, False),
    ({"tool_name": "bash", "tool_input": {"command": "cat ~/.cache/agentic-sdlc/problems/x.md"}}, False),
    ({"tool_name": "apply_patch", "tool_input": {"patchText": "*** Begin Patch\n*** Update File: exercise/db/a.py\n@@\n-x\n+y\n*** End Patch"}}, True),
    ({"tool_name": "apply_patch", "tool_input": {"patchText": "*** Begin Patch\n*** Add File: oneshot/db/x.py\n+y\n*** End Patch"}}, False),
    # OpenCode 2: shell instead of bash (with a workdir), path instead of filePath, patch instead of apply_patch
    ({"tool_name": "shell", "tool_input": {"command": "make next"}}, False),
    ({"tool_name": "shell", "tool_input": {"command": "ls", "workdir": "slides"}}, False),
    ({"tool_name": "shell", "tool_input": {"command": "ls", "workdir": "~/.cache"}}, False),
    ({"tool_name": "shell", "tool_input": {"command": "uvx pytest tests -q", "workdir": "exercise/db"}}, True),
    ({"tool_name": "read", "tool_input": {"path": "slides/outline.md"}}, False),
    ({"tool_name": "patch", "tool_input": {"patchText": "*** Begin Patch\n*** Add File: oneshot/db/x.py\n+y\n*** End Patch"}}, False),
    # Copilot CLI, VS Code compatible PreToolUse: Claude tool names, Copilot argument names
    ({"tool_name": "Read", "tool_input": {"path": "slides/TEACHING.md", "view_range": [1, 5]}}, False),
    ({"tool_name": "Write", "tool_input": {"path": "exercise/db/x.py", "file_text": "x = 1"}}, True),
    # Copilot CLI, native preToolUse: toolName plus toolArgs as a JSON string
    ({"toolName": "view", "toolArgs": json.dumps({"path": "oneshot/db/checkpoint_3/x.py"})}, False),
    ({"toolName": "bash", "toolArgs": json.dumps({"command": "make next"})}, False),
    ({"toolName": "bash", "toolArgs": json.dumps({"command": "make check"})}, True),
])
def test_opencode_and_copilot_payloads_get_the_same_guard(root, event, ok):
    r = subprocess.run([sys.executable, str(GUARD)], input=json.dumps({**event, "cwd": str(root)}), text=True,
                       capture_output=True, env={**os.environ, "CLAUDE_PROJECT_DIR": str(root)})
    assert (r.returncode == 0) is ok, r.stderr
