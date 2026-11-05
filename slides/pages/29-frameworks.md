---
layout: default
outline: 29
tag: Design before code
---

# Pick any workflow, <span class="dm-accent">keep the checkpoints</span>

<!--
You don't have to use our workflow.

[click] The default is in the repo: you decide at every step.

[click] Superpowers takes over the whole loop and triggers by itself. Built for long autonomous runs; watch how much control you keep.

[click] Pstack routes your goal to a playbook and can run agents in parallel.

[click] Elephant-Goldfish has one agent with deep context draft the design and fresh agents review it. They differ a lot. Use whichever you like, as long as each checkpoint still ends with a design, green checks and a review.
-->

<p class="lead">The default is already in the repo. These frameworks are worth a try on a fresh track or a later checkpoint. Each one gets its own row on the board.</p>
<div class="cmp mt-2" style="--cols: 1fr 1.6fr 1fr"><div class="cmp-row"><div class="cmp-h">WORKFLOW</div><div class="cmp-h">WHAT IT DOES</div><div class="cmp-h v">CONTROL YOU KEEP</div></div><div v-click class="cmp-row"><div class="cmp-r">Default</div><div class="cmp-n">explain-the-code → grilling → implement → fresh review. Nothing to install.</div><div class="cmp-n">You decide at every step</div></div><div v-click class="cmp-row"><div class="cmp-r" style="color:var(--dm-navy)">superpowers</div><div class="cmp-n">Takes over the whole loop: brainstorm, plan, subagents, review. Triggers on its own.</div><div class="cmp-n">Less: watch how much</div></div><div v-click class="cmp-row"><div class="cmp-r" style="color:var(--dm-navy)">pstack</div><div class="cmp-n">Routes your goal to a playbook; parallel agents; review skills like blast-radius.</div><div class="cmp-n">Medium</div></div><div v-click class="cmp-row"><div class="cmp-r" style="color:var(--dm-navy)">Elephant-Goldfish</div><div class="cmp-n">A deep-context agent drafts the design; fresh-context agents review it before you approve.</div><div class="cmp-n">High on design</div></div></div>
