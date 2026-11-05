# Agentic SDLC

**Module:** Agentic SDLC, the AI Academy module (Thursday morning, 4h: about 75 min theory in five short blocks, the rest hands-on). The skillboost (9 Dec) uses the same deck with shorter theory, about 50 min. Agenda: see the repo's COURSE.md.

**Timing:** Why 20 · Setup 15 (hands-on) · Design before code 15 · Checkpoints 1–2 · Review and gates 10 · Checkpoint 3 and the explain test · Debrief 35 · Beyond the inner loop 15.

**The story.** Agents pass benchmarks, then the spec changes. The deck sets up one claim, *control is not the price of speed, it's how you keep it*, and the exercise tests it: each participant builds a tool against a changing spec with a structured loop, while a one-shot agent builds the same tool in the background. Each theory block comes right before the moment it's used. The debrief uses our own dry run as the reference: pass rates tie, the code doesn't.

**Voice.** Same as the agents-in-production deck: plain words, an everyday comparison for every new idea, one idea per slide, action titles. Less text on the slide; the speaker carries it.

**Build rule.** Things appear when the speaker talks about them. Every `[click]` in the narrative is one `v-click` on the slide.

**Sources.** Hannes's Agentic SDLC assessment and maturity ladder (with their linked sources), the SlopCodeBench paper (arXiv 2603.24755), and our dry run (`dry-run/oneshot-vs-workflow` branch). Items marked `[verify]` aren't checked against the primary source yet.

**Global TODOs**
- TODO: `[verify]` the ETH AGENTS.md study (arXiv 2602.11988) and the SCB "~40 h per problem" estimate before teaching.
- TODO: Swap the dry-run numbers for the numbers from the dry run with Jonny if they differ.
- TODO: Decide which blocks the skillboost drops to get to about 50 min of theory.

---

## 1. Agentic SDLC

- **Section**: Why
- **Type**: Cover
- **Title**: Agentic SDLC
- **Narrative**: Welcome. For the next four hours you build one tool with an agent, against a spec that keeps changing. A one-shot agent builds the same tool next to you, on its own. At the end we compare the two, and not only on whether the tests pass.
- **Visual**: Cover layout. Subtitle "Speed and control in the inner loop". `date: AI Academy`.
- **Linked content**: none

## 2. Agents ace the benchmark, then the spec changes

- **Section**: Why
- **Title**: Agents ace the benchmark, then the spec changes
- **Narrative**: Coding agents score very well on the benchmarks you read about. Those benchmarks give the agent one issue and check one patch. [click] Real code lives longer than that. SlopCodeBench builds one tool over several checkpoints, and every checkpoint changes the spec, the way requirements change at work. [click] So the agent has to extend its own code, again and again. [click] And then the scores drop hard: the best model in the paper passes every test of every checkpoint in 14.8% of the problems. Core tests pass around 67% of the time. It's not that agents can't code. It's that they write code that's hard to change.
- **Visual**: Three cards, one per click: SWE-bench style, SlopCodeBench, best strict solve 14.8% (violet).
- **Linked content**: [SlopCodeBench](https://www.scbench.ai/); paper arXiv 2603.24755, Table 1

## 3. Every checkpoint, the code gets a bit harder to change

- **Section**: Why
- **Title**: Every checkpoint, the code gets a bit harder to change
- **Narrative**: The benchmark measures two more things besides tests. [click] Erosion: how much of the code's complexity sits in functions that are already too complex. Think of a kitchen drawer where everything ends up. [click] Verbosity: copy-pasted blocks, wrappers that do nothing, the typical AI filler. [click] In the paper both go up checkpoint after checkpoint for every model. Tests tell you it works today. Erosion tells you what tomorrow costs. You'll see both numbers for your own code today.
- **Visual**: Two cards (Erosion, Verbosity) one per click, then a banner.
- **Linked content**: [SlopCodeBench](https://www.scbench.ai/); `scb-check` (static, no LLM judge)

## 4. Writing code shrinks, design and review grow

- **Section**: Why
- **Title**: Writing code shrinks, design and review grow
- **Narrative**: Here's the whole lifecycle, the five phases you know. This is roughly where a team's time goes today: most of it in implementation. [click] And this is where we think it goes once agents do the typing. Implementation shrinks from 40 to 15. Design doubles, to 40. Testing and review stay big, but change shape. Writing code is cheap now. Knowing what to write, and checking it, is not. These are our estimates from the assessment we run with clients, not a law of nature.
- **Visual**: A two-row comparison: today vs agent-native share per phase. The agent-native row appears on the click, with design and implementation highlighted.
- **Linked content**: Dataminded Agentic SDLC assessment (https://claude.ai/artifact/QrBad4hSD7tHNHC6mLp3bx)

## 5. Two loops: the one you run alone, and the one your team runs

- **Section**: Why
- **Title**: Two loops: the one you run alone, and the one your team runs
- **Narrative**: Software engineers talk about two loops. [click] The inner loop is what you do alone: design a bit, write it, run it, test it, fix it. Dozens of times a day. [click] The outer loop is everything after you push: review, CI, merge, deploy, monitor, and back to planning. Slower, and shared with your team and the business. The framing is borrowed from software. For data it works the same, with one twist we'll get to at the end.
- **Visual**: Two cards, one per click: inner loop (navy), outer loop (violet).
- **Linked content**: Inner/outer loop framing (Sourcegraph, borrowed from software)

## 6. Today we work on the inner loop: design, implement, validate

- **Section**: Why
- **Title**: Today we work on the inner loop: design, implement, validate
- **Narrative**: Today is about the inner loop: design, implement, validate. That's where agents changed the most, and where it's easiest to lose control without noticing. Planning stays out. The outer loop gets fifteen minutes at the end.
- **Visual**: Statement layout with the title only.
- **Linked content**: none

## 7. When code is cheap, review becomes the bottleneck

- **Section**: Why
- **Title**: When code is cheap, review becomes the bottleneck
- **Narrative**: So agents write code faster. Does the team get faster? [click] Faros AI looked at telemetry from 22,000 developers on 4,000 teams. [click] With high AI adoption, more work gets done. But review time goes up, and so do bugs and incidents per change. The bottleneck didn't go away, it moved: from writing to checking. If you only speed up the writing, you pile up work in front of review.
- **Visual**: Left: Stat "22,000". Right: card "What went up".
- **Linked content**: [Faros AI: The Acceleration Whiplash](https://www.faros.ai/research/ai-acceleration-whiplash)

## 8. Fast and shallow is debt with interest

- **Section**: Why
- **Title**: Fast and shallow is debt with interest
- **Narrative**: Three people who build with agents every day say the same thing in different words. [click] Kent Beck: code has two kinds of value, the features it has today and the futures it keeps open. One-shot from a big spec is waterfall again. [click] Dex Horthy: two to three times faster at human quality beats ten times faster slop, and you get there by aligning up front. [click] Matt Pocock: stop trying to one-shot good code; build a fast loop that gets you there. Fast and shallow is debt, and agents pay it back with interest at the next change.
- **Visual**: Three quote cards, one per click.
- **Linked content**: [Kent Beck: Software Engineering in the Age of AI](https://www.youtube.com/watch?v=F8fBgDCf2Y4); [Why Software Factories Fail](https://github.com/humanlayer/advanced-context-engineering-for-coding-agents/blob/main/wsff.md); [Matt Pocock: Fixing the PR Bottleneck](https://www.youtube.com/watch?v=LlgiOCmFG_w)

## 9. Control is not the price of speed. It's how you keep it.

- **Section**: Why
- **Title**: Control is not the price of speed. It's how you keep it.
- **Narrative**: Many of you are worried about losing control when agents write the code. Fair. Today's claim is that you don't have to choose. The checks that give you control are the same ones that let you go fast next week, when the spec changes again. You'll test that claim yourself.
- **Visual**: Statement layout with the title only.
- **Linked content**: none

## 10. Agents amplify the loops you already have

- **Section**: Why
- **Title**: Agents amplify the loops you already have
- **Narrative**: None of this works on sand. Four foundations from our assessment. [click] Version control and CI for everything: no hand edits in a console or a notebook. [click] Validation loops that actually run, and someone acts on the result. [click] A review habit: if you don't review each other well today, an agent won't fix that. [click] And a written process, because agents follow whatever you have, gaps included. In the exercise these are already in place: CI, lint, a test folder. That's on purpose.
- **Visual**: 2×2 cards, one per click.
- **Linked content**: Dataminded Agentic SDLC assessment, foundations

## 11. You and a one-shot agent build the same tool

- **Section**: Why
- **Title**: You and a one-shot agent build the same tool
- **Narrative**: Here's the game. [click] You get a spec, one checkpoint at a time: a SQLite migration tool. You only see the next spec after you score the current one, like requirements at work. [click] You build it with your agent, in a loop. [click] At the same time, a one-shot agent gets each spec as one prompt and runs on its own. No steering, no instructions file. [click] After each checkpoint, make score puts both on the board: hidden tests, erosion, verbosity, and how much code changed. Pick any model and harness you like; the board records which one.
- **Visual**: Four horizontal steps, one per click.
- **Linked content**: Repo README and COURSE.md

## 12. Open the Codespace and start the one-shot

- **Section**: Hands-on
- **Title**: Open the Codespace and start the one-shot
- **Narrative**: Fifteen minutes. Open the Codespace, log in to your model, and run these two commands. The first one hands you checkpoint 1 in exercise/db. The second starts the one-shot baseline in the background. Then take a look around: AGENTS.md, the skills folder, and what make score prints.
- **Visual**: Code block with the two commands, a muted line with the tour.
- **Linked content**: COURSE.md, Setup

## 13. Design before code

- **Section**: Design before code
- **Type**: Section divider
- **Title**: Design before code
- **Narrative**: Before you start checkpoint 1: what you give the agent decides what you get back.
- **Visual**: Section layout.
- **Linked content**: none

## 14. The agent builds from what you give it

- **Section**: Design before code
- **Title**: The agent builds from what you give it
- **Narrative**: An agent can't ask a colleague over coffee. Everything it knows comes from what's in its context. [click] A standing instructions file, AGENTS.md. [click] Skills: packaged know-how that loads only when a task needs it, so it doesn't fill the context the rest of the time. [click] The spec. [click] And your tests, which say what done means in a way the agent can check. That is the agent's whole world. Garbage in, garbage out, and stale in, stale out.
- **Visual**: Four horizontal steps, one per click.
- **Linked content**: [Anthropic: effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)

## 15. Keep AGENTS.md short and write it yourself

- **Section**: Design before code
- **Title**: Keep AGENTS.md short and write it yourself
- **Narrative**: Two findings that surprised me. [click] A study from ETH found that context files generated by an agent tend to make agents worse, not better. Hand-written and short works. [click] And Chroma tested 18 models: the longer the input, the worse the answers, even when everything needed is in there. So more context is not better context. The AGENTS.md in your repo is twenty lines, on purpose.
- **Visual**: Two cards, one per click.
- **Linked content**: ETH study arXiv 2602.11988 `[verify]`; [Chroma: Context Rot](https://www.trychroma.com/research/context-rot)

## 16. Understand the code before you steer it

- **Section**: Design before code
- **Title**: Understand the code before you steer it
- **Narrative**: Step one of every checkpoint: understand. Tomorrow you'll work on code you didn't write, and that's normal now. [click] The explain-the-code skill makes the agent walk you through the spec and the code, and then quiz you. If you can't answer, you can't steer. [click] Research on teams that vibe-code found exactly this risk: people settle for the first draft and slowly lose the skill to judge it. Juniors risk becoming prompt writers instead of engineers.
- **Visual**: Two cards, one per click.
- **Linked content**: [Vibe Coding in Product Teams](https://arxiv.org/abs/2509.10652)

## 17. Let the agent ask its questions before it builds

- **Section**: Design before code
- **Title**: Let the agent ask its questions before it builds
- **Narrative**: Step two: design. Left alone, an agent guesses where the spec is vague, and it guesses quietly. [click] The grilling skill flips that: before any code, it lists the open questions. [click] For each one it recommends an answer, so you can go fast where you agree. [click] You decide, and the decisions go in DESIGN.md. That file is what the next checkpoint builds on.
- **Visual**: Three horizontal steps, one per click, muted attribution.
- **Linked content**: [Matt Pocock: grill-with-docs](https://www.aihero.dev/grill-with-docs); [mattpocock/skills](https://github.com/mattpocock/skills)

## 18. Tests first give the agent a target it can't fake

- **Section**: Design before code
- **Title**: Tests first give the agent a target it can't fake
- **Narrative**: Step three: implement, tests first. [click] Red, green, refactor. A failing test is a target the agent can run itself, a hundred times, without you. And the refactor step is where erosion gets paid down. [click] One warning: agents are very good at making tests pass. Sometimes by writing tests that test nothing. Read the tests, not only the code.
- **Visual**: Two cards, one per click.
- **Linked content**: tdd skill, after Matt Pocock (MIT)

## 19. Judgement to the model, rules to code

- **Section**: Design before code
- **Title**: Judgement to the model, rules to code
- **Narrative**: Birgitta Böckeler at Thoughtworks has two useful words. [click] Computational checks: lint, type checks, tests. Milliseconds, free, same answer every time. Run them on every edit, and let the agent fix what they flag. [click] Inferential: asking a model. Use it for what needs judgement: design, naming, review. Anything you can write down as a rule belongs in code, not in a prompt.
- **Visual**: Two cards, one per click.
- **Linked content**: [Böckeler: Harness engineering for coding agent users](https://martinfowler.com/articles/harness-engineering.html)

## 20. Every step leaves something you can check

- **Section**: Design before code
- **Title**: Every step leaves something you can check
- **Narrative**: Put together, this is the default loop for every checkpoint. The point is not the skills; it's what each step leaves behind. [click] After understanding, you can answer three questions. [click] After design, there's a DESIGN.md. [click] After implementing, your tests are green and make check passes. [click] After review, there's a REVIEW.md and the real findings are fixed. If a step leaves nothing you can check, you skipped it.
- **Visual**: Four horizontal steps, one per click.
- **Linked content**: COURSE.md, WORKFLOWS.md

## 21. Pick any workflow, keep the checkpoints

- **Section**: Design before code
- **Title**: Pick any workflow, keep the checkpoints
- **Narrative**: You don't have to use our workflow. [click] The default is in the repo, nothing to install. [click] Superpowers takes over the whole loop and triggers by itself; watch how much control you keep. [click] Pstack routes your goal to a playbook and runs agents in parallel. [click] Elephant-Goldfish has one agent with deep context write the design, and fresh agents review it. They differ a lot. What matters is that you still end each checkpoint with a design, green tests and a review. The board will show which did best.
- **Visual**: Four cards, one per click.
- **Linked content**: WORKFLOWS.md

## 22. Measure tools, don't believe their README

- **Section**: Design before code
- **Title**: Measure tools, don't believe their README
- **Narrative**: A word on the token savers and context tools you'll see on LinkedIn: RTK, Context7, caveman. [click] Caveman claims 65% fewer tokens. [click] An independent test on 86 paired tasks found about 8.5%, and no quality gain. Telling the model to answer concisely gets you most of that. Some tools do help: RTK trims shell output and shows what it saved. Measure on your own work. That's a stretch exercise today.
- **Visual**: Two cards, one per click.
- **Linked content**: WORKFLOWS.md, Context tools; research note context-and-efficiency-tools

## 23. Checkpoint 1: 30 minutes

- **Section**: Hands-on
- **Title**: Checkpoint 1: 30 minutes
- **Narrative**: Thirty minutes. Follow the loop, then make score and make next. After that, a break, and checkpoint 2, where the requirements change.
- **Visual**: Code block with the loop and the two commands.
- **Linked content**: COURSE.md

## 24. Who checks the agent?

- **Section**: Review and gates
- **Type**: Section divider
- **Title**: Who checks the agent?
- **Narrative**: Two checkpoints in. Before the third: who reviews the agent's work, and what can it not talk its way past?
- **Visual**: Section layout.
- **Linked content**: none

## 25. A fresh context sees what the author can't

- **Section**: Review and gates
- **Title**: A fresh context sees what the author can't
- **Narrative**: You can't proofread your own text well, because you read what you meant to write. Agents have the same problem, and a long context makes it worse. [click] The agent that wrote the code knows what it meant. [click] So the review runs in a fresh context: a subagent that never saw the conversation, and that can't edit, only read and report. [click] It writes a REVIEW.md, and you decide which findings are real. Keep an eye on what it finds that your tests didn't.
- **Visual**: Three horizontal steps, one per click.
- **Linked content**: fresh-review skill, reviewer agent; Chroma Context Rot

## 26. A rule in the prompt is a suggestion, CI is a law

- **Section**: Review and gates
- **Title**: A rule in the prompt is a suggestion, CI is a law
- **Narrative**: Same idea as in the agents-in-production module. [click] A rule in AGENTS.md is a suggestion. The agent follows it most of the time. [click] A rule in CI is a law: lint and your own tests run on every push, and red means it doesn't merge. The agent can't argue with a pipeline. Notice that CI runs your tests, not the hidden ones: writing the tests is part of the work.
- **Visual**: Two cards, one per click.
- **Linked content**: .github/workflows/ci.yml

## 27. Let the risk of a change decide who reviews it

- **Section**: Review and gates
- **Title**: Let the risk of a change decide who reviews it
- **Narrative**: You can't read every line agents write. So decide up front who reviews what, based on risk. [click] Docs and config with passing checks: an agent review is enough. [click] A new pipeline or a schema change: a human looks. [click] Anything touching access or personal data: two people. [click] Uber runs agent review on over 90% of about 65,000 diffs a week, and engineers rate three quarters of the comments useful. Agents take the first pass, people go where it matters.
- **Visual**: Three horizontal steps, one per click, then a muted Uber line.
- **Linked content**: Dataminded assessment, Review agents & risk tiers; [Uber uReview](https://www.uber.com/blog/ureview/)

## 28. Checkpoint 3: include the fresh review

- **Section**: Hands-on
- **Title**: Checkpoint 3: include the fresh review
- **Narrative**: Thirty minutes. This time don't skip the review. Then score, and we do the explain test in pairs.
- **Visual**: Code block.
- **Linked content**: COURSE.md

## 29. Can you explain your code faster than the one-shot's?

- **Section**: Hands-on
- **Title**: Can you explain your code faster than the one-shot's?
- **Narrative**: Pair up and swap screens. Ask each other three questions about your code. [click] One about structure. [click] One about an edge case. [click] One about the future: where would checkpoint 4 land? Then ask the same three about the one-shot code. Which answers came faster?
- **Visual**: Three horizontal steps, one per click.
- **Linked content**: COURSE.md, explain test

## 30. What the board says

- **Section**: Debrief
- **Type**: Section divider
- **Title**: What the board says
- **Narrative**: Let's look at the board, and at what we saw when we ran this ourselves.
- **Visual**: Section layout.
- **Linked content**: none

## 31. Pass rates tie, the code doesn't

- **Section**: Debrief
- **Title**: Pass rates tie, the code doesn't
- **Narrative**: We ran this ourselves before the course, agents only, no humans. Database problem, after checkpoint 3. Look at the first column: all three pass 84 of 86 hidden tests. If you only looked at tests, you'd call it a tie. [click] Now the rest. Erosion 0.82 and 0.81 for the one-shot runs, 0.23 for the structured one. The longest function: over a hundred lines against 39. Same tests passing, very different code to live with. Even the bigger model, Opus, doesn't fix it on its own. Compare this with your board.
- **Visual**: Comparison table, three runs × four metrics; the structured row's quality numbers appear in violet on the click.
- **Linked content**: agentic-sdlc branch `dry-run/oneshot-vs-workflow`, dry-run/RESULTS.md

## 32. One-shot only adds code

- **Section**: Debrief
- **Title**: One-shot only adds code
- **Narrative**: Here's how you get there. Look at the churn: lines added and removed per checkpoint. [click] The one-shot run added a hundred lines and removed one, then added 271 and removed one. It bolts the new requirement on and never touches what's there. [click] The structured run removed 202 lines at checkpoint 3. It reshaped the code for the new spec. That's the refactor step paying down erosion. What does your churn say?
- **Visual**: Two cards, one per click.
- **Linked content**: dry-run/results-table.md

## 33. The review found a bug the hidden tests missed

- **Section**: Debrief
- **Title**: The review found a bug the hidden tests missed
- **Narrative**: My favourite result. At checkpoint 3, the fresh-context review flagged something. [click] Foreign keys were only checked from one side. [click] We probed it: a migration happily left an orphaned child row and exited with code 0. Success. [click] And the hidden tests, the benchmark's own, were all still green. That's the data engineer's nightmare in one example: green tests, wrong data. The review is where the control comes from.
- **Visual**: Three horizontal steps, one per click.
- **Linked content**: dry-run runs/database_migration/structured-sonnet/logs/cp3-REVIEW.md

## 34. Structure costs more, and is still far faster than you

- **Section**: Debrief
- **Title**: Structure costs more, and is still far faster than you
- **Narrative**: The fair question: isn't one-shot just faster? Yes. [click] One-shot did three checkpoints in three minutes for under a dollar. [click] Structured took 26 minutes and five dollars: six times the cost, eight times the time. [click] And a person writing this by hand? The benchmark sizes a full problem at about 40 hours. Both are far faster than us. The question isn't one-shot versus human, it's what you pay at the next change. One-shot looks faster at the moment you ship, and sends the bill later.
- **Visual**: Three stats, one per click.
- **Linked content**: dry-run/RESULTS.md; SCB human estimate `[verify]`

## 35. Match the effort to how long the code lives

- **Section**: Debrief
- **Title**: Match the effort to how long the code lives
- **Narrative**: So when do you one-shot? [click] When you'll throw it away: a spike, a quick analysis, a prototype to look at. Fine. [click] When the code lives, changes and others build on it, run the loop. People spend their time on judgement, not on typing, and the code stays changeable. That's speed and control together.
- **Visual**: Two cards, one per click.
- **Linked content**: none

## 36. Beyond the inner loop

- **Section**: Beyond the inner loop
- **Type**: Section divider
- **Title**: Beyond the inner loop
- **Narrative**: Fifteen minutes on what happens when this leaves your laptop.
- **Visual**: Section layout.
- **Linked content**: none

## 37. The same loop scales from you to the team

- **Section**: Beyond the inner loop
- **Title**: The same loop scales from you to the team
- **Narrative**: Today you worked at the first level. [click] Personal: you and your agents. [click] Team: the skills and AGENTS.md you used today live in the repo, so anyone can rerun the same workflow, and plans get reviewed before code. That's what we just practised, really. [click] Connected: agents working across teams, through contracts. Spotify had agents open over 1,500 merged PRs across teams' repos for fleet-wide changes. Each level only works on top of the previous one.
- **Visual**: Three vertical-ish steps, one per click.
- **Linked content**: Dataminded Agentic maturity ladder; [Spotify background coding agent](https://engineering.atspotify.com/2025/11/spotifys-background-coding-agent-part-1)

## 38. In data, validation runs twice

- **Section**: Beyond the inner loop
- **Title**: In data, validation runs twice
- **Narrative**: Here's the twist for data. In software, once code is tested and deployed, it behaves the same tomorrow. [click] In data you test code and dev data while you build, like today. [click] But the data changes every day, so validation has to run again at every load in production, even when nobody touched the code. In a Monte Carlo survey, a vendor, so a grain of salt, 74% of data teams said the business finds data issues before they do. Green tests, wrong numbers. Remember the orphaned row.
- **Visual**: Two cards, one per click.
- **Linked content**: [Monte Carlo State of Data Quality 2023](https://tdwi.org/articles/2023/05/04/data-downtime-nearly-doubled-survey.aspx)

## 39. Agents take the first pass in the outer loop too

- **Section**: Beyond the inner loop
- **Title**: Agents take the first pass in the outer loop too
- **Narrative**: The same pattern, agent first and person on the risk, shows up in the outer loop. [click] Review agents in CI. [click] Agents started from a Slack thread that open a PR: Stripe merges over a thousand of those a week. [click] And triage: an alert fires, an agent arrives with a diagnosis and a proposed fix, and a person approves it. All of it rests on the same foundations: CI, tests, a review habit.
- **Visual**: Three cards, one per click.
- **Linked content**: [Stripe Minions](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents); [Uber uReview](https://www.uber.com/blog/ureview/); [Pragmatic Engineer: AI SRE](https://newsletter.pragmaticengineer.com/p/ai-sre)

## 40. Speed and control, together

- **Section**: Beyond the inner loop
- **Title**: Speed and control, together
- **Narrative**: Five things to take back. [click] Score the code, not only the tests: passing is the easy part. [click] Design before code: let the agent ask its questions first. [click] Rules in code and checks in CI, not in the prompt. [click] Review in a fresh context. [click] And match the effort to how long the code lives. None of it slows you down for long. All of it keeps you fast at the next change.
- **Visual**: Values layout, five badges, one per click.
- **Linked content**: none

## 41. Thank you

- **Section**: Beyond the inner loop
- **Title**: Thank you
- **Narrative**: Questions? The repo stays open: try another workflow on the ETL track.
- **Visual**: Thanks layout.
- **Linked content**: none
