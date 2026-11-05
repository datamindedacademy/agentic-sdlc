---
layout: default
outline: 21
tag: Design before code
---

# Pick any workflow, <span class="dm-accent">keep the checkpoints</span>

<!--
You don't have to use our workflow.

[click] The default is in the repo, nothing to install.

[click] Superpowers takes over the whole loop and triggers by itself; watch how much control you keep.

[click] Pstack routes your goal to a playbook and runs agents in parallel.

[click] Elephant-Goldfish has one agent with deep context write the design, and fresh agents review it. They differ a lot. What matters is that you still end each checkpoint with a design, green tests and a review. The board will show which did best.
-->

<div class="grid grid-cols-4 gap-6 mt-24">
<div v-click><DmCard header="Default" tone="violet"><div class="text-lg">In the repo: explain, grill, tdd, fresh review</div></DmCard></div>
<div v-click><DmCard header="superpowers" tone="navy"><div class="text-lg">Takes over the whole loop on its own</div></DmCard></div>
<div v-click><DmCard header="pstack" tone="navy"><div class="text-lg">Playbooks, parallel agents, review skills</div></DmCard></div>
<div v-click><DmCard header="Elephant-Goldfish" tone="navy"><div class="text-lg">Deep-context author, fresh-context reviewers</div></DmCard></div>
</div>
