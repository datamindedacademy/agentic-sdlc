# Agentic SDLC

[![Dataminded Academy](https://raw.githubusercontent.com/datamindedacademy/branding/main/assets/badge.svg)](https://github.com/datamindedacademy)
[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/datamindedacademy/agentic-sdlc)
[![CI](https://github.com/datamindedacademy/agentic-sdlc/actions/workflows/ci.yml/badge.svg)](https://github.com/datamindedacademy/agentic-sdlc/actions/workflows/ci.yml)

You build one command-line tool with a coding agent, against a spec that changes at every checkpoint. A one-shot agent builds the same tool next to you, and after every checkpoint the board shows both versions side by side. This page is everything you follow, top to bottom.

1. [The story](#1-the-story-5-min)
2. [How the exercise works](#2-how-the-exercise-works-5-min)
3. [What you'll build, and how it's scored](#3-what-youll-build-and-how-its-scored-5-min)
4. [Set up](#4-set-up-15-min)
5. [Each checkpoint](#5-each-checkpoint-2530-min)
6. [The explain test](#6-after-checkpoint-3-the-explain-test-15-min)
7. [Done early?](#7-done-early)
8. [When something's off](#8-when-somethings-off)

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

## 2. How the exercise works (5 min)

### One act at a time

The tool grows over five checkpoints, and you only ever see the current one. `make start` hands out act 1; `make next` hands out the next act once you've scored the current one. Every hand-out drops two files in `exercise/db/specs/`:

- **`act_N.md`, the story.** What went wrong at Zending, who asks for what, and which step deserves most of your attention this time. Every act ends with a "Done when" checklist. **Read it first.**
- **`checkpoint_N.md`, the spec.** The exact contract. Hidden tests check it.

We hold the future back on purpose, for three reasons:
1. **Neither you nor your agent can build for a spec you haven't seen.** That's how requirements arrive at work, and it's the whole test: does the design you chose at checkpoint 1 still hold at checkpoint 3?
2. **Wout's agent gets the same treatment.** It also receives one spec at a time, so the comparison is fair.
3. **The benchmark works this way.** [SlopCodeBench](https://www.scbench.ai/) measures how code holds up when the spec keeps changing. The hidden tests and later specs live outside your folder, in `~/.cache/agentic-sdlc/`, and `AGENTS.md` tells your agent never to go looking for them.

### Two agents, and when each one runs

| Agent | You start it | It runs | You touch it |
|---|---|---|---|
| **Yours** | `claude` in a terminal at the root of the repo. **Start a fresh session for every checkpoint** (exit and run `claude` again, or type `/clear`), so it only knows the current act and spec. | While you build the checkpoint, with the tools from the toolbox (section 5) | All the time: you decide, it types |
| **The reviewer** | Your agent starts it when you ask ("use the reviewer agent") | A few minutes, in its own fresh context, without edit rights | You read its `REVIEW.md` and decide what's real |
| **Wout's** | `make oneshot`, **once**, right after `make start` | In the background: checkpoint 1, 2 and 3 back to back, about 5 minutes each, in a folder outside the repo with no `AGENTS.md` and no skills | Never. Its results show up next to yours when you run `make score` |

### What each command does

| Command | When | What happens |
|---|---|---|
| `make doctor` | Once, at setup | Sends your agent a one-line prompt to check the model answers |
| `make start` | Once, at setup | Creates `exercise/db/` (an empty `migration_tool.py`, `specs/`, `tests/`) and hands out act 1 |
| `make oneshot` | Once, right after `make start` | Starts Wout's agent in the background |
| `make check` | As often as you like; your agent can run it too | Lint and your own tests, the same as CI |
| `make score` | When you're done with a checkpoint | Runs the hidden tests for this checkpoint and every earlier one, measures erosion and verbosity, and prints your row next to Wout's |
| `make next` | After `make score` | Hands out the next act and spec. It refuses until you've scored |

You never create a database yourself. The tool works on SQLite files, which are just files: the hidden tests create their own, and your agent creates small ones in your tests to try things out.

## 3. What you'll build, and how it's scored (5 min)

The tool is a command-line migration tool: `python3 migration_tool.py migrate <migration.json> <depot.db>` applies one schema change to one depot database. Here's where the five acts take it. The full act arrives in your `specs/` folder when it's your turn.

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

## 4. Set up (15 min)

1. Click **Open in GitHub Codespaces** at the top. Everything is installed.
2. Get model access, one of two ways:
   - **An OpenRouter key** from your trainer: fill it in as `OPENROUTER_API_KEY` when the Codespace asks, or run `export OPENROUTER_API_KEY=sk-or-...` in the terminal.
   - **Your own subscription:** run `claude` and then `/login`.
3. Run three commands:

   ```bash
   make doctor     # checks that your agent answers, and prints which agent and model you use
   make start      # creates exercise/db/ and hands out act 1
   make oneshot    # starts Wout's agent in the background; leave it alone from here
   ```

The agent is **Claude Code with Sonnet**. If you prefer OpenCode, log in there with `opencode` and `/connect`, and add `HARNESS=opencode MODEL=<provider/model>` to `make doctor` and `make start`.

## 5. Each checkpoint (25–30 min)

Do this for checkpoint 1, then 2, then 3:

1. **Read the act** (`exercise/db/specs/act_N.md`) and the spec next to it. Look at your own code from the previous checkpoint before you ask an agent anything.
2. **Start a fresh agent session.** In a terminal at the root of the repo, run `claude` (or `/clear` in the one you have open).
3. **Build the checkpoint** with whatever tools from the toolbox below help you. The act's "Done when" list is the bar.
4. **Score and move on:** `make score`, then `make next`, and back to 1 with the new act.

**Checkpoints 1, 2 and 3 are the core.**

### Your toolbox

There's no fixed script. These tools are already in the repo and your agent can use all of them; which ones you reach for, and when, is your call. Part of the exercise is finding out which ones pay off.

| Tool | What it does | When it tends to help | How to use it |
|---|---|---|---|
| **`AGENTS.md`** | Standing instructions your agent reads at the start of every session: where the code lives, standard library only, never look for hidden tests, keep `DESIGN.md` current | Always on. Read it once, so you know what your agent already knows | Nothing to do. Edit it if you want your agent to work differently |
| **`/teach`** ([Matt Pocock](https://github.com/mattpocock/skills), MIT) | Teaches you a concept with short HTML lessons, quizzes and a reference sheet, saved in `learn/` | When the act needs something you don't know yet: SQLite transactions (act 2), foreign keys and table rebuilds (act 3) | `/teach how SQLite rebuilds a table to add a constraint` |
| **`explain-the-code`** | Walks you through the new spec and your current code, points out where the change will hurt, then asks you three questions | After you've read the code yourself, to check what you missed | "Use explain-the-code for checkpoint N" |
| **`grilling`** ([Matt Pocock](https://github.com/mattpocock/skills), MIT) | Asks you about the design one round at a time, each question with a recommended answer, until nothing is left open | Before any code, when a change has several ways to go: where a new operation lives, what one transaction covers | "Grill me on the design for checkpoint N" |
| **`DESIGN.md`** | A short file in `exercise/db/` with the current structure and the decisions behind it | Written after a design discussion; read by your agent, the reviewer and the next checkpoint | Ask your agent to keep it current |
| **`make check`** | Lint and your own tests, the same as CI runs | Every time code changes. Let your agent run it until it passes | `make check` |
| **The `reviewer` agent** | Reviews a checkpoint in a fresh context with no edit rights, probes the tool, and writes `REVIEW.md` | When the code is done and before you score. It catches what the session that wrote the code can't see | "Use the reviewer agent to review checkpoint N of exercise/db", then decide which findings are real |

## 6. After checkpoint 3: the explain test (15 min)

Pair up and swap screens. Ask each other three questions about your code: how it's structured, one edge case, and where checkpoint 4 would land. Then ask the same three about Wout's code in `oneshot/db/checkpoint_3/`. Notice which answers come faster.

## 7. Done early?

**Checkpoint 4 (rollback).** Run `make next`. Checkpoint 5 comes after it.

**Another way of working.** The toolbox above is one way to work. These plugins bring their own workflow; install one, start fresh (`make reset`, then `make start`) and compare its row on the board.

| Plugin | What it does | Install in Claude Code |
|---|---|---|
| [superpowers](https://github.com/obra/superpowers) (Jesse Vincent) | Runs the whole loop by itself: brainstorm, spec, plan, test-first subagents, review. Watch how much control you keep. | `/plugin install superpowers@claude-plugins-official` |
| [Elephant-Goldfish](https://github.com/google/elephant-goldfish-model) (Google) | One agent with the full context writes the design; fresh-context subagents review it before you approve | `claude plugin marketplace add google/elephant-goldfish-model`, then `claude plugin install egm@egm` |
| [pstack](https://github.com/cursor/plugins/tree/main/pstack) (Cursor) | Routes a goal to a playbook, with parallel agents and review commands | `/plugin marketplace add cursor/plugins`, then `/plugin install pstack@cursor-plugins` |
| [Matt Pocock's skills](https://github.com/mattpocock/skills) | The full set our `grilling` skill comes from: `tdd`, `prototype`, `code-review`, `wayfinder` | `claude plugin install mattpocock-skills@claude-plugins-official` |

**Measure a token saver.** Tools like [RTK](https://github.com/rtk-ai/rtk) claim large token savings. Run one checkpoint with it (`rtk init`, then `rtk gain`) and one without, and compare token use in your agent's session stats.

**The second track.** An ETL pipeline tool with its own story. Run `make start TRACK=etl` and `make oneshot TRACK=etl`, and add `TRACK=etl` to every command after that.

## 8. When something's off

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
