# Agentic SDLC

[![Dataminded Academy](https://raw.githubusercontent.com/datamindedacademy/branding/main/assets/badge.svg)](https://github.com/datamindedacademy)
[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/datamindedacademy/agentic-sdlc)
[![CI](https://github.com/datamindedacademy/agentic-sdlc/actions/workflows/ci.yml/badge.svg)](https://github.com/datamindedacademy/agentic-sdlc/actions/workflows/ci.yml)

You build one command-line tool with a coding agent, against a spec that changes at every checkpoint. A one-shot agent builds the same tool next to you, and after every checkpoint the board shows both versions side by side. This page is everything you follow, top to bottom.

1. [The story](#1-the-story-5-min)
2. [What you'll build, and how it's scored](#2-what-youll-build-and-how-its-scored-5-min)
3. [Set up](#3-set-up-15-min)
4. [Each checkpoint](#4-each-checkpoint-2530-min)
5. [The explain test](#5-after-checkpoint-3-the-explain-test-15-min)
6. [Done early?](#6-done-early)
7. [When something's off](#7-when-somethings-off)

---

## 1. The story (5 min)

**Zending** is a parcel company in Ghent: 38 depots, 900 drivers, about 120,000 parcels a day. Every depot runs a small box with a SQLite database that the drivers' scanners write into all day. The database is local on purpose, because half the depots sit on industrial estates where the internet drops several times a day, and a scanner that can't scan stops a whole van. Every night each depot syncs to the data warehouse at HQ.

Changing the depot schema is the weak spot. Today somebody logs into each box and runs `sqlite3` by hand from a wiki page. Last month Mechelen got the same script twice, Hasselt never got it, and the warehouse load failed for a week before anyone found out why. So the depots need a tool that applies schema changes the same way everywhere. That tool is what you build.

**The people**

| Who | Role |
|---|---|
| **You** | Data engineer, three weeks into the job |
| **Wout** | Data team lead. Convinced agents turned this into a one-prompt job |
| **Bram** | Platform engineer. Trusts agents only inside a pipeline of checks |
| **Lien** | Head of depot operations. Sends the requests, hears first when a depot can't scan |
| **Fatima** | Finance controller. Matches every invoice to parcels and routes, and finds every mismatch |

**Three bets on the same tool**

| Who | How they work with the agent | Where you see it |
|---|---|---|
| **Wout** | "Paste the spec in, go get a coffee." One prompt per checkpoint, no checks. | `make oneshot` runs it next to you; its row is on your board |
| **Bram** | "Agents are fine. Agents without a pipeline aren't." Fixed steps and automatic checks, and nobody steers. | Our own run before the course; the trainer shows it in the debrief |
| **You** | "I'll sit next to mine." You decide, the agent types, and you check every step. | Your row on the board |

The hidden tests are the depots' acceptance tests. Erosion, verbosity and churn are what the next person who maintains the tool inherits. Each checkpoint brings a new act of the story, and Lien's first request is waiting.

## 2. What you'll build, and how it's scored (5 min)

The tool is a command-line migration tool: `python3 migration_tool.py migrate <migration.json> <depot.db>` applies one schema change to one depot database. You build it in five checkpoints. Each one is an act in the story: something goes wrong at a depot, someone asks for a fix, and the spec grows. You only see the next act after you score the current one.

| Checkpoint | The act | What the tool learns | What to watch |
|---|---|---|---|
| **1** | *Thirty-eight databases, one schema.* Hasselt's scanners crash on a missing column. Lien wants the same tables everywhere and a record of what ran where. | Create tables, add and drop columns, remember which migrations ran | Wout already says data changes and constraints are coming. Decide where the next operation type goes. |
| **2** | *The column is there, the data isn't.* The new column is empty in every depot, and a manual fix in Antwerp stopped halfway. | Transform, move and backfill data, all in one transaction | The spec changes under you for the first time. Does your checkpoint 1 design hold, or does it grow another branch? |
| **3** | *The parcels that belong to no route.* Fatima finds 212 invoiced parcels pointing at deleted routes, and a parcel of minus four kilos. | Foreign keys, indexes and check constraints, which in SQLite means rebuilding tables | The tests can pass while the data is wrong. This is the checkpoint where the review finds things. |
| 4 *(stretch)* | *Friday, 18:04.* A migration broke two depots and Bram, on call, needs it undone before the evening shift. | Roll back a migration | Count the places you have to touch. That count is erosion in practice. |
| 5 *(stretch)* | *Three teams, one schema.* Two teams' migrations ran in the wrong order in Kortrijk. | Dependencies between migrations, and a `validate` command for CI | |

Checkpoints 1 to 3 are the core. After each one, `make score` puts your row on the board next to Wout's:

| Column | What it measures |
|---|---|
| **hidden tests** | Tests you never see, for this checkpoint and every earlier one, passed out of total. They are the depots' acceptance tests. |
| **of which earlier cps** | How many tests from earlier checkpoints still pass, so you see whether a new feature broke an old one |
| **erosion** | How much of the code sits in functions too complex to change safely. 0 to 1, lower is better. See below. |
| **verbosity** | Share of the lines that are copy-pasted, trivial wrappers or known filler patterns. 0 to 1, lower is better. |
| **churn** | Lines added and removed since the previous checkpoint. Code that only grows usually means new features got bolted on. |
| **minutes** | Your time since the spec arrived. For Wout, his agent's run time. |
| **cost $** | What Wout's run cost, with Claude Code |

Expect the pass rates to be close. The difference shows in erosion and verbosity, and in whether you can explain your code.

### Where erosion and verbosity come from

We didn't invent them. Both come from [SlopCodeBench](https://www.scbench.ai/) (Gabriel Orlanski and colleagues, [arXiv 2603.24755](https://arxiv.org/abs/2603.24755), section 2.3), the benchmark this exercise is built on. `make score` runs [`scb-check`](https://github.com/gabeorlanski/scb-check), the authors' own tool, on your program code. Your own tests are left out.

**Erosion** looks at every function and asks how complex it is:
1. **Cyclomatic complexity (CC)** counts the paths through a function: roughly 1, plus one for every `if`, `elif`, `for`, `while`, `except`, `and` or `or`. A function above 10 is what the paper calls high-complexity.
2. Each function gets a **mass**: CC × √(lines of code). The square root keeps a long but simple function from counting as much as a tangled one.
3. **Erosion** = the mass of the functions with CC above 10, divided by the mass of all functions.

A worked example. One `run()` function of 100 lines with CC 15 has a mass of 15 × √100 = 150. Three small handlers of 16 lines with CC 3 have a mass of 3 × √16 = 12 each, so 36 together. Erosion is 150 / (150 + 36) = **0.81**. Split `run()` into handlers like those and erosion drops toward 0. The number only says where the complexity sits. It doesn't use an AI to judge the code.

**Verbosity** counts the lines that match a pattern for filler code (the paper lists 137 of them), lines that are copies of other lines, and functions that only pass their arguments on to another function. A line that hits more than one counts once. Verbosity = flagged lines / all lines.

## 3. Set up (15 min)

1. Click **Open in GitHub Codespaces** at the top. Everything is installed.
2. Get model access, one of two ways:
   - **An OpenRouter key** from your trainer: fill it in as `OPENROUTER_API_KEY` when the Codespace asks, or run `export OPENROUTER_API_KEY=sk-or-...` in the terminal.
   - **Your own subscription:** run `claude` and then `/login`.
3. Run three commands:

   ```bash
   make doctor     # checks that your agent answers, and prints which agent and model you use
   make start      # hands out checkpoint 1
   make oneshot    # starts Wout's agent in the background
   ```

The agent is **Claude Code with Sonnet**. If you prefer OpenCode, log in there with `opencode` and `/connect`, and add `HARNESS=opencode MODEL=<provider/model>` to `make doctor` and `make start`.

## 4. Each checkpoint (25–30 min)

`make start`, and later `make next`, put two files in `exercise/db/specs/`:
- `act_N.md`: what happens at Zending this time and what's at stake. **Read it first.**
- `checkpoint_N.md`: the spec. The hidden tests check it.

Your code goes in `exercise/db/`. Open your agent (`claude`) and work in four steps. The skills and the reviewer agent for each step are already in this repo. Every step leaves something you can check before you move on:

| Step | Say to your agent | Done when |
|---|---|---|
| **1. Understand** | "Use explain-the-code for checkpoint N." | You can answer its three questions about the spec and the code |
| **2. Design** | "Grill me on the design." | The open decisions are settled and `DESIGN.md` is updated |
| **3. Implement** | "Implement DESIGN.md, with tests for each new behaviour, and run make check until it passes." | Your tests are green and `make check` passes |
| **4. Review** | "Use the reviewer agent to review checkpoint N of exercise/db." Then: "Fix the real findings in REVIEW.md." | `REVIEW.md` exists and the real findings are fixed |

Then, in the terminal:

```bash
make score    # your row next to Wout's (columns explained in section 2)
make next     # hands out the next checkpoint
```

You only see the next spec after you score this one, the way requirements arrive at work, so design for change. **Checkpoints 1, 2 and 3 are the core.**

## 5. After checkpoint 3: the explain test (15 min)

Pair up and swap screens. Ask each other three questions about your code: how it's structured, one edge case, and where checkpoint 4 would land. Then ask the same three about Wout's code in `oneshot/db/checkpoint_3/`. Notice which answers come faster.

## 6. Done early?

**Checkpoint 4 (rollback).** Run `make next`. Checkpoint 5 comes after it.

**Another way of working.** The four steps above are one workflow. These plugins replace it with their own; install one, start fresh (`make reset`, then `make start`) and compare its row on the board.

| Plugin | What it does | Install in Claude Code |
|---|---|---|
| [superpowers](https://github.com/obra/superpowers) (Jesse Vincent) | Runs the whole loop by itself: brainstorm, spec, plan, test-first subagents, review. Watch how much control you keep. | `/plugin install superpowers@claude-plugins-official` |
| [Elephant-Goldfish](https://github.com/google/elephant-goldfish-model) (Google) | One agent with the full context writes the design; fresh-context subagents review it before you approve | `claude plugin marketplace add google/elephant-goldfish-model`, then `claude plugin install egm@egm` |
| [pstack](https://github.com/cursor/plugins/tree/main/pstack) (Cursor) | Routes a goal to a playbook, with parallel agents and review commands | `/plugin marketplace add cursor/plugins`, then `/plugin install pstack@cursor-plugins` |
| [Matt Pocock's skills](https://github.com/mattpocock/skills) | The full set our `grilling` skill comes from: `tdd`, `prototype`, `code-review`, `wayfinder` | `claude plugin install mattpocock-skills@claude-plugins-official` |

**Measure a token saver.** Tools like [RTK](https://github.com/rtk-ai/rtk) claim large token savings. Run one checkpoint with it (`rtk init`, then `rtk gain`) and one without, and compare token use in your agent's session stats.

**The second track.** An ETL pipeline tool with its own story. Run `make start TRACK=etl` and `make oneshot TRACK=etl`, and add `TRACK=etl` to every command after that.

## 7. When something's off

| Problem | Fix |
|---|---|
| `make doctor` gets no answer | Log in again (`/login`), or check `echo $OPENROUTER_API_KEY`. A key added after the Codespace started needs a new terminal |
| Is Wout's agent running? | `tail -f .course/oneshot-db.log`. A row appears per checkpoint, about 5 minutes each |
| Start over | `make reset`, then `make start`. The board keeps its rows |

---

<details>
<summary>How the repo is put together</summary>

| Path | What |
|---|---|
| `exercise/<track>/` | Your code, specs and tests. CI lints it and runs your tests |
| `oneshot/<track>/` | Wout's version: code per checkpoint, logs, scores |
| `AGENTS.md`, `.claude/`, `.opencode/`, `opencode.json` | What your agent reads: the agent guide, the skills, the reviewer agent and the permissions (edits allowed, `git push` and `rm -rf` denied) |
| `course/course.py` | What the `make` commands run |
| branch `hidden` | Specs, hidden tests and reference solutions, unpacked into `~/.cache/agentic-sdlc/`, outside your working tree |
| `slides/` | The theory deck and the trainer guide ([slides/TEACHING.md](slides/TEACHING.md)) |

The problems come from [SlopCodeBench](https://www.scbench.ai/) by Gabe Orlanski and colleagues ([problems](https://github.com/gabeorlanski/scb-problems), Apache-2.0). The benchmark data must never end up in training corpora, so keep this repository private. The run that shaped this course is on the branch `dry-run/oneshot-vs-workflow`.

Outside the Codespace you need Python 3.12, [uv](https://docs.astral.sh/uv/) and `claude` or `opencode`.
</details>
