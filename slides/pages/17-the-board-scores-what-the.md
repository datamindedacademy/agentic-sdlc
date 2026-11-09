---
layout: default
outline: 17
tag: Zending
clicks: 5
---

# The board scores what the next person inherits

<style>
.bd { display: grid; grid-template-columns: 12rem repeat(5, minmax(0, 1fr)); column-gap: 0.8rem; align-items: start; }
.bd-h { border-bottom: 2px solid var(--dm-purple); padding-bottom: 0.4rem; min-height: 4.2rem; }
.bd-h b { font-size: 1rem; color: var(--dm-navy); }
.bd-h p { margin: 0.2rem 0 0; font-size: 0.78rem; line-height: 1.3; color: var(--dm-muted); }
.bd-r { align-items: center; padding: 0.7rem 0; border-bottom: 1px solid var(--dm-lavender); }
.bd-r :deep(span) { white-space: nowrap; }
.bd-r :deep(.font-normal) { color: #080635; opacity: 1; }
.bd-r .chip { background: var(--dm-surface); color: var(--dm-muted); white-space: normal; }
</style>

<div class="bd mt-4">
  <div />
  <div v-click class="bd-h"><b>Hidden tests</b><p>Spec met, earlier checkpoints still pass</p></div>
  <div v-click class="bd-h"><b>Erosion</b><p>Code too tangled to change safely</p></div>
  <div v-click class="bd-h"><b>Churn</b><p>Lines added and deleted</p></div>
  <div v-click class="bd-h"><b>Minutes</b><p>Time, in min</p></div>
  <div v-after class="bd-h"><b>Cost</b><p>$ agent spend</p></div>
</div>
<div v-click>
  <div class="bd bd-r"><Lane lane="pairing" who /><div /><div /><div /><div /><div /></div>
  <div class="bd bd-r"><Lane lane="ticket" who /><div /><div /><div /><div /><div /></div>
  <div class="bd bd-r"><div><Lane lane="workshop" who /><div class="mt-1"><span class="chip">agent review only, no human review</span></div></div><div /><div /><div /><div /><div /></div>
</div>

<!--
After each checkpoint you run make score, and the board fills in.

[click] Hidden tests: does it do what the spec says, and does everything from before still work?

[click] Erosion: how much of the code is too tangled to change safely.

[click] Churn: lines added and deleted. Not the churn you know: here deleting is the good sign. Only adding means bolting on; deleting too means reshaping.

[click] And minutes and cost.

[click] Three rows: you and Wout live, and Bram's row from our dry run. Note the marker on Bram's row: in the dry run an agent reviewed the work, and no person did.

TODO: the real make score output also has an "of which earlier cps", a verbosity and a LOC column; the outline lists five columns, so those are left out here.

Sources: README.md, Reading your score; Hannes's page 18-scoring.
-->
