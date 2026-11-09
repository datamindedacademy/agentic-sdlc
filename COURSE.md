# The exercise

About 2.5 hours of hands-on work. You build a CLI tool against a spec that changes three times. Your agent does the typing; you decide.

It starts with a story: read [STORY.md](STORY.md) first (5 minutes). You're the new data engineer at Zending, a parcel company whose 38 depots each run their own SQLite database, and your team lead Wout has bet that his one-shot agent will beat you.

## Setup (15 min)

1. Open the Codespace and get model access, one of two ways:

   | Route | How | Works with |
   |---|---|---|
   | **An OpenRouter key** (from your trainer or your own) | Fill in `OPENROUTER_API_KEY` when the Codespace asks for secrets, or `export OPENROUTER_API_KEY=sk-or-...` in the terminal | OpenCode (`openrouter/anthropic/claude-sonnet-5.5`, or any model in `opencode models openrouter`) and Claude Code (routed through OpenRouter automatically) |
   | **Your own subscription** | OpenCode: `opencode`, then `/connect` (GitHub Copilot, Anthropic, OpenAI, …). Claude Code: `claude`, then `/login` | Whatever that subscription includes |

   Then check it:

   ```bash
   make doctor                      # Claude Code with Sonnet, the default
   make doctor HARNESS=opencode MODEL=<provider/model from `opencode models`>   # or OpenCode
   ```

   It prints which agent and model it uses, sends a one-line prompt and tells you whether an answer came back. The agent is **Claude Code** when it's installed (it is in the Codespace), otherwise OpenCode. Every `make` command uses the same choice; pass the same `HARNESS=`/`MODEL=` to `make start` if you changed it.
2. Start the track:

   ```bash
   make start                       # or: make start HARNESS=opencode MODEL=<the model you'll use>
   ```

   Your workspace is `exercise/db/`. The **database track** is a SQLite migration tool (`python3 migration_tool.py migrate migration.json app.db`).

3. Start the one-shot baseline. It gives the agent each checkpoint as one prompt, with no steering and no AGENTS.md, and runs on its own while you work:

   ```bash
   make oneshot                     # same agent and model as your make start
   # or pick another: make oneshot ONESHOT_HARNESS=opencode ONESHOT_MODEL=<provider/model>
   ```

## Each checkpoint (25–30 min)

Every checkpoint arrives as two files in `exercise/<track>/specs/`: `act_N.md`, the story of who needs it and what's at stake, and `checkpoint_N.md`, the spec the hidden tests check. Read the act first. It also says which step deserves most of your attention this time.

Follow the default workflow, or another one from [WORKFLOWS.md](WORKFLOWS.md). In every case, each step has to leave something you can check:

| Step | What you do | What it leaves behind |
|---|---|---|
| **Understand** | `explain-the-code` skill: the agent explains the spec and the current code, and quizzes you | You can answer its 3 questions |
| **Design** | `grilling` skill: settle the open decisions before any code | `DESIGN.md` updated |
| **Implement** | the agent builds what `DESIGN.md` says, writes tests for each new behaviour, and runs `make check` until it passes | your tests in `tests/` are green, and `make check` passes |
| **Review** | `fresh-review` skill: the `reviewer` subagent, or a new session, reviews | `REVIEW.md`, then the real findings fixed |

Then:

```bash
make score    # hidden tests (this checkpoint + all earlier ones), erosion, verbosity, churn, minutes
make next     # hand out the next spec; you only see it after scoring this one
```

You only see the next spec after scoring the current one. Requirements arrive the way they do in real work, so design for change, not for the spec you can see.

**Core:** checkpoints 1–3.

## Reading your score

`make score` prints your row next to the one-shot row for the same checkpoint and adds both to `BOARD.md`.

| Column | Meaning |
|---|---|
| hidden tests | passed / total for checkpoints 1..N |
| of which earlier cps | regressions: tests from earlier checkpoints that still pass |
| erosion | share of code complexity in overly complex functions; lower is better ([SlopCodeBench](https://www.scbench.ai/)) |
| verbosity | share of lines that are clones, trivial wrappers or slop patterns; lower is better |
| churn | lines of program code added and removed since the previous checkpoint. One-shot tends to only add. |
| minutes | your time since the spec was handed out; the agent's run time for one-shot |
| cost $ | one-shot only, when run with Claude Code |

Expect the pass rates to be close. The difference shows in erosion and verbosity, and in whether you can explain your code.

## After checkpoint 3: the explain test (15 min)

Pair up and swap screens. Ask each other three questions about your code: one about how it's structured, one about an edge case, one about where checkpoint 4 would land. Then ask the same three about the one-shot code in `oneshot/db/checkpoint_3/`. Which answers came faster?

## Stretch, in this order

1. **ETL track:** `make start TRACK=etl`, `make oneshot TRACK=etl`, then the same loop with `TRACK=etl` on every command.
2. **Checkpoint 4 (rollback)** of the database track: just `make next`. Checkpoint 5 is there too.
3. **Measure, don't believe:** run one checkpoint with and without RTK (`rtk init`) and compare token use in your agent's session stats.
4. **Another workflow** from [WORKFLOWS.md](WORKFLOWS.md) on a fresh track or checkpoint. Compare its row on the board.

## Starting over

```bash
make reset TRACK=db   # deletes exercise/db and its progress; the board keeps its rows
```
