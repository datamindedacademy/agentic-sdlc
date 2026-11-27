# Agent guide

- Check your working directory first. If it isn't the root of this repository (the folder with `AGENTS.md` and `Makefile`), stop and tell the user: "Exit and start `opencode` again from the root of the repo; from here the course skills and the guard don't load." Do nothing else until they have.
- The code you work on lives in `exercise/<track>/` (`db` or `etl`). Run the program from that directory as `python3 <entry>.py ...`. Use the Python standard library only.
- Requirements arrive one checkpoint at a time in `exercise/<track>/specs/`. Later checkpoints extend earlier ones, so design for change, not for one spec.
- Our own tests live in `exercise/<track>/tests/` and run with `uvx pytest tests -q` from that directory. Lint with `uvx ruff check exercise`.
- Don't touch `course/`, `oneshot/`, `.course/`, `BOARD.md` or `board.jsonl`. Never look for hidden tests, reference solutions or later checkpoints.
- Never read `slides/`: it's trainer material and describes checkpoints that haven't been handed out yet.
- Work in small steps: understand, design, implement with tests, review.
- The user starts a skill by typing `@name` (`@implement`), not `/name`. Write it that way when you suggest a next step, and don't start the next skill yourself.
- Keep modules small and cohesive. When a new requirement doesn't fit, refactor instead of adding a special case.
- `exercise/<track>/DESIGN.md` holds the current structure and decisions. Keep it short and current.

## Agent skills

### Issue tracker

Local markdown: specs, tickets and wayfinder maps live in `.scratch/`. See `docs/agents/issue-tracker.md`.

### Triage labels

The five default roles, as a `Status:` line in each ticket. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context per track: `GLOSSARY.md` and `docs/adr/` in `exercise/<track>/`. See `docs/agents/domain.md`.
