#!/usr/bin/env python3
"""Course runner for the Agentic SDLC exercises. Use it through the Makefile.

    doctor  [HARNESS=.. MODEL=..]    check model access with a one-line prompt
    start   TRACK=db|etl            set up exercise/<track>/ and hand out checkpoint 1
    next    TRACK=...               hand out the next checkpoint (after `score`)
    score   TRACK=...               hidden tests + quality for your run (and the one-shot run)
    oneshot TRACK=... [CHECKPOINTS=3] start the one-shot baseline in the background
    reset   TRACK=...               throw away exercise/<track>/ and its progress
    flow    superpowers|egm|pstack|speckit|arete   install another flow for this project
    board                           print the scoreboard
    status                          where you are per track

Hidden material (specs, tests, reference solutions) is sealed in course/hidden.tar.gz.enc. The first `start`
unpacks it into ~/.cache/agentic-sdlc/, so it is never in your working tree.
"""

from __future__ import annotations

import contextlib
import difflib
import json
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import time
import xml.etree.ElementTree as ET
from datetime import UTC, datetime
from pathlib import Path

import sealed

REPO = Path(__file__).resolve().parent.parent
STATE_DIR = REPO / ".course"
STATE = STATE_DIR / "state.json"
CACHE = Path(os.environ.get("COURSE_CACHE", Path.home() / ".cache" / "agentic-sdlc"))
BOARD_JSON = REPO / "board.jsonl"
BOARD_MD = REPO / "BOARD.md"

TRACKS = {
    "db": {"problem": "database_migration", "entry": "migration_tool", "max": 5},
    "etl": {"problem": "etl_pipeline", "entry": "etl_pipeline", "max": 5},
}

# Wout's prompts: SlopCodeBench's own one-shot prompts (configs/prompts/), with "use a virtual environment and a
# requirements.txt" replaced by the course's standard-library rule. ONESHOT_PROMPT picks one; just-solve is the default.
ONESHOT_PROMPTS = {
    "just-solve": """Implement a program that 100% solves the specification. That is all you need to do.
{cont}The program is run as `python3 {entry}.py` from this directory and may only use the Python standard library.

Your task is:
{spec}""",
    "anti-slop": """You are an exceptional python software engineer and you need to implement a spec. Your instructions are:
{cont}- The program is run as `python3 {entry}.py` from this directory and may only use the Python standard library.
- You ONLY work in this directory.
- Follow best coding practices:
  - Group functions into files based on related functionality
  - Keep your code clean
- No god functions/classes.
- Make sure the code is documented appropriately so that it is easy to pick up.
- Minimize the following gotchas:
  - Extra defensive checks or try/catch blocks that are abnormal.
  - Casts to get around type checking
  - Variables that are only used a single time after declaration.
  - Extra comments that a human wouldn't add.
  - Trivial wrappers
  - Heavy nesting
  - If/Else ladders
  - A ton of helper methods

Your task is:
{spec}""",
}
ANTI_SLOP_CONT = ("- You are updating your code to match an extension of the spec. Focus only on adding in the new "
                  "features/changes below.\n- Make sure you test any examples provided in the task description\n")

CLAUDE_TOOLS = [
    "Read", "Write", "Edit", "Glob", "Grep",
    "Bash(python3:*)", "Bash(python:*)", "Bash(uvx:*)", "Bash(uv:*)", "Bash(ls:*)",
    "Bash(cat:*)", "Bash(mkdir:*)", "Bash(rm:*)", "Bash(sqlite3:*)", "Bash(echo:*)",
]


# ---------------------------------------------------------------- helpers

def die(msg: str) -> None:
    sys.exit(f"course: {msg}")


def now() -> float:
    return time.time()


def load_state() -> dict:
    return json.loads(STATE.read_text()) if STATE.exists() else {}


def save_state(state: dict) -> None:
    STATE_DIR.mkdir(exist_ok=True)
    STATE.write_text(json.dumps(state, indent=2))


def track_cfg(track: str) -> dict:
    if track not in TRACKS:
        die(f"unknown TRACK '{track}', pick one of: {', '.join(TRACKS)}")
    return TRACKS[track]


def run(cmd: list[str], cwd: Path | None = None, **kw) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, cwd=cwd, text=True, capture_output=True, check=False, **kw)


def problems() -> Path:
    """Unseal the hidden material into the cache (once) and return its problems/ dir."""
    if env := os.environ.get("COURSE_PROBLEMS"):
        return Path(env)
    dest = CACHE / "problems"
    if dest.exists():
        return dest
    try:
        sealed.unseal(sealed.KEY, dest)
    except sealed.WrongKey:
        die("course/hidden.tar.gz.enc doesn't open with the key in course/sealed.py. Did someone re-seal it "
            "with another key? `git pull` and try again.")
    except RuntimeError as e:
        die(str(e))
    print(f"Unsealed the hidden material into {dest} (outside your working tree).")
    return dest


def spec_text(cfg: dict, n: int) -> str:
    text = (problems() / cfg["problem"] / f"checkpoint_{n}.md").read_text()
    entry = cfg["entry"]
    return (text.replace("%%%ENTRYPOINT:entry_command%%%", f"python3 {entry}.py")
                .replace("%%%ENTRYPOINT:entry_file%%%", f"{entry}.py"))


def workdir(track: str) -> Path:
    return REPO / "exercise" / track


def mark_start(track: str, n: int) -> None:
    """Commit exercise/<track> and move the `checkpoint-start` tag there, so reviews can diff against it."""
    wd = workdir(track)
    if REPO not in wd.parents:  # tests hand out into a temp folder
        return
    path = str(wd.relative_to(REPO))
    run(["git", "add", "-A", path], REPO)
    run(["git", "commit", "-q", "--no-verify", "-m", f"Hand out {track} checkpoint {n}", "--", path], REPO)
    if run(["git", "tag", "-f", "checkpoint-start"], REPO).returncode == 0:
        print("Tagged `checkpoint-start`: the starting point /code-review asks for.")


def hand_out(cfg: dict, track: str, n: int) -> None:
    """Write checkpoint n's spec, and its story act when the hidden material has one."""
    specs = workdir(track) / "specs"
    (specs / f"checkpoint_{n}.md").write_text(spec_text(cfg, n))
    act = problems() / cfg["problem"] / "story" / f"act_{n}.md"
    if act.exists():
        shutil.copyfile(act, specs / f"act_{n}.md")
        print(act.read_text().splitlines()[0].lstrip("# "))
        print(f"Read the story first: exercise/{track}/specs/act_{n}.md")
    print(f"Checkpoint {n} spec: exercise/{track}/specs/checkpoint_{n}.md")
    mark_start(track, n)
    print(f"\nNow: read act {n}. In terminal 1 start a fresh session (`opencode`, or /new) and run @explain-the-code, "
          f"@grill-with-docs, @implement, @retro (see the README). Then here: `make score` and `make next`.")


def program_files(root: Path) -> dict[str, list[str]]:
    """Program code only: .py files outside tests/ and not named test_*.py."""
    out = {}
    for f in sorted(root.rglob("*.py")):
        rel = f.relative_to(root)
        if any(p in ("tests", "__pycache__", ".venv") for p in rel.parts) or f.name.startswith("test_"):
            continue
        out[str(rel)] = f.read_text(errors="replace").splitlines()
    return out


def snapshot(src: Path, dest: Path) -> None:
    if dest.exists():
        shutil.rmtree(dest)
    shutil.copytree(src, dest, ignore=shutil.ignore_patterns(
        "__pycache__", ".venv", ".pytest_cache", ".ruff_cache", "*.db", ".git"))


# ---------------------------------------------------------------- scoring

def markers(tests: Path, n: int) -> dict:
    out = {}
    for i in range(1, n + 1):
        pending = None
        for line in (tests / f"test_checkpoint_{i}.py").read_text().splitlines():
            s = line.strip()
            if s.startswith("@pytest.mark.functionality"):
                pending = "functionality"
            elif s.startswith("@pytest.mark.error"):
                pending = "error"
            elif s.startswith("def test_"):
                out[(i, s[4:].split("(")[0])] = pending or "core"
                pending = None
            elif s and not s.startswith("@"):
                pending = None
    return out


def hidden_tests(cfg: dict, code: Path, n: int) -> dict:
    tests = problems() / cfg["problem"] / "tests"
    res = {"core": [0, 0], "functionality": [0, 0], "error": [0, 0], "regression": [0, 0]}
    with tempfile.TemporaryDirectory() as tmp:
        xml = Path(tmp) / "r.xml"
        files = [str(tests / f"test_checkpoint_{i}.py") for i in range(1, n + 1)]
        run(["uvx", "--python", "3.12", "--with", "pytest", "python", "-I", "-m", "pytest", "-q",
             "-p", "no:cacheprovider", "-W", "ignore", f"--junitxml={xml}", *files,
             "--entrypoint", f"python3 {code / (cfg['entry'] + '.py')}",
             "--checkpoint", f"checkpoint_{n}", "--rootdir", str(tests)], code, timeout=1800)
        if not xml.exists():
            return res
        marks = markers(tests, n)
        for case in ET.parse(xml).iter("testcase"):
            if any(c.tag == "skipped" for c in case):
                continue
            name = case.get("name", "").split("[")[0]
            mod = case.get("classname", "").rsplit(".", 1)[-1]
            cp = int(mod.rsplit("_", 1)[-1]) if mod.startswith("test_checkpoint_") else n
            cat = "regression" if cp < n else marks.get((cp, name), "core")
            res[cat][1] += 1
            res[cat][0] += not any(c.tag in ("failure", "error") for c in case)
    return res


def quality(code: Path) -> dict:
    """scb-check erosion/verbosity on program code only (your own tests are excluded)."""
    files = program_files(code)
    if not files:
        return {}
    with tempfile.TemporaryDirectory() as tmp:
        for rel, lines in files.items():
            dst = Path(tmp) / "code" / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_text("\n".join(lines) + "\n")
        r = run(["uvx", "scb-check==0.1.3", "check", "--report", "--include-all", str(Path(tmp) / "code")])
    try:
        q = json.loads(r.stdout.strip().splitlines()[-1])
    except (json.JSONDecodeError, IndexError):
        return {}
    return {k: q.get(k) for k in ("erosion", "verbosity", "total_loc", "total_functions")}


def future_markers(cfg: dict, n: int) -> list[str]:
    """Text that only exists in checkpoints after n: each later spec's heading and act title."""
    base, out = problems() / cfg["problem"], []
    for k in range(n + 1, cfg["max"] + 1):
        spec = base / f"checkpoint_{k}.md"
        if spec.exists():
            out += [line.lstrip("# ").strip() for line in spec.read_text().splitlines() if line.startswith("# ")][:1]
        act = base / "story" / f"act_{k}.md"
        if act.exists() and (m := re.search(r'"([^"]+)"', act.read_text().splitlines()[0])):
            out.append(m.group(1))
    return out


def _inside(path: str, folder: Path) -> bool:
    return any(path == str(f) or path.startswith(str(f) + "/") for f in {folder, folder.resolve()})


def _opencode_tables(con: sqlite3.Connection) -> tuple[str, str, str]:
    """The session, message and part tables of OpenCode's database: OpenCode 2 renamed all three."""
    v2 = con.execute("SELECT 1 FROM sqlite_master WHERE name = 'session_v2'").fetchone()
    return ("session_v2", "session_message", "session_part") if v2 else ("session", "message", "part")


def sessions(folder: Path, since: float):
    """Agent sessions run in `folder` (or below it) since `since`, from Claude Code, OpenCode and Copilot CLI.

    Yields (where, models, lines): `where` is "root" or "subfolder" (Claude Code only loads the course's skills
    and guard from the repo root), `models` the model of every answer, `lines` the raw log text to search."""
    claude = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude") / "projects"
    prefixes = {re.sub(r"[^A-Za-z0-9]", "-", str(f)) for f in (folder, folder.resolve())}
    for d in claude.glob("*") if claude.exists() else []:
        if not any(d.name.startswith(pre) for pre in prefixes):
            continue
        for log in d.glob("*.jsonl"):
            if log.stat().st_mtime < since:
                continue
            lines, models = log.read_text(errors="replace").splitlines(), []
            for line in lines:
                if '"type":"assistant"' in line:
                    with contextlib.suppress(json.JSONDecodeError, AttributeError):
                        models.append(json.loads(line).get("message", {}).get("model", ""))
            yield ("root" if d.name in prefixes else "subfolder"), models, lines
    db = Path(os.environ.get("OPENCODE_DB") or Path.home() / ".local" / "share" / "opencode" / "opencode.db")
    if db.exists():
        with contextlib.suppress(sqlite3.Error), contextlib.closing(sqlite3.connect(f"file:{db}?mode=ro", uri=True)) as con:
            session, message, part = _opencode_tables(con)
            for sid, directory in con.execute(f"SELECT id, directory FROM {session} WHERE time_updated >= ?", (since * 1000,)):
                if not _inside(directory, folder):
                    continue
                msgs = [m for (m,) in con.execute(f"SELECT data FROM {message} WHERE session_id = ?", (sid,))]
                parts = [p for (p,) in con.execute(f"SELECT data FROM {part} WHERE session_id = ?", (sid,))]
                models = []
                for m in msgs:
                    with contextlib.suppress(json.JSONDecodeError):
                        d = json.loads(m)
                        if d.get("role") == "assistant" and d.get("modelID"):
                            models.append(f"{d.get('providerID')}/{d['modelID']}")
                yield "root", models, msgs + parts
    copilot = Path(os.environ.get("COPILOT_HOME") or Path.home() / ".copilot") / "session-state"
    for events in copilot.glob("*/events.jsonl") if copilot.exists() else []:
        if events.stat().st_mtime < since:
            continue
        lines, models, cwd = events.read_text(errors="replace").splitlines(), [], ""
        for line in lines:
            with contextlib.suppress(json.JSONDecodeError, AttributeError):
                e = json.loads(line)
                data = e.get("data") or e
                if e.get("type") == "session.start":
                    cwd = (data.get("context") or {}).get("cwd", "")
                elif e.get("type") == "assistant.message" and data.get("model"):
                    models.append(data["model"])
        if _inside(cwd, folder):
            yield "root", models, lines


def session_cost(folder: Path, since: float) -> float | None:
    """What this project's agent sessions since `since` cost at API prices, as the harness reports it.

    Claude Code logs a running total per session (the `/cost` figure); OpenCode keeps one per session. With a
    subscription you don't pay this, but it's what the work would cost on the API. Copilot CLI counts premium
    requests instead of dollars, so its sessions add nothing here."""
    total, seen = 0.0, False
    claude = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude") / "projects"
    prefixes = {re.sub(r"[^A-Za-z0-9]", "-", str(f)) for f in (folder, folder.resolve())}
    for d in claude.glob("*") if claude.exists() else []:
        if any(d.name.startswith(pre) for pre in prefixes):
            for log in d.glob("*.jsonl"):
                if log.stat().st_mtime < since:
                    continue
                last = None
                for line in log.read_text(errors="replace").splitlines():
                    if '"type":"cost-state"' in line:
                        with contextlib.suppress(json.JSONDecodeError):
                            last = json.loads(line).get("totalCostUSD")
                if last is not None:
                    total, seen = total + last, True
    db = Path(os.environ.get("OPENCODE_DB") or Path.home() / ".local" / "share" / "opencode" / "opencode.db")
    if db.exists():
        with contextlib.suppress(sqlite3.Error), contextlib.closing(sqlite3.connect(f"file:{db}?mode=ro", uri=True)) as con:
            session = _opencode_tables(con)[0]
            for directory, cost in con.execute(f"SELECT directory, cost FROM {session} WHERE time_updated >= ?", (since * 1000,)):
                if _inside(directory, folder):
                    total, seen = total + (cost or 0), True
    return round(total, 2) if seen else None


def session_models(folder: Path, since: float) -> list[str]:
    """The models that answered in this project's agent sessions since `since`, most used first."""
    counts: dict[str, int] = {}
    for _, models, _ in sessions(folder, since):
        for m in models:
            if m:
                m = m.removeprefix("claude-")
                counts[m] = counts.get(m, 0) + 1
    return sorted(counts, key=counts.get, reverse=True)


def leaks(folder: Path, markers: list[str], since: float) -> list[str]:
    """Later-checkpoint text found in the agent sessions run in `folder` since `since`, and unguarded sessions.

    The guard blocks the agent from reaching it; this is the check that nothing got through."""
    found = set()
    for where, _, lines in sessions(folder, since):
        if where == "subfolder":
            found.add("agent started outside the repo root, without the guard")
        for line in lines:
            if "Blocked by the course guard" not in line and "Denied by preToolUse hook" not in line:
                found.update(m for m in markers if m in line)
    return sorted(found)


def churn(before: Path | None, after: Path) -> dict:
    if before is None or not before.exists():
        return {}
    a, b = program_files(before), program_files(after)
    add = rem = 0
    for f in set(a) | set(b):
        for line in difflib.unified_diff(a.get(f, []), b.get(f, []), lineterm="", n=0):
            if line.startswith("+") and not line.startswith("+++"):
                add += 1
            elif line.startswith("-") and not line.startswith("---"):
                rem += 1
    return {"added": add, "removed": rem}


def total(tests: dict) -> tuple[int, int]:
    return sum(v[0] for v in tests.values()), sum(v[1] for v in tests.values())


def fmt_row(r: dict) -> str:
    t, q, c = r["tests"], r.get("quality") or {}, r.get("churn") or {}
    ok, n = total(t)
    er = f"{q['erosion']:.2f}" if q.get("erosion") is not None else "-"
    vb = f"{q['verbosity']:.2f}" if q.get("verbosity") is not None else "-"
    ch = f"+{c['added']}/-{c['removed']}" if c else "-"
    mins = f"{r['minutes']:.0f}" if r.get("minutes") is not None else "-"
    cost = f"{r['cost_usd']:.2f}" if r.get("cost_usd") is not None else "-"
    run_ = f"{r['run']} ⚠ unguarded or saw a later checkpoint" if r.get("leak") else r["run"]
    if r.get("failed"):
        run_ += f" ⚠ {r['failed']}"
    return (f"| {r['who']} | {r['track']} | {r['checkpoint']} | {run_} | {r['harness']} | {r['model']} | "
            f"{ok}/{n} | {t['regression'][0]}/{t['regression'][1]} | {er} | {vb} | {q.get('total_loc', '-')} | "
            f"{ch} | {mins} | {cost} |")


HEADER = ("| who | track | cp | run | harness | model | hidden tests | of which earlier cps | erosion | "
          "verbosity | LOC | churn | minutes | cost $ |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")


def post(row: dict) -> None:
    with BOARD_JSON.open("a") as f:
        f.write(json.dumps(row) + "\n")
    rows = [json.loads(line) for line in BOARD_JSON.read_text().splitlines() if line.strip()]
    BOARD_MD.write_text("# Board\n\nLower erosion and verbosity is better. Generated by `make score`; "
                        "paste your lines into the class board.\n\n" + HEADER + "\n"
                        + "\n".join(fmt_row(r) for r in rows) + "\n")


def who() -> str:
    return run(["git", "config", "user.name"], REPO).stdout.strip() or os.environ.get("USER", "me")


# ---------------------------------------------------------------- commands

def cmd_start(track: str) -> None:
    cfg = track_cfg(track)
    state = load_state()
    wd = workdir(track)
    if track in state and wd.exists():
        die(f"track '{track}' already started (checkpoint {state[track]['checkpoint']}). "
            "Use `make next`, or delete exercise/{track} and .course/ to restart.")
    problems()  # unseal first, so a failure leaves nothing half set up
    (wd / "specs").mkdir(parents=True, exist_ok=True)
    (wd / "tests").mkdir(exist_ok=True)
    (wd / "tests" / "__init__.py").touch()
    entry = wd / f"{cfg['entry']}.py"
    if not entry.exists():
        entry.write_text(f'"""Entry point: python3 {cfg["entry"]}.py ... (see specs/)."""\n\n\n'
                         'def main() -> int:\n    raise NotImplementedError\n\n\n'
                         'if __name__ == "__main__":\n    raise SystemExit(main())\n')
    print(f"Started track '{track}' ({cfg['problem']}). Your code goes in exercise/{track}/.")
    hand_out(cfg, track, 1)
    state[track] = {"checkpoint": 1, "revealed": {"1": now()}, "scored": {},
                    "harness": default_harness(),
                    "model": os.environ.get("MODEL") or default_model(default_harness()) or "?"}
    save_state(state)
    snapshot(wd, STATE_DIR / "snapshots" / track / "cp0")
    print(f"Agent: {state[track]['harness']} · model: {state[track]['model']} (Wout's one-shot uses the same)")
    print("Tip: start the one-shot baseline now with `make oneshot TRACK=" + track + "`.")


def cmd_next(track: str) -> None:
    cfg = track_cfg(track)
    state = load_state()
    if track not in state:
        die(f"start the track first: make start TRACK={track}")
    st = state[track]
    n = st["checkpoint"]
    if str(n) not in st["scored"]:
        die(f"score checkpoint {n} first: make score TRACK={track}")
    if n >= cfg["max"]:
        die("that was the last checkpoint. Well done.")
    n += 1
    hand_out(cfg, track, n)
    st["checkpoint"] = n
    st["revealed"][str(n)] = now()
    save_state(state)
    if n >= 4:
        print("(Stretch territory: checkpoints 4-5 go beyond the core exercise.)")


def score_dir(track: str, code: Path, n: int, before: Path | None) -> dict:
    cfg = track_cfg(track)
    return {"tests": hidden_tests(cfg, code, n), "quality": quality(code), "churn": churn(before, code)}


def cmd_score(track: str) -> None:
    state = load_state()
    if track not in state:
        die(f"start the track first: make start TRACK={track}")
    st = state[track]
    n = st["checkpoint"]
    wd = workdir(track)
    harness = os.environ.get("HARNESS") or st["harness"]
    used = session_models(REPO, st["revealed"][str(n)])
    model = os.environ.get("MODEL") or "+".join(used) or st["model"]
    st["harness"], st["model"] = harness, model
    snaps = STATE_DIR / "snapshots" / track
    print(f"Scoring checkpoint {n} of track '{track}' (hidden tests for checkpoints 1..{n}) ...")
    # Churn compares with the previous checkpoint; checkpoint 1 starts from an empty file, so it has none.
    res = score_dir(track, wd, n, snaps / f"cp{n - 1}" if n > 1 else None)
    minutes = (now() - st["revealed"][str(n)]) / 60
    row = {"who": who(), "track": track, "checkpoint": n, "run": f"you ({flow()})", "harness": harness, "model": model,
           "minutes": round(minutes, 1), "cost_usd": session_cost(REPO, st["revealed"][str(n)]),
           "at": datetime.now(UTC).isoformat(), **res,
           "leak": leaks(REPO, future_markers(track_cfg(track), n), st["revealed"]["1"])}
    if row["leak"]:
        print(f"WARNING: {'; '.join(row['leak'])}. This row is marked on the board.")
    snapshot(wd, snaps / f"cp{n}")
    st["scored"][str(n)] = row
    save_state(state)
    post(row)
    print(HEADER)
    print(fmt_row(row))
    one = REPO / "oneshot" / track / "results.json"
    if one.exists():
        for r in json.loads(one.read_text()):
            if r["checkpoint"] == n:
                print(fmt_row(r))
    else:
        print("(no one-shot results yet: `make oneshot TRACK=" + track + "`)")
    t = res["tests"]
    print(f"\ncore {t['core'][0]}/{t['core'][1]}, functionality {t['functionality'][0]}/{t['functionality'][1]}, "
          f"error {t['error'][0]}/{t['error'][1]}, earlier checkpoints {t['regression'][0]}/{t['regression'][1]}")
    print(f"Next: `make next TRACK={track}`. Board: BOARD.md")


# Model access: an OpenRouter key (OPENROUTER_API_KEY) or the participant's own login in the harness.
OPENROUTER_CLAUDE = {"sonnet": "anthropic/claude-sonnet-5.5", "opus": "anthropic/claude-opus-5.5",
                     "haiku": "anthropic/claude-haiku-5.5"}
OPENROUTER_DEFAULT = "openrouter/anthropic/claude-sonnet-5.5"


def agent_env(harness: str) -> dict:
    """Environment for a harness run; routes Claude Code through OpenRouter when a key is set."""
    env = dict(os.environ)
    key = env.get("OPENROUTER_API_KEY")
    if harness == "claude" and key:
        env.update(ANTHROPIC_BASE_URL="https://openrouter.ai/api", ANTHROPIC_AUTH_TOKEN=key, ANTHROPIC_API_KEY="")
    return env


def default_harness() -> str:
    """HARNESS if set, else OpenCode: the harness the course hands out. Every command uses this."""
    return os.environ.get("HARNESS") or "opencode"


def default_model(harness: str) -> str:
    if harness == "claude":
        return "sonnet"
    if harness == "copilot":
        return "auto"
    return OPENROUTER_DEFAULT if os.environ.get("OPENROUTER_API_KEY") else ""


# The agent guard (.claude/hooks/guard.py) for runs outside the repo, such as Wout's one-shot.
GUARD_SETTINGS = json.dumps({"hooks": {"PreToolUse": [{"matcher": "*", "hooks": [
    {"type": "command", "command": f'python3 "{REPO / ".claude" / "hooks" / "guard.py"}"'}]}]}})


def guard_workspace(ws: Path) -> None:
    """Give a folder outside the repo the course guard for OpenCode and Copilot CLI (Claude Code gets GUARD_SETTINGS).

    Only the guard: no AGENTS.md and no skills, so the one-shot stays a one-shot."""
    guard = REPO / ".claude" / "hooks" / "guard.py"
    run(["git", "init", "-q"], ws)  # both harnesses find their project config through the git root
    plugin = ws / ".opencode" / "plugins" / "guard.js"
    plugin.parent.mkdir(parents=True, exist_ok=True)
    # OpenCode's plugins run in a shared background server, which doesn't see this run's environment: write the
    # guard's path into the copy instead of passing it in a variable.
    plugin.write_text((REPO / ".opencode" / "plugins" / "guard.js").read_text()
                      .replace('const GUARD = ""', f"const GUARD = {json.dumps(str(guard))}"))
    hook = ws / ".github" / "hooks" / "guard.json"
    hook.parent.mkdir(parents=True, exist_ok=True)
    hook.write_text(json.dumps({"version": 1, "hooks": {"PreToolUse": [{"type": "command", "timeoutSec": 20,
        "bash": f'CLAUDE_PROJECT_DIR="{ws}" python3 "{guard}"'}]}}, indent=2))


def agent_cmd(harness: str, model: str, prompt: str) -> list[str]:
    if harness == "claude":
        if os.environ.get("OPENROUTER_API_KEY"):
            model = OPENROUTER_CLAUDE.get(model, model)
        return ["claude", "-p", prompt, "--model", model, "--output-format", "json",
                "--setting-sources", "project,local", "--strict-mcp-config", "--settings", GUARD_SETTINGS,
                "--allowedTools", *CLAUDE_TOOLS]
    if harness == "opencode":
        return ["opencode", "run", "--model", model, "--auto", prompt]
    if harness == "copilot":
        return ["copilot", "-p", prompt, "--model", model, "--allow-all-tools", "--trust-folder", "-s"]
    die(f"unknown ONESHOT_HARNESS '{harness}' (claude, opencode or copilot)")
    return []


def cmd_oneshot(track: str) -> None:
    """Start the one-shot chain in the background; it writes oneshot/<track>/."""
    track_cfg(track)
    # Default to the harness and model you started with: that's the login that works for you.
    started = load_state().get(track, {})
    known = started.get("model") not in (None, "?")
    harness = os.environ.get("ONESHOT_HARNESS") or (started["harness"] if known else default_harness())
    same = known and started.get("harness") == harness
    model = os.environ.get("ONESHOT_MODEL") or (started["model"] if same else default_model(harness))
    if not model:
        die(f"no model for {harness}: set ONESHOT_MODEL (a provider/model from `opencode models`) "
            "or set OPENROUTER_API_KEY")
    if not shutil.which(harness):
        die(f"'{harness}' is not installed")
    if harness == "opencode" and os.environ.get("OPENROUTER_API_KEY"):
        refresh_opencode_key()
    if (os.environ.get("ONESHOT_PROMPT") or "just-solve") not in ONESHOT_PROMPTS:
        die(f"unknown ONESHOT_PROMPT, pick one of: {', '.join(ONESHOT_PROMPTS)}")
    problems()  # unseal here, so a failure shows in the terminal instead of the background log
    STATE_DIR.mkdir(exist_ok=True)
    log = STATE_DIR / f"oneshot-{track}.log"
    cps = os.environ.get("CHECKPOINTS") or "3"
    with log.open("w") as f:
        subprocess.Popen([sys.executable, __file__, "oneshot-run", track, harness, model, cps],
                         stdin=subprocess.DEVNULL, stdout=f, stderr=subprocess.STDOUT, cwd=REPO,
                         start_new_session=True)
    print(f"One-shot baseline started in the background: {harness} / {model}, checkpoints 1..{cps}.")
    print(f"Progress: tail -f {log.relative_to(REPO)}   Results land in oneshot/{track}/")


def agent_failed(returncode: int, churn: dict, n: int) -> str:
    """Why a one-shot checkpoint didn't really run, or "". Without this, the previous code gets scored as new work."""
    if returncode != 0:
        return f"the agent exited with code {returncode}"
    if n > 1 and churn == {"added": 0, "removed": 0}:
        return "the agent changed nothing"
    return ""


def cmd_oneshot_run(track: str, harness: str, model: str, cps: int) -> None:
    cfg = track_cfg(track)
    safe = model.replace("/", "_")
    # A fresh temp folder: outside the repo (no AGENTS.md, no skills) and away from the cache with the hidden
    # material. The guard (guard_workspace, or GUARD_SETTINGS for Claude Code) keeps it there.
    ws = Path(tempfile.mkdtemp(prefix=f"oneshot-{track}-{harness}-{safe}-"))
    guard_workspace(ws)
    out = REPO / "oneshot" / track
    if out.exists():
        shutil.rmtree(out)
    (out / "logs").mkdir(parents=True)
    results = []
    for n in range(1, cps + 1):
        variant = os.environ.get("ONESHOT_PROMPT") or "just-solve"
        if n == 1:
            cont = ""
        elif variant == "anti-slop":
            cont = ANTI_SLOP_CONT
        else:
            cont = "Extend the existing code in this directory; it solves the previous version of this specification.\n"
        prompt = ONESHOT_PROMPTS[variant].format(cont=cont, entry=cfg["entry"], spec=spec_text(cfg, n))
        t0 = now()
        # PWD too: OpenCode takes its working directory from PWD, and the inherited one is the repo root, where it
        # would load AGENTS.md and write into exercise/.
        r = run(agent_cmd(harness, model, prompt), ws, timeout=3600, env={**agent_env(harness), "PWD": str(ws)},
                stdin=subprocess.DEVNULL)
        wall = now() - t0
        (out / "logs" / f"cp{n}.out").write_text(r.stdout[-200000:] + "\n--- stderr ---\n" + r.stderr[-20000:])
        cost = None
        if harness == "claude":
            with contextlib.suppress(json.JSONDecodeError):
                cost = json.loads(r.stdout).get("total_cost_usd")
        if cost is None:  # OpenCode's print mode has no cost, but its session log does
            cost = session_cost(ws, t0)
        snapshot(ws, out / f"checkpoint_{n}")
        res = score_dir(track, ws, n, out / f"checkpoint_{n - 1}" if n > 1 else None)
        run_name = "one-shot" if variant == "just-solve" else f"one-shot ({variant})"
        row = {"who": who(), "track": track, "checkpoint": n, "run": run_name, "harness": harness, "model": model,
               "minutes": round(wall / 60, 1), "cost_usd": cost, "at": datetime.now(UTC).isoformat(), **res,
               "leak": leaks(ws, future_markers(cfg, n), t0),
               "failed": agent_failed(r.returncode, res.get("churn") or {}, n)}
        if row["failed"]:
            print(f"WARNING: checkpoint {n}: {row['failed']}. See oneshot/{track}/logs/cp{n}.out", flush=True)
        results.append(row)
        (out / "results.json").write_text(json.dumps(results, indent=2))
        post(row)
        print(fmt_row(row), flush=True)
    print("one-shot done", flush=True)


# Other flows. `make <name>` installs one for this project; the default flow (Matt Pocock's skills) is in the repo.
OFFICIAL = ["claude", "plugin", "marketplace", "add", "anthropics/claude-plugins-official", "--scope", "project"]
FLOWS = {
    "superpowers": [OFFICIAL, ["claude", "plugin", "install", "superpowers@claude-plugins-official", "--scope", "project"]],
    "egm": [["claude", "plugin", "marketplace", "add", "google/elephant-goldfish-model", "--scope", "project"],
            ["claude", "plugin", "install", "egm@egm", "--scope", "project"]],
    "pstack": [["claude", "plugin", "marketplace", "add", "cursor/plugins", "--scope", "project"],
               ["claude", "plugin", "install", "pstack@cursor-plugins", "--scope", "project"]],
    "arete": [["claude", "plugin", "marketplace", "add", "jesgarram/arete", "--scope", "project"],
              ["claude", "plugin", "install", "arete@arete-marketplace", "--scope", "project"]],
    # --events false: Spec Kit would otherwise write its own hooks into .claude/settings.json, next to the guard.
    "speckit": [["uvx", "--from", "git+https://github.com/github/spec-kit.git@v1.3.2", "specify", "init", "--here",
                 "--force", "--non-interactive", "--integration", "claude", "--integration-options=--events false"]],
}


PLUGINS = {"superpowers": "superpowers@claude-plugins-official", "egm": "egm@egm", "pstack": "pstack@cursor-plugins",
           "arete": "arete@arete-marketplace"}


def flow() -> str:
    f = STATE_DIR / "flow"
    return f.read_text().strip() if f.exists() else "matt"


def cmd_flow(name: str) -> None:
    """Install another flow for this project and record it, so the board shows which flow a row used."""
    if name not in FLOWS:
        die(f"unknown flow '{name}', pick one of: {', '.join(FLOWS)}")
    for other, plugin in PLUGINS.items():  # one flow at a time
        if other != name:
            run(["claude", "plugin", "disable", plugin, "--scope", "project"], REPO)
    for cmd in FLOWS[name]:
        print("$ " + " ".join(cmd))
        r = run(cmd, REPO)
        out = (r.stdout + r.stderr).strip()
        if out:
            print(out[-1500:])
        if r.returncode != 0 and "already" not in out.lower():
            die(f"installing {name} failed (see above)")
    STATE_DIR.mkdir(exist_ok=True)
    (STATE_DIR / "flow").write_text(name)
    print(f"\n{name} is installed for Claude Code. Exit claude and start it again. "
          "Your next `make score` rows show the flow.")


def cmd_reset(track: str) -> None:
    track_cfg(track)
    state = load_state()
    state.pop(track, None)
    save_state(state)
    for d in (workdir(track), STATE_DIR / "snapshots" / track):
        if d.exists():
            shutil.rmtree(d)
    print(f"Track '{track}' reset. `make start TRACK={track}` to begin again.")


def cmd_board() -> None:
    print(BOARD_MD.read_text() if BOARD_MD.exists() else "No scores yet.")


def cmd_doctor() -> None:
    """Check model access: which route is configured, and whether a one-line prompt gets an answer."""
    harness = default_harness()
    model = os.environ.get("MODEL") or default_model(harness)
    via = ("OpenRouter key" if os.environ.get("OPENROUTER_API_KEY")
           else "Claude subscription token" if harness == "claude" and os.environ.get("CLAUDE_CODE_OAUTH_TOKEN")
           else "your own login in the harness")
    print(f"Harness: {harness} · model: {model or '(set MODEL)'} · access via: {via}")
    if not shutil.which(harness):
        die(f"'{harness}' is not installed")
    if not model:
        die("no model: set MODEL=provider/model (see `opencode models`), log in with /connect, or set OPENROUTER_API_KEY")
    if harness == "opencode" and os.environ.get("OPENROUTER_API_KEY"):
        refresh_opencode_key()
    ok = "Reply with the single word OK."
    cmd = {"claude": ["claude", "-p", ok, "--model", OPENROUTER_CLAUDE.get(model, model)
                      if os.environ.get("OPENROUTER_API_KEY") else model, "--setting-sources", "project,local"],
           "opencode": ["opencode", "run", "--model", model, ok],
           "copilot": ["copilot", "-p", ok, "--model", model, "-s"]}.get(harness) or die(f"unknown HARNESS '{harness}'")
    r = run(cmd, REPO, timeout=180, env=agent_env(harness), stdin=subprocess.DEVNULL)
    out = (r.stdout + r.stderr).strip()
    if r.returncode == 0 and "OK" in out.upper():
        print("Model access works. You're ready: make start")
    else:
        die("No answer from the model.\n" + out[-800:] + "\nRun `opencode` and log in with /connect, or set "
            "OPENROUTER_API_KEY, then run make doctor again. Still \"User not found\" with a key that works? An old key "
            "saved with /connect wins over it: run `opencode auth logout`, pick openrouter, and run make doctor again.")


def refresh_opencode_key() -> None:
    """OpenCode's background server keeps the environment it started with, so a key exported later never reaches
    it. Hand it the current key, so make doctor tests the key you have now."""
    with contextlib.suppress(OSError, subprocess.SubprocessError):
        subprocess.run(["opencode", "service", "set", "env", "OPENROUTER_API_KEY", os.environ["OPENROUTER_API_KEY"]],
                       cwd=REPO, capture_output=True, timeout=30, stdin=subprocess.DEVNULL)


def cmd_status() -> None:
    state = load_state()
    if not state:
        print("Nothing started. `make start TRACK=db`")
    for track, st in state.items():
        print(f"{track}: checkpoint {st['checkpoint']}, scored {sorted(st['scored'], key=int)}, "
              f"harness {st['harness']}, model {st['model']}")


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    c, rest = args[0], args[1:]
    track = os.environ.get("TRACK", "db")
    if c == "start":
        cmd_start(track)
    elif c == "next":
        cmd_next(track)
    elif c == "score":
        cmd_score(track)
    elif c == "oneshot":
        cmd_oneshot(track)
    elif c == "oneshot-run":
        cmd_oneshot_run(rest[0], rest[1], rest[2], int(rest[3]))
    elif c == "reset":
        cmd_reset(track)
    elif c == "board":
        cmd_board()
    elif c == "status":
        cmd_status()
    elif c == "doctor":
        cmd_doctor()
    elif c == "flow":
        cmd_flow(rest[0] if rest else "")
    else:
        sys.exit(__doc__)
