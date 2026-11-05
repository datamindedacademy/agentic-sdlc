---
layout: default
outline: 8
tag: Why
---

# In the inner loop, <span class="dm-accent">the agent types and you decide</span>

<!--
Here's the inner loop with an agent in it. Same three steps you know from building a dbt model or a Spark job.

[click] Design: the agent reads the spec and lists what is unclear. You choose, and it gets written down.

[click] Implement: the agent writes the code and the tests and runs them. You steer: keep it to the design, read the tests.

[click] Validate: a fresh agent reviews. You judge which findings are real. The agent does the typing in every step. You make the decisions in every step.
-->

<p class="lead">The same three steps you already run on a dbt model or a Spark job. What changes is who does what.</p>
<div class="cmp mt-4" style="--cols: 0.8fr 1.4fr 1.4fr"><div class="cmp-row"><div class="cmp-h">STEP</div><div class="cmp-h">THE AGENT</div><div class="cmp-h v">YOU</div></div><div v-click class="cmp-row"><div class="cmp-r" style="color:var(--dm-navy)">Design</div><div class="cmp-n">Reads the spec and the code, lists what is unclear, proposes options with a recommendation</div><div class="cmp-n"><b>Choose.</b> Answer the open questions, agree the structure, write it down in DESIGN.md</div></div><div v-click class="cmp-row"><div class="cmp-r" style="color:var(--dm-navy)">Implement</div><div class="cmp-n">Writes the code and its tests, runs lint and tests, fixes what fails</div><div class="cmp-n"><b>Steer.</b> Keep it to the design; stop it when it wanders; read the tests</div></div><div v-click class="cmp-row"><div class="cmp-r" style="color:var(--dm-navy)">Validate</div><div class="cmp-n">A fresh reviewer agent checks the change against the spec and the design</div><div class="cmp-n"><b>Judge.</b> Which findings are real, and is this what we meant?</div></div></div>
