---
layout: default
outline: 35
tag: Debrief
---

# Match the effort <span class="dm-accent">to how long the code lives</span>

<!--
So when do you one-shot?

[click] When you'll throw it away: a spike, a quick analysis, a prototype to look at. Fine.

[click] When the code lives, changes and others build on it, run the loop. People spend their time on judgement, not on typing, and the code stays changeable. That's speed and control together.
-->

<div class="grid grid-cols-2 gap-6 mt-24">
<div v-click><DmCard header="One-shot is fine" tone="navy"><div class="text-lg">Spikes, throwaway scripts, a prototype to react to</div><div class="text-sm mt-2" style="color: var(--dm-muted)">You'll delete it anyway</div></DmCard></div>
<div v-click><DmCard header="Run the loop" tone="violet"><div class="text-lg">Code that lives, changes and that others build on</div><div class="text-sm mt-2" style="color: var(--dm-muted)">Most of what a data team ships</div></DmCard></div>
</div>
