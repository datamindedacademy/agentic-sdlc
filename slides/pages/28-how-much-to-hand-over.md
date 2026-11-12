---
layout: default
outline: 28
tag: 'How much to hand over'
clicks: 2
---

# How much to hand over

<div style="position: absolute; top: 1.2rem; right: 3.2rem; width: 36%"><Loops corner :markers="{ decide: ['agent', 'head'], design: ['agent', 'head'], write: 'agent', check: ['agent', 'head'], ship: ['agent', 'lock'] }" /></div>
<div v-click style="margin-top: 5rem; max-width: 55%">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">GOAL</div>
  <p class="font-bold" style="font-size: 2rem; line-height: 1.3; margin-top: 0.6rem; color: var(--dm-navy)">Decide per change how much an agent runs.</p>
</div>
<div v-click style="margin-top: 2rem; max-width: 55%">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">TRADE-OFF</div>
  <p style="font-size: 1.25rem; margin-top: 0.4rem; color: var(--dm-navy)">Hand over more: faster,<br>and you see less of what it did.</p>
</div>

<!--
We know where an agent can work. Now the question everyone asks next: how much of the loop do I hand over? The answer comes per change, and the same team gives different answers in the same week.

[click] The goal: decide per change how much an agent runs.

[click] The trade-off: hand over more and you go faster, but you see less of what it did. Let's start with where teams actually stand today.
-->
