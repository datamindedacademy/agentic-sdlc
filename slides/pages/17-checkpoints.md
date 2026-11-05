---
layout: default
outline: 17
tag: Why
---

# Your problem: a migration tool that <span class="dm-accent">grows five times</span>

<!--
This is what you'll build. Checkpoint 1: create tables, add and drop columns, and remember which migrations ran.

[click] Checkpoint 2 adds data: transform, copy and backfill, in the same transaction.

[click] Checkpoint 3 adds foreign keys, indexes and check constraints, and SQLite can't alter those in place, so you rebuild tables. That's where design decisions start to bite.

[click] Checkpoint 4, rollback,

[click] and 5, dependencies, are stretch goals.

[click] The hidden tests run your CLI from the outside and rerun every earlier checkpoint, so breaking checkpoint 1 at checkpoint 3 costs you.
-->

<p class="lead">The tool Zending needs is the benchmark's database problem. Each checkpoint arrives as a new act of the story plus a spec, and you only see it after finishing the previous one.</p>
<div class="g4 mt-6" style="grid-template-columns: repeat(5, minmax(0,1fr))"><div class="tb "><div class="cap">CHECKPOINT 1</div><h3>Schema changes</h3><p>Create tables, add and drop columns, and track which migrations ran.</p></div><div v-click class="tb v"><div class="cap">CHECKPOINT 2</div><h3>Data migrations</h3><p>Transform, copy and backfill data, all in one transaction.</p></div><div v-click class="tb v"><div class="cap">CHECKPOINT 3</div><h3>Keys and constraints</h3><p>Foreign keys, indexes, checks. SQLite makes you rebuild tables.</p></div><div v-click class="tb ghost"><div class="cap">STRETCH · 4</div><h3>Rollback</h3><p>Undo the last migration, or go back to a version.</p></div><div v-click class="tb ghost"><div class="cap">STRETCH · 5</div><h3>Dependencies</h3><p>Dependencies between migrations, and <code>validate</code>.</p></div></div><p v-click class="small mt-4">Hidden tests run your CLI from the outside and inspect the SQLite file. Every checkpoint reruns all earlier tests.</p>
