---
layout: default
outline: 39
tag: 'Easy to change'
practice: true
source: 'Our dry run, Nov 2026, one run each'
clicks: 3
---

# Which one would you rather change next week?

<div class="mt-4" style="display: grid; grid-template-columns: 1fr 1fr; gap: 3rem; align-items: start">
<div>
<div class="flex items-baseline gap-3 mb-3"><span style="font-family: 'El Messiri', serif; font-size: 2.6rem; font-weight: 700; color: var(--dm-navy)">A</span><span class="chip" style="font-size: 0.85rem; background: var(--dm-surface); color: var(--dm-muted)">84/86, same hidden tests</span></div>
<div v-click="1"><div class="panel big"><div class="panel-h"><span>migration_tool.py</span><span class="tag">run()</span></div>

```python
for op in m["operations"]:
    t = op["type"]
    if t == "create_table":
        do_create(conn, op)
    elif t == "add_column":
```

<div v-click="3" class="flex items-center justify-between" style="background: #f3f1fd; border-top: 1px dashed #b3a7f2; padding: 0.35rem 0.8rem; font-family: ui-monospace, Menlo, monospace; font-size: 0.85rem; font-weight: 700; color: #543edc; white-space: pre"><span>    elif t == "new_kind":</span><span class="chip" style="background: #543edc; color: #fff; font-family: 'DM Sans', sans-serif">+1 branch</span></div>
</div><div class="mt-4 text-center" style="font-family: 'El Messiri', serif; font-size: 1.6rem; font-weight: 700; color: var(--dm-navy)">one 103-line function</div></div>
</div>
<div>
<div class="flex items-baseline gap-3 mb-3"><span style="font-family: 'El Messiri', serif; font-size: 2.6rem; font-weight: 700; color: var(--dm-navy)">B</span><span class="chip" style="font-size: 0.85rem; background: var(--dm-surface); color: var(--dm-muted)">84/86, same hidden tests</span></div>
<div v-click="2"><div class="panel big"><div class="panel-h"><span>migration/operations.py</span><span class="tag">table</span></div>

```python
HANDLERS = {
    CreateTable: create_table,
    AddColumn: add_column,
    ...
```

<div v-click="3" class="flex items-center justify-between" style="background: #f3f1fd; border-top: 1px dashed #b3a7f2; padding: 0.35rem 0.8rem; font-family: ui-monospace, Menlo, monospace; font-size: 0.85rem; font-weight: 700; color: #543edc; white-space: pre"><span>    NewKind: new_kind,</span><span class="chip" style="background: #543edc; color: #fff; font-family: 'DM Sans', sans-serif">+ new_kind.py</span></div>
</div><div class="mt-4 text-center" style="font-family: 'El Messiri', serif; font-size: 1.6rem; font-weight: 700; color: var(--dm-navy)">a table of small handlers</div></div>
</div>
</div>

<!--
Earlier I promised you two versions of the same tool. Here they are. They come from our own dry run: before the course we ran this exercise with agents alone, one run per way of working, so they are examples, and no statistics. Both pass the same hidden tests, 84 of 86. Hidden tests run the tool from the outside, and neither you nor the agent ever sees them, so nobody can write code just to pass them.

[click] A: one run function of 103 lines, with a branch for every kind of change.

[click] B: the same behaviour, split up. A small table points each kind of change to a handler, and each handler lives in a module of its own. In data terms, A is one long query with a CASE WHEN for every case, and B is a lookup table that points to small pieces.

[click] Now picture taking over the last shift's station, and one more requirement arrives; after today's three checkpoints there is always a next one. In A, it's one more branch inside that same long function, next to all the others. In B, it's one new row in the table and one new file. Which one would you rather open? Keep that question in mind; you'll answer it in a minute, and the debrief tells you who wrote which. The difference you just felt has a name.

TODO: [verify] dry-run numbers may be stale since Wout got a better prompt (84 of 86; the 103-line function). Check the A excerpt still matches Wout's default just-solve run. Code: dry-run branch dry-run/oneshot-vs-workflow, runs/database_migration/oneshot-sonnet/ and structured-sonnet/, checkpoint 3.
-->
