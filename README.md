# Agentic SDLC

[![Dataminded Academy](https://raw.githubusercontent.com/datamindedacademy/branding/main/assets/badge.svg)](https://github.com/datamindedacademy)
[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/datamindedacademy/agentic-sdlc)
[![CI](https://github.com/datamindedacademy/agentic-sdlc/actions/workflows/ci.yml/badge.svg)](https://github.com/datamindedacademy/agentic-sdlc/actions/workflows/ci.yml)

You build one command-line tool with a coding agent, against a spec that changes at every checkpoint. A one-shot agent builds the same tool next to you, and after every checkpoint the board shows both versions side by side. This page is everything you follow, top to bottom.

1. [The story](#1-the-story-5-min)
2. [Set up](#2-set-up-15-min)
3. [Each checkpoint](#3-each-checkpoint-2530-min)
4. [Read your score](#4-read-your-score)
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

## 2. Set up (15 min)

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

## 3. Each checkpoint (25–30 min)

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
make score    # your row next to Wout's
make next     # hands out the next checkpoint
```

You only see the next spec after you score this one, the way requirements arrive at work, so design for change. **Checkpoints 1, 2 and 3 are the core.**

## 4. Read your score

| Column | Meaning |
|---|---|
| hidden tests | Passed out of total, for checkpoints 1 to N |
| of which earlier cps | Tests from earlier checkpoints that still pass |
| erosion | Share of the code in functions too complex to change safely. Lower is better |
| verbosity | Share of lines that are copies, trivial wrappers or filler. Lower is better |
| churn | Lines added and removed since the previous checkpoint |
| minutes | Your time since the spec arrived; for Wout, the agent's run time |
| cost $ | Wout's run, with Claude Code |

Expect the pass rates to be close. The difference shows in erosion and verbosity, and in whether you can explain your code. `BOARD.md` keeps every row.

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
