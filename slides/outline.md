# Agentic SDLC

**Module:** Agentic SDLC, AI Academy (Thursday morning, 4h: about 75 min of theory in short blocks, the rest hands-on). The skillboost (9 Dec) reuses the deck with about 50 min of theory.

**Timing:** Why 20 · Setup 15 (hands-on) · Design before code 15 · Checkpoints 1–2 · Review and gates 10 · Checkpoint 3 and the explain test · Debrief 35 · Beyond the inner loop 15.

**The story.** Agents pass benchmarks, then the spec changes. The deck sets up one claim, *control is not the price of speed, it's how you keep it*, and the exercise tests it: each participant builds a tool against a changing spec with a structured loop (understand, design, implement, review) while a one-shot agent builds the same tool in the background. Theory blocks come right before the moment they're used. The debrief uses our dry run as the reference: pass rates tie, the code doesn't.

**Voice.** Plain words, one idea per slide, action titles. Academy slides carry content: a lead sentence, real examples from the exercise and the dry run, and the source on the slide.

**Visual system.** `style.css` holds the shared blocks: `.lead`, top-border cards `.tb` (navy default, `.v` violet for the one that matters, `.c` coral for risk, `.ghost` for out of scope), comparison rows `.cmp`, code panels `.panel`, quotes `.qt`, callouts `.callout`, numbered `.rows`. Diagrams are inline SVG in the theme's `.dg` classes. Chart colours: muted violet #7b74b8 vs violet #543edc (validated for colour-blind separation).

**Build rule.** Things appear when the speaker talks about them. Every `[click]` in the narrative is one click on the slide.

**No TDD.** The implement step is "code and tests together, run make check until green", not test-first. The repo's default workflow matches.

**Real output.** The `make score` output, the explain-the-code chat and the grilling round are real runs (2026-11-05) on the dry-run code; the excerpts are trimmed, not rewritten.

**Sources.** Hannes's Agentic SDLC assessment and maturity ladder (with their linked sources), SlopCodeBench (arXiv 2603.24755), and our dry run (`dry-run/oneshot-vs-workflow` branch). Items marked `[verify]` aren't checked against the primary source yet.

**Global TODOs**
- TODO: `[verify]` the ETH AGENTS.md study (arXiv 2602.11988) and the SCB "~40 h per problem" estimate.
- TODO: Decide which slides the skillboost drops to reach about 50 min of theory.

---

## 1. Agentic SDLC

- **Section**: Why
- **Type**: Cover
- **Title**: Agentic SDLC
- **Narrative**: Welcome. This morning you build one tool with a coding agent, against a spec that keeps changing. Next to you, a one-shot agent builds the same tool on its own. At the end we compare the two, and not only on whether the tests pass.
- **Visual**: Cover layout, subtitle, `date: AI Academy`.
- **Linked content**: none

## 2. Four hours, mostly hands-on

- **Section**: Why
- **Title**: Four hours, mostly hands-on
- **Narrative**: Here's the morning. Most of it is hands-on: purple is you building. The navy blocks are theory, and they're short, each one just before you need it. You need a Codespace and a model. You build a SQLite migration tool, the kind of thing a data team writes for real. And you take home a loop you can reuse in your own repos.
- **Visual**: Timeline 0:00–4:00 with theory (navy), hands-on (purple), scoring (lilac), break; three cards below: you need, you build, you take home.
- **Linked content**: DM-0022 agenda; COURSE.md

## 3. Agents ace the benchmark, then the spec changes

- **Section**: Why
- **Title**: Agents ace the benchmark, then the spec changes
- **Narrative**: Coding agents score very well on the benchmarks you read about. [click] Those benchmarks give the agent one issue, it writes one patch, and the tests decide. Done. [click] Real code lives longer than that. SlopCodeBench builds one tool over several checkpoints. Each checkpoint changes the spec, the way requirements change at work, and the agent has to extend the code it wrote itself. Watch the purple part grow: that's code that's getting hard to change. [click] And then the scores drop. About two thirds of the core tests pass, so the happy path mostly works. But the best model in the paper passes every test of every checkpoint for only 14.8% of the problems. Agents can code. They write code that's hard to change.
- **Visual**: Left panel: issue → patch → tests pass. Right panel: five checkpoint bars growing, with a growing purple share of hard-to-change code. Then two callouts: ~67% core tests, 14.8% fully solved.
- **Linked content**: [SlopCodeBench](https://www.scbench.ai/); arXiv 2603.24755, Table 1

## 4. Tests tell you it works today. Erosion tells you what tomorrow costs.

- **Section**: Why
- **Title**: Tests tell you it works today. Erosion tells you what tomorrow costs.
- **Narrative**: Besides tests, the benchmark measures two things about the code itself. [click] Erosion: how much of the complexity sits in functions that are already too complex. On the right of this card is real code from our one-shot run: one run function of 103 lines, with a branch for every operation type. Every new requirement lands there. [click] Verbosity: lines that add nothing. Wrappers that only call something else, five lines where one would do. Both are computed statically, no AI judging AI. You'll see both numbers for your own code after every checkpoint.
- **Visual**: Two columns: erosion card + real one-shot `run()` excerpt; verbosity card + slop-pattern example.
- **Linked content**: [SlopCodeBench](https://www.scbench.ai/); dry run one-shot Sonnet `migration_tool.py`

## 5. Writing code shrinks, design and review grow

- **Section**: Why
- **Title**: Writing code shrinks, design and review grow
- **Narrative**: Zoom out to the whole lifecycle: the five phases you know. The muted bars are roughly where a team's time goes today. Most of it is implementation. [click] The purple bars are where we think it goes once agents do the typing. Implementation drops from 40 to 15 percent. Design doubles, to 40. Testing stays big. Writing code got cheap. Knowing what to write, and checking it, did not.
- **Visual**: Grouped bar chart, today (muted violet) vs agent-native (violet, on click) per phase, legend top right, value labels.
- **Linked content**: Dataminded Agentic SDLC assessment (https://claude.ai/artifact/QrBad4hSD7tHNHC6mLp3bx)

## 6. Each phase changes shape, not only size

- **Section**: Why
- **Title**: Each phase changes shape, not only size
- **Narrative**: It's not only that the bars move. The work inside each phase changes. [click] Design goes from a handover to pair design: the product owner, an engineer and an agent grill the idea together, and cheap spikes answer open questions. [click] Implementation goes from pair programming to agents building from the agreed plan, with people steering. [click] Review goes from a human reading every line to agents doing a first pass and people looking where the risk is. [click] So the human work doesn't disappear. It moves to both sides of the coding: before it, into design, and after it, into checking. Today's exercise practises exactly those two sides.
- **Visual**: Comparison rows: phase · today → agent-native for design, implementation, review; callout on where human work moves.
- **Linked content**: Dataminded Agentic SDLC assessment, modes per phase

## 7. Two loops, and today is about the inner one

- **Section**: Why
- **Title**: Two loops, and today is about the inner one
- **Narrative**: Software engineers talk about two loops. [click] The inner loop is what you do alone: design a bit, write it, run it, check it, fix it. Minutes per round, dozens of rounds a day. [click] The outer loop is everything after you push: review, CI, deploy, operate, and back to planning. Slower, shared, with more people. The inner loop sits inside the outer one. Today is about the inner loop, because that's where agents changed the most, and where it's easiest to lose control without noticing. The outer loop gets fifteen minutes at the end.
- **Visual**: Nested loops diagram (inner solid ring Design → Implement → Validate; outer dashed ring Plan → Review → CI → Deploy → Operate) with two explanatory cards on the right.
- **Linked content**: Inner/outer loop framing, borrowed from software

## 8. In the inner loop, the agent types and you decide

- **Section**: Why
- **Title**: In the inner loop, the agent types and you decide
- **Narrative**: Here's the inner loop with an agent in it. Same three steps you know from building a dbt model or a Spark job. [click] Design: the agent reads the spec and lists what is unclear. You choose, and it gets written down. [click] Implement: the agent writes the code and the tests and runs them. You steer: keep it to the design, read the tests. [click] Validate: a fresh agent reviews. You judge which findings are real. The agent does the typing in every step. You make the decisions in every step.
- **Visual**: Three comparison rows: step · the agent · you.
- **Linked content**: COURSE.md

## 9. When code is cheap, review becomes the bottleneck

- **Section**: Why
- **Title**: When code is cheap, review becomes the bottleneck
- **Narrative**: So agents write code faster. Does the team get faster? [click] Faros AI looked at telemetry from 22,000 developers on 4,000 teams. [click] With high AI adoption, more work gets done. [click] But review time goes up, and so do bugs and incidents per change. [click] The bottleneck moved from writing to checking. If you only speed up the writing, you pile work up in front of review. That's why today's loop puts as much effort into checking as into building.
- **Visual**: Stat 22,000 left; two stacked cards right (more work / review time, bugs, incidents in coral); callout.
- **Linked content**: [Faros AI: The Acceleration Whiplash](https://www.faros.ai/research/ai-acceleration-whiplash)

## 10. Fast and shallow is debt with interest

- **Section**: Why
- **Title**: Fast and shallow is debt with interest
- **Narrative**: Three people who build with agents every day, saying the same thing. [click] Kent Beck: code has two kinds of value, the features it has and the futures it keeps open. One-shot from a big spec is waterfall again. [click] Dex Horthy: the coding part goes from four hours to twenty minutes, but the feature still takes two days unless you move the alignment up front. [click] Matt Pocock: stop trying to one-shot it; build a fast loop. [click] Two to three times faster at human quality beats ten times faster slop. That's the bet we test today.
- **Visual**: Three quote blocks with violet left border; callout below.
- **Linked content**: [Kent Beck talk](https://www.youtube.com/watch?v=F8fBgDCf2Y4); [Why Software Factories Fail](https://github.com/humanlayer/advanced-context-engineering-for-coding-agents/blob/main/wsff.md); [Dex Horthy: Everything We Got Wrong About RPI](https://www.youtube.com/watch?v=YwZR6tc7qYg); [Matt Pocock: Fixing the PR Bottleneck](https://www.youtube.com/watch?v=LlgiOCmFG_w)

## 11. Control is not the price of speed. It's how you keep it.

- **Section**: Why
- **Title**: Control is not the price of speed. It's how you keep it.
- **Narrative**: Many of you worry about losing control when agents write the code. Fair. Today's claim is that you don't have to choose. The checks that give you control are the same ones that keep you fast next week, when the spec changes again. You'll test that claim yourself.
- **Visual**: Statement layout.
- **Linked content**: none

## 12. Agents amplify the loops you already have

- **Section**: Why
- **Title**: Agents amplify the loops you already have
- **Narrative**: One warning before we start. Agents add speed: more changes, written faster. Whether that's good depends on what's underneath. [click] Version control and CI for everything: no hand edits in a console or a notebook. [click] Validation loops that actually run, where someone acts on the result. [click] A review habit: if you don't review each other well today, an agent won't fix that. [click] And your way of working, written down, because agents follow whatever process you have, gaps included. In the exercise repo all four are in place. That's on purpose: without them, today's results would look very different.
- **Visual**: Layer diagram: dashed 'what agents add' band on top, four navy foundation blocks underneath appearing one per click.
- **Linked content**: Dataminded Agentic SDLC assessment, foundations

## 13. Meet Zending: 38 depots, 38 databases

- **Section**: Why
- **Title**: Meet Zending: 38 depots, 38 databases
- **Narrative**: Let me set the stage. For the next three hours you're the new data engineer at Zending, a parcel company in Ghent. Made up, but you'll recognise it. [click] 38 depots, each with its own SQLite database, 120,000 parcels a day, and schema changes rolled out from a wiki page. [click] Why a local database? Because half the depots lose their internet several times a day, and a scanner that can't scan stops a van. [click] The weak spot: every schema change is someone SSHing into each box. Last month one depot got a script twice, another never got it, and the warehouse load broke for a week.
- **Visual**: Three stats (38 depots, 120,000 parcels, 1 wiki page), then two cards: why a local database, the weak spot (coral).
- **Linked content**: STORY.md

## 14. The people waiting for your tool

- **Section**: Why
- **Title**: The people waiting for your tool
- **Narrative**: The people around you. [click] Wout, your team lead. Pragmatic, and convinced agents turned this into a one-prompt job. [click] Lien runs depot operations. She sends the requests, and she's the first to hear when a depot can't scan. [click] Fatima in finance, who matches every invoice to a parcel and a route. [click] And Bram, on call, who you'll only meet if you get to the stretch act. [click] And you: three weeks in, with a coding agent and a repo that's set up properly.
- **Visual**: Four character cards with icons (Wout violet, Bram ghost), callout for 'you'.
- **Linked content**: STORY.md

## 15. Wout's bet: one prompt against your loop

- **Section**: Why
- **Title**: Wout's bet: one prompt against your loop
- **Narrative**: On your first day with the tool, Wout makes you an offer. [click] He'll paste each spec into an agent, one prompt, no fiddling, and on Friday you compare whose version you'd rather maintain. [click] That's make oneshot: Wout's agent, running in the background on the same spec. [click] The hidden tests are the depots' acceptance tests. [click] And 'rather maintain' is the rest of the board: erosion, verbosity, churn, and the explain test. Let's see who wins.
- **Visual**: #data-team channel with Wout's two messages; numbered mapping of the bet to make oneshot, hidden tests, quality columns.
- **Linked content**: STORY.md

## 16. You and a one-shot agent build the same tool

- **Section**: Why
- **Title**: You and a one-shot agent build the same tool
- **Narrative**: Here's the game. [click] You get a spec, one checkpoint at a time. [click] You build it with your agent in the loop we just saw, and every step leaves something behind. [click] At the same time a one-shot agent gets each spec as one prompt and runs on its own: no instructions file, no steering. [click] After each checkpoint, make score puts both on the board: hidden tests, erosion, verbosity, churn. Pick any model and harness you like; the board records which one.
- **Visual**: Flow: Spec → steered lane (Understand → Design → Implement → Review) and one-shot lane → Board.
- **Linked content**: README.md, COURSE.md

## 17. Your problem: a migration tool that grows five times

- **Section**: Why
- **Title**: Your problem: a migration tool that grows five times
- **Narrative**: This is what you'll build. Checkpoint 1: create tables, add and drop columns, and remember which migrations ran. [click] Checkpoint 2 adds data: transform, copy and backfill, in the same transaction. [click] Checkpoint 3 adds foreign keys, indexes and check constraints, and SQLite can't alter those in place, so you rebuild tables. That's where design decisions start to bite. [click] Checkpoint 4, rollback, [click] and 5, dependencies, are stretch goals. [click] The hidden tests run your CLI from the outside and rerun every earlier checkpoint, so breaking checkpoint 1 at checkpoint 3 costs you.
- **Visual**: Five cards: checkpoints 1–3 (navy/purple) and stretch 4–5 (ghost); a small line on how hidden tests work.
- **Linked content**: SlopCodeBench `database_migration` checkpoint specs

## 18. The board scores what the next person inherits

- **Section**: Why
- **Title**: The board scores what the next person inherits
- **Narrative**: After each checkpoint you run make score. [click] It runs the hidden tests for this checkpoint and all earlier ones. [click] It computes erosion and verbosity. [click] It counts churn: how much you added and removed. [click] And it records minutes and, for the one-shot, the cost. [click] This is real output from checkpoint 1: our structured code in the 'you' slot and a fresh one-shot Sonnet run next to it. Both pass 39 of 39. Erosion 0.14 against 0.77. Expect the test columns to look alike; watch the others.
- **Visual**: Numbered list of the score columns; real `make score` output (columns trimmed) from checkpoint 1.
- **Linked content**: COURSE.md, Reading your score

## 19. Setup: open the Codespace and start the one-shot

- **Section**: Hands-on
- **Title**: Setup: open the Codespace and start the one-shot
- **Narrative**: Fifteen minutes. Open the Codespace. For model access, either fill in the OpenRouter key when the Codespace asks for secrets, or log in with your own subscription: slash connect in OpenCode, slash login in Claude Code. make doctor checks that a model answers. Then run these two commands. The first hands you checkpoint 1 in exercise/db. The second starts the one-shot baseline in the background. Then take a short tour: AGENTS.md, the skills, the spec, and the empty board.
- **Visual**: Terminal panel with the two commands; numbered repo tour.
- **Linked content**: COURSE.md, Setup

## 20. Design before code

- **Section**: Design before code
- **Type**: Section divider
- **Title**: Design before code
- **Narrative**: Before checkpoint 1: what you give the agent decides what you get back.
- **Visual**: Section layout.
- **Linked content**: none

## 21. The agent only knows what's in its context

- **Section**: Design before code
- **Title**: The agent only knows what's in its context
- **Narrative**: An agent has no memory between sessions and can't ask a colleague. All it knows is what's in its context window. The harness puts its own instructions at the top. [click] Then your AGENTS.md, which is loaded every time. [click] Skills: only their name and a one-line description are always there; the full skill loads when the task needs it. [click] The spec for this checkpoint. [click] And everything it reads and runs along the way: code, test output, lint output. That last part grows with every step. And more context is not better context: Chroma tested 18 models and all of them got worse as the input grew.
- **Visual**: Context window stack (harness, AGENTS.md, skill descriptions, skill bodies dashed, spec, code and output), parts appearing per click; two cards on the right.
- **Linked content**: [Anthropic: effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents); [Chroma: Context Rot](https://www.trychroma.com/research/context-rot)

## 22. Keep AGENTS.md short and write it yourself

- **Section**: Design before code
- **Title**: Keep AGENTS.md short and write it yourself
- **Narrative**: This is the AGENTS.md in your repo. Ten lines. [click] What goes in: what the agent can't guess. Where the code lives, how to run the checks, what's off-limits, and one design rule: refactor instead of adding a special case. [click] And write it yourself. A study from ETH found that context files generated by an agent tend to make agents worse. Short and hand-written beats long and generated. Treat it like code: reviewed, owned, kept current.
- **Visual**: AGENTS.md panel (real content, condensed) left; two cards right.
- **Linked content**: ETH study arXiv 2602.11988 `[verify]`; [agents.md](https://agents.md)

## 23. Skills package know-how the agent loads when needed

- **Section**: Design before code
- **Title**: Skills package know-how the agent loads when needed
- **Narrative**: Skills are how you package know-how. A skill is a folder with a markdown file. [click] The name and description are always in context: one line, so the agent knows the skill exists and when to use it. [click] The body loads only when the skill is triggered, so it doesn't fill the context the rest of the time. [click] And it's portable: OpenCode and Claude Code read the same folder. That's how a workflow that works for one person becomes the team's workflow. Your repo has three: explain-the-code, grilling and fresh-review.
- **Visual**: SKILL.md panel (grilling, real) left; three cards right: always in context, only when triggered, portable.
- **Linked content**: [mattpocock/skills](https://github.com/mattpocock/skills) (MIT); Claude Code and OpenCode skill docs

## 24. Step 1: understand the code before you steer it

- **Section**: Design before code
- **Title**: Step 1: understand the code before you steer it
- **Narrative**: Step one of every checkpoint: understand. [click] This is real output of the explain-the-code skill on the checkpoint 1 code, when checkpoint 2 arrived. It spots that the new operations take SQL expressions, and that the existing validation trick, parsing against an empty scratch database, can't work for expressions that reference real columns. Then it asks three questions, one of which points at a contradiction in the spec. [click] If you can't answer those, you can't steer the agent. [click] And the longer-term risk: people settle for the first draft and slowly lose the skill to judge it.
- **Visual**: Real explain-the-code output (excerpt) as chat; two cards: why, the risk it guards (coral).
- **Linked content**: Real run 2026-11-05 on the dry-run checkpoint 1 code; [Vibe Coding in Product Teams](https://arxiv.org/abs/2509.10652)

## 25. Step 2: let the agent ask its questions before it builds

- **Section**: Design before code
- **Title**: Step 2: let the agent ask its questions before it builds
- **Narrative**: Step two: design. Left alone, the agent guesses where the spec is vague, and it guesses quietly. Grilling flips that. This is a real first round on checkpoint 2: seven questions, three shown here. [click] Where do the new operations live? Recommended: their own module, registered in the existing table of handlers, so the runner doesn't change. [click] Are the SQL expressions validated up front? Recommended: trust them, but wrap them, and let the transaction roll back on a bad one. [click] And a contradiction in the spec: should transform_data create a missing column? Recommended: no, document the departure. [click] The answers land in DESIGN.md. Here's what our structured run wrote: the new operations only run updates inside the existing transaction, so nothing else changes. That's a design that held.
- **Visual**: Real grilling questions with recommended answers (3 of 7); real DESIGN.md excerpt from the structured run.
- **Linked content**: Real grilling run 2026-11-05; dry-run checkpoint_2/DESIGN.md

## 26. Step 3: the agent implements, you keep it to the design

- **Section**: Design before code
- **Title**: Step 3: the agent implements, you keep it to the design
- **Narrative**: Step three: implement. This is where the agent does most of the typing. [click] Ask for code and tests together, and let it run make check until it's green. [click] Your job is to keep it to the design. If it starts adding a special case to a big run function instead of the module you agreed on, stop it early. [click] And read the tests. [click] On the left, the kind of test that passes for almost any code. On the right, a real test from our structured run: a migration whose second operation fails must leave the data exactly as it was. That test pins the transaction decision from the design.
- **Visual**: Three cards (ask for / watch for / read); an anti-pattern test vs a real test from the structured run.
- **Linked content**: dry-run checkpoint_2/tests/test_data_ops.py

## 27. Judgement to the model, rules to code

- **Section**: Design before code
- **Title**: Judgement to the model, rules to code
- **Narrative**: Birgitta Böckeler at Thoughtworks has two useful words. Computational checks: deterministic code. Inferential: asking a model. [click] Lint is computational: milliseconds, free, same answer every time. Let the agent run it after every edit. [click] Tests too, and CI runs them again on every push. [click] Design is inferential: it needs judgement, so that's you and the agent in grilling. [click] Review too: a fresh agent first, then you. The rule of thumb: if you can write it down as a rule, it belongs in code, not in the prompt.
- **Visual**: Comparison rows: check · kind (gear/brain icon) · who runs it, when.
- **Linked content**: [Böckeler: Harness engineering for coding agent users](https://martinfowler.com/articles/harness-engineering.html)

## 28. Every step leaves something you can check

- **Section**: Design before code
- **Title**: Every step leaves something you can check
- **Narrative**: Put together, this is the default loop for each checkpoint. What matters is what each step leaves behind. [click] After understanding, you can answer three questions. [click] After design, there's a DESIGN.md. [click] After implementing, your tests are green and make check passes. [click] After review, there's a REVIEW.md and the real findings are fixed. [click] If a step leaves nothing you can check, you skipped it. That rule holds whatever framework you pick.
- **Visual**: Four cards with icons (question, file, check, magnifier), the review card violet; callout.
- **Linked content**: COURSE.md; WORKFLOWS.md

## 29. Pick any workflow, keep the checkpoints

- **Section**: Design before code
- **Title**: Pick any workflow, keep the checkpoints
- **Narrative**: You don't have to use our workflow. [click] The default is in the repo: you decide at every step. [click] Superpowers takes over the whole loop and triggers by itself. Built for long autonomous runs; watch how much control you keep. [click] Pstack routes your goal to a playbook and can run agents in parallel. [click] Elephant-Goldfish has one agent with deep context draft the design and fresh agents review it. They differ a lot. Use whichever you like, as long as each checkpoint still ends with a design, green checks and a review.
- **Visual**: Comparison rows: workflow · what it does · control you keep.
- **Linked content**: WORKFLOWS.md

## 30. Measure tools, don't believe their README

- **Section**: Design before code
- **Title**: Measure tools, don't believe their README
- **Narrative**: A word on the token savers and context tools you'll see on LinkedIn. [click] Caveman claims 65 percent fewer tokens. [click] An independent test on 86 paired tasks found about eight and a half percent fewer output tokens, and no quality gain. [click] So measure on your own work. That's one of today's stretch exercises: run a checkpoint with and without RTK and compare. [click] What holds up is plain: lint on every edit, short context, fresh review.
- **Visual**: Two stats (claimed vs measured); two cards (stretch exercise, what holds up).
- **Linked content**: WORKFLOWS.md, Context tools; research note context-and-efficiency-tools

## 31. Act 1: thirty-eight databases, one schema

- **Section**: Hands-on
- **Title**: Act 1: thirty-eight databases, one schema
- **Narrative**: Act 1. Monday morning. [click] Lien: Hasselt's scanners crash, because Hasselt is missing a column Mechelen has, maybe twice. [click] She wants the same tables everywhere, and to know which change ran where. [click] Wout: numbered JSON migrations and a small CLI that remembers what ran. And notice his last line: data changes and constraints come next. [click] What's at stake: running twice or never is exactly how they lost a week. [click] So your focus this checkpoint is the first design: where does the next operation go?
- **Visual**: Slack-style #data-team channel with the act's messages (one per click); two cards: what's at stake (coral), focus this checkpoint (violet).
- **Linked content**: story/database_migration/act_1.md (hidden branch)

## 32. Checkpoint 1: 30 minutes

- **Section**: Hands-on
- **Title**: Checkpoint 1: 30 minutes
- **Narrative**: Thirty minutes. Follow the four steps, then make score and make next. After that, a break, and checkpoint 2, where the requirements change.
- **Visual**: Four numbered steps with the prompts; terminal panel; callout.
- **Linked content**: COURSE.md

## 33. Act 2: the column is there, the data isn't

- **Section**: Hands-on
- **Title**: Act 2: the column is there, the data isn't
- **Narrative**: After the break: Act 2. [click] Your tool worked: every depot has the column. It's also empty everywhere, 41,000 parcels without a window. [click] And Antwerp tried to fix it by hand and stopped halfway. Lien never wants halfway again. [click] Wout: transform, move, backfill, all or nothing. His already does it. [click] What's at stake: a half-done data change is worse than none. [click] Your focus: this is the first time the spec changes under you. Check where the new operations go in your own code before you let the agent loose.
- **Visual**: Slack-style #data-team channel with the act's messages (one per click); two cards: what's at stake (coral), focus this checkpoint (violet).
- **Linked content**: story/database_migration/act_2.md (hidden branch)

## 34. Who checks the agent?

- **Section**: Review and gates
- **Type**: Section divider
- **Title**: Who checks the agent?
- **Narrative**: Two checkpoints in. Before the third: who reviews the agent's work, and what can't it talk its way past?
- **Visual**: Section layout.
- **Linked content**: none

## 35. A fresh context sees what the author can't

- **Section**: Review and gates
- **Title**: A fresh context sees what the author can't
- **Narrative**: You can't proofread your own text, because you read what you meant to write. Agents have the same problem, and a long context makes it worse. [click] The author's context is full of the conversation, its intentions and its failed attempts. [click] So the review runs in a fresh context: a subagent that never saw the conversation and can't edit, only read and report. [click] It writes REVIEW.md, and you triage the findings. Keep an eye on what it finds that your tests didn't.
- **Visual**: Author's context vs reviewer's fresh context, then arrow to REVIEW.md.
- **Linked content**: fresh-review skill; reviewer agent; Chroma Context Rot

## 36. A review is a list of claims: you decide which are real

- **Section**: Review and gates
- **Title**: A review is a list of claims: you decide which are real
- **Narrative**: Here's a real excerpt from our dry run's review at checkpoint 3. A high finding: rebuilding a table silently drops its triggers, and the reviewer proved it with a probe. And some low ones: the design file got long, some duplication. [click] Real and important: fix it now, with a test. [click] Real but not urgent: note it. [click] Wrong or out of scope: reviewers overreach too. Write one line on why and move on. The review gives you claims; you're the one who decides.
- **Visual**: REVIEW.md panel (real excerpt) and three triage cards: real, real later, wrong.
- **Linked content**: dry-run runs/database_migration/structured-sonnet/logs/cp3-REVIEW.md

## 37. A rule in the prompt is a suggestion, CI is a law

- **Section**: Review and gates
- **Title**: A rule in the prompt is a suggestion, CI is a law
- **Narrative**: Same idea as in the agents-in-production module. [click] A rule in AGENTS.md is a suggestion. The agent follows it most of the time. [click] A rule in CI is a law: lint and your tests run on every push, and red means it doesn't merge. [click] And when it's red, the agent can read the failure and fix it itself, before anyone looks. Notice CI runs your tests, not the hidden ones. Writing tests is part of the work.
- **Visual**: Two cards (prompt rule vs CI) and a pipeline: push → ruff → pytest → merge, failure loop back in coral.
- **Linked content**: .github/workflows/ci.yml; Makefile `check`

## 38. Let the risk of a change decide who reviews it

- **Section**: Review and gates
- **Title**: Let the risk of a change decide who reviews it
- **Narrative**: You can't read every line agents write. So decide up front who reviews what, based on risk. [click] Docs, config and tests with green checks: an agent review is enough. [click] A new pipeline or a schema change: a person looks too, against the plan. [click] Anything touching access, personal data or money: two people. [click] This isn't theory: Uber runs agent review on over 90 percent of about 65,000 diffs a week, and engineers rate three quarters of the comments useful.
- **Visual**: Three tier cards with icons and reviewer chips (navy / violet / coral); Uber callout.
- **Linked content**: Dataminded assessment, review agents & risk tiers; [Uber uReview](https://www.uber.com/blog/ureview/)

## 39. Act 3: the parcels that belong to no route

- **Section**: Hands-on
- **Title**: Act 3: the parcels that belong to no route
- **Narrative**: Act 3. Month-end. [click] Fatima walks over in person: 212 invoiced parcels point at routes that no longer exist. [click] And parcels weighing minus four kilos. [click] Lien adds that end-of-day scanning is slow. [click] Wout: foreign keys, indexes, check constraints, and a warning that SQLite makes you rebuild tables. His is done, all green. [click] What's at stake: this is where green tests and wrong data part ways. [click] So your focus is the review. Ask the reviewer to probe a real database, not just read the code.
- **Visual**: Slack-style #finance-data channel with the act's messages (one per click); two cards: what's at stake (coral), focus this checkpoint (violet).
- **Linked content**: story/database_migration/act_3.md (hidden branch)

## 40. Checkpoint 3: don't skip the review

- **Section**: Hands-on
- **Title**: Checkpoint 3: don't skip the review
- **Narrative**: Thirty minutes. Checkpoint 3 brings foreign keys and constraints, and table rebuilds. This time don't skip the review: it's where most of the interesting findings show up. Then score, and we do the explain test in pairs.
- **Visual**: Prompt panel; two cards.
- **Linked content**: COURSE.md

## 41. Can you explain your code faster than the one-shot's?

- **Section**: Hands-on
- **Title**: Can you explain your code faster than the one-shot's?
- **Narrative**: Pair up and swap screens. Three questions. [click] Structure: where does a new operation go, and how many places do you touch? [click] An edge case: what if the second operation fails, what's left in the database? [click] The future: checkpoint 4 adds rollback, where would that land? [click] Then ask the same three about the one-shot code. Time the answers. That difference is what you feel in maintenance.
- **Visual**: Three question cards with icons; callout.
- **Linked content**: COURSE.md, explain test

## 42. Finished early? Bram is on call.

- **Section**: Hands-on
- **Title**: Finished early? Bram is on call.
- **Narrative**: If you finish early, Bram is on call. Friday, 18:04: a migration broke two depots and he needs it undone before the evening shift. [click] That's Act 4, rollback. Before you start, count how many places rollback touches in your code, and in Wout's. [click] Act 5: three teams writing migrations, so dependencies and a validate command. [click] Or the ETL track: same company, the nightly scan feed. [click] Or measure a context tool, or try another workflow on a fresh track.
- **Visual**: #incidents channel with Bram's messages; numbered stretch options.
- **Linked content**: COURSE.md, Stretch; story act 4 and 5

## 43. What the board says

- **Section**: Debrief
- **Type**: Section divider
- **Title**: What the board says
- **Narrative**: Let's look at the board, and at what we saw when we ran this ourselves.
- **Visual**: Section layout.
- **Linked content**: none

## 44. Pass rates tie, the code doesn't

- **Section**: Debrief
- **Title**: Pass rates tie, the code doesn't
- **Narrative**: We ran this ourselves before the course. Database problem, after checkpoint 3. Look at the hidden tests: all three runs pass 84 of 86. If you only looked at tests, you'd call it a tie. [click] Now the rest. Erosion 0.82 and 0.81 for the one-shot runs, 0.23 for the structured one. Longest function over a hundred lines against 39. Seven test files against none. [click] And the bigger model doesn't save you: Opus erodes as much as Sonnet. The ETL problem shows the same picture. Now compare with your own board.
- **Visual**: Comparison table, three runs × five metrics; the structured row's quality numbers appear in violet on the click; callout.
- **Linked content**: agentic-sdlc branch `dry-run/oneshot-vs-workflow`, dry-run/RESULTS.md

## 45. One-shot starts eroded and stays that way

- **Section**: Debrief
- **Title**: One-shot starts eroded and stays that way
- **Narrative**: Here's erosion per checkpoint for the same two Sonnet runs. The one-shot code starts at 0.91 and stays there: every new requirement lands in the same big functions. [click] The structured run starts low and stays low, with a small bump at checkpoint 3 when the spec got harder. The gap isn't something that slowly builds up. It's there from the first checkpoint, and you pay for it at every change after. For comparison: the benchmark's own reference solution scores 0.54 at checkpoint 1.
- **Visual**: Line chart, erosion per checkpoint 1–3: one-shot Sonnet (muted violet), structured Sonnet (violet, on click); legend and direct labels.
- **Linked content**: dry-run/RESULTS.md, results-table.md

## 46. What 0.82 and 0.23 look like in the repo

- **Section**: Debrief
- **Title**: What 0.82 and 0.23 look like in the repo
- **Narrative**: Numbers mean little until you see the code. [click] The one-shot: one file. A run function of a hundred lines with a branch for each of twelve operation types, and no tests. [click] The structured run: more lines in total, but split by responsibility. A runner, a registry from operation type to handler, a module per checkpoint, and seven test files. [click] Now imagine checkpoint 4, rollback. In the one-shot you touch run and every do-function. In the structured run you add a module and register it. That's what erosion means for your next sprint.
- **Visual**: Two file-tree panels (one-shot vs structured, real names and sizes); callout on where checkpoint 4 would land.
- **Linked content**: dry-run runs, checkpoint_3 trees

## 47. One-shot only adds code

- **Section**: Debrief
- **Title**: One-shot only adds code
- **Narrative**: Here's how you get there. This is churn: lines added and removed per checkpoint. [click] The one-shot run added 100 lines and removed one, then added 271 and removed one. It bolts each new requirement on and never touches what's there. [click] The structured run removed 15 lines at checkpoint 2 and 202 at checkpoint 3. It reshapes the code when the spec changes. That's refactoring paying down erosion. What does your churn column say?
- **Visual**: Diverging bar chart: added above / removed below the axis, per checkpoint, one-shot vs structured (on click).
- **Linked content**: dry-run/results-table.md

## 48. The review found a bug the hidden tests missed

- **Section**: Debrief
- **Title**: The review found a bug the hidden tests missed
- **Narrative**: My favourite result. [click] At checkpoint 3 the fresh reviewer didn't just read the code, it probed it. It set up a user and a post, ran a backfill that changed the user's id, and got exit code 0, committed. The post was left pointing at a user that no longer exists. [click] The cause: foreign keys were switched off for the whole migration and only checked on one side. [click] And the hidden tests, the benchmark's own, were all still green. [click] The fix is one check before commit. That's the data engineer's nightmare in one example: green tests, wrong data. This is where the control comes from.
- **Visual**: Probe panel (real, from REVIEW.md) left; three cards: finding (coral), hidden tests, fix (violet).
- **Linked content**: dry-run runs/database_migration/structured-sonnet/logs/cp3-REVIEW.md

## 49. Structure costs more, and is still far faster than you

- **Section**: Debrief
- **Title**: Structure costs more, and is still far faster than you
- **Narrative**: The fair question: isn't one-shot just faster? Yes. [click] One-shot did three checkpoints in three minutes for under a dollar. [click] Structured took 26 minutes and five dollars: six times the cost, eight times the time. [click] And a person writing this by hand? The benchmark sizes a full problem at about 40 hours. On this scale both agent runs are a rounding error. [click] So the question isn't one-shot versus human. It's what you pay at the next change.
- **Visual**: Horizontal bars of wall-clock time: one-shot 3 min, structured 26 min, a person ~40 h (one per click); callout.
- **Linked content**: dry-run/RESULTS.md; SCB human estimate `[verify]`

## 50. Match the effort to how long the code lives

- **Section**: Debrief
- **Title**: Match the effort to how long the code lives
- **Narrative**: So when do you one-shot? [click] When you'll throw it away: a spike, a one-off analysis, a prototype to look at. Fine, go fast. [click] When the code lives, changes and others build on it, run the loop. Especially when it touches data you can't easily restore. [click] Most of what a data team ships lives for years. In the loop, people spend their time on judgement, not on typing. That's speed and control together.
- **Visual**: Two cards with lists (one-shot is fine / run the loop) and a callout.
- **Linked content**: none

## 51. Beyond the inner loop

- **Section**: Beyond the inner loop
- **Type**: Section divider
- **Title**: Beyond the inner loop
- **Narrative**: Fifteen minutes on what happens when this leaves your laptop.
- **Visual**: Section layout.
- **Linked content**: none

## 52. The same loop scales from you to the team

- **Section**: Beyond the inner loop
- **Title**: The same loop scales from you to the team
- **Narrative**: Today you worked at the first level. [click] Personal: you and your agents. Your own work gets faster; the team's process stays the same. [click] Team: the skills and AGENTS.md you used today live in the repo, so anyone can rerun the same workflow, and plans get reviewed before code. [click] Connected: agents working across team boundaries, through contracts. Spotify had agents open over 1,500 merged PRs in other teams' repos for fleet-wide changes. Each level only works on top of the previous one.
- **Visual**: Three panels, one per click: one person with three agents; a team with shared context; two teams joined by a contract.
- **Linked content**: Dataminded Agentic maturity ladder; [Spotify background coding agent](https://engineering.atspotify.com/2025/11/spotifys-background-coding-agent-part-1)

## 53. In data, validation runs twice

- **Section**: Beyond the inner loop
- **Title**: In data, validation runs twice
- **Narrative**: Here's the twist for data. In software, once code is tested and deployed, it behaves the same tomorrow. [click] In data you test code and dev data while you build, like today. [click] But the data changes every day, so validation has to run again at every load in production, even when nobody touched the code. On Thursday the code didn't change, the data did. In a Monte Carlo survey, a vendor, so take it with salt, 74 percent of data teams said the business finds data issues before they do. Green tests, wrong numbers. Remember the orphaned row.
- **Visual**: Timeline: inner loop checks on dev data, deploy marker, production loads Mon–Thu with Thursday failing (coral); callout.
- **Linked content**: [Monte Carlo State of Data Quality 2023](https://tdwi.org/articles/2023/05/04/data-downtime-nearly-doubled-survey.aspx)

## 54. Agents take the first pass in the outer loop too

- **Section**: Beyond the inner loop
- **Title**: Agents take the first pass in the outer loop too
- **Narrative**: The same pattern, agent first and a person on the risk, shows up in the outer loop. [click] Review agents in CI: Uber runs one on over 90 percent of its diffs. [click] Agents started from a chat thread that open a PR in the team template: Stripe merges over a thousand of those a week. [click] And triage: an alert fires, an agent arrives with a diagnosis and a proposed fix, and a person approves. All of it rests on the same foundations: CI, tests, a review habit.
- **Visual**: Three cards with icons and stats (Uber, Stripe, triage).
- **Linked content**: [Uber uReview](https://www.uber.com/blog/ureview/); [Stripe Minions](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents); [Pragmatic Engineer: AI SRE](https://newsletter.pragmaticengineer.com/p/ai-sre)

## 55. What to do on Monday

- **Section**: Beyond the inner loop
- **Title**: What to do on Monday
- **Narrative**: Four things you can do on Monday, in your own repos. [click] Write an AGENTS.md by hand for one repo. Ten lines. [click] Copy the grilling skill and ask for questions before code. [click] Make CI the gate, for agents as much as for people. [click] And add a fresh review on every non-trivial change. None of it needs a platform or a budget.
- **Visual**: Numbered rows, one per click.
- **Linked content**: Repo skills and agents

## 56. Speed and control, together

- **Section**: Beyond the inner loop
- **Title**: Speed and control, together
- **Narrative**: Five things to take back. [click] Score the code, not only the tests: passing is the easy part. [click] Design before code: let the agent ask its questions first. [click] Rules in code and checks in CI, not in the prompt. [click] Review in a fresh context. [click] And match the effort to how long the code lives. None of it slows you down for long. All of it keeps you fast at the next change.
- **Visual**: Values layout, five badges, one per click.
- **Linked content**: none

## 57. Thank you

- **Section**: Beyond the inner loop
- **Title**: Thank you
- **Narrative**: Questions? The repo stays open: try another workflow on the ETL track.
- **Visual**: Thanks layout.
- **Linked content**: none
