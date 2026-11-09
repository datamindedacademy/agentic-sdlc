# Teaching the Agentic SDLC module

For the trainer. Everything you need to run the four hours alone: what to prepare, what to say per block, what to show in the debrief and what to do when something breaks. The deck is in `slides/` (`npm run dev`, press `p` for presenter mode); every slide has its speaker notes.

**Learning goals.** After the module, participants can:
- explain the inner and outer loop, and where agents move the bottleneck (from writing to checking);
- run a design → implement → validate loop with an agent where every step leaves something checkable;
- read a board that scores code on more than pass rate, and explain why one-shot code ties on tests but not on erosion;
- decide when one-shot is fine and when the loop pays off.

**Audience.** Data engineers. Comfortable with Python and SQL; most have used a coding agent, few with a structured workflow. Many worry about losing control: the module's claim is that control is how you keep speed, and the board is the evidence.

---

## Before the session

**A week before**
- Decide model access. Both routes work, mix them freely:
  - **OpenRouter keys.** Create one key per participant at <https://openrouter.ai/settings/keys> with a credit limit. $15 a person covers the three core checkpoints twice over (our dry run: one-shot Sonnet about $0.90, a structured Sonnet run about $5 for three checkpoints). Hand them out on paper or in the session chat; participants paste theirs when the Codespace asks for `OPENROUTER_API_KEY`.
  - **Their own subscription.** GitHub Copilot, Anthropic or OpenAI through OpenCode `/connect`, or Claude Code `/login`. Ask people to check they can log in before the day.
- Make sure participants can create a Codespace on `datamindedacademy/agentic-sdlc` (org access, Codespaces enabled).

**The day before**
- Create a Codespace yourself and run the whole path: `make doctor`, `make start`, `make oneshot`, work checkpoint 1 for ten minutes, `make score`, `make next`. It takes about 20 minutes and catches anything that changed upstream.
- Open the deck in presenter mode once; the story slides and the debrief have the most clicks.
- Have the dry-run results open in a tab: `dry-run/RESULTS.md` on the `dry-run/oneshot-vs-workflow` branch. They are your fallback debrief.

---

## Timeline

Theory comes in short blocks right before the moment it's used. Times give or take five minutes.

| Time | Block | Slides | What happens |
|---|---|---|---|
| 0:00 | **Why** (20′) | 1–12 | Benchmarks vs code that lives, erosion, the phase shift, the two loops, review as the bottleneck, foundations |
| 0:20 | **The story and setup** (15′) | 13–19 | Zending, the people, Wout's bet, the problem, the board. Then everyone opens a Codespace: `make doctor`, `make start`, `make oneshot` |
| 0:35 | **Design before code** (15′) | 20–30 | Context, AGENTS.md, skills, the four steps with real output, rules to code, workflows, measure-don't-believe |
| 0:50 | **Checkpoint 1** (30′) | 31–32 | Act 1 slide, then hands-on |
| 1:20 | Score, `make next` (5′) | | |
| 1:25 | Break (10′) | | |
| 1:35 | **Checkpoint 2** (25′) | 33 | Act 2 slide, then hands-on |
| 2:00 | **Review and gates** (10′) | 34–38 | Fresh context, triage a review, CI as a law, risk tiers |
| 2:10 | **Checkpoint 3** (30′) | 39–40 | Act 3 slide, then hands-on, with the review |
| 2:40 | Score and the explain test (20′) | 41–42 | Pairs swap screens; early finishers get slide 42 |
| 3:00 | **Debrief** (35′) | 43–50 | The board, then our dry run, then the trade-off |
| 3:35 | **Beyond the inner loop** (15′) | 51–56 | Scaling, data validation twice, outer-loop agents, Monday |
| 3:50 | Wrap-up and buffer (10′) | 57 | |

**Skillboost variant (9 Dec).** Same timeboxes, open workflow choice: people pick a framework from the README (section 7) or compare several. Theory drops to about 50 minutes: skip slides 5–6, 9–10, 23, 27 and 29–30, and keep the story, the four steps and the whole debrief.

---

## Per block

### Why (slides 1–12)
- The hook is slide 3: agents ace one-patch benchmarks and fall apart when the spec keeps changing. Don't dwell on the numbers; the room will produce its own.
- Slide 11 ("Control is not the price of speed") is the claim the whole morning tests. Say it, pause, move on.
- Slide 12: point out the foundations are already in the repo, on purpose.

### The story and setup (slides 13–19)
- Tell the story, don't read it. Wout is the friendly antagonist: he's not wrong that one-shot is fast, and the debrief should be fair to him.
- During setup, walk the room. `make doctor` is the gate: nobody runs `make start` until it says *Model access works*.
- Make sure every participant starts `make oneshot` right after `make start`, so Wout's results are ready when they score.

### Design before code (slides 20–30)
- Slides 24–26 show real output from the skills on this exact problem. Say that: these aren't mock-ups.
- The implement step is *code and tests together, then `make check` until green*. Not test-first. If someone asks about TDD, superpowers (README, section 7) works test-first; fine to try, not the default.
- Slide 29: participants may switch workflows, but every checkpoint still ends with DESIGN.md, green checks and REVIEW.md.

### Checkpoints 1–3 (slides 31–33, 39–40)
Each checkpoint opens with its act slide. `make start` / `make next` also drop the act into `exercise/db/specs/act_N.md` next to the spec; tell people to read the act first.

| Act | What participants feel | What to watch for while walking around |
|---|---|---|
| **1** · Thirty-eight databases | Easy, the agent gets there fast | People skipping grilling. Ask: "where does the next operation go?" If the answer is "in `run()`", they'll feel it in act 2. |
| **2** · The column is there, the data isn't | The spec changes under them | Agents bolting three new branches onto checkpoint 1's structure. Nudge: run `explain-the-code` on your own code first. Check that someone has a test for full rollback. |
| **3** · Parcels that belong to no route | Constraints, table rebuilds | People skipping the review because they're short on time. This is the checkpoint where the review finds things: push them to let the reviewer *probe* a real database. |

If someone falls far behind, let them skip to `make score` and `make next` with whatever they have: the board still works, and the debrief is about the comparison, not completion.

### Review and gates (slides 34–38)
- Slide 36 is a real REVIEW.md from our dry run. Use it to model triage: real, real-later, wrong.
- Slide 38 (risk tiers) lands best with a question to the room: "which of your changes last week would have needed two people?"

### Explain test (slide 41)
Pairs swap screens, three questions about their code, then the same three about the one-shot code in `oneshot/db/checkpoint_3/`. Ask two or three pairs what they noticed. The usual answer: finding anything in the one-shot file takes longer.

### Debrief (slides 43–50)
1. **Start with the room's board.** Ask three or four people to read their `make score` row next to Wout's: hidden tests, erosion, churn. Expect pass rates to be close and erosion to differ.
2. **Then our dry run** (slides 44–48): pass rates tie at 84/86, erosion 0.82 vs 0.23, one-shot only adds code, and the foreign-key bug the review found while every hidden test stayed green.
3. **Be fair to Wout** (slides 49–50): one-shot is far cheaper and faster. The point is what you pay at the next change, and that both are far faster than a person. One-shot is fine for throwaway code.

If the room's results contradict the dry run (it happens with one run per person), say so. Ask what was different: model, workflow, skipped steps. The board records the harness and model per row.

### Beyond the inner loop (slides 51–56)
Keep it short. The data-specific point is slide 53: validation runs twice in data, because the data changes even when the code doesn't. End on slide 55: four things they can do on Monday.

---

## Fair scoring

The board only means something if no agent saw a later checkpoint or a hidden test. A guard hook blocks that in Claude Code, and `make score` flags any row where it got through anyway ("⚠ unguarded or saw a later checkpoint"). If a row carries that flag, leave it out of the debrief. How it works and its limits: [docs/hidden-material.md](../docs/hidden-material.md).

## When something breaks

| Problem | Fix |
|---|---|
| `make doctor` says no answer | Without a key: log in again (OpenCode `/connect`, Claude Code `/login`). With a key: check `echo $OPENROUTER_API_KEY` in that terminal; a key added after the Codespace started needs a new terminal. Still stuck: give them a spare OpenRouter key. |
| Claude Code ignores the OpenRouter key | A personal `~/.claude/settings.json` with its own `ANTHROPIC_BASE_URL` overrides it. Only happens outside the Codespace. Use OpenCode, or remove that setting. |
| Codespace won't start | Run locally: Python 3.12, `uv`, `npm i -g opencode-ai`, clone the repo, same `make` commands. Or pair the person up. |
| `make start`: can't find the `hidden` branch | `git fetch origin hidden`, then try again. Offline: copy `~/.cache/agentic-sdlc/problems` from a working machine and set `COURSE_PROBLEMS` to it. |
| An old cache has no story acts | `rm -rf ~/.cache/agentic-sdlc/problems` and rerun `make next`. |
| The one-shot fails or hangs | `tail .course/oneshot-db.log`. Restart with `make oneshot`. If model access is the problem, skip it for that person: the debrief uses the room's board and our dry run. |
| Someone wants to start over | `make reset TRACK=db` (the board keeps its rows). |
| Model or rate limits mid-session | Switch model with `MODEL=...` on the next `make score` row and carry on; the board records the change. |

---

## After the session

Ask participants to keep their Codespace for a week if they want to try the stretch acts (rollback, dependencies) or the ETL track. Revoke the OpenRouter keys after that.
