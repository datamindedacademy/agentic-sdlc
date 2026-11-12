---
layout: default
outline: 32
tag: 'How much to hand over'
clicks: 5
---

# Four questions before you hand over

<div style="width: 84%; margin: 1.4rem auto 0; font-size: 1.15rem"><Checklist tone="navy" reserve :show="Math.min($clicks, 4)" :active="$clicks <= 4 ? [$clicks] : []" :rule="$clicks >= 5" /></div>

<!--
The field is a picture. Here it is as four questions you can ask out loud before you hand a change to an agent.

[click] One: is the task clear enough to write down? That's the decisions dial, the order ticket.

[click] Two: can a machine check done? That's the checks dial.

[click] Three: is the check independent of whoever wrote the code? Also the checks dial: remember the agent's green test on calendar days, the author grading its own exam.

[click] Four, the one the field doesn't show: is a mistake small and easy to undo? The lock at Ship and run keeps it small, and Friday's commit let you go back. A rename in a dev schema is not a deleted production table. A lock beats a note on the fridge: in that April incident the task said test copy, but the key opened every door. A lock is a key for one door, enforced by the system, like an agent that may only write to one folder.

[click] The rule: more yeses, and you can hand over more. And whatever you hand over, a person still decides what ships. You'll meet these questions again in the exercise.

TODO: Sources for the lock: https://code.claude.com/docs/en/security (Manual mode starts read-only and asks first) and https://anthropic.com/engineering/claude-code-sandboxing (filesystem isolation to specific directories).
-->
