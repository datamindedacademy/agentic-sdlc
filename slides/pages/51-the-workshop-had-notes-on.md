---
layout: default
outline: 51
tag: Debrief
clicks: 1
source: 'Our dry run, checkpoint 3, plus a control run of the ticket with the same AGENTS.md'
---

# The workshop had notes on its desk. The ticket didn't.

<!--
Before you take that home, a caveat. The workshop had an AGENTS.md asking for small modules and refactoring. The ticket had none. So is 0.23 the steps, or the notes? We checked. [click] We gave the ticket the same AGENTS.md and ran it again: erosion 0.66. The notes help, from 0.82 to 0.66. The steps and the checks do the rest, down to 0.23. One run each, so read it as a direction, not a measurement. You had the same AGENTS.md too, by the way.

Control run, 2026-11-06: variant oneshotnotes, Sonnet, the one-shot prompt plus the workshop's AGENTS.md and CLAUDE.md, with empty specs/ and tests/ folders. Erosion per checkpoint 0.61, 0.59, 0.66 (the ticket without notes: 0.91, 0.88, 0.82; the workshop: 0.14, 0.11, 0.23). Hidden tests after checkpoint 3: 82/86 (core 3/3, regression 57/61). Cost $0.84 for three checkpoints. One run per variant.

Sources: dry-run/RESULTS.md (Limits); control run results.json (oneshotnotes-sonnet, not yet committed); research/STORY-PLAN.md.
-->

<div class="mt-6" style="display: grid; row-gap: 1.2rem; grid-template-columns: 13rem 1fr 7rem; align-items: center">
  <div><Lane lane="workshop" /></div>
  <div class="inline-flex items-center gap-3 px-4 py-3 rounded" style="background: var(--dm-authentic); width: fit-content"><span class="i-ph-file-text-bold text-2xl" style="color: var(--dm-purple)" /><span><b>AGENTS.md</b><br><span class="small">small modules, refactor</span></span></div>
  <div class="text-right"><span class="cap muted">EROSION </span><span class="text-3xl font-bold" style="color: var(--dm-navy)">0.23</span></div>
  <div><Lane lane="ticket" /></div>
  <div class="inline-flex items-center px-4 py-3 rounded small" style="border: 2px dashed var(--dm-muted); width: fit-content">empty desk</div>
  <div class="text-right"><span class="cap muted">EROSION </span><span class="text-3xl font-bold" style="color: var(--dm-navy)">0.82</span></div>
  <div v-click="1"><Lane lane="ticket" /></div>
  <div v-click="1" class="inline-flex items-center gap-3 px-4 py-3 rounded" style="background: var(--dm-authentic); width: fit-content"><span class="i-ph-file-text-bold text-2xl" style="color: var(--dm-purple)" /><span><b>same AGENTS.md</b><br><span class="small">small modules, refactor</span></span></div>
  <div v-click="1" class="text-right"><span class="cap muted">EROSION </span><span class="text-3xl font-bold" style="color: var(--dm-purple)">0.66</span></div>
</div>
