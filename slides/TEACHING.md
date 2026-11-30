# Teaching the Agentic SDLC module

For the trainer. Everything you need to run the four hours alone: what to prepare, what to say per block, what to show in the debrief and what to do when something breaks. The deck is in `slides/` (`npm run dev`, press `p` for presenter mode); every slide has its speaker notes. The plan behind the deck, slide by slide, is `slides/outline.md`.

**Learning goals.** After the module, participants can:
- draw how a change travels from a request to production: the five steps (decide, design, write, check, ship and run) on top of version control, and the two loops they run in;
- say where an agent can work at each step, who decides there, and how to check what it does;
- place a change on the field by how well it's written down and what checks itself, and use the four hand-over questions to decide how much of it to hand to an agent;
- say what a spec is, size it to the change, and explain why only the part that runs also checks the agent;
- keep code easy to change with an agent while the requirements keep moving, in a loop where every step leaves something they can check.

**Audience.** Introductory. Data people who write SQL and some Python, often alone. Many have never written a test, had a review or used CI, so section A builds each word on its own slide (version control 9, test 10, branch, pull request and review 11, CI 12) and nothing uses them earlier. The one exception is the hands-up stair on slide 2, which glosses each step in a few words. Most have used a chat assistant; few have used a coding agent, which arrives on slide 20.

**The sentence of the day.** "An agent can run more of the loop. How much you hand over depends on how well it's written down and what checks itself." It is not on the cover. It first appears on slide 41 as the answer to the cover's question, then on 43 and 62.

---

## Before the session

**A week before**
- Decide model access. Both routes work, mix them freely:
  - **OpenRouter keys.** Create one key per participant at <https://openrouter.ai/settings/keys> with a credit limit. $15 a person covers the three core checkpoints twice over (our dry run: one-shot Sonnet about $0.90, a structured Sonnet run about $5 for three checkpoints). Hand them out on paper or in the session chat. Slide 49 has participants add theirs as a secret, `OPENROUTER_API_KEY`; the README walks through each way.
  - **Their own subscription.** GitHub Copilot, Anthropic or OpenAI through OpenCode `/connect`, or Claude Code `/login`. Ask people to check they can log in before the day.
- Make sure participants can create a Codespace on `datamindedacademy/agentic-sdlc` (org access, Codespaces enabled).

**The day before**
- Have the course key at hand: `make start` asks for it. Show it on the screen at Setup and tell people to keep it, because it opens the solutions after the course too.
- Create a Codespace yourself and run the whole path: `make doctor`, `make start`, `make oneshot`, work checkpoint 1 for ten minutes, `make score`, `make next`. It takes about 20 minutes and catches anything that changed upstream.
- Open the deck in presenter mode once; Part 1 (slides 1 to 42) and the debrief have the most clicks.
- Have the dry-run results open in a tab: `dry-run/RESULTS.md` on the `dry-run/oneshot-vs-workflow` branch. They are your fallback debrief.

---

## Timeline

Part 1 is the foundations, with no exercise: one hands-up (slide 2) and one pair moment (slide 42). Part 2 is the exercise, with about 83 minutes hands-on; every theory line in it points back to Part 1 instead of explaining again. Minutes come from the length of the notes, not from timed runs. Start times are rounded to the minute.

| Start | Block | Slides | Minutes | What happens |
|---|---|---|---|---|
| 0:00 | **Opening** | 1–3 | 6 | The question of the day, the hands-up stair, goal and trade-off |
| 0:06 | **A · What a change needs** | 4–18 | 28 | Lien's `days_late` through the five steps; the change map built; the Swiss cheese |
| 0:34 | **B · Where agents fit** | 19–28 | 24.5 | The new colleague at every station; at Check: cheap tests, the same author's blind spot, who owns the tests, a hook, data checks, a clean-desk review |
| 0:59 | **C · How much to hand over** | 29–34 | 14 | Cognitive debt, the stair in navy, two changes, the field, the four questions |
| 1:13 | **S · Spec-driven development** | 35–40 | 13.5 | What a spec is, five meanings, what it isn't, the ticket split in two, the field again |
| 1:26 | **Close Part 1** | 41–42 | 5 | The map filled in with the sentence of the day; pair card, 3 minutes; start the Codespace |
| 1:31 | Break | | 10 | Codespaces build |
| 1:41 | **E · The exercise** | 43–48 | 13.5 | Back on the map, the migration tool, A and B, erosion, the board and the hidden tests, three colleagues and the bet |
| 1:55 | **Setup** | 49 | 12 | `make doctor`, `make start`, `make oneshot`, the agent in a second terminal |
| 2:07 | **Your loop** | 50 | 3 | Explain, grill, implement, retro; what each step asks of you |
| 2:10 | **F · Checkpoint 1** | 51 | 22 | 1 brief, 21 hands-on |
| 2:32 | **The first score** | 52 | 3 | Two or three rows read out next to Wout's |
| 2:35 | **Checkpoint 2** | 53 | 22 | 1 brief, 21 hands-on |
| 2:57 | **Checkpoint 3** | 54 | 22 | 1 brief, 21 hands-on, triaging the fresh review line by line |
| 3:19 | **The explain test** | 55 | 8 | Pairs, agent closed |
| 3:27 | **G · Debrief** | 56–59 | 9.5 | The room first, then who wrote A and B, the reviewer's bug, and fairness to Wout |
| 3:36 | **Close** | 60–62 | 6 | Your change and the four questions, three things for Monday, thank you |
| 3:42 | Buffer | | 18 | |

The day adds up to 91 + 10 + 121 = 222 minutes, about 18 under the four hours.

**Reserve cuts.** If Part 1 runs long, cut in this order: fold 8 into 9's first state (about 1 minute), trim 21's Ship and run story to one line (about 0.5), drop the orbiter aside on 10 (about 0.3). If checkpoint 1 runs long, 58 goes to the backups (about 2). Two more are noted on their slides: read slide 2's six steps without the glosses (about 1), and make 42's pair a 2-minute solo card (about 2). The GitLab story on 13 is optional too.

**Skillboost variant (9 Dec).** Open decision: which slides it reuses. Part 1 (slides 1 to 42) stands on its own, with its own close.

---

## Per block

**For every block.**
- Six pictures return all day. When one comes back, say so: "you've seen this".
  - The change map: built on 15 to 17, back on 19, 21, 28, 29, 35, 41, 43, 50, 60 and 62. Never shown before 15.
  - The opening stair: 2, then 31, 33, 40 and 61.
  - The Swiss cheese: 18, then grey on 58 and 60. It is the deck's one metaphor; don't add others.
  - The test card: 22; its title returns as the question on 52 ("Could your tests ever fail?"), which checkpoint 2 (53) answers. Always "the test card", never "four questions".
  - The hook gate: 25, then grey on 39.
  - The field: 33, then 40, 41, 42, 48 and 60. It is not the change map; don't call it the map.
  - The hand-over checklist: 34, then complete on 42 beside a smaller field, one question at a time on 51 to 54, complete again on 60.
- Say what kind of evidence each number is. Measured: our dry run (one run per way of working), SlopCodeBench, the Anthropic trial, Böckeler's TDD experiment (one small study). DORA is a survey that shows a link, not a cause. A company's own report or an expert's practice: the risk-tiered review, Shapiro's dark-factory teams, Farley's held-back tests, Vaccari's read-only test data. Story: Zending, Wout, Bram, and your own experience. Slides never present a claim or a story as a result.
- Zending is invented. Its slides carry a "what if" pill. Slides with dry-run output carry "in practice". No dry-run evidence appears in Part 1.
- Wherever the outline marks a `[verify]` or a `[speaker: …]`, you confirm it or fill it in before the session. The blocks below name the ones you say aloud.
- Backups in `pages/backup/`, for questions: the agent staircase, an agent as a model in a loop, "passes today, hard to change tomorrow", the real AGENTS.md, a real grilling round, and Bram's REVIEW.md excerpt.

### Opening (slides 1–3)
- The cover asks the question: how agents help us deliver faster, with more confidence. The sentence of the day is not on it.
- Slide 2 is the hands-up. Hands stay up while each step is true for their last change. Write the rough count per step on the whiteboard and keep it: you read it back on 31.
- On 2, add where you or a team you worked in stood on these stairs. The line "many teams stop somewhere on these stairs" has no source: confirm it from your own experience or drop it.
- On 3, the shape of the day is spoken only.

### A · What a change needs (slides 4–18)
- One change, Lien's `days_late`, goes through every step. There are no parallel examples.
- The ticket on 6 is the spine of the day. Its done-when line becomes the first test on 10, it gains "Leave out: cancelled" on 14, and it keeps coming back through B and S.
- Each habit gets its cost line. Say it: the point is that every step costs time now and pays back later.
- Slide 13 plants the week-long failed load. It returns on 32, 36 and 44.
- On 14, frame it as what running a change teaches you. Don't say "every check passed and it was still wrong".
- Slides 15 to 17 build the change map. The record cards on 17 return on 50.
- Confirm before the session that `days_late`, working days and cancelled parcels don't clash with a hidden exercise checkpoint (5, 6, 14, 26).

### B · Where agents fit (slides 19–28)
- The new colleague on 20 is the frame for the section, not a metaphor. The desk drawn there returns on 27.
- On 21, add an example from your own work of an agent at Decide or Design. The interview at Decide gets its name, grilling, on 50.
- PocketOS (21) rests on the founder's and the host's accounts. That data is still missing is the founder's claim only; say "the founder says".
- On 22, "+12 cases, 14 passed" is our own run on a toy `days_late`, not the dry run. It may be stale since Wout got a better prompt; confirm it. The revert outcome on click 3 is illustrative, and the slide says so.
- On 23, the 2026 study is spoken only, with no number. Say "tests written from the code", never "the same model".
- On 24, Böckeler's TDD trial is one small greenfield study: one data point, never a verdict. Its date rests on her series index only.
- On 26, confirm that "run the nightly load twice and compare" doesn't preview a hidden checkpoint. If it does, keep only "never below zero" as the property.
- On 27, both review findings are invented. Use a real overreach example from your own work if you have one.
- On 28, the struck sentence "Writing got cheap, checking didn't" appears only here.

### C · How much to hand over (slides 29–34)
- On 30, the Anthropic trial is measured: 52 mostly junior engineers, 50% against 67% on a quiz, about two minutes faster and not significant. Say it's small, one library, a chat assistant, and published by the model provider itself. Say "patterns", never "everyone who delegated".
- The dark factory (30) is Shapiro's term and his anecdote: a handful of people, in teams of fewer than five. It is defined once, here.
- On 31, read back the room's counts from the whiteboard. DORA 2025 covers AI tools in general and shows a link, not a cause.
- On 32, take two answers before you click.
- On 33, the field debuts. Risk is never an axis: it is held constant and handed to question 4. No lanes, no borders, no dials.
- On 34, the risk tiers are in the notes for questions only. Confirm the post's domain (claude.dev) before you name it aloud.

### S · Spec-driven development (slides 35–40)
- On 36, the non-functional row reads "Ready by: 07:00". It is invented, chosen to pair with the alert's 07:00: confirm it, or replace it with one of your own. The alert's check "skip one load in staging" is invented: confirm you want it on the slide.
- On 37, tool placements are "as of October 2025", never "today". Tessl is a 2025 example only.
- On 38, Scott Logic is one author and one app. Say "several times more markdown than code" and "much faster", never the exact figures. Don't quote "3.5 hours" unless you say it's the post's own total. The ETH Zurich study is about instruction files, so it stays a spoken aside. Thoughtworks put it at Assess "in November 2025", never "today".
- 39 is our view, an opinion and not a study. It joins 24 and 25; say "you've seen this". Farley's quote comes from his DevCon 2026 transcript.
- On 40, check that you agree with where "examples that run" sits and with the shading. It reuses 33's field in grey; only "examples that run" is in colour.

### Close Part 1 (slides 41–42)
- On 41, the sentence of the day appears for the first time, on the last click.
- 42 is the pair moment: 3 minutes, one change of their own on the field, then the four questions. The Zending changes are spares. Take two answers. Tell them to keep the card: it comes back on 60.
- The teaser says "same tests". That rests on the dry run's 84 of 86, which may be stale; confirm it.
- People open their Codespace at the end of 42 so it builds during the break. Know where they find the link and how long the build takes.

### The exercise (slides 43–48)
- 43 zooms the change map into the inner loop. The outer loop stays grey today.
- 44 pays off the plant from 13: the failed load came from 38 depot databases changed by hand from a wiki page. Click 5 is for people who have never written a migration: keep the two words apart (the migration is the file, the migration tool is what they build) and show the same file skipping Mechelen and fixing Hasselt.
- On 45, A and B are shown without saying who wrote which. Keep it that way until 57. They come from our dry run, one run each: examples, not statistics.
- On 46, erosion comes from SlopCodeBench (measured, 2026). The 77% is spoken only. It's a signal, never read alone: low erosion can still miss half the spec. Say "too large to work on", never "too tangled to change safely". Confirm who wrote `scb-check` before you say it.
- On 47, the board, hidden tests and churn. Give churn its one-line definition only (lines added and removed since the last checkpoint); the rule comes on 52 and the full reading on 56. Farley's held-back tests are paraphrased, never "in his own practice".
- On 48, read the table row by row: what each one types, who decides the design, what checks it, where you see it. The line people miss: Wout runs live next to them, Bram is a recording from our dry run that only shows up in the debrief. The field comes last as the summary; Wout, Bram and You are three points on it, not lanes. Bram's row carries the grey chip "no human review". Write the room's bets on the whiteboard; the debrief opens with them.
- Tell the story, don't read it. Wout is the friendly antagonist: he's not wrong that the ticket is fast, and the debrief should be fair to him.

### Setup and your loop (slides 49–50)
- Setup is 12 minutes if people started the Codespace at 42. If they didn't, it needs its full 15.
- Walk the room. Two terminals, both at the repo root: the course skills and the guard only load from there. `make doctor` is the gate: nobody runs `make start` until it says *Model access works*. Make sure everyone starts `make oneshot` right after `make start`, so Wout's results are ready when they score.
- One habit for the whole exercise: a fresh agent session for every checkpoint.
- On 50, the loop has four steps, and each leaves something to check: explain (three answers), grill (decisions in `docs/adr` and a glossary), implement (green `make check`, then reviewers with a clean desk), retro (a better desk). If a step leaves nothing, it was skipped.
- Click 5 adds what each step asks of you, and the line that matters most: said yes to everything? Then the agent made every decision. A tester did exactly that, so say it out loud.

### Checkpoints 1–3 (slides 51, 53, 54)
Each checkpoint opens with its slide: a REMEMBER line, one question from the checklist (Q1, Q2, Q3), the task as the routine in terminal 1, with your part next to each command. Short on time? Skip `@retro`, never the grilling. `make start` and `make next` also drop the act into `exercise/db/specs/act_N.md` next to the spec; tell people to read the act first.

| Act | What participants feel | What to watch for while walking around |
|---|---|---|
| **1** · Thirty-eight databases | Easy, the agent gets there fast | People skipping grilling, or saying yes to every recommendation. Ask which one they changed, then: "where does the next operation go?" If the answer is "in `run()`", they'll feel it in act 2. |
| **2** · The column is there, the data isn't | The spec changes under them | Agents bolting three new branches onto checkpoint 1's structure. Nudge: ask the agent to explain your own code first. Check that people revert once before they accept green: slide 53 asks for it. |
| **3** · Parcels that belong to no route | Constraints, table rebuilds | People skipping the review because they're short on time. This is the checkpoint where the review finds things: push them to let the reviewer *probe* a real database. |

- Slide 53 has a placeholder for one line on what the empty column costs Zending. Fill it in from `act_2.md`.
- The lessons step up: 53's REMEMBER is "A check only counts if it can fail" (revert once, then let the hook run it); 54 adds "The author doesn't get the last word on done", and its new habit is triaging REVIEW.md line by line, not only running the review.
- Confirm slide 54's "212 invoiced parcels pointing at routes that don't exist" against the current `act_3.md`.

If someone falls far behind, let them skip to `make score` and `make next` with whatever they have: the board still works, and the debrief is about the comparison, not completion.

### The first score (slide 52)
Two or three people read their row next to Wout's, left to right: hidden tests first, then erosion and churn, which is what the next person inherits. In our dry run both rows tied on hidden tests here; confirm that still holds. The question that matters: which decisions did you make, and which did the agent make for you without asking? Take two answers, then ask for hands: who changed at least one grilling recommendation? Click 2 shows why it matters. Then the second half of the sentence: "checks itself" means a check that runs without you, not the agent's say-so. End on "Could your tests ever fail?": checkpoint 2 answers it.

### The explain test (slide 55)
Eight minutes. Pairs: each person turns their screen to their neighbour and explains their own code with the agent closed. The neighbour asks three questions: how is it structured, what happens with one edge case, where would checkpoint 4 land. Then the same for Wout's code, in the oneshot folder for their track (`oneshot/db/checkpoint_3/` on the db track). Ask them to note roughly how many seconds each answer takes: you ask for the times on 56.

### Debrief (slides 56–59)
1. **Start with the room** (56, about 3 minutes). The bets on the whiteboard, and "where do you think you were wrong?". Then the explain-test times for their own code and Wout's. Be honest: you always know your own code best, so this shows how much you still carry in your head, not that your code is easier to take over. Then the live board, left to right: hidden tests, erosion, churn. Churn isn't lower-is-better: a big rewrite with low erosion means the code bent to fit the new requirement, a small diff with rising erosion means it was bolted on. Read it next to erosion.
2. **Who wrote A and B** (57). Both pass 84 of 86 hidden tests: a tie on the tests. A was Wout's dry run, erosion 0.82. B was Bram's run, erosion 0.23. Then the fair question: is it the steps or the instruction file? Wout's run with Bram's AGENTS.md scored 0.66. The instruction file helps; the steps and the checks do the rest. The 0.66 is spoken, not on the slide.
3. **The bug only the reviewer found** (58). The fresh reviewer in Bram's run probed the tool and found foreign keys switched off for the whole migration: an orphaned row, exit code 0, and no hidden test caught it. The Swiss cheese comes back at 18's size: two thin slices between write and check, the hidden tests let it through, the fresh review stopped it, and the team's review and CI still sit behind both. Still 84 of 86 after the fix.
4. **Be fair to Wout** (59). One run per way of working, on one model and one track: a test or two is noise. Bram's run cost about six times more and took about eight times as long, at API prices. No person reviewed it, and Bram's own time isn't in that cost. Wout's run was fast and the next person pays; Bram's paid up front. Read the numbers as signals, and measure at work too.

All dry-run numbers may be stale since Wout got a better prompt (84 of 86; erosion 0.82, 0.66, 0.23; about 6x the cost and 8x the time). Re-read `RESULTS.md` before the session. The README's "about 5 minutes per checkpoint" for Wout's agent doesn't match the cost line's "about three minutes" for three checkpoints; confirm which holds.

If the room's results contradict the dry run (it happens with one run per person), say so. Ask what was different: model, steps skipped. The board records the harness and model per row.

### Close (slides 60–62)
- On 60, back on the map: three things the exercise added (decisions written down at checkpoint 1, a test you've seen fail at checkpoint 2, a fresh review you triaged at checkpoint 3), then the Swiss cheese with two extra slices in front of the team's review and CI, not instead of them. Then the card from 42 and the four questions, 3 minutes in pairs. A yes on Q1 moves the card up, on Q2 or Q3 right; Q4 doesn't move it, it sets how far along the card must be. Take two answers.
- On 61, three things for Monday (the four questions, a test you've seen fail in a hook, a fresh review), then the stair from slide 2 with the cue "Pick one step up": one step up, just one. The notes call the hook line the second half of the sentence.
- On 62, the sentence of the day, and the capstone as the way to the full loop. Fill in what the capstone is, when and how it runs, and confirm its name.

---

## Fair scoring

The board only means something if no agent saw a later checkpoint or a hidden test. A guard hook blocks that in Claude Code, and `make score` flags any row where it got through anyway ("⚠ unguarded or saw a later checkpoint"). If a row carries that flag, leave it out of the debrief. How it works and its limits: [docs/hidden-material.md](../docs/hidden-material.md).

## When something breaks

| Problem | Fix |
|---|---|
| `make doctor` says no answer | Without a key: log in again (OpenCode `/connect`, Claude Code `/login`). With a key: check `echo $OPENROUTER_API_KEY` in that terminal; a key added after the Codespace started needs a new terminal. Still stuck: give them a spare OpenRouter key. |
| Claude Code ignores the OpenRouter key | A personal `~/.claude/settings.json` with its own `ANTHROPIC_BASE_URL` overrides it. Only happens outside the Codespace. Use OpenCode, or remove that setting. |
| Codespace won't start | Run locally: Python 3.12, `uv`, `npm i -g opencode-ai`, clone the repo, same `make` commands. Or pair the person up. |
| `make start`: the course key doesn't open the hidden material | Check for typos and spaces; the key is case-sensitive. Still stuck: copy `~/.cache/agentic-sdlc/problems` from a working machine. |
| `make start`: `openssl` is not installed | Only outside the Codespace: install OpenSSL, or copy `~/.cache/agentic-sdlc/problems` from a working machine. |
| An old cache has no story acts | `rm -rf ~/.cache/agentic-sdlc/problems` and rerun `make next`. |
| The one-shot fails or hangs | `tail .course/oneshot-db.log`. Restart with `make oneshot`. If model access is the problem, skip it for that person: the debrief uses the room's board and our dry run. |
| Someone wants to start over | `make reset TRACK=db` (the board keeps its rows). |
| Model or rate limits mid-session | Switch model with `MODEL=...` on the next `make score` row and carry on; the board records the change. |

---

## After the session

Ask participants to keep their Codespace for a week if they want to try the stretch acts (rollback, dependencies) or the ETL track. Revoke the OpenRouter keys after that.

---

## Handout material

Kept off the slides to keep the day short. Use it for questions, or send it afterwards.

**Our dry run**
- Branch `dry-run/oneshot-vs-workflow`, runs of 2026-11-05 and the control run of 2026-11-06. One run per way of working: a direction, not a measurement. The numbers may be stale since Wout got a better prompt.
- Churn, from the dry run (how to read churn is on slide 56). The ticket added 100 lines and removed 1 at checkpoint 2, then added 271 and removed 1 at checkpoint 3. The workshop removed 15 lines at checkpoint 2 and 202 at checkpoint 3. Source: dry-run `results-table.md`.

**After the exercise**
- Act 5, three teams, one schema: three teams now write migrations into the same folder. In Kortrijk two of them ran in the wrong order and the depot was stuck for 20 minutes.
- Bram's answer is a pipeline: migrations arrive as pull requests, the tool's validate command checks the folder in CI before anything reaches a depot, and a person reviews each pull request. That is the outer loop of slide 17, and the workshop going company-wide.

**Going further, evidence**
- SlopCodeBench ([arXiv 2603.24755](https://arxiv.org/abs/2603.24755v2)): erosion rises in 77% of runs; the best model fully solves 14.8% of checkpoints.
- The Anthropic study on AI assistance and learning to code, 29 January 2026 ([post](https://www.anthropic.com/research/AI-assistance-coding-skills), [paper](https://arxiv.org/pdf/2601.20245)).
- Böckeler, [TDD in the agent loop](https://martinfowler.com/articles/exploring-gen-ai/tdd-in-the-agent-loop.html) (2026): one small greenfield study.
- Zhao, Zhou, Cohen, [tests written from buggy code tend to confirm it](https://arxiv.org/abs/2607.22883) (Jul 2026).
- Gloaguen et al., [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988) (ETH Zurich, 2026): more context costs more and doesn't buy more.
- DORA 2025 (23 Sep 2025): AI is "a mirror and a multiplier" of the organisation around it ([report](https://dora.dev/research/2025/dora-report/)).
- EvilGenie (arXiv 2511.21654, Nov 2025): measured test gaming by coding agents. METR on [reward hacking](https://metr.org/blog/2025-06-05-recent-reward-hacking/), 5 June 2025.

**Going further, practice**
- Anthropic, [Claude Code best practices](https://code.claude.com/docs/en/best-practices): the agent's desk, the interview, hooks, the fresh reviewer.
- Willison, [Your job is to deliver code you have proven to work](https://simonwillison.net/2025/Dec/18/code-proven-to-work/) (Dec 2025): the revert test.
- Vaccari, [Tests as data](https://martinfowler.com/articles/tests-as-data.html) (Nov 2026), and Kent Beck on agents deleting tests ([newsletter](https://newsletter.kentbeck.com/p/genie-wants-to-leap), May 2025).
- Storey, [cognitive debt](https://arxiv.org/abs/2603.22106) (2026), and Shapiro, [the five levels to the dark factory](https://www.danshapiro.com/blog/2026/01/the-five-levels-from-spicy-autocomplete-to-the-software-factory/) (Jan 2026, his anecdote).
- Böckeler, [Understanding spec-driven development](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html) (Oct 2025), and Eberhardt, [Putting Spec Kit through its paces](https://blog.scottlogic.com/2025/11/26/putting-spec-kit-through-its-paces-radical-idea-or-reinvented-waterfall.html) (Nov 2025, one author, one app).
- Fowler, [Given When Then](https://martinfowler.com/bliki/GivenWhenThen.html), and Farley's [DevCon 2026 talk transcript](https://tessl.io/registry/ainativedev/aidevcon-2026-ldn/files/talk-farley-vibe-coding-best-we-can-do/transcript.md) on executable specifications.
- The Claude Code team's [risk-tiered review](https://claude.dev/blog/solving-code-review-at-anthropic/) (Oct 2026, their own report; confirm the domain before sharing).
- Böckeler, [harness engineering for coding agent users](https://martinfowler.com/articles/harness-engineering.html) (rules in code, not in the prompt). Stripe Minions parts 1 and 2 (Feb 2026, their own report). Spotify's background coding agent (Nov and Dec 2025, their own report).
- Anthropic's C compiler post (5 Feb 2026, their own report): "the task verifier is nearly perfect, otherwise Claude will solve the wrong problem". Anthropic docs on sandbox environments.
- Checking the data (slide 26): [dbt-audit-helper](https://github.com/dbt-labs/dbt-audit-helper) for a row-by-row data diff, and the [Airflow best practices](https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html) for a load that gives the same result on every re-run.
- [Matt Pocock's skills](https://github.com/mattpocock/skills), which the exercise's loop builds on.

**Incidents, as the people's own accounts**
- PocketOS (April 2026; [the host's post](https://blog.railway.com/p/your-ai-wants-to-nuke-your-database)), DataTalks.Club (26 Feb 2026, restored from a snapshot about a day later), Replit and SaaStr (July 2025).
