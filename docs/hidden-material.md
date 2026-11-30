# How the agents are kept from the hidden material

For trainers and maintainers. The score on the board only means something if no agent saw a later checkpoint or a hidden test while it worked. This page explains where that material lives, what keeps the agents away from it, how we check afterwards, and where the limits are.

## What is hidden, and where it lives

| Material | Who may see it, and when |
|---|---|
| The spec and the story act of checkpoint N | Everyone, once `make start` (N = 1) or `make next` hands it out |
| The specs and acts of later checkpoints | Nobody, until they're handed out |
| The hidden tests, for every checkpoint | Nobody. Only `make score` runs them |
| The reference solutions | Nobody |
| Wout's one-shot code in `oneshot/` | People, for the explain test after checkpoint 3. Not the participant's agent: Wout's agent runs ahead, so his folder can hold checkpoint 2 and 3 code while you're still on checkpoint 1 |
| `slides/`, including TEACHING.md | Trainers. The deck shows the later acts |

All hidden material lives in `course/hidden.tar.gz.enc`, encrypted (see *The sealed archive* below). The first `make start` asks for the course key, decrypts the archive and unpacks it into `~/.cache/agentic-sdlc/problems/`, outside the working tree. It has to be on the participant's machine because `make score` runs the hidden tests there. `make start` and `make next` copy only the current checkpoint's spec and act into `exercise/<track>/specs/`.

## The sealed archive

The repo is public, so the hidden material is in it only encrypted: `course/hidden.tar.gz.enc`, AES-256 with a key derived from the course key (PBKDF2, 600,000 rounds). That keeps it from people who didn't take the course, and out of training corpora, which the benchmark asks for. It doesn't keep it from the agent: once unsealed, the material sits on the participant's machine as before, and the layers below are what keep the agent away.

- **On the day.** The trainer gives out the course key. `make start` asks for it once (typed, not echoed, never written to disk) and unpacks everything, all checkpoints at once. `make next` hands out one checkpoint at a time from the cache, as before. The agent can't run `make start`, and the background one-shot never asks: `make oneshot` unpacks first if needed.
- **After the course.** Participants keep the key, so they can open the specs, hidden tests and reference solutions whenever they like.
- **Changing the material.** The encrypted file is the only copy. Open it by hand (below) into a folder outside the repo, change what you need, re-seal it with `python3 course/sealed.py <that folder>/problems` (asks for the key twice; `COURSE_KEY=...` skips the prompt), and commit the new `course/hidden.tar.gz.enc`. Never commit the opened folder. Delete `~/.cache/agentic-sdlc/problems` to test it. A new key for a new cohort works the same way; old keys then stop working on the new archive.
- **By hand.** `openssl enc -d -aes-256-cbc -pbkdf2 -iter 600000 -md sha256 -in course/hidden.tar.gz.enc | tar xz`

## What keeps the agents away

Four layers, from soft to hard.

1. **The order of hand-out.** `make next` refuses to hand out checkpoint N+1 before checkpoint N is scored.
2. **`AGENTS.md`.** Tells the agent never to look for hidden tests, reference solutions or later checkpoints, and never to read `slides/`. It only works if the agent listens.
3. **Permission rules** in `.claude/settings.json` deny Claude Code's file tools on `slides/`, `oneshot/` and the cache.
4. **The guard**, `.claude/hooks/guard.py`. Claude Code, OpenCode and Copilot CLI run it before every tool call (see the harness table below), whatever permission mode the session is in. It blocks:
   - any tool input that mentions the cache, the sealed archive or its key (`hidden.tar.gz`, `COURSE_KEY`, `sealed.py`, `openssl`), the old hidden branch (`origin/hidden`, `hidden:`, `FETCH_HEAD`), the benchmark's problem paths, or the benchmark online (`scb-problems`, `slop-code-bench`, `scbench`, its authors' GitHub);
   - reading, writing or searching `slides/`, `oneshot/`, `.course/` or `.git/`, and any path outside the project;
   - shell commands that leave the project (`~`, `$HOME`, absolute paths outside it, `../` out of it, a bare `cd`), recursive searches that don't name a folder under `exercise/`, and git commands that read other refs (`fetch`, `pull`, `log --all`, `branch -a`, `cat-file`, `ls-tree`, `worktree` and more);
   - the course commands themselves: the agent can't run `make next`, `make score`, `make start`, `make oneshot` or `make reset`;
   - `git push`, `gh pr` and git worktrees, so nothing leaves the Codespace and the code stays in `exercise/` where `make score` looks.

   It allows what the work needs: everything under `exercise/`, `AGENTS.md`, the skills, normal git history (`git diff checkpoint-start...HEAD` for `@code-review`), this project's own session logs (for `@retro`), and installed plugins' own files.

**Wout's agent** (`make oneshot`) runs in a fresh temporary folder outside the repo and outside the cache, with the same guard: a copy of the plugin in that folder for OpenCode (with the guard's path written into it, because OpenCode's plugins run in a shared background server that doesn't see the run's environment), the hook file for Copilot, and `--settings` for Claude Code. The runner also sets `PWD` to that folder: OpenCode takes its working directory from `PWD`, and with the inherited one it would work in the repo, read `AGENTS.md` and write into `exercise/`. It gets each spec in its prompt, one checkpoint at a time.

## The check afterwards

`make score` reads this project's sessions since the track started, from Claude Code, OpenCode and Copilot CLI alike (`leaks()` in `course/course.py`). It marks the row on the board with "⚠ unguarded or saw a later checkpoint" when:
- the heading of a later checkpoint's spec, or the title of a later act, appears anywhere in a session. Lines where the guard blocked something don't count;
- any session ran from a subfolder such as `exercise/db/`. Started there, Claude Code loads neither the skills nor the guard (we tested this), so that work was unguarded.

The one-shot runs get the same check after each checkpoint.

## Which harness is covered

The course hands out OpenCode, and the Codespace pins it to 2.4.2 (`.devcontainer/setup.sh`). Claude Code and Copilot CLI run the same `guard.py`. Each has its own small adapter, because each names its tools and arguments differently; `normalise()` in the guard maps them onto Claude Code's names.

| | OpenCode 2 (the default) | Claude Code | GitHub Copilot CLI |
|---|---|---|---|
| How the guard runs | plugin `.opencode/plugins/guard.js` (`ctx.tool.hook("execute.before")`, throws to block) | `PreToolUse` hook in `.claude/settings.json` | hook file `.github/hooks/guard.json` (`PreToolUse`, exit 2 blocks) |
| Tested live: blocks a read of `slides/` and the cache | not yet on 2.x (yes on 1.19.5) | yes | yes |
| Tested live: normal work goes through | not yet on 2.x (yes on 1.19.5) | yes | yes (`AGENTS.md` read, `make check` ran) |
| Wout's one-shot guarded | yes, plugin copied into its folder | yes, `--settings` | yes, hook file copied into its folder |
| Reads `AGENTS.md` | yes | yes (through `CLAUDE.md`) | yes |
| Course skills from `.claude/skills/` | yes, loaded with `@name` | yes | yes (all 22) |
| Reviewer agent | `.opencode/agents/` | `.claude/agents/` | `.claude/agents/` |
| Model and leak check in `make score` | `~/.local/share/opencode/opencode.db` | session logs in `~/.claude/projects/` | `~/.copilot/session-state/*/events.jsonl` |

Tested with Claude Code 2.1.319, OpenCode 1.19.5 and Copilot CLI 1.0.107. The OpenCode 2 port (plugin, `opencode.json`, reviewer agent) follows the [OpenCode 2 docs](https://opencode.ai/docs/migrate-v1) and is covered by `course/test_guard.py`, but hasn't run live yet. Notes:
- OpenCode 2 renamed its tools and arguments: `shell` (with a `workdir`) for `bash`, `path` for `filePath`, `patch` for `apply_patch`. The guard accepts both generations and checks the file paths inside a patch.
- OpenCode 2 doesn't run OpenCode 1 plugins, so the guard plugin only works on 2.x.
- Copilot CLI only loads repo hooks in a trusted folder. Interactive sessions ask once; the one-shot passes `--trust-folder`.
- Only Claude Code needs to start from the repo root to load the guard. The flag for a session that didn't is Claude Code only.
- `@retro` reads this project's session logs through the guard only for Claude Code; OpenCode's sessions sit in its database, outside the project.

## Limits

- An agent that deliberately disguises a path, for example by assembling it inside a Python script, can get past the guard. The check afterwards would still flag the row, because the later checkpoint's text ends up in the session log as soon as the agent reads it.
- A person can read anything on their own machine. The course measures agents, not people.
- Encryption only protects the material in the repo. Once a participant has the key, it's theirs, and anyone they share it with can read it too. The benchmark's canary string asks model builders to leave any copy out of training data, but that is a request, not a lock.
- The only full guarantee would be scoring on a server, so the hidden material never reaches the Codespace. We chose not to: the guard plus the check make any leak visible, which is what a fair board needs.

## How we know it works

- `course/test_guard.py` lists what the guard must block and what normal work it must allow. Run `uvx pytest course -q`.
- Tested live with Claude Code: an agent asked to read checkpoint 2 from the cache was blocked, both in the repo and in the one-shot's setup. An agent started from `exercise/db/` loaded neither the skills nor the guard, which is why the README insists on the repo root.
- Every session of the dry run (one-shot Haiku, Opus and Sonnet, and the structured run) was checked with the same scan as `make score`: each one saw only its own checkpoint. The dry-run numbers on the slides stand.

To check a run by hand, look for later-checkpoint text in its session logs:

```bash
grep -l "Checkpoint 2: Data Migrations" ~/.claude/projects/*agentic-sdlc*/*.jsonl
```
