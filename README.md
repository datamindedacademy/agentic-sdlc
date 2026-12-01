# Agentic SDLC

[![Dataminded Academy](https://raw.githubusercontent.com/datamindedacademy/branding/main/assets/badge.svg)](https://github.com/datamindedacademy)
[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/datamindedacademy/agentic-sdlc)
[![CI](https://github.com/datamindedacademy/agentic-sdlc/actions/workflows/ci.yml/badge.svg)](https://github.com/datamindedacademy/agentic-sdlc/actions/workflows/ci.yml)

You build one command-line tool with a coding agent ([OpenCode](https://opencode.ai)), in five checkpoints.

Most AI coding benchmarks are one prompt and done: the agent writes the code, the tests run, and that's the score. Real code doesn't work like that. It lives for years, the requirements keep changing, and someone has to keep changing the code with them. So this exercise splits one story into five checkpoints. Each checkpoint changes the spec, and you build on the code you wrote for the previous one. The real test is whether the design you picked at checkpoint 1 still holds at checkpoint 3.

Next to you, a one-shot agent builds the same tool: one prompt per checkpoint, nobody steering. After every checkpoint the board shows both versions side by side. The board doesn't crown a winner. Read its numbers together, watch how they move over the checkpoints, and trust the explain test (section 6) as much as the board.

## 1. Set up

1. Click **Open in GitHub Codespaces** at the top. When it asks for `OPENROUTER_API_KEY`, paste the key from your trainer. Everything else is installed.
2. Open **two terminals** (the **+** in the terminal panel). Both stay at the root of the repo, `/workspaces/agentic-sdlc`. Never `cd` into `exercise/`.
   - **Terminal 1, the agent:** `opencode`, and everything you type to it.
   - **Terminal 2, the course:** the `make` commands.
3. In terminal 2:

   ```bash
   make doctor     # checks that the model answers, and prints which model
   make start      # creates exercise/db/ and hands out act 1
   make oneshot    # starts Wout's agent in the background; leave it alone from here
   ```

4. In terminal 1, run `opencode`. It starts on the course model, the one `make doctor` printed. Everyone uses the same one, so don't switch with `/models`.

No OpenRouter key? Run `opencode`, log in with `/connect`, and add `MODEL=<provider/model>` (from `opencode models`) to `make doctor` and `make start`, and `ONESHOT_MODEL=<provider/model>` to `make oneshot`.

### Another agent than OpenCode

The course is built and tested with OpenCode, but you can bring your own.

**Claude Code or GitHub Copilot CLI.** Both are installed in the Codespace and work with every `make` command. Tell the course once, in terminal 2, before `make doctor`:

```bash
export HARNESS=claude     # or: export HARNESS=copilot
```

- **Claude Code.** With the OpenRouter key, the `make` commands route Claude Code through OpenRouter themselves. The `claude` you run in terminal 1 needs the route too, so start it like this (or skip the exports and log in with your own subscription via `/login`):

  ```bash
  export ANTHROPIC_BASE_URL=https://openrouter.ai/api ANTHROPIC_AUTH_TOKEN="$OPENROUTER_API_KEY" ANTHROPIC_API_KEY=""
  claude
  ```

  You load a skill with `/name` instead of `@name`.
- **Copilot CLI.** Log in with `/login` and your own Copilot seat; the OpenRouter key doesn't apply. The cost column stays empty, because Copilot counts premium requests, not dollars.

**Anything else (pi, Codex, Cursor, ...).** Use it in terminal 1 for your own work, and leave `HARNESS` unset so `make doctor` and `make oneshot` keep using OpenCode. When you score, say what you used: `make score HARNESS=pi MODEL=<model>`. The course can't see into other agents, so you lose three things: the guard doesn't stop the agent from reading later checkpoints (keep it away from `~/.cache/agentic-sdlc/`), `make score` can't check its sessions for leaks, and the cost column stays empty. The skills are plain Markdown in `.claude/skills/`: point your agent at that folder, or paste in the one you need.

## 2. The story

**Zending** is a parcel company in Ghent: 38 depots, 900 drivers, about 120,000 parcels a day. Every depot runs a small box with a SQLite database that the drivers' scanners write into. Schema changes are done by hand, per depot, from a wiki page, and last month that went wrong. The depots need a tool that applies a schema change the same way everywhere. You build it.

Three people bet on how to build it with an agent:

| Who | How they work | Where you see it |
|---|---|---|
| **Wout**, data team lead | One prompt per checkpoint, no checks | `make oneshot` runs his agent next to you; its row is on your board |
| **Bram**, platform engineer | A fixed pipeline: the agent builds, and automatic checks plus a second agent review every step. No person looks at it | Not in your exercise. He ran before the course, and the trainer shows his result in the debrief |
| **You**, data engineer | You decide, the agent types, you check every step | Your row on the board |

## 3. How it works

The tool grows over five checkpoints, and you only ever see the current one. Each hand-out drops two files in `exercise/db/specs/`:

- **`act_N.md`, the story**: who asks for what, and a "Done when" checklist. Read it first.
- **`checkpoint_N.md`, the spec**: the exact contract. Hidden tests check it.

Later checkpoints stay hidden from you, your agent and Wout's agent alike, because the test is whether the design you chose at checkpoint 1 still holds at checkpoint 3. A guard blocks every tool call that reaches for them, and `make score` marks your row if later material ended up in a session anyway. Details: [docs/hidden-material.md](docs/hidden-material.md).

| Command | When | What happens |
|---|---|---|
| `make doctor` | Once, at setup | Checks that the model answers |
| `make start` | Once, at setup | Creates `exercise/db/` and hands out act 1 |
| `make oneshot` | Once, right after `make start` | Starts Wout's agent in the background: checkpoints 1 to 3, about 5 minutes each, in a folder outside the repo |
| `make check` | Whenever; your agent can run it too | Lint and your own tests, the same as CI |
| `make score` | When a checkpoint is done | Runs the hidden tests and puts your row on the board next to Wout's |
| `make next` | After `make score` | Hands out the next act and spec |

## 4. What you build, and how it's scored

`python3 migration_tool.py migrate <migration.json> <depot.db>` applies one schema change to one depot database. You start from an empty file. You never create a database yourself: the tests create their own SQLite files.

The problem is the `database_migration` problem of [SlopCodeBench](https://www.scbench.ai/) ([scb-problems](https://github.com/gabeorlanski/scb-problems), Apache-2.0), specs and hidden tests unchanged. Nothing on this page describes a later checkpoint, so your agent can read it safely.

| Column | What it measures |
|---|---|
| **run** | Whose row it is. `you (matt)` is you with the default flow, Matt Pocock's skills; another flow shows its own name |
| **hidden tests** | Tests you never see, for this checkpoint and every earlier one, passed out of total |
| **of which earlier cps** | Tests from earlier checkpoints that still pass: did a new feature break an old one? |
| **erosion** | Share of the code's complexity that sits in functions too complex to change safely. 0 to 1, lower is better |
| **verbosity** | Share of the lines that are copies, trivial wrappers or filler. 0 to 1, lower is better |
| **churn** | Lines added and removed since the previous checkpoint. Growth while erosion climbs means new cases piled into old functions |
| **minutes** | Your time since the spec arrived; for Wout, his agent's run time |
| **cost $** | What the agent sessions for this checkpoint cost at API prices |

Expect the pass rates to be close. The difference shows in erosion and verbosity, and in whether you can explain your code.

Erosion and verbosity come from SlopCodeBench ([arXiv 2603.24755](https://arxiv.org/abs/2603.24755), section 2.3); `make score` runs the authors' [`scb-check`](https://github.com/gabeorlanski/scb-check) on your program code, not on your tests.

- **Erosion.** Every function gets a mass: cyclomatic complexity × √(lines of code). Erosion is the mass of the functions with a complexity above 10, divided by the mass of all functions. Split one tangled `run()` into small handlers and it drops toward 0.
- **Verbosity.** Lines that match a known filler pattern, copy other lines, or sit in a function that only passes its arguments on, divided by all lines.

## 5. Each checkpoint

For checkpoint 1, then 2, then 3:

1. **Read the act** (`exercise/db/specs/act_N.md`) and the spec next to it, and look at your own code from the previous checkpoint.
2. **Start a fresh session** in terminal 1 with `/new`, so the agent only knows the current act and spec.
3. **Build the checkpoint.** The act's "Done when" list is the bar.
4. **Score and move on** in terminal 2: `make score`, then `make next`.

The repo ships [Matt Pocock's skills](https://github.com/mattpocock/skills) (MIT) plus a few of our own. You load a skill by mentioning it as `@name` in your prompt. The default flow is four of them, in one session:

```text
@explain-the-code    the new spec and your current code, and three questions to check you've got it
@grill-with-docs     settle the design by interview; terms go to GLOSSARY.md, decisions to docs/adr/
@implement           build what you agreed, with tests, then a code review (starting point when it asks: checkpoint-start)
@retro               before you leave the session: what to change in AGENTS.md, the checks or the review
```

Which ones you use is up to you: finding out which ones pay off is part of the exercise. Checkpoint too big for one session? After the grilling, run `@to-spec` and `@to-tickets`, then per ticket: `/new`, `@implement <ticket>`.

<details>
<summary>The rest of the toolbox</summary>

| Skill | What it does |
|---|---|
| `@ask-matt <your situation>` | Tells you which skill or flow fits |
| `@teach <topic>` | Short HTML lessons on a concept you need, saved in `learn/` |
| `@research <question>` | Looks something up in primary sources and saves the findings |
| `@grilling` | The design interview without the docs |
| `@codebase-design` | Vocabulary and checks for small modules with a clear interface |
| `@prototype` | A throwaway version to answer one design question |
| `@wayfinder` | A map of open decisions for work too big for one session; try it on checkpoint 4 or 5 |
| `@diagnosing-bugs` | Reproduce, narrow down, fix the cause |
| `@code-review checkpoint-start` | Two fresh-context reviewers: one against good practice, one against the spec |
| `@fresh-review` | The reviewer subagent probes the tool and writes `REVIEW.md`, changing no code |
| `@handoff` | A summary for a fresh session when the current one gets long |

Specs and tickets live in `.scratch/`. `checkpoint-start` is a git tag that `make start` and `make next` set on your `exercise/` folder; it's what the code review compares against.
</details>

## 6. After checkpoint 3: the explain test

Pair up and swap screens. Ask each other three questions about your code: how it's structured, one edge case, and where checkpoint 4 would land. Then ask the same three about Wout's code in `oneshot/db/checkpoint_3/`. Notice which answers come faster.

## 7. Done early?

- **Checkpoints 4 and 5.** Run `make next`.
- **Give Wout a better prompt.** `make oneshot ONESHOT_PROMPT=anti-slop` runs SlopCodeBench's prompt with explicit quality rules. How much of the gap does a better prompt close, without any steering?
- **Measure a token saver.** Run one checkpoint with [RTK](https://github.com/rtk-ai/rtk) (`rtk init -g --opencode`, then `rtk gain`) and one without, and compare the cost column.
- **The second track.** An ETL pipeline tool with its own story: `make start TRACK=etl`, `make oneshot TRACK=etl`, and `TRACK=etl` on every command after that.

## 8. When something's off

| Problem | Fix |
|---|---|
| `make doctor` gets no answer | Check the key arrived: `echo $OPENROUTER_API_KEY`. A secret added under [Settings → Codespaces → Secrets](https://github.com/settings/codespaces) only arrives after you stop the Codespace on [github.com/codespaces](https://github.com/codespaces) and open it again. `make doctor` hands a key you `export` by hand to OpenCode's background server itself. Still "User not found" with a working key? An old key saved with `/connect` wins: run `opencode auth logout`, pick openrouter, and run `make doctor` again |
| The agent says "Blocked by the course guard" | It reached for something it may not see yet. That's the guard working |
| Is Wout's agent running? | `tail -f .course/oneshot-db.log`. A row appears per checkpoint |
| Wout's row says "the agent changed nothing" or "exited with code" | His agent didn't run for that checkpoint, so its scores are the previous checkpoint's code. The reason is in `oneshot/db/logs/cpN.out`; often it's the key. Fix that and run `make oneshot` again |
| Start over | `make reset`, then `make start`. The board keeps its rows |

---

<details>
<summary>How the repo is put together</summary>

| Path | What |
|---|---|
| `exercise/<track>/` (created by `make start`) | Your code, specs and tests. CI lints it and runs your tests |
| `oneshot/<track>/` (created by `make oneshot`) | Wout's version: code per checkpoint, logs, scores |
| `AGENTS.md`, `opencode.json`, `.opencode/`, `.claude/skills/` | What your agent reads: the agent guide, the permissions, the guard plugin and the reviewer subagent, and the skills |
| `course/course.py` | What the `make` commands run |
| `course/hidden.tar.gz.enc` | Specs, hidden tests and reference solutions, encrypted. only to keep bots and crawlers out: the key is public, in `course/sealed.py`. `make start` unpacks it into `~/.cache/agentic-sdlc/`, outside your working tree. After the course, open it there to see the solutions |
| `slides/` | The theory deck and the trainer guide ([slides/TEACHING.md](slides/TEACHING.md)) |

The problems come from [SlopCodeBench](https://www.scbench.ai/) by Gabe Orlanski and colleagues ([problems](https://github.com/gabeorlanski/scb-problems), Apache-2.0). The benchmark data must never end up in training corpora, which is why the hidden material is only in the repo encrypted. Don't publish it unencrypted.

Outside the Codespace you need Python 3.12, [uv](https://docs.astral.sh/uv/), `openssl` (already on macOS and Linux) and [OpenCode 2](https://opencode.ai/docs).
</details>
