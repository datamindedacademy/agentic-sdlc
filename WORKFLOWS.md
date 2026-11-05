# Workflows

Whatever workflow you use, each checkpoint has to leave the same things behind:
- a design before code (`DESIGN.md`);
- your own tests, green;
- a review by a context that didn't write the code.

How you get there is up to you. Put each workflow on the board under its own name (`make score MODEL=... HARNESS=...`), so the comparison shows on the board.

## Default: the guided path

It's already in this repo. Nothing to install, and it works in OpenCode and Claude Code.

| Piece | Where | What it does |
|---|---|---|
| `AGENTS.md` | root | A short, hand-written standing context. (Generated context files tend to *lower* agent success; see the ETH study, arXiv 2602.11988.) |
| `explain-the-code` | `.claude/skills/` | Understand: explains the spec and the code, then quizzes you |
| `grilling` | `.claude/skills/` | Design: one round of questions per decision tree level, with a recommended answer each ([Matt Pocock](https://github.com/mattpocock/skills), MIT) |
| `tdd` | `.claude/skills/` | Implement: red → green → refactor, with guidance on what a good test is ([Matt Pocock](https://github.com/mattpocock/skills), MIT) |
| `fresh-review` + `reviewer` | `.claude/skills/`, `.opencode/agents/`, `.claude/agents/` | Review: a subagent with no edit rights reviews in a fresh context |
| `opencode.json` | root | Permissions: edits allowed; common commands allowed; everything else asks first; `git push` and `rm -rf` denied |

**Typical checkpoint:**
1. "Use explain-the-code for checkpoint 2."
2. "Grill me on the design."
3. "Implement it with tdd."
4. "@reviewer review checkpoint 2 of exercise/db." (In Claude Code, ask it to use the reviewer agent.)
5. "Fix the real findings in REVIEW.md."
6. `make score`.

## Other frameworks to try

Install them in your devcontainer only. Each one replaces the default for a run, so try them on a fresh track (`make reset`) or a later checkpoint, and compare the rows on the board.

| Framework | What changes | Install (Claude Code) | Notes |
|---|---|---|---|
| **[superpowers](https://github.com/obra/superpowers)** (MIT) | Takes over the whole loop: brainstorm → spec → plan → subagent TDD → review, triggering on its own | `/plugin install superpowers@claude-plugins-official` | A SessionStart hook drives it. Built for long autonomous runs; watch how much control you keep. |
| **[pstack](https://github.com/cursor/plugins/tree/main/pstack)** ("poteto", MIT) | `/poteto-mode` routes the goal to a playbook; parallel agents (`/arena`, `/swarm`), review skills (`/interrogate`, `/blast-radius`), `/unslop` | `/plugin marketplace add cursor/plugins` then `/plugin install pstack@cursor-plugins` | Cursor-first. Port for Codex and Copilot: [michael-denyer/pstack-claude](https://github.com/michael-denyer/pstack-claude). |
| **[Elephant-Goldfish](https://github.com/google/elephant-goldfish-model)** (Apache-2.0) | The elephant (deep context) drafts the design; goldfish (fresh-context subagents) review it before you approve | `claude plugin marketplace add google/elephant-goldfish-model` then `claude plugin install egm@egm` | Needs subagents. Heavy for small fixes, strong for design. |
| **[Matt Pocock's full set](https://github.com/mattpocock/skills)** (MIT) | More than grilling and tdd: `prototype`, `code-review`, `diagnosing-bugs`, `wayfinder` | `claude plugin install mattpocock-skills@claude-plugins-official` | Other agents: `npx skills@latest add mattpocock/skills`. |
| **Your own harness** | Whatever you built in the Academy | – | The repo only needs a harness that reads `AGENTS.md` and skills. |

OpenCode reads skills from `.claude/skills/`, `.agents/skills/` and `.opencode/skills/`. A framework that ships plain `SKILL.md` files can be copied into one of those folders.

## Context tools: measure, don't believe

| Tool | What it claims | What independent measurements found | Try it |
|---|---|---|---|
| **[RTK](https://github.com/rtk-ai/rtk)** | 60–90% fewer tokens from shell output | measured on bash output only | `rtk init` (Claude Code hook) or `rtk init --codex`; `rtk gain` shows the savings |
| **[Context7](https://context7.com)** | Current library docs | an account and network needed; little gain on stdlib-only problems | `npx ctx7 setup` |
| **[caveman](https://github.com/JuliusBrussee/caveman)** | 65% fewer tokens | an independent test (86 paired tasks) found about 8.5% fewer output tokens and no quality gain; "answer concisely" gets most of it | slide only; telemetry is on by default |

The evidence that holds up is plainer: run lint on every edit, trim tool output to what failed, keep the context short and hand-written, and review in a fresh context.
