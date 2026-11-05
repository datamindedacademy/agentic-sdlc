---
layout: default
outline: 11
tag: Why
---

# You and a one-shot agent build <span class="dm-accent">the same tool</span>

<!--
Here's the game.

[click] You get a spec, one checkpoint at a time: a SQLite migration tool. You only see the next spec after you score the current one, like requirements at work.

[click] You build it with your agent, in a loop.

[click] At the same time, a one-shot agent gets each spec as one prompt and runs on its own. No steering, no instructions file.

[click] After each checkpoint, make score puts both on the board: hidden tests, erosion, verbosity, and how much code changed. Pick any model and harness you like; the board records which one.
-->

<DmSteps dir="horizontal" class="mt-28"><div v-click><DmStep n="1" label="Spec">A checkpoint arrives. You only see the next one after scoring.</DmStep></div><div v-click><DmStep n="2" label="You + agent">Understand, design, implement, review</DmStep></div><div v-click><DmStep n="3" label="One-shot">Same spec, one prompt, no steering, in the background</DmStep></div><div v-click><DmStep n="4" label="Board">Hidden tests, erosion, verbosity, churn, side by side</DmStep></div></DmSteps>
