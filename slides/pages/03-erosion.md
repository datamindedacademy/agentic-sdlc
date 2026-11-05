---
layout: default
outline: 3
tag: Why
---

# Every checkpoint, the code gets <span class="dm-accent">a bit harder to change</span>

<!--
The benchmark measures two more things besides tests.

[click] Erosion: how much of the code's complexity sits in functions that are already too complex. Think of a kitchen drawer where everything ends up.

[click] Verbosity: copy-pasted blocks, wrappers that do nothing, the typical AI filler.

[click] In the paper both go up checkpoint after checkpoint for every model. Tests tell you it works today. Erosion tells you what tomorrow costs. You'll see both numbers for your own code today.
-->

<div class="grid grid-cols-2 gap-6 mt-24">
<div v-click><DmCard header="Erosion" tone="navy"><div class="text-lg">Share of the code's complexity sitting in functions that are too complex</div><div class="text-sm mt-2" style="color: var(--dm-muted)">Lower is better</div></DmCard></div>
<div v-click><DmCard header="Verbosity" tone="navy"><div class="text-lg">Share of lines that are clones, trivial wrappers or slop patterns</div><div class="text-sm mt-2" style="color: var(--dm-muted)">Lower is better</div></DmCard></div>
</div><div v-click class="mt-8 text-center font-bold text-3xl">Tests tell you it works today. Erosion tells you what tomorrow costs.</div>
