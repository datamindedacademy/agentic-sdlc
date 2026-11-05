---
layout: default
outline: 32
tag: Debrief
---

# One-shot only <span class="dm-accent">adds code</span>

<!--
Here's how you get there. Look at the churn: lines added and removed per checkpoint.

[click] The one-shot run added a hundred lines and removed one, then added 271 and removed one. It bolts the new requirement on and never touches what's there.

[click] The structured run removed 202 lines at checkpoint 3. It reshaped the code for the new spec. That's the refactor step paying down erosion. What does your churn say?
-->

<div class="grid grid-cols-2 gap-6 mt-24">
<div v-click><DmCard header="One-shot Sonnet" tone="navy"><div class="text-lg">+100 / −1, then +271 / −1</div><div class="text-sm mt-2" style="color: var(--dm-muted)">Checkpoints 2 and 3: bolts new code on, never reshapes</div></DmCard></div>
<div v-click><DmCard header="Structured Sonnet" tone="violet"><div class="text-lg">+811 / −202</div><div class="text-sm mt-2" style="color: var(--dm-muted)">Checkpoint 3: deletes and reshapes as the spec changes</div></DmCard></div>
</div>
