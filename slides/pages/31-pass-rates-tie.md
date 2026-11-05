---
layout: default
outline: 31
tag: Debrief
source: Dry run, 2026-11-05
---

# Pass rates tie, <span class="dm-accent">the code doesn't</span>

<!--
We ran this ourselves before the course, agents only, no humans. Database problem, after checkpoint 3. Look at the first column: all three pass 84 of 86 hidden tests. If you only looked at tests, you'd call it a tie.

[click] Now the rest. Erosion 0.82 and 0.81 for the one-shot runs, 0.23 for the structured one. The longest function: over a hundred lines against 39. Same tests passing, very different code to live with. Even the bigger model, Opus, doesn't fix it on its own. Compare this with your board.
-->

<div class="mt-8">
<DmComparison :rows="['One-shot Sonnet', 'One-shot Opus', 'Structured Sonnet']" :cols="['Hidden tests', 'Erosion', 'Verbosity', 'Longest function']">
<template #r0c0>84/86</template><template #r0c1>0.82</template><template #r0c2>0.48</template><template #r0c3>103 lines</template>
<template #r1c0>84/86</template><template #r1c1>0.81</template><template #r1c2>0.38</template><template #r1c3>135 lines</template>
<template #r2c0>84/86</template><template #r2c1><span v-click class="font-bold" style="color: var(--dm-purple)">0.23</span></template><template #r2c2><span v-after class="font-bold" style="color: var(--dm-purple)">0.28</span></template><template #r2c3><span v-after class="font-bold" style="color: var(--dm-purple)">39 lines</span></template>
</DmComparison>
</div><div class="mt-6 text-center text-base" style="color: var(--dm-muted)">Our dry run, database problem after checkpoint 3, one run per cell. ETL: same picture (erosion 0.91 / 0.80 vs 0.20).</div>
