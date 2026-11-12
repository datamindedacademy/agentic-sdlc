# Teaching the Agentic SDLC module

For the trainer. Everything you need to run the four hours alone: what to prepare, what to say per block, what to show in the debrief and what to do when something breaks. The deck is in `slides/` (`npm run dev`, press `p` for presenter mode); every slide has its speaker notes.

**Learning goals.** After the module, participants can:
- name the five steps every change takes (decide, design, write, check, ship and run) and the two loops they run in;
- place a way of working on the staircase (suggests, does a task, works alone, factory) and say who checks at each step;
- run a loop with an agent where every step leaves something they can check: questions answered, a DESIGN.md, green checks, a REVIEW.md;
- use the four hand-over questions to decide how much of a change to hand to an agent, and what must be in place first.

**Audience.** Introductory. Data people who write SQL and some Python, often alone. Many have never written a test, had a review or used CI, so slide 3 explains those words and nothing uses them earlier. Most have used a chat assistant; few have used a coding agent.

**The sentence of the day.** An agent can run more of the loop. How much you hand over depends on what you decided on purpose and what checks itself.

---

## Before the session

**A week before**
- Decide model access. Both routes work, mix them freely:
  - **OpenRouter keys.** Create one key per participant at <https://openrouter.ai/settings/keys> with a credit limit. $15 a person covers the three core checkpoints twice over (our dry run: one-shot Sonnet about $0.90, a structured Sonnet run about $5 for three checkpoints). Hand them out on paper or in the session chat; participants paste theirs when the Codespace asks for `OPENROUTER_API_KEY`.
  - **Their own subscription.** GitHub Copilot, Anthropic or OpenAI through OpenCode `/connect`, or Claude Code `/login`. Ask people to check they can log in before the day.
- Make sure participants can create a Codespace on `datamindedacademy/agentic-sdlc` (org access, Codespaces enabled).

**The day before**
- Create a Codespace yourself and run the whole path: `make doctor`, `make start`, `make oneshot`, work checkpoint 1 for ten minutes, `make score`, `make next`. It takes about 20 minutes and catches anything that changed upstream.
- Open the deck in presenter mode once; the front theory (slides 1 to 22) and the debrief have the most clicks.
- Have the dry-run results open in a tab: `dry-run/RESULTS.md` on the `dry-run/oneshot-vs-workflow` branch. They are your fallback debrief.

---

## Timeline

The first 50 minutes are the map, with three pair moments so it isn't a lecture. After that, theory comes in short blocks right before the checkpoint that needs it. Minutes are estimates from the length of the notes; nobody has timed a beginner on checkpoint 1, and the 10-minute buffer is there for that.

| Time | Block | Slides | What happens |
|---|---|---|---|
| 0:00 | **What building software looks like** (9′) | 1–4 | The day, the five steps with one data example, the two loops |
| 0:09 | **How we got here** (9′) | 5–8 | The staircase as history, how long a task an agent finishes alone, why it's still supervised, benchmarks against changing specs. Hands up on slide 8 |
| 0:18 | **Where agents help** (12′) | 9–13 | The new colleague, then decide, write and check with data examples, and where it works best today. Two minutes in pairs on slide 13 |
| 0:30 | **From assistant to factory** (14′) | 14–19 | Who checks at each step, Stripe, the lights-out factory, the four questions, the sentence of the day. Pair exercise on slide 19 |
| 0:44 | **Today** (6′) | 20–22 | Today is the inner loop; the three lanes on the staircase; the map |
| 0:50 | **The exercise** (7′) | 23–28 | Zending, snippets A and B, erosion, the tool, the board, the bet on paper |
| 0:57 | **Setup** (8′) | 29 | Everyone opens a Codespace: `make doctor`, `make start`, `make oneshot` |
| 1:05 | **The colleague's desk** (9′) | 30–33 | Context, the instruction file, a spec as decisions written down, the four-step loop |
| 1:14 | **Checkpoint 1 and the first score** (25′) | 34–35 | About 22 minutes hands-on, then the first score and question 1 |
| 1:39 | Break (10′) | | |
| 1:49 | **Checkpoint 2** (25′) | 36 | Hands-on |
| 2:14 | **Who checks the checker** (14′) | 37–41 | The author can't be the checker, gates, checking the data itself, fresh-context review, triage. Questions 2 and 3 |
| 2:28 | **Checkpoint 3** (26′) | 42 | Hands-on, with the review |
| 2:54 | **The explain test** (10′) | 43 | Pairs swap screens |
| 3:04 | Break (10′) | | |
| 3:14 | **Debrief** (14′) | 44–49 | The room's board, then our dry run, then the honest caveats |
| 3:28 | **Which lane for which change** (17′) | 50–54 | Question 4, permissions, eight minutes placing their own changes, the full checklist, the map filled in |
| 3:45 | **Close** (5′) | 55–56 | The sentence in their own words, three things for Monday |
| 3:50 | Buffer (10′) | | |

**Skillboost variant (9 Dec).** Open decision: which slides it reuses. The proposal is the front theory (slides 1 to 19) and the close.

---

## Per block

### The front theory (slides 1–22)
- It stands on three pictures that return all day: the five steps with the two loops (3, 4, 20), the staircase (5, 8, 14, 21, 55) and the hand-over checklist (18, then one question at a time on 35, 39, 41, 50, complete on 53). When one returns, say so: "you've seen this".
- Slide 3 carries the vocabulary for the day: test, review, CI, pull request. Take the time. If the room is all engineers, go faster here and nowhere else.
- Say what kind of evidence each number is. Measured: METR, DORA, Stack Overflow, SlopCodeBench, EvilGenie, the Anthropic trial. A company's own report: Stripe, Airbnb, Google, StrongDM, Anthropic's compiler. The slides carry the label; repeat it out loud.
- Slide 7's METR trial is dated, and the slide says so. Use it for "we misjudge our own speed", not for "AI makes you slower".
- Slide 16: no independent results exist for a factory with no human review. Don't soften that.
- Don't cut the three pair moments (8, 13, 19) when short on time. Cut a click's worth of talking instead.
- Nothing before slide 21 mentions Zending, Wout or Bram. The lanes are three positions on the staircase that the board compares, not the day's subject.

### The exercise and setup (slides 23–29)
- Tell the story, don't read it. Wout is the friendly antagonist: he's not wrong that the ticket is fast, and the debrief should be fair to him.
- Slide 24 shows snippets A and B without saying who wrote which. Keep it that way until slide 46.
- Write the room's bets (slide 28) on the whiteboard. The debrief opens with them.
- During setup, walk the room. `make doctor` is the gate: nobody runs `make start` until it says *Model access works*. Make sure everyone starts `make oneshot` right after `make start`, so Wout's results are ready when they score.

### The colleague's desk (slides 30–33)
- Slides 31 and 32 show the real AGENTS.md and a real grilling round on this exact problem. Say that: these aren't mock-ups.
- The implement step is code and tests together, then `make check` until green. Not test-first.

### Checkpoints 1–3 (slides 34, 36, 42)
Each checkpoint opens with its slide. `make start` and `make next` also drop the act into `exercise/db/specs/act_N.md` next to the spec; tell people to read the act first.

| Act | What participants feel | What to watch for while walking around |
|---|---|---|
| **1** · Thirty-eight databases | Easy, the agent gets there fast | People skipping grilling. Ask: "where does the next operation go?" If the answer is "in `run()`", they'll feel it in act 2. |
| **2** · The column is there, the data isn't | The spec changes under them | Agents bolting three new branches onto checkpoint 1's structure. Nudge: ask the agent to explain your own code first. Check that someone has a test for full rollback: slide 37 opens with it. |
| **3** · Parcels that belong to no route | Constraints, table rebuilds | People skipping the review because they're short on time. This is the checkpoint where the review finds things: push them to let the reviewer *probe* a real database. |

If someone falls far behind, let them skip to `make score` and `make next` with whatever they have: the board still works, and the debrief is about the comparison, not completion.

### The first score (slide 35)
Two or three people read their row next to Wout's, tests only. Erosion stays for the debrief. The question that matters: which decisions did the agent make for you without asking?

### Who checks the checker (slides 37–41)
- Slide 37 opens with two minutes in pairs on their own tests. Take two answers before you click.
- Slide 41 is a real REVIEW.md from our dry run. Use it to model triage: fix now, or reject with a reason. The reviewer was wrong once; say so.

### The explain test (slide 43)
Pairs swap screens, three questions about their own code, then the same three about the one-shot code in `oneshot/db/checkpoint_3/` and one module from the workshop run. Time the answers. Open: how participants get the workshop module.

### Debrief (slides 44–49)
1. **Start with the room** (44): the bets on the whiteboard, then the live board: hidden tests, erosion, churn.
2. **Then our dry run** (45–47): pass rates tie at 84/86, erosion 0.82 against 0.23, the control run at 0.66, and the foreign-key bug the review found while every hidden test stayed green.
3. **Be fair to Wout** (48–49): one run per lane, the workshop had notes the ticket didn't, it cost about six times more, and no person reviewed it.

If the room's results contradict the dry run (it happens with one run per person), say so. Ask what was different: model, steps skipped. The board records the harness and model per row.

### Which lane for which change (slides 50–54)
The eight minutes on slide 52 are the point of the block: their own changes, placed with the four questions. The Zending changes are spares for pairs who get stuck. Walk the room and ask "what would have to be true for the workshop?"

### Close (slides 55–56)
Have them say the sentence to a neighbour with one example from their own run. End on the staircase and the question for Monday.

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

---

## Handout material

Cut from the slides to keep the day short. Use it for questions, or send it afterwards.

- Churn, from the dry run: lines added and removed at each checkpoint. Erosion says the code got tangled; churn says how it got there, bolted on or reshaped. Here, deleting is the good sign.
- The ticket added 100 lines and removed 1 at checkpoint 2, then added 271 and removed 1 at checkpoint 3: every new requirement bolted on, nothing that was there touched.
- The workshop removed 15 lines at checkpoint 2 and 202 at checkpoint 3: it reshapes the code when the spec changes.
- Source: dry-run `results-table.md`. One run per lane. Ask participants what their own churn column says.
- Act 5, three teams, one schema: three teams now write migrations into the same folder. In Kortrijk two of them ran in the wrong order and the depot was stuck for 20 minutes.
- Bram's answer is a pipeline: migrations arrive as pull requests, the tool's validate command checks the folder in CI before anything reaches a depot, and a person reviews each pull request. That is the outer loop of slide 4, and the workshop going company-wide.
- Going further, evidence: SlopCodeBench (arXiv 2603.24755): the best model fully solves 14.8% of checkpoints and its code gets harder to change.
- EvilGenie (arXiv 2511.21654, Nov 2025): measured test gaming by coding agents. METR on reward hacking, 5 June 2025.
- The Anthropic study on AI assistance and learning to code, 29 January 2026.
- DORA 2025 (23 Sep 2025): AI is "a mirror and a multiplier" of the organisation around it.
- Going further, practice: Böckeler, harness engineering for coding agent users (rules in code, not in the prompt). Stripe Minions parts 1 and 2 (Feb 2026, their own report). Spotify's background coding agent (Nov and Dec 2025, their own report).
- Anthropic's C compiler post (5 Feb 2026, their own report): "the task verifier is nearly perfect, otherwise Claude will solve the wrong problem". Anthropic docs on sandbox environments.
- Going further, our dry run: branch `dry-run/oneshot-vs-workflow`, runs of 2026-11-05 and the control run of 2026-11-06. One run per lane: a direction, not a measurement.
- Incidents, as the people's own accounts: PocketOS (April 2026), DataTalks.Club (26 Feb 2026, restored from a snapshot about a day later), Replit and SaaStr (July 2025).
- Data validation runs twice, on the code and on the data: example test, property, data diff (Ecolab with dbt, 2026-10-27, vendor post; Datafold data diff).
