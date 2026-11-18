---
name: implement
description: "Implement a piece of work based on a spec or set of tickets."
disable-model-invocation: true
---

Implement the work described by the user in the spec or tickets.

If the user passes a ticket reference, fetch it from the issue tracker and state its title before starting. If the reference is ambiguous, ask.

Write the tests together with the code, at pre-agreed seams. (Changed for this course: the original calls the `tdd` skill, which this repo leaves out.)

Run single test files regularly, and `make check` (lint and the full test suite) once at the end.

Once done, call the Skill tool with "code-review" to review the work.

Commit your work to the current branch.
