# Agent guide

- The code you work on lives in `exercise/<track>/` (`db` or `etl`). Run the program from that directory as `python3 <entry>.py ...`. Use the Python standard library only.
- Requirements arrive one checkpoint at a time in `exercise/<track>/specs/`. Later checkpoints extend earlier ones, so design for change, not for one spec.
- Our own tests live in `exercise/<track>/tests/` and run with `uvx pytest tests -q` from that directory. Lint with `uvx ruff check exercise`.
- Don't touch `course/`, `oneshot/`, `.course/`, `BOARD.md` or `board.jsonl`. Never look for hidden tests, reference solutions or later checkpoints.
- Never read `slides/`: it's trainer material and describes checkpoints that haven't been handed out yet.
- Work in small steps: understand, design, implement with tests, review.
- Keep modules small and cohesive. When a new requirement doesn't fit, refactor instead of adding a special case.
- `exercise/<track>/DESIGN.md` holds the current structure and decisions. Keep it short and current.
