---
layout: default
outline: 52
tag: Debrief
clicks: 3
source: 'Our dry run, database track, checkpoints 1 to 3 summed. Cost is the agent''s own estimate.'
---

# The workshop cost six times more, and no person reviewed it

<!--
The fair question: isn't the ticket just cheaper? Yes. [click] Three checkpoints in about three minutes, for under a dollar. [click] The workshop: 26 minutes and about five dollars. About six times the cost, about eight times the time. [click] And that's before any person reviews it. In the dry run nobody did. In the story Bram would, and that time isn't in the five dollars. Cost is the agent's own estimate.

Sources: dry-run/RESULTS.md; theory-slides page 49-isnt-one-shot-faster.md.
-->

<div :style="{ opacity: $clicks >= 1 ? 1 : 0, transition: 'opacity 0.3s' }" class="mt-8" style="display: grid; grid-template-columns: 19rem 1fr; column-gap: 1rem; align-items: start">
  <div><Lane lane="ticket" /></div>
  <div style="display: grid; grid-template-columns: 3rem 1fr; row-gap: 0.6rem; align-items: center">
    <span class="cap muted">MIN</span><div class="flex items-center gap-3"><div style="height: 1.6rem; width: 8.6%; background: #7b74b8; border-radius: 4px" /><b>3.4 min</b></div>
    <span class="cap muted">USD</span><div class="flex items-center gap-3"><div style="height: 1.6rem; width: 11.2%; background: #7b74b8; border-radius: 4px" /><b>$0.89</b></div>
  </div>
</div>
<div :style="{ opacity: $clicks >= 2 ? 1 : 0, transition: 'opacity 0.3s' }" class="mt-8" style="display: grid; grid-template-columns: 19rem 1fr; column-gap: 1rem; align-items: start">
  <div><Lane lane="workshop" />
    <div :style="{ opacity: $clicks >= 3 ? 1 : 0, transition: 'opacity 0.3s' }" class="mt-2"><span class="chip" style="white-space: nowrap; background: var(--dm-surface); color: var(--dm-muted)">agent review only, no human review</span></div>
  </div>
  <div style="display: grid; grid-template-columns: 3rem 1fr; row-gap: 0.6rem; align-items: center">
    <span class="cap muted">MIN</span><div class="flex items-center gap-3"><div style="height: 1.6rem; width: 65%; background: #080635; border-radius: 4px" /><b>25.8 min</b> <span class="font-bold" style="color: var(--dm-muted)">about x8</span></div>
    <span class="cap muted">USD</span><div class="flex items-center gap-3"><div style="height: 1.6rem; width: 65%; background: #080635; border-radius: 4px" /><b>$5.15</b> <span class="font-bold" style="color: var(--dm-muted)">about x6</span></div>
  </div>
</div>
