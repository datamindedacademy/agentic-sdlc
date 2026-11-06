---
layout: default
outline: 5
tag: The big picture
source: 'Our dry run, <code>database_migration</code>, checkpoint 3'
---

# Which one would you rather change next week?

<!--
Two versions of the same migration tool, from our own dry run: before the course we ran today's exercise with agents alone, one run per setup, so these are examples, not statistics. Both pass the same hidden tests, tests the builders never see: 84 out of 86. [click] A: one run function of 103 lines, with a branch for every operation type. [click] B: the same behaviour, split up. A small table maps each operation type to a handler, and each handler lives in a module of its own. Checkpoint 4 adds rollback. Which one would you rather open? Keep your answer; I'll tell you this afternoon who wrote which.

Sources: dry run 2026-11-05, branch dry-run/oneshot-vs-workflow, runs/database_migration/oneshot-sonnet and structured-sonnet, checkpoint 3 code; Hannes's page 46-what-erosion-looks-like.md (theory-slides).
-->

<div class="g2 mt-1">
<div>
<div class="flex items-baseline gap-3 mb-2"><span style="font-family: 'El Messiri', serif; font-size: 2.4rem; font-weight: 700; color: var(--dm-navy)">A</span><span class="chip">84/86 hidden tests</span></div>
<div v-click><div class="panel"><div class="panel-h"><span>migration_tool.py</span><span class="tag">run()</span></div>

```python
for op in m["operations"]:
    t = op["type"]
    if t == "create_table":
        do_create(conn, op)
    elif t == "add_column":
```

</div><div class="mt-3 text-center" style="font-family: 'El Messiri', serif; font-size: 1.7rem; font-weight: 700; color: var(--dm-navy)">one 103-line function</div></div>
</div>
<div>
<div class="flex items-baseline gap-3 mb-2"><span style="font-family: 'El Messiri', serif; font-size: 2.4rem; font-weight: 700; color: var(--dm-navy)">B</span><span class="chip">84/86 hidden tests</span></div>
<div v-click><div class="panel"><div class="panel-h"><span>migration/operations.py</span><span class="tag">registry</span></div>

```python
HANDLERS = {
    CreateTable: create_table,
    AddColumn: add_column,
    **data_ops.HANDLERS,
```

</div><div class="mt-3 text-center" style="font-family: 'El Messiri', serif; font-size: 1.7rem; font-weight: 700; color: var(--dm-navy)">a table of small handlers</div></div>
</div>
</div>
