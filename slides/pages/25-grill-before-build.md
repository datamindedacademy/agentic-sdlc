---
layout: default
outline: 25
tag: Design before code
---

# Step 2: let the agent <span class="dm-accent">ask its questions</span> before it builds

<!--
Step two: design. Left alone, the agent guesses where the spec is vague, and it guesses quietly. Grilling flips that. This is a real first round on checkpoint 2: seven questions, three shown here.

[click] Where do the new operations live? Recommended: their own module, registered in the existing table of handlers, so the runner doesn't change.

[click] Are the SQL expressions validated up front? Recommended: trust them, but wrap them, and let the transaction roll back on a bad one.

[click] And a contradiction in the spec: should transform_data create a missing column? Recommended: no, document the departure.

[click] The answers land in DESIGN.md. Here's what our structured run wrote: the new operations only run updates inside the existing transaction, so nothing else changes. That's a design that held.
-->

<p class="lead">Real first round from the grilling skill on checkpoint 2 (7 questions, 3 shown). Each comes with a recommended answer you accept or change.</p><div class="g2 mt-2" style="grid-template-columns: 1.5fr 1fr"><div class="rows"><div v-click><span class="n">Q1</span><div><b>Where do the new ops live?</b><p>→ A new <code>data_ops.py</code>, registered in the existing <code>HANDLERS</code>. <code>operations.py</code> stays DDL only; the runner is untouched.</p></div></div><div v-click><span class="n">Q2</span><div><b>Are the SQL expressions validated up front?</b><p>→ Trusted but guarded: wrap each in the real <code>UPDATE</code>, let SQLite fail at run time, and rely on the rollback.</p></div></div><div v-click><span class="n">Q4</span><div><b><code>transform_data</code> on a column that doesn't exist?</b><p>→ Reject it. Creating it would need a type the spec never gives. Document the departure.</p></div></div></div><div v-click><div class="panel "><div class="panel-h"><span>exercise/db/DESIGN.md</span><span class="tag">REAL · STRUCTURED RUN</span></div>

```markdown
New ops transform_data, migrate_column_data,
backfill_data. They only run UPDATEs inside the
existing transaction, so runner, CLI, tracking
and rollback are unchanged (a failing op
already rolls back everything).
```

</div></div></div>
