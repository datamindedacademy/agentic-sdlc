---
layout: default
outline: 34
tag: 'How much to hand over'
clicks: 5
---

# Four questions before you hand over

<div style="width: 92%; margin: 1.4rem auto 0; font-size: 1.15rem"><Checklist tone="navy" reserve :show="Math.min($clicks, 4)" :active="$clicks <= 4 ? [$clicks] : []" :rule="$clicks >= 5" /></div>

<!--
The field is a picture. Here it is as four questions you can ask out loud before you hand a change to an agent.

[click] One: is the task clear enough to write down? That's the up axis, how well it's written down, like Lien's ticket. The question asks whether it can be written down; the axis asks whether it has been.

[click] Two: can a machine check done? That's the across axis.

[click] Three: is the check independent of whoever wrote the code? Also the across axis: remember the agent's green test on calendar days, same author, same blind spot.

[click] Four, the one the field holds constant: is a mistake small and easy to undo? The lock at Ship and run keeps a mistake small, and version control lets you go back to Friday's version: together they make undo cheap. A renamed column in a dev schema is small; a deleted production table is not. Start with a person on every change.

[click] The rule: more yeses, and you can hand over more. And whatever you hand over, a person still decides what ships. The checklist also tells you where to invest: if three of your tickets fail on "can a machine check done?", that's the check to build first, and an agent can help you build it. Take question one: can you write it down? Writing a change down for an agent has a name now: a spec.
-->
