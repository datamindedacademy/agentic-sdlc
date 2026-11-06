---
layout: default
outline: 16
tag: Zending
source: '<a href="https://arxiv.org/abs/2603.24755">SlopCodeBench, arXiv 2603.24755</a>'
clicks: 4
---

# Your tool: a migration CLI that grows five times

<div class="g4 mt-6" style="grid-template-columns: repeat(5, minmax(0,1fr))">
  <div class="tb"><div class="cap">Checkpoint 1</div><h3>Schema changes</h3><p>Tables, columns, what ran</p></div>
  <div v-click class="tb"><div class="cap">Checkpoint 2</div><h3>Data</h3><p>Transform, copy, backfill</p></div>
  <div v-click class="tb"><div class="cap">Checkpoint 3</div><h3>Constraints</h3><p>Keys, indexes, checks</p></div>
  <div v-click class="tb ghost"><div class="cap muted">Stretch 4</div><h3>Rollback</h3><p>Undo a migration</p></div>
  <div v-after class="tb ghost"><div class="cap muted">Stretch 5</div><h3>Dependencies</h3><p>Order between migrations</p></div>
</div>

<p v-click class="callout mt-8"><b>Hidden tests</b> rerun every earlier checkpoint. You and the agent never see them.</p>

<!--
This is what you'll build. Checkpoint 1: create tables, add and drop columns, and remember which migrations ran.

[click] Checkpoint 2 adds data: transform, copy and backfill, in the same transaction.

[click] Checkpoint 3 adds foreign keys, indexes and check constraints, and SQLite can't alter those in place, so you rebuild tables. That's where design decisions start to bite.

[click] Checkpoints 4 and 5 are stretch goals.

[click] The hidden tests run your CLI from the outside and rerun every earlier checkpoint. Neither you nor the agent sees them.

Sources: Hannes's page 17-checkpoints.
-->
