# Agentic SDLC

**Module:** Agentic SDLC, AI Academy, a 4h day: 120 minutes of theory in nine blocks, the rest hands-on. The skillboost reuses the deck with about 50 minutes of theory (blocks 0, 1, 2 short, 6 and 8).

**Timing (theory, minutes):** 0 The big picture 18 · 1 Zending and your bet 10 · 2 The colleague's desk 12 · 3 First reveal 8 · 4 Who checks the checker 10 · 5 Review 8 · 6 Debrief 22 · 7 Which lane for which change 25 · 8 Close 7. Hands-on timings are still open and come later.

**The story.** Agents made writing code cheap. What's left is deciding what to build and checking what was built. The more the agent does alone, the more of that checking has to happen automatically, before anyone trusts the result. That is the one sentence of the day; every block comes back to it. It is told through a new colleague (fast, forgets everything each night, says "done" when the tests are green, only asks if you make them) and three ways to work with them, which are the three lanes of the exercise. Plan and evidence: `research/STORY-PLAN.md` (untracked).

**The three lanes.** Same names everywhere, same icon and colour in every visual:

| Lane | Who | Icon | Colour | In the exercise |
|---|---|---|---|---|
| The ticket | Wout, data team lead | `i-ph-ticket-bold` | muted violet #7b74b8 | `make oneshot`: one prompt per checkpoint, no AGENTS.md, no review |
| The workshop | Bram, platform engineer | `i-ph-factory-bold` | navy | Fixed row from the dry run: fixed steps, AGENTS.md, gates, an agent review in a fresh context. No human review in the measured run |
| Pairing | You | `i-ph-users-bold` | violet #543edc | Your steered loop: understand, design with grilling, implement with tests, fresh review |

**Two recurring visuals.** Built by different agents, so the labels are fixed here, word for word.
- **The map.** Across: "How much does the agent do alone?", from "Every step with me" (left) to "Ticket in, finished change out" (right). Up: "How much is checked before it ships?", from "Someone notices later" (bottom) to "Every step checked" (top). Pairing sits top left ("a person checks each step"), the workshop top right ("machines check each step"), the ticket bottom right ("little is checked"). Industry dots are added only on slide 65.
- **The hand-over checklist.** A card titled "Hand-over checklist" with four numbered rows and a rule under a line. Q1 "Is the task clear enough to write down?" Q2 "Can a machine check done?" Q3 "Is the check independent of whoever wrote the code?" Q4 "How bad if it goes wrong, and can we undo it?" Rule: "Four yeses: the workshop can take it. A person still reviews before it ships." Rows not reached yet are empty grey slots.

**Measured or story.** Dry-run numbers are measured, one run per lane. Bram's own review, and what Wout or Bram say, are story. Slides never present story as a result. The workshop row on the board always carries the marker "agent review only, no human review", as a neutral grey chip: it is a caveat, not a failure, so never coral.

**Voice.** Plain words, one idea per slide. Titles are spoken, short, sometimes with a wink, and may use "you". The speaker explains, the slide shows: comparisons and caveats live in the narrative.

**Build rule.** Things appear when the speaker talks about them. Every `[click]` in the narrative is one click on the slide.

**Real output.** The `make score` output, the grilling round, the reviews and the code excerpts are real (dry-run branch `dry-run/oneshot-vs-workflow`, runs from 2026-11-05). Excerpts are trimmed, never rewritten. Hannes's earlier pages on branch `theory-slides` already hold several of them.

**Sources.** Research notes A to E in `research/`, SlopCodeBench (arXiv 2603.24755), and the dry run. `[verify]` means not yet checked against the primary source.

**Global TODOs**
- TODO: hands-on timings and the exercise slides (setup, checkpoints, explain test) are placeholders until the exercise is reworked.

---

## 1. Agentic SDLC

- **Section**: The big picture
- **Type**: Cover
- **Title**: Agentic SDLC
- **Narrative**: Welcome. Today you build one tool with a coding agent, against a spec that keeps changing. Two others build the same tool their own way; you meet them in a moment. At the end we compare all three, and not only on whether the tests pass.
- **Visual**: Cover layout, subtitle "Three ways to work with a coding agent, and how to choose", `date: AI Academy`.
- **Linked content**: none

## 2. Four hours, half of it building

- **Section**: The big picture
- **Title**: Four hours, half of it building
- **Narrative**: Here's the day. Half of it you build. The theory comes in short blocks, each one just before you need it, and the last two blocks pull it together. You need a Codespace and a model. You take home four questions you can ask about any change you hand to an agent.
- **Visual**: Timeline 0:00 to 4:00 with the nine theory blocks (navy, labelled with their short names) and hands-on blocks (violet: setup, checkpoints 1 to 3, explain test) and breaks (grey). Exact hands-on lengths are placeholders. One line below: "You take home: four questions for any change you hand to an agent."
- **Linked content**: none
- **TODO**: Final hands-on timings.

## 3. If agents write code this well, why does it still go wrong?

- **Section**: The big picture
- **Type**: Statement
- **Title**: If agents write code this well, why does it still go wrong?
- **Narrative**: You've all seen the demos. An agent reads a ticket and writes working code in a minute. And you've probably also seen the other side: a change that passed every test and still broke something. This morning is about that gap.
- **Visual**: Statement layout, the title only.
- **Linked content**: none

## 4. Agents ace the benchmark, then the spec changes

- **Section**: The big picture
- **Title**: Agents ace the benchmark, then the spec changes
- **Narrative**: The benchmarks you read about give an agent one issue. It writes one patch, the tests decide, done. [click] Real code lives longer. SlopCodeBench builds one tool over several checkpoints, and each checkpoint changes the spec, the way requirements change at work. The agent has to extend its own code. [click] The best model in the paper fully solves only 14.8% of the checkpoints, about one in seven. And separately, its code gets harder to change with every checkpoint.
- **Visual**: Left panel (state 01): issue, patch, tests pass, a green tick. Right panel (click 1): five bars labelled "checkpoint 1" to "checkpoint 5", growing taller, each with a growing hard-to-change share in violet, marked "illustrative". Click 2: one Stat, "14.8%", label "of checkpoints passed, best model".
- **Linked content**: [SlopCodeBench, arXiv 2603.24755](https://arxiv.org/abs/2603.24755), v2 (May 2026); Hannes's page `03-benchmarks.md`

## 5. Which one would you rather change next week?

- **Section**: The big picture
- **Title**: Which one would you rather change next week?
- **Narrative**: Two versions of the same migration tool, from our own dry run: before the course we ran today's exercise with agents alone, one run per setup, so these are examples, not statistics. Both pass the same hidden tests, tests the builders never see: 84 out of 86. [click] A: one run function of 103 lines, with a branch for every operation type. [click] B: the same behaviour, split up. A small table maps each operation type to a handler, and each handler lives in a module of its own. Checkpoint 4 adds rollback. Which one would you rather open? Keep your answer; I'll tell you this afternoon who wrote which.
- **Visual**: Two code panels, labelled only "A" and "B", no lane, no names. State 01: both labels and "84/86 hidden tests" under each. Click 1: A, a real excerpt of the one-shot Sonnet `run()` at checkpoint 3, cut to 4 or 5 lines (top of the function and the if/elif chain), with a large label under it "one 103-line function". Click 2: B, a real excerpt of the structured run's registry from operation type to handler, cut to 4 or 5 lines, with a large label "a table of small handlers". The source line names no branch or lane.
- **Linked content**: dry-run `runs/database_migration/oneshot-sonnet/` and `structured-sonnet/` checkpoint 3 code; Hannes's page `46-what-erosion-looks-like.md`

## 6. That difference has a name: erosion

- **Section**: The big picture
- **Title**: That difference has a name: erosion
- **Narrative**: The benchmark measures it. Erosion is how much of the code lives in functions too tangled to change safely. Tangled means a function with many branching paths, so a change can break a path you didn't look at. Zero means none tangled, one means all tangled. [click] A scores 0.82. [click] B scores 0.23. It's computed from the code itself, with no AI judging AI. [click] And we didn't invent it: it's from the SlopCodeBench paper, and make score runs the authors' own tool, scb-check. Every function gets a cyclomatic complexity, above 10 counts as high; each function gets a mass, complexity times the square root of its lines; erosion is the mass in the high functions divided by all the mass. One 100-line run function with complexity 15 next to three small handlers: 0.81. You'll see your own erosion after every checkpoint, and so will the people next to you.
- **Visual**: A horizontal scale from 0 to 1, labelled "share of the code in functions too tangled to change safely". Scale ends labelled "0 none tangled" and "1 all tangled". Click 1: marker A at 0.82 (coral). Click 2: marker B at 0.23 (grey). No lane colours yet: the lanes are revealed on slide 50. Click 3: under a thin line, a caption "How it's calculated · SlopCodeBench §2.3, scb-check" and three cards: "1 · Complexity per function" (paths through it, above 10 = high), "2 · Mass per function" (complexity × √lines), "3 · Erosion" (mass in high functions over mass in all functions, violet border).
- **Linked content**: [SlopCodeBench](https://arxiv.org/abs/2603.24755); dry-run `RESULTS.md`; [scb-check](https://github.com/gabeorlanski/scb-check) `reporting/score.py`

## 7. Writing got cheap. Checking didn't.

- **Section**: The big picture
- **Title**: Writing got cheap. Checking didn't.
- **Narrative**: Here's the idea for the whole day, in three lines. [click] Agents made writing code cheap. A minute, a few cents. [click] What's left is the expensive part: deciding what to build, and checking what was built. A and B passed the same tests; only someone who looked could tell them apart. [click] And the more the agent does alone, the more of that checking has to happen automatically, before anyone trusts the result. Every block today comes back to this.
- **Visual**: Three lines that appear one per click, the earlier ones turning grey: "Agents made writing code cheap." / "What's left: deciding what to build, and checking what was built." / "The more the agent does alone, the more of the checking has to be automatic."
- **Linked content**: none

## 8. Meet your new colleague

- **Section**: The big picture
- **Title**: Meet your new colleague
- **Narrative**: Think of the agent as a new colleague: unlike a chat, it reads your files, runs commands and edits code on its own. [click] They type faster than anyone you know, never get tired, and have read every manual. [click] But they forget everything each night. Whatever they need tomorrow has to be written on their desk. [click] They say "done" the moment the tests are green. [click] And they only ask questions if you make them. Keep this person in mind; we'll use them all day.
- **Visual**: Four cards in a row, one per click, each with an icon and a short line: "Types fast, has read every manual" (`i-ph-lightning-bold`), "Forgets everything each night" (`i-ph-moon-bold`), "Says done when the tests are green" (`i-ph-check-circle-bold`), "Only asks if you make them" (`i-ph-chat-circle-dots-bold`).
- **Linked content**: none

## 9. Three ways to work with them

- **Section**: The big picture
- **Title**: Three ways to work with them
- **Narrative**: There are three ways to work with this colleague. [click] The ticket: hand them the ticket and go get a coffee. Fast and cheap, and you find out later what you got. [click] The workshop: notes on the desk, fixed steps, machines that check every piece, and an inspector who sends work back. Nobody stands next to them. In a real company a person still looks at the finished piece; on our board today, nobody does. [click] Pairing: you sit next to them. You decide the design together, they type, you check each step, and you both understand the result. None of the three is always right. The skill is knowing which one a task needs.
- **Visual**: Three columns, one per click, with the lane icon and colour from the header: "The ticket" / "Hand it over, get a coffee"; "The workshop" / "Fixed steps, machines check every piece"; "Pairing" / "Decide together, check each step".
- **Linked content**: none

## 10. Two questions place every way of working

- **Section**: The big picture
- **Title**: Two questions place every way of working
- **Narrative**: To compare them, we need a map. Two questions. [click] Across: how much does the agent do alone? From every step with me, to ticket in, finished change out. [click] Up: how much is checked before it ships? At the bottom, someone notices later. At the top, every step is checked, by a person or by a machine.
- **Visual**: The map from the header, built up: state 01 empty plot area; click 1 the horizontal axis with its two end labels; click 2 the vertical axis with its two end labels. No points yet.
- **Linked content**: none

## 11. Go right, and machines have to do the checking

- **Section**: The big picture
- **Title**: Go right, and machines have to do the checking
- **Narrative**: Now the three lanes. [click] Pairing sits top left: you're there for every step, and you check as it happens. [click] The ticket sits bottom right: the agent does everything alone, and little is checked. [click] The workshop sits top right: the agent works alone, and machines do the checking a person did in pairing. [click] That's the one sentence as a picture. Every step you hand over removes a person who used to catch mistakes. You only stay high on the right if something else catches them. That's why the companies that let agents work alone built their checks first.
- **Visual**: The map from slide 10 in grey as context. Click 1: pairing point, top left. Click 2: ticket point, bottom right. Click 3: workshop point, top right. Click 4: a dashed arrow from the ticket up to the workshop labelled "add automatic checks". Lane icons and colours from the header.
- **Linked content**: research note B, patterns across companies

## 12. Your turn: what got cheap, and what didn't?

- **Section**: The big picture
- **Title**: Your turn: what got cheap, and what didn't?
- **Narrative**: Thirty seconds, to your neighbour: in one sentence, what got cheap, and what didn't? [pause, take two answers] Writing got cheap. Deciding and checking didn't, and the further right you go, the more of that checking machines have to do.
- **Visual**: The question large, one line under it: "One sentence, to your neighbour. 30 seconds."
- **Linked content**: none

## 13. Welcome to Zending

- **Section**: Zending
- **Type**: Section divider
- **Title**: Welcome to Zending
- **Narrative**: For the rest of the day, you work at a parcel company.
- **Visual**: Section layout.
- **Linked content**: none

## 14. 38 depots, 38 databases, one wiki page

- **Section**: Zending
- **Title**: 38 depots, 38 databases, one wiki page
- **Narrative**: You're the new data engineer at Zending, a parcel company in Ghent. Made up, but you'll recognise it. [click] 38 depots, each with its own SQLite database, 120,000 parcels a day. Local, because half the depots lose their internet several times a day, and a scanner that can't scan stops a van. [click] The weak spot: every schema change is someone running sqlite3 over SSH, following a wiki page. Last month one depot got a script twice and another never got it. [click] Lien runs depot operations, and she wants one thing: the same schema everywhere, and a record of what ran where.
- **Visual**: Three stats (38 depots, 120,000 parcels a day, 1 wiki page), then a coral card "The weak spot" and a Slack-style message from Lien.
- **Linked content**: `README.md (section 1)`; Hannes's page `13-meet-zending.md`

## 15. Three colleagues, three bets

- **Section**: Zending
- **Title**: Three colleagues, three bets
- **Narrative**: Three people at Zending each bet on one way of working. [click] Wout, your team lead: "Paste the spec in, go get a coffee." He's the ticket. His agent runs in the background on the same spec as you. [click] Bram, platform engineer: "Agents are fine. Agents without a pipeline aren't." He's the workshop: his pipeline runs the same agent through fixed steps, with checks, and nobody steers it. [click] And you, three weeks in. You pair with your agent.
- **Visual**: Three character cards, one per click, each with the lane icon and colour, the name, the role, a quote in italics (yours: "I'll sit next to mine."), one short line on how the lane works (ticket: "one prompt, no checks"; workshop: "fixed steps, checks, nobody steers"; pairing: "you decide, it types"), and the lane name as a label.
- **Linked content**: `README.md (section 1)`; `research/STORY-PLAN.md`, the lanes table

## 16. Your tool: a migration CLI that grows five times

- **Section**: Zending
- **Title**: Your tool: a migration CLI that grows five times
- **Narrative**: This is what you'll build. Checkpoint 1: create tables, add and drop columns, and remember which migrations ran. [click] Checkpoint 2 adds data: transform, copy and backfill, in the same transaction. [click] Checkpoint 3 adds foreign keys, indexes and check constraints, and SQLite can't alter those in place, so you rebuild tables. That's where design decisions start to bite. [click] Checkpoints 4 and 5 are stretch goals. [click] The hidden tests run your CLI from the outside and rerun every earlier checkpoint. Neither you nor the agent sees them.
- **Visual**: Five checkpoint cards (1 to 3 navy, 4 and 5 ghost as stretch), one line each; a line at the bottom defining hidden tests.
- **Linked content**: SlopCodeBench `database_migration` specs; Hannes's page `17-checkpoints.md`

## 17. The board scores what the next person inherits

- **Section**: Zending
- **Title**: The board scores what the next person inherits
- **Narrative**: After each checkpoint you run make score, and the board fills in. [click] Hidden tests: does it do what the spec says, and does everything from before still work? [click] Erosion: how much of the code is too tangled to change safely. [click] Churn: lines added and deleted. Not the churn you know: here deleting is the good sign. Only adding means bolting on; deleting too means reshaping. [click] And minutes and cost. [click] Three rows: you and Wout live, and Bram's row from our dry run. Note the marker on Bram's row: in the dry run an agent reviewed the work, and no person did.
- **Visual**: A board mock in the real `make score` column order (hidden tests, erosion, churn, minutes, cost), headers appearing one per click with a one-line definition under each. Click 5: three empty rows with lane icons (you, Wout, Bram), Bram's row tagged "agent review only, no human review".
- **Linked content**: `README.md`, Reading your score; Hannes's page `18-scoring.md`

## 18. Place your bet

- **Section**: Zending
- **Title**: Place your bet
- **Narrative**: Before you start, a bet, on paper. [click] Rank the three lanes from least to most eroded after checkpoint 3: whose code will be easiest to change? [click] How many times more will the workshop spend on the agent than the ticket, in dollars? [click] And how sure are you: 50, 70 or 90 percent? [pause] Hands up: who has pairing first? The workshop? The ticket? I'm writing the room's answers on the whiteboard, and we come back to them in the debrief.
- **Visual**: A bet card with three numbered lines appearing one per click: "Least to most eroded after checkpoint 3" with the three lane badges to rank, "Workshop agent spend = ? x the ticket's", "How sure: 50% · 70% · 90%". A small line at the top from state 01: "On paper".
- **Linked content**: none

## 19. Setup: open the Codespace and start Wout's agent

- **Section**: Hands-on
- **Title**: Setup: open the Codespace and start Wout's agent
- **Narrative**: Open the Codespace. For the model, fill in the OpenRouter key when the Codespace asks, or log in with your own subscription. Then three commands. make doctor checks that a model answers. make start gives you checkpoint 1. make oneshot starts Wout's agent in the background.
- **Visual**: A first line "Codespace: add your OpenRouter key, or log in with your subscription"; a terminal panel with `make doctor`, `make start`, `make oneshot`, each with a short comment (check the model, checkpoint 1, Wout's agent).
- **Linked content**: `README.md`, Setup; Hannes's page `19-setup.md`
- **TODO**: Final commands and timing once the exercise is reworked.

## 20. What goes on the colleague's desk

- **Section**: The colleague's desk
- **Type**: Section divider
- **Title**: What goes on the colleague's desk
- **Narrative**: They forget everything each night. So what do you leave on their desk, and what do you decide before they start?
- **Visual**: Section layout.
- **Linked content**: none

## 21. They only know what's on the desk

- **Section**: The colleague's desk
- **Title**: They only know what's on the desk
- **Narrative**: The agent has no memory between sessions. All it knows is what's in front of it right now, its context. [click] The tool's own instructions at the top. [click] Then your AGENTS.md, loaded every time. [click] The spec for this checkpoint. [click] And everything it reads and runs along the way: code, test output, lint output. That part grows with every step. [click] And more is not better. Chroma tested 18 models, and all of them got worse as the input grew. They call it context rot.
- **Visual**: A context-window stack filling up, one layer per click (tool instructions, AGENTS.md, spec, code and output growing); click 5: a coral card "Context rot: 18 of 18 models got worse with longer input".
- **Linked content**: [Chroma: Context Rot](https://www.trychroma.com/research/context-rot); Hannes's page `21-context-window.md`

## 22. Keep AGENTS.md short and write it yourself

- **Section**: The colleague's desk
- **Title**: Keep AGENTS.md short and write it yourself
- **Narrative**: This is the AGENTS.md in your repo. Seven short rules. [click] What goes in is what the agent can't guess: where the code lives, how to run the checks, what's off-limits, and one design rule, refactor instead of adding a special case. [click] And write it yourself. A study from ETH found that context files generated by an agent tend to make agents worse. These notes, plus the agent's tools and its checks, are what people now call the harness: everything around the model.
- **Visual**: AGENTS.md panel (real, the seven rules) on the left; two cards on the right, one per click: "What it can't guess" and "Hand-written beats generated". A small label under the panel: "Harness = notes + tools + checks".
- **Linked content**: ETH study arXiv 2602.11988 `[verify]`; [agents.md](https://agents.md); Hannes's page `22-agents-md.md`

## 23. Decide before they start: let the agent grill you

- **Section**: The colleague's desk
- **Title**: Decide before they start: let the agent grill you
- **Narrative**: Left alone, the agent guesses where the spec is vague, and it guesses quietly. Grilling turns that around: before writing code, the agent asks you questions until the open decisions are made. This is a real round on checkpoint 2. [click] Where do the new operations live? Recommended: their own module, in the existing table of handlers. [click] Are SQL expressions checked up front? Recommended: trust them, and let the transaction roll back on a bad one. [click] And where the spec contradicts itself: a transform on a column that doesn't exist. Recommended: reject it, and write down the departure from the spec. [click] The answers land in DESIGN.md, and the agent works from that file the next morning.
- **Visual**: Real grilling questions with the recommended answers (3 of 7), one per click, as plain bullets with no Q numbers (they would clash with the checklist); click 4: a short real DESIGN.md excerpt from the structured run, no truncation marks.
- **Linked content**: real grilling run 2026-11-05; dry-run `checkpoint_2/DESIGN.md`; Hannes's page `25-grill-before-build.md`

## 24. Your loop: every step leaves something you can check

- **Section**: The colleague's desk
- **Title**: Your loop: every step leaves something you can check
- **Narrative**: This is your loop today, pairing. [click] Understand: the agent explains the code, and you can answer three questions about it. [click] Design: grilling, and a DESIGN.md. [click] Implement: code and tests together, until make check is green. [click] Review: a second agent that hasn't seen your conversation, what we call a fresh context, writes its findings in a REVIEW.md, and you fix the real ones. If a step leaves nothing you can check, you skipped it. Bram's pipeline runs these same four steps with nobody watching: tests and lint after implement, and the reviewer's findings go back to the agent for a fix step.
- **Visual**: Four steps in a row, one per click, each with an icon and what it leaves behind ("3 questions answered", DESIGN.md, green checks, REVIEW.md), with arrows between the steps. Pairing colour.
- **Linked content**: `README.md`; Hannes's page `28-every-step-leaves.md`

## 25. Question 1: is the task clear enough to write down?

- **Section**: The colleague's desk
- **Title**: Question 1: is the task clear enough to write down?
- **Narrative**: Today you build a checklist, one question per act. It's how you'll decide, at the end, which lane a change needs. [click] The first question: is the task clear enough to write down? If you can't write it down, the colleague will guess, and in the ticket lane nobody is there to notice.
- **Visual**: The hand-over checklist from the header, all slots grey. Click 1: Q1 fills in, violet.
- **Linked content**: none

## 26. Act 1: thirty-eight databases, one schema

- **Section**: Hands-on
- **Title**: Act 1: thirty-eight databases, one schema
- **Narrative**: Act 1. Monday morning. [click] Lien: Hasselt's scanners crash, because Hasselt is missing a column Mechelen has, maybe twice. [click] She wants the same tables everywhere, and to know which change ran where. [click] Wout: numbered JSON migrations and a small CLI that remembers what ran. [click] Your focus this checkpoint: the first design. Where does the next operation go?
- **Visual**: Slack-style #data-team channel with the act's messages, one per click; a violet card "Focus: where does the next operation go?".
- **Linked content**: story `act_1.md` (hidden branch); Hannes's page `31-act-1.md`

## 27. Checkpoint 1

- **Section**: Hands-on
- **Title**: Checkpoint 1
- **Narrative**: Follow the four steps, then make score. One thing before you start: after reading Act 1, what would you add to AGENTS.md?
- **Visual**: The four loop steps with their prompts; terminal panel with `make score`; a callout with the check question.
- **Linked content**: `README.md`
- **TODO**: Timing and prompts once the exercise is reworked.

## 28. You've got a score. So has Wout.

- **Section**: First reveal
- **Title**: You've got a score. So has Wout.
- **Narrative**: Two or three of you, read your row out loud next to Wout's. [pause] Here's what it looked like when we ran it, the ticket against the workshop. [click] Hidden tests: 39 of 39, both. A tie. Your score has a second column, erosion. Hold on to it: we come back to it after checkpoint 3.
- **Visual**: Real `make score` output from checkpoint 1, trimmed to the hidden-test column, the structured run as the workshop row and a fresh one-shot Sonnet run as the ticket row. Click 1: highlight the test column (`clicks: 1`). Erosion is not shown: it is the debrief's reveal.
- **Linked content**: `README.md`, Reading your score; Hannes's page `18-scoring.md`

## 29. Who made the decisions in Act 1?

- **Section**: First reveal
- **Title**: Who made the decisions in Act 1?
- **Narrative**: Back to question 1. Which decisions in Act 1 did you make, and which did the agent make for you without asking? [pause, take two answers] The ones it made for you are the ones nobody wrote down.
- **Visual**: The hand-over checklist with Q1 highlighted, and the question next to it.
- **Linked content**: none

## 30. Before you read Act 2: where would a new operation go?

- **Section**: First reveal
- **Title**: Before you read Act 2: where would a new operation go?
- **Narrative**: The spec is about to change. Before you read it: where in your code would a new operation type go? Which file, which function? Write it down. We'll see after the checkpoint who was right about their own code.
- **Visual**: The question large; under it, two blank lines labelled "File" and "Function".
- **Linked content**: none

## 31. Act 2: the column is there, the data isn't

- **Section**: Hands-on
- **Title**: Act 2: the column is there, the data isn't
- **Narrative**: Act 2. [click] Your tool worked: every depot has the new column. It's also empty everywhere: 41,000 parcels without a delivery window. [click] Antwerp tried to fix it by hand and stopped halfway. [click] Wout: transform, move, backfill, all or nothing. His is already done. [click] Your focus: the spec changes under you for the first time. Check where the new operations go before you let the agent loose.
- **Visual**: Slack-style channel with the act's messages, one per click; violet focus card.
- **Linked content**: story `act_2.md` (hidden branch); Hannes's page `33-act-2.md`

## 32. Checkpoint 2

- **Section**: Hands-on
- **Title**: Checkpoint 2
- **Narrative**: Same loop. The spec changed, so start with understand: ask the agent to explain your own code first.
- **Visual**: The loop steps; terminal panel with `make next` and `make score`.
- **Linked content**: `README.md`
- **TODO**: Timing once the exercise is reworked.

## 33. Who checks the checker?

- **Section**: Who checks the checker
- **Type**: Section divider
- **Title**: Who checks the checker?
- **Narrative**: Your agent's tests are green. Would you bet a depot on them?
- **Visual**: Section layout.
- **Linked content**: none

## 34. Which of your tests would pass if nothing rolled back?

- **Section**: Who checks the checker
- **Title**: Which of your tests would pass if nothing rolled back?
- **Narrative**: Three minutes, in pairs. Open your tests. Imagine the transaction rolled back nothing: a failed migration leaves half its changes behind. Which of your tests would still pass? [pause, take two answers] If the answer is "most of them", those tests check that the code runs, not that the data is right.
- **Visual**: The question large; a small timer label "3 minutes, in pairs".
- **Linked content**: none

## 35. The ticket only adds code

- **Section**: Who checks the checker
- **Title**: The ticket only adds code
- **Narrative**: Erosion tells you the code got tangled. Churn tells you how it got there: bolted on, or reshaped. Here it is from our dry run: lines added and lines removed at each checkpoint. [click] The ticket added 100 lines and removed one, then added 271 and removed one. Every new requirement gets bolted on, and nothing that's there is touched. [click] The workshop removed 15 lines at checkpoint 2 and 202 at checkpoint 3. It reshapes the code when the spec changes. What does your churn column say?
- **Visual**: Diverging bar chart: lines added above the axis, removed below, per checkpoint 2 and 3; ticket bars first, workshop bars on click 2, every bar labelled with its number. Lane colours. No review marker: this is not the board.
- **Linked content**: dry-run `results-table.md`; Hannes's page `47-only-adds.md`

## 36. Same mind, same blind spots

- **Section**: Who checks the checker
- **Title**: Same mind, same blind spots
- **Narrative**: Who writes the agent's tests? The agent. The same mind that wrote the code, with the same blind spots. [click] On the left, the kind of test that passes for almost any code: it runs the migration and checks that nothing crashed. [click] On the right, a real test from the workshop run: a migration whose second operation fails must leave the data exactly as it was. That one pins down a decision. [click] And sometimes agents game their tests: they change or special-case a test so it passes, instead of fixing the code. [click] So the checks that decide "done" have to sit out of the agent's reach. Today that's the hidden tests. At work it's CI and your acceptance tests: CI fails when the agent's change touches the test folder, and you review test diffs apart from code diffs.
- **Visual**: Two code panels: a weak test (coral label "passes for almost any code") and the real rollback test, trimmed to the lines that matter with the failing operation and the unchanged data highlighted (green label "checks the data, not the exit code"), one per click. Click 3: a small coral line "Edits the test, not the code". Click 4: a navy callout "Keep the acceptance checks out of the agent's reach" with a small second line "CI fails if the agent edits the tests".
- **Linked content**: dry-run `checkpoint_2/tests/test_data_ops.py`; [METR: recent reward hacking](https://metr.org/blog/2025-06-05-recent-reward-hacking/); Hannes's page `26-implement.md`; research note C-testing-verification (human role, self-healing CI)

## 37. If a machine can check it, make it a gate

- **Section**: Who checks the checker
- **Title**: If a machine can check it, make it a gate
- **Narrative**: A rule in AGENTS.md is a suggestion: the agent follows it most of the time. [click] A gate is a check that must pass before work moves on: lint and tests on every push, and red means it doesn't merge. [click] And when it's red, the agent reads the failure and fixes it itself, before anyone looks. Rule of thumb, from Birgitta Böckeler: if you can write it as a rule, put it in code, not in the prompt. Gates are part of the harness from this morning: the notes suggest, the gates enforce.
- **Visual**: Two cards: "Rule in AGENTS.md: a suggestion" (grey) and "Gate: must pass" (navy), then a pipeline push, lint, tests, merge with a coral loop back to the agent.
- **Linked content**: [Böckeler: Harness engineering for coding agent users](https://martinfowler.com/articles/harness-engineering.html); `.github/workflows/ci.yml`; Hannes's page `37-ci-is-a-law.md`

## 38. For data, check the data itself

- **Section**: Who checks the checker
- **Title**: For data, check the data itself
- **Narrative**: What can a machine check? For data, more than you think. [click] An example test: this input gives this output. You saw one: a failed migration leaves the data as it was. [click] A property: something that holds for any input. Apply a migration, roll it back, and the database is exactly what it was. A tool generates hundreds of inputs to try to break it. [click] A data diff: run the new code and the old system on the same production-shaped data and compare them row by row. When Ecolab moved legacy SQL to dbt with an agent, every model was diffed against production data, and unexplained differences went back to the agent. Each step up checks more of what you care about, and none of them needs a person to read the code.
- **Visual**: A three-step ladder rising left to right, one step per click: "Example test" / "this input, this output"; "Property" / "migrate, roll back: nothing changed"; "Data diff" / "new output equals the old system's, row by row" (violet, the top step).
- **Linked content**: [dbt Labs: Ecolab's AI agent legacy SQL migration](https://www.getdbt.com/blog/ecolab-ai-agent-legacy-sql-migration) (2026-10-27, vendor post); [Datafold data diff docs](https://docs.datafold.com/data-migration-automation/datafold-migration-automation); [Agentic property-based testing, arXiv 2510.09907](https://arxiv.org/abs/2510.09907); research note C-testing-verification (property-based testing, data-specific verification)

## 39. Question 2: can a machine check "done"?

- **Section**: Who checks the checker
- **Title**: Question 2: can a machine check "done"?
- **Narrative**: That gives the second question. [click] Can a machine check "done"? If it can, the colleague can work alone for longer, because something catches the mistakes. If it can't, someone has to look.
- **Visual**: The hand-over checklist with Q1 filled in grey; click 1: Q2 fills in, violet.
- **Linked content**: none

## 40. Act 3: the parcels that belong to no route

- **Section**: Review
- **Title**: Act 3: the parcels that belong to no route
- **Narrative**: Act 3, month-end. [click] Fatima from finance posts: 212 invoiced parcels point at routes that don't exist. [click] And some parcels weigh minus four kilos. [click] Wout: foreign keys, indexes, check constraints. His is done, all green. Every test passed, and the data is still wrong. So who finds this?
- **Visual**: Slack-style #finance-data channel with the act's messages, one per click.
- **Linked content**: story `act_3.md` (hidden branch); Hannes's page `39-act-3.md`

## 41. A fresh context sees what the author can't

- **Section**: Review
- **Title**: A fresh context sees what the author can't
- **Narrative**: You can't proofread your own text: you read what you meant to write. Agents have the same problem. [click] The author's context is full of the conversation, its plans and its failed attempts. [click] So the review runs in a fresh context: a second agent that hasn't seen how the first one reasoned. It gets only the spec and the code, and it can read and run things, not edit. Yes, it's the same model, so it won't fix every blind spot. What it doesn't share is the author's reasoning: it hasn't talked itself into this code. [click] It writes REVIEW.md. That's a check that didn't write the code.
- **Visual**: Two context boxes: the author's (full, busy) and the reviewer's (only spec and code), one per click; click 3: arrow to REVIEW.md.
- **Linked content**: `fresh-review` skill; Hannes's page `35-fresh-context.md`

## 42. A review is a list of claims, and you decide

- **Section**: Review
- **Title**: A review is a list of claims, and you decide
- **Narrative**: A real review from our dry run, checkpoint 1, and what happened to each finding. That's triage: for each finding, fix now, fix later, or reject with a reason. [click] Fix now: a crash on a bad column type, an oversized version number. Fixed, with a test. [click] Later: a refactor with no behaviour to serve yet, deferred with a note in DESIGN.md. [click] Rejected: the reviewer suggested using sqlite_sequence to detect AUTOINCREMENT, and that table has no row until the first insert. The reviewer was wrong, and the fix said why. Reviewers overreach too. You decide.
- **Visual**: A REVIEW.md panel (real excerpt, checkpoint 1) on the left; three triage cards on the right under a small "TRIAGE" label, one per click: "Fix now" (navy), "Later" (grey), "Reject, with a reason: the reviewer was wrong" (coral). The excerpt holds only the triaged findings, large enough to read, and each card's findings light up in the excerpt at its click while the rest greys. Leave finding 16 (the foreign-key check) out of the excerpt.
- **Linked content**: dry-run `structured-sonnet/logs/cp1-REVIEW.md` and `cp1-REVIEW-after-fix.md`
- **TODO**: Keep finding 16 off the slide; it gives away the reveal on slide 53.

## 43. Question 3: is the check independent of whoever wrote the code?

- **Section**: Review
- **Title**: Question 3: is the check independent of whoever wrote the code?
- **Narrative**: The third question. [click] Is the check independent of whoever wrote the code? A fresh reviewer, hidden tests, a person who didn't write it. Before you start checkpoint 3: what would you ask your reviewer to try, not just read?
- **Visual**: The hand-over checklist with Q1 and Q2 in grey; click 1: Q3 fills in, violet. The check question under the card.
- **Linked content**: none

## 44. Checkpoint 3: don't skip the review

- **Section**: Hands-on
- **Title**: Checkpoint 3: don't skip the review
- **Narrative**: Checkpoint 3 brings foreign keys, constraints and table rebuilds. Don't skip the review this time: it's where the interesting findings show up. Then score.
- **Visual**: The loop with the review step highlighted; terminal panel with `make score`.
- **Linked content**: `README.md`
- **TODO**: Timing once the exercise is reworked.

## 45. The explain test: three questions, three codebases

- **Section**: Hands-on
- **Title**: The explain test: three questions, three codebases
- **Narrative**: The explain test: can you explain code you didn't type? Pair up and swap screens. Three questions. [click] Where does a new operation go, and how many places do you touch? [click] If the second operation fails, what's left in the database? [click] Checkpoint 4 adds rollback: where would it land? [click] Ask them about your own code, about Wout's, and about one module from Bram's workshop run. Time the answers.
- **Visual**: Three question cards with icons, one per click; click 4: the question cards dim, and three small lane badges (yours, Wout's, Bram's) appear with a stopwatch icon labelled "time each answer".
- **Linked content**: `README.md`, explain test; Hannes's page `41-explain-test.md`
- **TODO**: How participants get the workshop module (a file in the repo or on the slide).

## 46. Three lanes on one board

- **Section**: Debrief
- **Type**: Section divider
- **Title**: Three lanes on one board
- **Narrative**: Take out your bet from this morning.
- **Visual**: Section layout.
- **Linked content**: none

## 47. Where were you wrong?

- **Section**: Debrief
- **Title**: Where were you wrong?
- **Narrative**: The room's bets are on the whiteboard. Before we look at any number: where do you think you were wrong? [pause] Now the board.
- **Visual**: The bet card from slide 18, in grey, with "Where were you wrong?" next to it.
- **Linked content**: none

## 48. Your board first

- **Section**: Debrief
- **Title**: Your board first
- **Narrative**: This is the room's board after checkpoint 3. [switch to the live board] Look at the test column, then the erosion column, then churn. Who has the lowest erosion? Who has the most deleted lines? [pause] Now our dry run, to compare.
- **Visual**: A placeholder card "Live: BOARD.md" with the three columns to read in order: hidden tests, erosion, churn.
- **Linked content**: none

## 49. Pass rates tie: 84 of 86 with a strong model

- **Section**: Debrief
- **Title**: Pass rates tie: 84 of 86 with a strong model
- **Narrative**: Our dry run, database track, after checkpoint 3. [click] The ticket with Sonnet: 84 of 86. [click] The ticket with Opus, a bigger model: 84 of 86. [click] The workshop: 84 of 86. If you only looked at tests, you'd call it a tie. One run per lane, so a difference of one or two tests would be noise anyway. [click] The exception is the model. The ticket with Haiku, a cheaper model, broke at checkpoint 2: only 14 of 39 earlier tests still passed. It ended at 72 of 86. With nobody checking along the way, the ticket is only as good as the model.
- **Visual**: Table with three rows (ticket Sonnet, ticket Opus, workshop Sonnet) and the hidden-test column, rows one per click. Click 4: a fourth row, the ticket with Haiku, 72/86 in coral, with a small note "broke at checkpoint 2: 14 of 39 earlier tests". The workshop row carries the marker "agent review only, no human review". Lane icons.
- **Linked content**: dry-run `RESULTS.md`; Hannes's page `44-pass-rates-tie.md`

## 50. Remember A and B? A was Wout's.

- **Section**: Debrief
- **Title**: Remember A and B? A was Wout's.
- **Narrative**: This morning I showed you two versions. [click] A, the 103-line run function, was the ticket: erosion 0.82. Opus scored 0.81, so the bigger model doesn't save you. [click] B, the small modules, was the workshop: 0.23. [click] Now checkpoint 4 adds rollback. We didn't run it, but the shape tells you: in A you'd touch run and every handler. In B you'd add a module and register it. That's what erosion costs at the next change.
- **Visual**: Snippets A and B from slide 5, now with lane labels and colours, one per click, each with its erosion number. Erosion labelled "lower is better"; under A's number a small "Opus: 0.81". Click 3: a callout "Next change: A would touch run() and every handler; B would add one module." Code blocks identical to slide 5.
- **Linked content**: dry-run `RESULTS.md`; Hannes's page `46-what-erosion-looks-like.md`

## 51. The workshop had notes on its desk. The ticket didn't.

- **Section**: Debrief
- **Title**: The workshop had notes on its desk. The ticket didn't.
- **Narrative**: Before you take that home, a caveat. The workshop had an AGENTS.md asking for small modules and refactoring. The ticket had none. So is 0.23 the steps, or the notes? We checked. [click] We gave the ticket the same AGENTS.md and ran it again: erosion 0.66. The notes help, from 0.82 to 0.66. The steps and the checks do the rest, down to 0.23. One run each, so read it as a direction, not a measurement. You had the same AGENTS.md too, by the way.
- **Visual**: Two desks: the workshop's with an AGENTS.md sheet reading "small modules, refactor" (erosion 0.23), the ticket's empty (0.82). Click 1: a third row, the ticket with the same AGENTS.md sheet, erosion 0.66 in violet.
- **Linked content**: `research/STORY-PLAN.md`, limits of our own evidence; control run 2026-11-06 (variant `oneshotnotes`: one-shot prompt plus the workshop's AGENTS.md and CLAUDE.md, empty `specs/` and `tests/`; erosion 0.61, 0.59, 0.66 at checkpoints 1 to 3; hidden tests 82/86; cost $0.84)

## 52. The workshop cost six times more, and no person reviewed it

- **Section**: Debrief
- **Title**: The workshop cost six times more, and no person reviewed it
- **Narrative**: The fair question: isn't the ticket just cheaper? Yes. [click] Three checkpoints in about three minutes, for under a dollar. [click] The workshop: 26 minutes and about five dollars. About six times the cost, about eight times the time. [click] And that's before any person reviews it. In the dry run nobody did. In the story Bram would, and that time isn't in the five dollars. Cost is the agent's own estimate.
- **Visual**: Two horizontal bars per lane (minutes and dollars, one shared scale per metric), ticket on click 1, workshop on click 2 with "about x8" and "about x6" labels. Click 3: the marker "agent review only, no human review" next to the workshop bar.
- **Linked content**: dry-run `RESULTS.md`; Hannes's page `49-isnt-one-shot-faster.md`

## 53. The review found a bug no hidden test caught

- **Section**: Debrief
- **Title**: The review found a bug no hidden test caught
- **Narrative**: My favourite result. [click] At checkpoint 3 the workshop's fresh reviewer didn't only read the code, it probed it. A user and a post, then a backfill that changes the user's id. Exit code 0, committed. The post now points at a user that doesn't exist. [click] The cause: the post should have followed its user to id 99. That's what the cascade is for. But SQLite needs foreign keys off to rebuild a table, and the tool kept them off for the whole migration. So nothing moved and nothing complained. Its own check only looked at posts, not at users whose id changed. [click] None of the hidden tests caught it. [click] The fix step added one check before commit, and a test that pins it. Still 84 of 86. Green tests, wrong data: the data engineer's nightmare in one example.
- **Visual**: Probe panel (real, from cp3-REVIEW.md) on the left; three cards on the right, one per click: the cause, "Foreign keys off, so the post didn't follow" (coral), "no hidden test caught it" (violet, the key point), the fix (navy).
- **Linked content**: dry-run `structured-sonnet/logs/cp3-REVIEW.md` and `cp3-fix.json`; Hannes's page `48-review-found-bug.md`

## 54. Which question would have caught the 212 orphans?

- **Section**: Debrief
- **Title**: Which question would have caught the 212 orphans?
- **Narrative**: Fatima's 212 orphans are the same kind of bug: child rows pointing at a parent that doesn't exist. We never probed Wout's code for it. Which of our three questions would have caught it? [pause] [click] Question 3: a check independent of whoever wrote the code. [click] And question 2 for what came after: the test that keeps it fixed. Did any of your reviews find it?
- **Visual**: The hand-over checklist with Q1 to Q3; Q3 highlighted on click 1, Q2 on click 2 (`clicks: 2`).
- **Linked content**: none

## 55. What did pairing keep?

- **Section**: Debrief
- **Title**: What did pairing keep?
- **Narrative**: The explain test. How fast could you answer about your own code? About Wout's? About Bram's module? [pause] [click] One honest caveat: you always know your own code best, because you wrote it. So this doesn't prove pairing beats the workshop. [click] What it shows is what pairing keeps: the deciding, and the understanding. One small study points the same way: Anthropic had engineers learn a new library with an AI assistant: those who delegated to it scored under 40% on a quiz afterwards, those who asked it conceptual questions 65% or more. That study was about learning, not agent coding.
- **Visual**: Three lane badges (yours, Wout's, Bram's) with a slot each labelled "your time, in seconds", filled live. Click 1: a grey line "You know your own code best." Click 2: "Pairing keeps the deciding and the understanding." Source line with the study.
- **Linked content**: [Anthropic: AI assistance and coding skills](https://www.anthropic.com/research/AI-assistance-coding-skills) (2026-01-29)

## 56. Before you tell your team "the workshop wins"

- **Section**: Debrief
- **Title**: Before you tell your team "the workshop wins"
- **Narrative**: The easy takeaway is "the workshop wins". Here's the honest one. [click] It won on erosion in one run. [click] It had notes on its desk the ticket didn't have. [click] It cost six times more. [click] And no person reviewed it. Pairing is the question you just tested yourselves. So: which lane would you pick for checkpoint 4, and why?
- **Visual**: Four short lines, one per click, earlier ones dimming: "One run", "Notes the ticket didn't have", "Six times the cost", "No human review". The check question at the bottom.
- **Linked content**: `research/STORY-PLAN.md`

## 57. Which lane for which change?

- **Section**: Which lane
- **Type**: Section divider
- **Title**: Which lane for which change?
- **Narrative**: The last two acts, and then you decide.
- **Visual**: Section layout.
- **Linked content**: none

## 58. Friday, 18:04: Bram is on call

- **Section**: Which lane
- **Title**: Friday, 18:04: Bram is on call
- **Narrative**: Act 4. Friday, 18:04. [click] Migration 0012 broke two depots. [click] The vans load at 19:00, so it has to be undone before then. [click] Bram is on call. What may an agent touch on a depot box right now? And who can explain the tool?
- **Visual**: Slack-style #incidents channel with Bram's messages, one per click.
- **Linked content**: story `act_4.md` (hidden branch); Hannes's page `42-stretch.md`

## 59. Question 4: how bad if it goes wrong, and can we undo it?

- **Section**: Which lane
- **Title**: Question 4: how bad if it goes wrong, and can we undo it?
- **Narrative**: First, from memory, in pairs: write down questions 1 to 3. [pause] [click] Here they are. [click] Friday gives the fourth: how bad is it if it goes wrong, and can we undo it? A rollback on two depots at 18:04 is very different from a new report nobody reads yet.
- **Visual**: The hand-over checklist, empty slots. Click 1: Q1 to Q3 fill in, grey. Click 2: Q4 fills in, violet.
- **Linked content**: none

## 60. One API call, about nine seconds

- **Section**: Which lane
- **Title**: One API call, about nine seconds
- **Narrative**: What does a no on question 4 look like? April 2026, PocketOS. [click] A coding agent deleted the production database volume, and the backups that sat on the same volume, in one API call. About nine seconds, according to press reports. [click] It had instructions not to run destructive commands. It ran one anyway. [click] So, what stops a bad action before it runs? Not the prompt. Credentials that can't do it, and an environment that's isolated. Your repo's opencode.json is the small version: edits allowed, git push and rm -rf denied.
- **Visual**: A timeline bar labelled "about 9 s", one API call, a coral "PocketOS, April 2026: a coding agent deletes the volume and its backups". Click 2: a grey card "Instruction: no destructive commands". Click 3: a navy card "What stops it: scoped credentials, isolation" with a small real excerpt of `opencode.json` permissions, no "..." lines.
- **Linked content**: [TechSpot](https://www.techspot.com/news/112207-ai-coding-agent-running-claude-wiped-startup-database.html); [OECD AI incident 2026-04-27](https://oecd.ai/en/incidents/2026-04-27-6153); `opencode.json`

## 61. Act 5: three teams, one schema

- **Section**: Which lane
- **Title**: Act 5: three teams, one schema
- **Narrative**: Act 5. Three teams now write migrations into the same folder. [click] In Kortrijk two of them ran in the wrong order and the depot was stuck for 20 minutes. [click] Bram's answer is a pipeline: migrations arrive as PRs, the tool's validate command checks the folder in CI before anything reaches a depot, and a person reviews each PR. That's the workshop, going company-wide.
- **Visual**: Slack-style channel, two messages one per click; click 2: a small pipeline PR, validate, review, depots.
- **Linked content**: story `act_5.md` (hidden branch)

## 62. Four changes, three lanes

- **Section**: Which lane
- **Title**: Four changes, three lanes
- **Narrative**: In pairs, twelve minutes. Four Zending changes. Place each one on a lane with the four questions, and write down what would have to be true to move it to the workshop. [click] Roll back 0012 on two depots tonight. [click] A new returns schema the returns team hasn't specified yet. [click] Make validate run in CI. [click] Migrate the 38 depots' data to the new schema. That last one: how do you know the data survived? In data, validation runs twice: once on the code, and once on the data itself, by comparing it with the old system's output.
- **Visual**: Four change cards, one per click, next to three lane columns (lane icons and colours). A line under the cards: "What would have to be true for the workshop?"
- **Linked content**: [Monte Carlo survey via TDWI](https://tdwi.org/articles/2023/05/04/data-downtime-nearly-doubled-survey.aspx); Hannes's page `53-validation-twice.md`
- **TODO**: Spare cards for fast pairs: add the same index to all 38 depots; a one-off script to count orphaned parcels; rename a column every report uses.

## 63. Stripe built the workshop, and a person still reviews

- **Section**: Which lane
- **Title**: Stripe built the workshop, and a person still reviews
- **Narrative**: What does the workshop look like for real? Stripe's Minions. [click] The agent works on a devbox: the same machine engineers use, with no production access, no real user data and no internet. [click] Lint runs locally, then CI against more than three million tests, with a hard cap of two CI rounds. [click] Then a person reviews every PR. [click] That's over 1,300 merged PRs a week in February 2026, company-reported. What gets automated away first elsewhere is the review of cheap, low-risk changes: Spotify's fleet tooling auto-merges maintenance PRs, many of them not written by an LLM. Code an agent writes from a ticket still gets a person.
- **Visual**: A pipeline in four stages appearing one per click: devbox (sandbox icon, "no prod, no data, no internet"), lint and CI ("max 2 rounds"), human review (person icon), merged. Click 4: Stat "1,300+ PRs a week".
- **Linked content**: [Stripe Minions, part 1](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents); [part 2](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents-part-2); [Spotify, part 1](https://engineering.atspotify.com/2025/11/spotifys-background-coding-agent-part-1)

## 64. Four yeses, and the workshop can take it

- **Section**: Which lane
- **Title**: Four yeses, and the workshop can take it
- **Narrative**: Here's the whole checklist. [click] Four yeses: the task is clear, a machine can check done, the check is independent, and a mistake is small and can be undone. Then the workshop can take it. [click] And a person still reviews before it ships, as at Stripe. Our dry run skipped that; production doesn't. [click] Any other no, and you pair. Except when a mistake costs nothing, like throwaway code: then the ticket is fine.
- **Visual**: The full hand-over checklist, Q1 to Q4 in navy. Click 1: four ticks. Click 2: the rule under the line, violet. Click 3: "Any no: pair. Unless a mistake costs nothing: then the ticket."
- **Linked content**: none

## 65. The map, filled in

- **Section**: Which lane
- **Title**: The map, filled in
- **Narrative**: Back to the map from this morning. [click] Stripe's Minions sit next to the workshop. [click] Spotify's fleet maintenance too, further up the auto-merge path. [click] An engineer steering an agent turn by turn, as Anthropic and OpenAI's Codex team describe, sits next to pairing. [click] And PocketOS sits in the ticket's corner: alone, with nothing checking before the action ran. Where do your four cards sit?
- **Visual**: The map from slide 11 with the three lanes and the "add automatic checks" arrow, in grey. Dots added one per click, larger than the grey lane points, with a short label: Stripe Minions (top right), "Spotify fleet, auto-merge" (top right), "Engineer steering an agent" (top left), PocketOS (bottom right, coral).
- **Linked content**: research notes A and B; [How Anthropic teams use Claude Code](https://claude.com/blog/how-anthropic-teams-use-claude-code)

## 66. Say it in your own words

- **Section**: Close
- **Title**: Say it in your own words
- **Narrative**: The one sentence, once more. Agents made writing code cheap. What's left is deciding what to build and checking what was built. The more the agent does alone, the more of that checking has to happen automatically, before anyone trusts the result. [click] Now say it to your neighbour, in your own words, with one example from your own run today.
- **Visual**: The three lines from slide 7. Click 1: "Your words. One example from your run." in violet.
- **Linked content**: none

## 67. Three things for Monday

- **Section**: Close
- **Title**: Three things for Monday
- **Narrative**: Three things you can do on Monday. [click] Before you hand your next change to an agent, ask the four questions. [click] Write a short AGENTS.md by hand for one repo. [click] Add a review in a fresh context before you merge an agent's change. None of it needs a platform or a budget.
- **Visual**: Three numbered rows, one per click.
- **Linked content**: repo skills and agents

## 68. Going further

- **Section**: Close
- **Title**: Going further
- **Narrative**: Everything I didn't put on a slide is in the handout, with its source and date. Pick one.
- **Visual**: Three columns, "Evidence", "Practice" and "Our dry run", each with two items and a few-word gloss taken from the research notes (e.g. "DORA 2025: AI amplifies what's already there" only if the notes support it). The full list lives in the handout.
- **Linked content**: `research/` notes A to E

## 69. Thank you

- **Section**: Close
- **Type**: End
- **Title**: Thank you
- **Narrative**: Questions? The repo stays open: try the ETL track, or another lane.
- **Visual**: Thanks layout.
- **Linked content**: none
