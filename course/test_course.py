"""Checks for the scoring helpers that don't need the hidden material. Run: uvx pytest course -q"""

import pytest

import course


def test_markers_map_decorators_and_default_to_core(tmp_path):
    (tmp_path / "test_checkpoint_1.py").write_text(
        "def test_a():\n    pass\n\n"
        "@pytest.mark.functionality\ndef test_b():\n    pass\n\n"
        "@pytest.mark.error\n@pytest.mark.parametrize('x', [1])\ndef test_c(x):\n    pass\n"
    )
    assert course.markers(tmp_path, 1) == {
        (1, "test_a"): "core", (1, "test_b"): "functionality", (1, "test_c"): "error",
    }


def test_churn_counts_program_code_only(tmp_path):
    before, after = tmp_path / "a", tmp_path / "b"
    for d in (before, after):
        (d / "tests").mkdir(parents=True)
    (before / "tool.py").write_text("x = 1\ny = 2\n")
    (after / "tool.py").write_text("x = 1\ny = 3\nz = 4\n")
    (after / "tests" / "test_tool.py").write_text("def test_x():\n    pass\n")  # ignored
    assert course.churn(before, after) == {"added": 2, "removed": 1}
    assert course.churn(None, after) == {}


def test_total_sums_categories():
    assert course.total({"core": [1, 2], "error": [3, 3]}) == (4, 5)


def test_hand_out_writes_spec_and_story_act(tmp_path, monkeypatch, capsys):
    probs = tmp_path / "problems" / "x"
    (probs / "story").mkdir(parents=True)
    (probs / "checkpoint_2.md").write_text("Build %%%ENTRYPOINT:entry_file%%%")
    (probs / "story" / "act_2.md").write_text("# Act 2 — The column is there\nstory")
    monkeypatch.setenv("COURSE_PROBLEMS", str(tmp_path / "problems"))
    monkeypatch.setattr(course, "workdir", lambda track: tmp_path / "w")
    (tmp_path / "w" / "specs").mkdir(parents=True)
    course.hand_out({"problem": "x", "entry": "tool"}, "db", 2)
    specs = tmp_path / "w" / "specs"
    assert (specs / "checkpoint_2.md").read_text() == "Build tool.py"
    assert (specs / "act_2.md").read_text().startswith("# Act 2")
    assert "Act 2 — The column is there" in capsys.readouterr().out


def test_openrouter_key_routes_claude_code_through_openrouter(monkeypatch):
    monkeypatch.setenv("OPENROUTER_API_KEY", "sk-or-test")
    env = course.agent_env("claude")
    assert env["ANTHROPIC_BASE_URL"] == "https://openrouter.ai/api"
    assert env["ANTHROPIC_AUTH_TOKEN"] == "sk-or-test" and env["ANTHROPIC_API_KEY"] == ""
    assert "anthropic/claude-sonnet-5.5" in course.agent_cmd("claude", "sonnet", "hi")
    assert course.default_model("opencode") == "openrouter/anthropic/claude-sonnet-5.5"


def test_without_a_key_the_harness_login_is_used(monkeypatch):
    monkeypatch.delenv("OPENROUTER_API_KEY", raising=False)
    assert "ANTHROPIC_BASE_URL" not in course.agent_env("claude") or course.agent_env("claude")["ANTHROPIC_BASE_URL"] != "https://openrouter.ai/api"
    assert "sonnet" in course.agent_cmd("claude", "sonnet", "hi")
    assert course.default_model("opencode") == ""


def test_opencode_is_the_default_harness_even_with_claude_code_installed(monkeypatch):
    monkeypatch.delenv("HARNESS", raising=False)
    monkeypatch.setattr(course.shutil, "which", lambda name: "/usr/bin/claude" if name == "claude" else None)
    assert course.default_harness() == "opencode"
    monkeypatch.setenv("HARNESS", "claude")
    assert course.default_harness() == "claude"


def test_the_oneshot_agent_gets_its_own_folder_as_pwd(tmp_path, monkeypatch):
    """OpenCode works in PWD, not in the process's cwd: left inherited, the one-shot writes into the repo."""
    seen = {}

    def fake_run(cmd, cwd=None, **kw):
        if cmd[0] == "opencode":
            seen.update(cwd=str(cwd), pwd=kw["env"]["PWD"])
        return course.subprocess.CompletedProcess(cmd, 0, "", "")

    empty = {k: [0, 0] for k in ("core", "functionality", "error", "regression")}
    for name, fake in {"run": fake_run, "REPO": tmp_path, "BOARD_JSON": tmp_path / "board.jsonl",
                       "BOARD_MD": tmp_path / "BOARD.md", "guard_workspace": lambda ws: None,
                       "spec_text": lambda cfg, n: "SPEC", "score_dir": lambda *a: {"tests": empty},
                       "future_markers": lambda cfg, n: [], "leaks": lambda *a: []}.items():
        monkeypatch.setattr(course, name, fake)
    (tmp_path / "ws").mkdir()
    monkeypatch.setattr(course.tempfile, "mkdtemp", lambda **kw: str(tmp_path / "ws"))
    course.cmd_oneshot_run("db", "opencode", "x/y", 1)
    assert seen["pwd"] == seen["cwd"] == str(tmp_path / "ws")


def test_the_oneshot_folder_gets_the_guards_path_written_into_its_plugin(tmp_path, monkeypatch):
    """OpenCode's plugins can't read this run's environment, so the copy has to carry the path itself."""
    monkeypatch.setattr(course, "run", lambda *a, **kw: None)
    course.guard_workspace(tmp_path)
    plugin = (tmp_path / ".opencode" / "plugins" / "guard.js").read_text()
    assert f'const GUARD = "{course.REPO / ".claude" / "hooks" / "guard.py"}"' in plugin


def test_leaks_finds_later_checkpoint_text_in_the_session_logs(tmp_path, monkeypatch):
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(tmp_path / "claude"))
    repo = tmp_path / "repo"
    logs = tmp_path / "claude" / "projects" / course.re.sub(r"[^A-Za-z0-9]", "-", str(repo.resolve()) + "/exercise")
    logs.mkdir(parents=True)
    (logs / "s.jsonl").write_text('{"tool_result": "# Checkpoint 2: Data Migrations"}\n'
                                  '{"tool_result": "Blocked by the course guard: Friday, 18:04"}\n')
    assert course.leaks(repo, ["Checkpoint 2: Data Migrations", "Friday, 18:04"], 0) == [
        "Checkpoint 2: Data Migrations", "agent started outside the repo root, without the guard"]
    assert course.leaks(repo, ["Checkpoint 3: Constraints"], 0) == ["agent started outside the repo root, without the guard"]
    root_logs = logs.parent / course.re.sub(r"[^A-Za-z0-9]", "-", str(repo.resolve()))
    root_logs.mkdir()
    (logs / "s.jsonl").rename(root_logs / "s.jsonl")
    assert course.leaks(repo, ["Checkpoint 3: Constraints"], 0) == []


def test_session_models_reads_the_model_that_actually_answered(tmp_path, monkeypatch):
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(tmp_path / "claude"))
    repo = tmp_path / "repo"
    logs = tmp_path / "claude" / "projects" / course.re.sub(r"[^A-Za-z0-9]", "-", str(repo.resolve()))
    logs.mkdir(parents=True)
    (logs / "s.jsonl").write_text('{"type":"assistant","message":{"model":"claude-opus-5-5"}}\n' * 3
                                  + '{"type":"assistant","message":{"model":"claude-haiku-5-5"}}\n'
                                  + '{"type":"api-request-shape","shape":{"text":"\\"model\\":\\"claude-fable-5-1\\""}}\n')
    assert course.session_models(repo, 0) == ["opus-5-5", "haiku-5-5"]


@pytest.mark.parametrize("session,message,part", [
    ("session", "message", "part"),  # OpenCode 1
    ("session_v2", "session_message", "session_part"),  # OpenCode 2
])
def test_sessions_from_opencode_and_copilot_count_for_model_and_leaks(tmp_path, monkeypatch, session, message, part):
    repo = (tmp_path / "repo").resolve()
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(tmp_path / "claude"))
    db = tmp_path / "opencode.db"
    monkeypatch.setenv("OPENCODE_DB", str(db))
    con = course.sqlite3.connect(db)
    con.execute(f"CREATE TABLE {session} (id TEXT, directory TEXT, time_updated INTEGER, cost REAL)")
    con.execute(f"CREATE TABLE {message} (session_id TEXT, data TEXT)")
    con.execute(f"CREATE TABLE {part} (session_id TEXT, data TEXT)")
    con.execute(f"INSERT INTO {session} VALUES ('s1', ?, 9999999999999, 0.4)", (str(repo),))
    con.execute(f"INSERT INTO {session} VALUES ('s2', '/elsewhere', 9999999999999, 9)")
    con.execute(f"""INSERT INTO {message} VALUES ('s1', '{{"role":"assistant","providerID":"openrouter","modelID":"gpt-5"}}')""")
    con.execute(f"""INSERT INTO {part} VALUES ('s1', '{{"text":"# Checkpoint 2: Data Migrations"}}')""")
    con.execute(f"""INSERT INTO {message} VALUES ('s2', '{{"role":"assistant","providerID":"x","modelID":"not-mine"}}')""")
    con.commit()
    con.close()
    assert course.session_cost(repo, 0) == 0.4
    home = tmp_path / "copilot"
    monkeypatch.setenv("COPILOT_HOME", str(home))
    (home / "session-state" / "a").mkdir(parents=True)
    (home / "session-state" / "a" / "events.jsonl").write_text(
        course.json.dumps({"type": "session.start", "data": {"context": {"cwd": str(repo / "exercise")}}}) + "\n"
        + course.json.dumps({"type": "assistant.message", "data": {"model": "claude-sonnet-5.5"}}) + "\n")
    assert course.session_models(repo, 0) == ["openrouter/gpt-5", "sonnet-5.5"]
    assert course.leaks(repo, ["Checkpoint 2: Data Migrations"], 0) == ["Checkpoint 2: Data Migrations"]


def test_session_cost_takes_each_claude_sessions_last_total(tmp_path, monkeypatch):
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(tmp_path / "claude"))
    monkeypatch.setenv("OPENCODE_DB", str(tmp_path / "none.db"))
    repo = tmp_path / "repo"
    logs = tmp_path / "claude" / "projects" / course.re.sub(r"[^A-Za-z0-9]", "-", str(repo.resolve()))
    logs.mkdir(parents=True)
    (logs / "a.jsonl").write_text('{"type":"cost-state","totalCostUSD":0.5}\n{"type":"cost-state","totalCostUSD":1.25}\n')
    (logs / "b.jsonl").write_text('{"type":"cost-state","totalCostUSD":0.5}\n')
    assert course.session_cost(repo, 0) == 1.75
    assert course.session_cost(tmp_path / "elsewhere", 0) is None


def test_every_oneshot_prompt_formats():
    for name, text in course.ONESHOT_PROMPTS.items():
        out = text.format(cont=course.ANTI_SLOP_CONT, entry="migration_tool", spec="SPEC")
        assert "python3 migration_tool.py" in out and out.rstrip().endswith("SPEC"), name


def test_a_oneshot_checkpoint_that_did_nothing_is_marked():
    assert course.agent_failed(0, {"added": 10, "removed": 2}, 2) == ""
    assert course.agent_failed(0, {}, 1) == ""
    assert course.agent_failed(1, {"added": 10, "removed": 2}, 2) == "the agent exited with code 1"
    assert course.agent_failed(0, {"added": 0, "removed": 0}, 2) == "the agent changed nothing"
    row = {"who": "a", "track": "db", "checkpoint": 2, "run": "one-shot", "harness": "opencode", "model": "m",
           "tests": {"core": [1, 1], "regression": [0, 0]}, "failed": "the agent changed nothing"}
    assert "⚠ the agent changed nothing" in course.fmt_row(row)
