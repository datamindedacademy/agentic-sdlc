# Agentic SDLC

[![Dataminded Academy](https://raw.githubusercontent.com/datamindedacademy/branding/main/assets/badge.svg)](https://github.com/datamindedacademy)
[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/datamindedacademy/agentic-sdlc)
[![CI](https://github.com/datamindedacademy/agentic-sdlc/actions/workflows/ci.yml/badge.svg)](https://github.com/datamindedacademy/agentic-sdlc/actions/workflows/ci.yml)

You build one command-line tool with a coding agent, against a spec that changes at every checkpoint. A one-shot agent builds the same tool next to you, and after every checkpoint the board shows both versions side by side. This page is everything you follow, top to bottom.

**Why.** An agent can run more of the loop. How much you hand over depends on what you decided on purpose and what checks itself. This exercise is a safe place to try how you'd run the inner loop (design, build, check) with an agent: with the default flow, with another framework, or your own way. The board isn't there to crown a winner. It shows what each way of working costs and what it leaves behind for the next change, so you leave with an opinion about which flow fits which kind of work.

> **A word on the numbers.** This is an exercise, not a benchmark result. It gives you a feel for a few frameworks, shows where agents are strong and where they slip, and gives you one way to measure that. The metrics are signals, not verdicts: hidden tests say whether the tool works, erosion and verbosity say something about its shape, and neither says everything. Code can score low on erosion and still miss half the spec; a single run of a few hundred lines can swing either way. So read the numbers together, look at the trend over checkpoints, and trust the explain test as much as the board.
>
> Don't stop at the flows we ship. Change the prompts, write your own skills, give Wout a better prompt, mix frameworks. What this exercise mostly shows is that experience pays: knowing the frameworks, knowing when to steer and when to let the agent run, makes a visible difference.
>
> And measure, at work too. Going slower at the start to end up faster is fine: a design session or a review costs minutes now and saves hours at the next change. But only measurement tells you whether that trade pays off. Before you adopt a flow, know what the AI actually changes in your work (where time goes, what gets checked, what breaks later) and what effect that has. The board is a small version of that habit.

1. [The story](#1-the-story-5-min)
2. [How the exercise works](#2-how-the-exercise-works-5-min)
3. [What you'll build, and how it's scored](#3-what-youll-build-and-how-its-scored-5-min)
4. [Set up](#4-set-up-15-min)
5. [Each checkpoint](#5-each-checkpoint-2530-min)
6. [The explain test](#6-after-checkpoint-3-the-explain-test-10-min)
7. [Other flows](#7-other-flows)
8. [Done early?](#8-done-early)
9. [When something's off](#9-when-somethings-off)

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
| **Wout** | "Paste the spec in, go get a coffee." One prompt per checkpoint, no checks. His prompt is SlopCodeBench's own baseline prompt. | `make oneshot` runs it next to you; its row is on your board |
| **Bram** | "Agents are fine. Agents without a pipeline aren't." Fixed steps and automatic checks, and nobody steers. | Our own run before the course; the trainer shows it in the debrief |
| **You** | "I'll sit next to mine." You decide, the agent types, and you check every step. | Your row on the board |

The hidden tests are the depots' acceptance tests. Erosion, verbosity and churn are what the next person who maintains the tool inherits. Each checkpoint brings a new act of the story, and Lien's first request is waiting.

## 2. How the exercise works (5 min)

### One act at a time

The repo has no exercise code yet: `make start` creates `exercise/db/` and hands out act 1.

The tool grows over five checkpoints, and you only ever see the current one. `make start` hands out act 1; `make next` hands out the next act once you've scored the current one. Every hand-out drops two files in `exercise/db/specs/`:

- **`act_N.md`, the story.** What went wrong at Zending, who asks for what, and which step deserves most of your attention this time. Every act ends with a "Done when" checklist. **Read it first.**
- **`checkpoint_N.md`, the spec.** The exact contract. Hidden tests check it.

We hold the future back on purpose, for three reasons:
1. **Neither you nor your agent can build for a spec you haven't seen.** That's how requirements arrive at work, and it's the whole test: does the design you chose at checkpoint 1 still hold at checkpoint 3?
2. **Wout's agent gets the same treatment.** It also receives one spec at a time, so the comparison is fair.
3. **The benchmark works this way.** [SlopCodeBench](https://www.scbench.ai/) measures how code holds up when the spec keeps changing, so a score only means something if no agent saw a later checkpoint.

The later specs and hidden tests do sit on your machine, in `~/.cache/agentic-sdlc/`, because `make score` needs them. Three things keep them away from the agents:
- **A guard on every tool call.** `.claude/hooks/guard.py` blocks any read, search, shell command or web request that reaches for the cache, the hidden branch, `slides/`, Wout's code or the benchmark online, and it blocks the agent from running `make next` or `make score` itself. Wout's agent runs with the same guard.
- **A check afterwards.** `make score` reads your agent's session log. If text from a later checkpoint ever ended up in it, your row is marked "saw a later checkpoint" on the board.
- **`AGENTS.md`** tells the agent the same thing in words.

The guard and the check work in Claude Code, OpenCode and GitHub Copilot CLI. The full explanation, with what exactly is blocked and the limits, is in [docs/hidden-material.md](docs/hidden-material.md).

### Two agents, and when each one runs

| Agent | You start it | It runs | You touch it |
|---|---|---|---|
| **Yours** | `claude` in terminal 1, at the root of the repo (section 4). **Start a fresh session for every checkpoint** (exit and run `claude` again, or type `/clear`), so it only knows the current act and spec. | While you build the checkpoint, with the tools from the toolbox (section 5) | All the time: you decide, it types |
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
| `make superpowers`, `make egm`, `make pstack`, `make speckit`, `make arete` | Only to try another flow (section 7) | Installs that flow for this repo and records it on the board |

You never create a database yourself. The tool works on SQLite files, which are just files: the hidden tests create their own, and your agent creates small ones in your tests to try things out.

## 3. What you'll build, and how it's scored (5 min)

The tool is a command-line migration tool: `python3 migration_tool.py migrate <migration.json> <depot.db>` applies one schema change to one depot database. It grows over five checkpoints. Checkpoints 1 to 3 are the core and take most of the exercise; 4 and 5 are there if you finish early.

The problem is SlopCodeBench's `database_migration` problem ([scb-problems](https://github.com/gabeorlanski/scb-problems), Apache-2.0): its five specs and its hidden tests, unchanged. As in the benchmark, you start from an empty file. The Zending story around it is ours.

What each checkpoint asks for, you find out when its act arrives, and not before. That goes for this page too: nothing here describes a later checkpoint, so your agent can read it safely.

After each checkpoint, `make score` puts your row on the board next to Wout's:

| Column | What it measures |
|---|---|
| **hidden tests** | Tests you never see, for this checkpoint and every earlier one, passed out of total. They are the depots' acceptance tests. |
| **of which earlier cps** | How many tests from earlier checkpoints still pass, so you see whether a new feature broke an old one |
| **erosion** | How much of the code sits in functions too complex to change safely. 0 to 1, lower is better. See below. |
| **verbosity** | Share of the lines that are copy-pasted, trivial wrappers or known filler patterns. 0 to 1, lower is better. |
| **churn** | Lines added and removed since the previous checkpoint. Read it with erosion: growth while erosion climbs means new cases piled into old functions; growth while erosion stays flat means new pieces. |
| **minutes** | Your time since the spec arrived. For Wout, his agent's run time. |
| **cost $** | What the agent sessions for this checkpoint cost at API prices, yours and Wout's. With a subscription you don't pay it, but it shows what the work would cost on the API. Claude Code and OpenCode report it; Copilot CLI counts premium requests instead, so its rows show `-`. Start a fresh session per checkpoint, or the cost of the previous one counts too |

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

### Where to run what

Open **two terminals** in the Codespace (the **+** in the terminal panel). Both stay in the folder the Codespace opens in, the root of the repo: `/workspaces/agentic-sdlc`. Never `cd` into `exercise/`.

| Terminal | What runs there | Prompt looks like |
|---|---|---|
| **1. Agent** | `claude`, and everything you type to it (`/grilling`, `/implement`, …) | `/workspaces/agentic-sdlc $` |
| **2. Course** | The `make` commands: `make doctor`, `make start`, `make oneshot`, `make check`, `make score`, `make next` | `/workspaces/agentic-sdlc $` |

Why the root matters: the skills, the reviewer agent and the guard that keeps later checkpoints out of reach all live in `.claude/` at the root. Started from `exercise/db/`, Claude Code finds none of them. If that happens, your agent says so, and `make score` marks the row.

1. Click **Open in GitHub Codespaces** at the top. Everything is installed.
2. Get model access, one of three ways:
   - **Log in with your Claude subscription (Pro, Max, Team).** In a terminal, run `claude` and choose the subscription login. Ignore the browser tab that opens by itself: it tries to return to `localhost`, which a Codespace can't receive. Instead:
     1. In the terminal, press **`c`** to copy the login URL shown above `Paste code here`.
     2. Open that URL in your browser and sign in. The page then shows a **code**.
     3. Paste the code at `Paste code here` and press Enter. If pasting does nothing, exit and run `claude auth login`, which takes the same code.
   - **An OpenRouter key** from your trainer: add it on GitHub under [Settings → Codespaces → Secrets](https://github.com/settings/codespaces) as `OPENROUTER_API_KEY`, with access to this repository.
   - **A subscription token**, so you never log in inside a Codespace again: run `claude setup-token` on your own laptop and add the token it prints as the `CLAUDE_CODE_OAUTH_TOKEN` secret, the same way.

   A secret added while the Codespace runs only arrives after you stop it on [github.com/codespaces](https://github.com/codespaces) (⋯ → "Stop codespace") and open it again.
3. In **terminal 2**, run three commands:

   ```bash
   make doctor     # checks that your agent answers, and prints which agent and model you use
   make start      # creates exercise/db/ and hands out act 1
   make oneshot    # starts Wout's agent in the background; leave it alone from here
   ```

The agent is **Claude Code with Sonnet**. Two other harnesses work the same way, with the same skills, the same `AGENTS.md` and the same guard:

| Harness | Log in | Add to `make doctor` and `make start` | Start it in terminal 1 |
|---|---|---|---|
| Claude Code (default) | `claude`, then the login described above | nothing | `claude` |
| OpenCode | `opencode`, then `/connect` | `HARNESS=opencode MODEL=<provider/model>` (see `opencode models`) | `opencode` |
| GitHub Copilot CLI | `copilot`, then `/login` (needs a Copilot subscription) | `HARNESS=copilot` | `copilot` |

`make score` reads which model actually answered from your sessions, in all three.

## 5. Each checkpoint (25–30 min)

Do this for checkpoint 1, then 2, then 3:

1. **Read the act** (`exercise/db/specs/act_N.md`) and the spec next to it. Look at your own code from the previous checkpoint before you ask an agent anything.
2. **Start a fresh agent session** in **terminal 1**: exit the old one and run `claude`, or type `/clear`.
3. **Build the checkpoint** with the tools below, or with one of the other flows in section 7. The act's "Done when" list is the bar.
4. **Score and move on** in **terminal 2**: `make score`, then `make next`, and back to 1 with the new act.

**Checkpoints 1, 2 and 3 are the core.**

### Your toolbox: the default flow

The repo comes with [Matt Pocock's skills](https://github.com/mattpocock/skills) (MIT) for the whole cycle, plus three of our own. Each one is a slash command in Claude Code. Which ones you use, and when, is up to you: there's no fixed script, and part of the exercise is finding out which ones pay off.

Per checkpoint, four commands in **terminal 1**, all in the same session. The last three are Matt Pocock's own recommended flow for a change that fits in one session, which a checkpoint does; the first is ours:

```text
/explain-the-code    first: the new spec and your current code, and three questions to check you've got it
/grill-with-docs     settle the design by interview; terms go to GLOSSARY.md, decisions to docs/adr/
/implement           build what you agreed, with tests; it ends with /code-review (when it asks for a starting point: checkpoint-start)
/retro               before you leave the session: what to change in AGENTS.md, the checks or the review, so the next checkpoint goes better
```

Then `make score` and `make next` in **terminal 2**, and a fresh session for the next act.

When a checkpoint feels too big for one session, split it after the grilling, still in the same session: `/to-spec`, then `/to-tickets`. Then work the tickets one by one in `.scratch/`: `/clear`, `/implement <ticket>`, and again for the next ticket. Not sure which skill fits your situation? Ask `/ask-matt`.

Everything in the repo, by phase:

| Phase | Command | What it does |
|---|---|---|
| **Route** | `/ask-matt <your situation>` | Matt Pocock's router: tells you which skill or flow fits |
| **Understand** | `/explain-the-code` | Walks you through the new spec and your current code, and asks you three questions |
| | `/teach <topic>` | Short HTML lessons and a reference sheet on a concept you need, saved in `learn/`. For example `/teach how SQLite handles ALTER TABLE` |
| | `/research <question>` | Looks something up in primary sources and saves the findings as a file |
| **Design** | `/grilling` | Asks you about the design one round at a time, each question with a recommended answer, until nothing is left open |
| | `/grill-with-docs` | The same, and it writes down the terms (`GLOSSARY.md`) and the decisions (`docs/adr/`) as you go, in `exercise/db/`. Matt's recommended start in a repo |
| | `/codebase-design` | Vocabulary and checks for small modules with a clear interface. Useful when you ask "where does this new operation go?" |
| | `/prototype` | A quick throwaway version to answer one design question before you commit to it |
| | `/wayfinder` | For work too big for one session: a map of open decisions, settled one by one. Probably more than one checkpoint needs; try it on checkpoint 4 or 5 |
| **Plan** | `/to-spec` | Turns the conversation so far into a spec in `.scratch/` |
| | `/to-tickets` | Cuts a spec or the conversation into small tickets in `.scratch/`, each a thin working slice, in the order they block each other |
| **Build** | `/implement` | Builds what you agreed, a spec or one ticket, with tests, runs `make check`, then calls `/code-review` |
| | `/diagnosing-bugs` | A loop for a bug you can't explain: reproduce, narrow down, fix the cause |
| **Check** | `make check` | Lint and your own tests, the same as CI |
| | `/code-review checkpoint-start` | Two reviewers in parallel, both in a fresh context: one checks the code against good practice, one against the spec |
| | `/fresh-review` | Our reviewer agent: probes the tool against a real database and writes `REVIEW.md`, changing no code |
| **Learn** | `/retro` | Reads your session back and suggests what to change in `AGENTS.md`, the checks or the review, so the next checkpoint goes better. Run it before you clear the session |
| | `/handoff` | Writes a summary for a fresh session when the current one gets long |

Two things are set up so these work without extra steps:
- **The tickets and specs live in `.scratch/`.** Matt's skills normally ask you which issue tracker to use; here it's local Markdown files, configured in `docs/agents/`.
- **`checkpoint-start` is a git tag** that `make start` and `make next` set on a commit of your `exercise/` folder. That's the starting point `/code-review` compares against.

We left out Matt's `tdd` skill: in this repo the code and its tests get written together.

## 6. After checkpoint 3: the explain test (10 min)

Pair up and swap screens. Ask each other three questions about your code: how it's structured, one edge case, and where checkpoint 4 would land. Then ask the same three about Wout's code in `oneshot/db/checkpoint_3/`. Notice which answers come faster.

## 7. Other flows

The default flow is Matt Pocock's skills (section 5). These five are other people's answers to the same question, each with its own idea of how much the agent does alone. Pick one for a run, compare its row on the board with your default run, and talk about the difference in the debrief.

Every flow works the same way:
1. In **terminal 2**, run its `make` command. It installs the flow for this repo only, switches off the previous one, and records the flow so the board shows it.
2. In **terminal 1**, exit `claude` and start it again, so it loads the flow.
3. Type the commands below, per checkpoint. `make score` and `make next` stay the same.

### superpowers ([Jesse Vincent](https://github.com/obra/superpowers), MIT)

Takes over the whole loop and runs a lot of it by itself. Watch how much control you keep.

```text
make superpowers                          (terminal 2, once)
/superpowers:brainstorming                questions, then a design you approve
/superpowers:writing-plans                the design cut into tasks of a few minutes
/superpowers:subagent-driven-development  one fresh agent per task, a review after each
/superpowers:requesting-code-review       review against the plan
```
- It writes tests first and deletes code written before its test.
- When it offers a git worktree, say: "work on the current branch". The guard blocks worktrees, because your code has to stay in `exercise/db/` for `make score`.

### Elephant-Goldfish ([Google](https://github.com/google/elephant-goldfish-model), Apache-2.0)

One agent with the full context (the elephant) writes the design. Fresh agents with no context (the goldfish) review it before you approve.

```text
make egm                                  (terminal 2, once)
/egm:egm-brainstorm <what checkpoint N asks>   discussion, then goldfish stress-test it
/egm:egm-draft                            the design, section by section
/egm:egm-review design_draft.md           fresh agents review the design
"Implement the approved design, with tests, and run make check until it passes."
```
It has no build command: you ask for the implementation in plain words.

### pstack ([Lauren Tan, Cursor](https://github.com/cursor/plugins/tree/main/pstack), MIT)

One entry point that picks a playbook for the task. No separate planning step: "the best spec is code".

```text
make pstack                               (terminal 2, once)
/pstack:poteto-mode <what checkpoint N asks>   reads the code, settles the design, builds, verifies
/pstack:interrogate                       other models try to break the change
```
- Skip `/pstack:setup-pstack`: it writes outside the repo and the defaults work.
- The playbook ends with opening a pull request. Say "commit locally, no PR": the guard blocks pushes.

### Spec Kit ([GitHub](https://github.com/github/spec-kit), MIT)

Spec-driven: the spec, the plan and the task list are files, and the code is checked against them.

```text
make speckit                              (terminal 2, once)
/speckit-constitution <your rules>        once: the project's principles
/speckit-specify <what checkpoint N asks> the feature spec
/speckit-plan <python standard library only>   the technical plan
/speckit-tasks                            an ordered task list
/speckit-implement                        builds the tasks
/speckit-converge                         checks the code against the spec; repeat implement + converge until it says Converged
```
Its files go to `.specify/` and `specs/` at the root.

### Arête ([Jesus Garcia](https://github.com/jesgarram/arete), MIT)

A brainstorm that challenges you instead of agreeing with you: five phases, each with exit criteria, before any code. On a technical problem it ends with three files that point at each other: an ADR (why), a Spec with testable acceptance criteria (what's true when done) and a Plan whose tasks each carry a `Verify:` command (how).

```text
make arete                                (terminal 2, once)
/arete:brainstorm <what checkpoint N asks>   ground, explore, decide, stress, ship; one question at a time
/arete:implement-plan                     turns the plan into tasks, each followed by its Verify check
"Work through the tasks and run make check until it passes."
```
- The files land in `context/designs/`, `context/specs/` and `context/plans/` at the root.
- Already know the problem? Start at a later phase, for example `/arete:stress`.

## 8. Done early?

**Checkpoint 4 (rollback).** Run `make next`. Checkpoint 5 comes after it.

**Another flow.** Try one from section 7 on a fresh start (`make reset`, then `make start`) and compare its row on the board.

**Give Wout a better prompt.** His default is SlopCodeBench's baseline prompt (`just-solve`): solve the spec, nothing more. The benchmark also has an `anti-slop` prompt with explicit quality rules: no god functions, no if/else ladders, group code by what it does. Run `make oneshot ONESHOT_PROMPT=anti-slop`; its rows show up as "one-shot (anti-slop)". How much of the gap does a better prompt close, without any steering?

**Measure a token saver.** Tools like [RTK](https://github.com/rtk-ai/rtk) claim large token savings. Run one checkpoint with it (`rtk init`, then `rtk gain`) and one without, and compare token use in your agent's session stats.

**The second track.** An ETL pipeline tool with its own story. Run `make start TRACK=etl` and `make oneshot TRACK=etl`, and add `TRACK=etl` to every command after that.

## 9. When something's off

| Problem | Fix |
|---|---|
| The login hangs, or the browser shows a `localhost` error | Use the URL in the terminal (press `c`), not the tab that opened by itself, and paste the code the page shows. Or run `claude auth login`. Steps in section 4 |
| `make doctor` gets no answer | Log in again (section 4), or check your secret arrived: `echo $OPENROUTER_API_KEY` or `echo $CLAUDE_CODE_OAUTH_TOKEN`. A secret added later needs the Codespace stopped and opened again |
| Is Wout's agent running? | `tail -f .course/oneshot-db.log`. A row appears per checkpoint, about 5 minutes each |
| Start over | `make reset`, then `make start`. The board keeps its rows |

---

<details>
<summary>How the repo is put together</summary>

| Path | What |
|---|---|
| `exercise/<track>/` (created by `make start`) | Your code, specs and tests. CI lints it and runs your tests |
| `oneshot/<track>/` (created by `make oneshot`) | Wout's version: code per checkpoint, logs, scores |
| `AGENTS.md`, `.claude/`, `.opencode/`, `opencode.json` | What your agent reads: the agent guide, the skills, the reviewer agent and the permissions (edits allowed, `git push` and `rm -rf` denied) |
| `course/course.py` | What the `make` commands run |
| branch `hidden` | Specs, hidden tests and reference solutions, unpacked into `~/.cache/agentic-sdlc/`, outside your working tree |
| `slides/` | The theory deck and the trainer guide ([slides/TEACHING.md](slides/TEACHING.md)) |

The problems come from [SlopCodeBench](https://www.scbench.ai/) by Gabe Orlanski and colleagues ([problems](https://github.com/gabeorlanski/scb-problems), Apache-2.0). The benchmark data must never end up in training corpora, so keep this repository private. The run that shaped this course is on the branch `dry-run/oneshot-vs-workflow`.

Outside the Codespace you need Python 3.12, [uv](https://docs.astral.sh/uv/) and `claude` or `opencode`.
</details>
