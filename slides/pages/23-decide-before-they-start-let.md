---
layout: default
outline: 23
tag: The colleague's desk
clicks: 4
---

# Decide before they start: <span class="dm-accent">let the agent grill you</span>

<!--
Left alone, the agent guesses where the spec is vague, and it guesses quietly. Grilling turns that around: before writing code, the agent asks you questions until the open decisions are made. This is a real round on checkpoint 2. [click] Where do the new operations live? Recommended: their own module, in the existing table of handlers. [click] Are SQL expressions checked up front? Recommended: trust them, and let the transaction roll back on a bad one. [click] And where the spec contradicts itself: a transform on a column that doesn't exist. Recommended: reject it, and write down the departure from the spec. [click] The answers land in DESIGN.md, and the agent works from that file the next morning.

Sources: our dry run (real grilling run 2026-11-05; checkpoint_2 DESIGN.md, structured run); Hannes's page 25-grill-before-build.md.
-->

<div class="g2 mt-2" style="grid-template-columns: 1.4fr 1fr">
<div class="rows" style="--n: 1">
<div v-click="1" style="grid-template-columns: 1.4rem 1fr"><span class="n"><span class="i-ph-chat-circle-bold" /></span><div :class="$clicks > 1 ? 'dg-dim' : ''"><b>Where do the new ops live?</b><p>Recommended: a new <code>data_ops.py</code>, registered in the existing <code>HANDLERS</code>. The runner is untouched.</p></div></div>
<div v-click="2" style="grid-template-columns: 1.4rem 1fr"><span class="n"><span class="i-ph-chat-circle-bold" /></span><div :class="$clicks > 2 ? 'dg-dim' : ''"><b>Are the SQL expressions validated up front?</b><p>Recommended: trusted but guarded. Let SQLite fail at run time, and rely on the rollback.</p></div></div>
<div v-click="3" style="grid-template-columns: 1.4rem 1fr"><span class="n"><span class="i-ph-chat-circle-bold" /></span><div :class="$clicks > 3 ? 'dg-dim' : ''"><b><code>transform_data</code> on a column that doesn't exist?</b><p>Recommended: reject it. Document the departure from the spec.</p></div></div>
</div>
<div v-click="4"><div class="panel"><div class="panel-h"><span>DESIGN.md</span><span class="tag">REAL · STRUCTURED RUN</span></div>

```markdown
New ops `transform_data`, `migrate_column_data`,
`backfill_data`. They only run UPDATEs inside the
existing transaction, so runner, CLI, tracking and
rollback are unchanged (a failing op already rolls
back everything; no stdout on failure).
```

</div></div>
</div>
