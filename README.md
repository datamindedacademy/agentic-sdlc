# Agentic SDLC

[![Dataminded Academy](https://raw.githubusercontent.com/datamindedacademy/branding/main/assets/badge.svg)](https://github.com/datamindedacademy)
[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/datamindedacademy/agentic-sdlc)
[![CI](https://github.com/datamindedacademy/agentic-sdlc/actions/workflows/ci.yml/badge.svg)](https://github.com/datamindedacademy/agentic-sdlc/actions/workflows/ci.yml)

**This page is all you follow.** You build one CLI tool with a coding agent, against a spec that changes at every checkpoint. Meanwhile Wout's agent builds the same tool from one prompt per checkpoint. After every checkpoint the board puts both versions side by side.

Two other files, only when this page sends you there: [STORY.md](STORY.md) (the story, 5 minutes) and [WORKFLOWS.md](WORKFLOWS.md) (other ways of working, optional).

---

## 1. Read the story (5 min)

Read [STORY.md](STORY.md): you're the new data engineer at Zending, a parcel company with 38 depots, and your team lead Wout bets his one-shot agent will do your job.

## 2. Set up (15 min)

1. Click **Open in GitHub Codespaces** above. Everything is installed.
2. Model access, one of two:
   - **An OpenRouter key** (from your trainer): fill it in as `OPENROUTER_API_KEY` when the Codespace asks, or `export OPENROUTER_API_KEY=sk-or-...` in the terminal.
   - **Your own subscription:** run `claude` and `/login` (Claude Code), or `opencode` and `/connect` (OpenCode).
3. Run these three commands:

   ```bash
   make doctor     # checks your agent answers; prints which agent and model you use
   make start      # hands out checkpoint 1
   make oneshot    # starts Wout's agent in the background
   ```

   The agent is **Claude Code with Sonnet**. To use OpenCode instead, add `HARNESS=opencode MODEL=<provider/model>` to `make doctor` and `make start`.

## 3. Each checkpoint (25–30 min)

`make start` (and later `make next`) puts two files in `exercise/db/specs/`:
- `act_N.md`: what happens at Zending and what matters this time. **Read it first.**
- `checkpoint_N.md`: the spec. Hidden tests check it.

Your code goes in `exercise/db/`. Open your agent there (`claude`) and go through four steps. Each one leaves something you can check:

| Step | Say to your agent | Done when |
|---|---|---|
| **Understand** | "Use explain-the-code for checkpoint N." | You can answer its 3 questions |
| **Design** | "Grill me on the design." | `DESIGN.md` is updated |
| **Implement** | "Implement DESIGN.md, with tests for each new behaviour, and run make check until it passes." | `make check` passes |
| **Review** | "Use the reviewer agent to review checkpoint N of exercise/db." Then: "Fix the real findings in REVIEW.md." | `REVIEW.md` exists, real findings fixed |

Then, in the terminal:

```bash
make score    # your row next to Wout's: hidden tests, erosion, verbosity, churn, minutes
make next     # hands out the next checkpoint
```

You only see the next spec after scoring this one, the way requirements arrive at work. Design for change.

**Do checkpoints 1, 2 and 3.** That's the core.

## 4. Read your score

| Column | Meaning |
|---|---|
| hidden tests | passed / total, checkpoints 1..N |
| of which earlier cps | tests from earlier checkpoints that still pass |
| erosion | share of the code in functions too complex to change safely; lower is better |
| verbosity | share of lines that are clones, trivial wrappers or slop; lower is better |
| churn | lines added and removed since the previous checkpoint |
| minutes | your time since the spec arrived; the agent's run time for Wout |
| cost $ | Wout's run, with Claude Code |

Expect the pass rates to be close. The difference is in erosion and verbosity, and in whether you can explain your code. `BOARD.md` keeps all rows.

## 5. After checkpoint 3: the explain test (15 min)

Pair up and swap screens. Ask each other three questions about your code: how it's structured, one edge case, and where checkpoint 4 would land. Then ask the same three about Wout's code in `oneshot/db/checkpoint_3/`. Which answers came faster?

## Done early?

In this order:
1. **Checkpoint 4 (rollback):** `make next`. Checkpoint 5 comes after it.
2. **Another workflow** from [WORKFLOWS.md](WORKFLOWS.md) on a fresh start (`make reset`, then `make start`). Compare its row on the board.
3. **The second track**, an ETL pipeline tool with its own story: `make start TRACK=etl`, `make oneshot TRACK=etl`, and add `TRACK=etl` to every command.

## When something's off

| Problem | Fix |
|---|---|
| `make doctor` gets no answer | Log in again (`/login` or `/connect`), or check `echo $OPENROUTER_API_KEY`. A key added after the Codespace started needs a new terminal. |
| Wout's agent: is it running? | `tail -f .course/oneshot-db.log`. A row appears per checkpoint, about 5 minutes each. |
| Start over | `make reset`, then `make start`. The board keeps its rows. |

---

<details>
<summary>How the repo is put together</summary>

| Path | What |
|---|---|
| `exercise/<track>/` | Your code, specs and tests. CI lints it and runs your tests. |
| `oneshot/<track>/` | Wout's version: code per checkpoint, logs, scores. |
| `AGENTS.md`, `.claude/`, `.opencode/`, `opencode.json` | The default workflow: agent guide, skills, reviewer agent, permissions. |
| `course/course.py` | What the `make` commands run. |
| branch `hidden` | Specs, hidden tests and reference solutions, unpacked into `~/.cache/agentic-sdlc/`, outside your working tree. |
| `slides/` | The theory deck and the trainer guide ([slides/TEACHING.md](slides/TEACHING.md)). |

The problems come from [SlopCodeBench](https://www.scbench.ai/) ([problems](https://github.com/gabeorlanski/scb-problems), Apache-2.0). The benchmark data must never end up in training corpora, so keep this repository private. The dry run that shaped this course is on the branch `dry-run/oneshot-vs-workflow`.

Outside the Codespace you need Python 3.12, [uv](https://docs.astral.sh/uv/) and `claude` or `opencode`.
</details>
