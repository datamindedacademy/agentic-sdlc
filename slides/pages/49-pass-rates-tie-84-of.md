---
layout: default
outline: 49
tag: Debrief
clicks: 4
source: 'Our dry run, database track, after checkpoint 3'
---

# Pass rates tie: 84 of 86 with a strong model

<!--
Our dry run, database track, after checkpoint 3. [click] The ticket with Sonnet: 84 of 86. [click] The ticket with Opus, a bigger model: 84 of 86. [click] The workshop: 84 of 86. If you only looked at tests, you'd call it a tie. One run per lane, so a difference of one or two tests would be noise anyway. [click] The exception is the model. The ticket with Haiku, a cheaper model, broke at checkpoint 2: only 14 of 39 earlier tests still passed. It ended at 72 of 86. With nobody checking along the way, the ticket is only as good as the model.

Sources: dry-run/RESULTS.md, branch dry-run/oneshot-vs-workflow.
-->

<div class="cmp mt-8" style="--cols: 1.5fr 1fr 1.6fr">
  <div class="cmp-row"><div class="cmp-h">LANE</div><div class="cmp-h">HIDDEN TESTS</div><div class="cmp-h">&nbsp;</div></div>
  <div v-click class="cmp-row"><div class="cmp-l"><Lane lane="ticket" /> · Sonnet</div><div class="text-4xl font-bold" style="color: var(--dm-navy)">84/86</div><div></div></div>
  <div v-click class="cmp-row"><div class="cmp-l"><Lane lane="ticket" /> · Opus</div><div class="text-4xl font-bold" style="color: var(--dm-navy)">84/86</div><div></div></div>
  <div v-click class="cmp-row"><div class="cmp-l"><Lane lane="workshop" /> · Sonnet</div><div class="text-4xl font-bold" style="color: var(--dm-navy)">84/86</div><div><span class="chip" style="white-space: nowrap; background: var(--dm-surface); color: var(--dm-muted)">agent review only, no human review</span></div></div>
  <div v-click class="cmp-row"><div class="cmp-l"><Lane lane="ticket" /> · Haiku</div><div class="text-4xl font-bold" style="color: var(--dm-coral)">72/86</div><div class="small" style="color: var(--dm-muted)">broke at checkpoint 2: 14 of 39 earlier tests</div></div>
</div>
