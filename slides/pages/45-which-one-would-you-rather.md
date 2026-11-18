---
layout: default
outline: 45
tag: 'The exercise'
practice: true
source: 'Our dry run, Nov 2026, one run each'
clicks: 3
---

# Which one would you rather change next week?

<div class="mt-4" style="display: grid; grid-template-columns: 1fr 1fr; gap: 3rem; align-items: stretch">
<div class="col45">
<div class="flex items-baseline gap-3 mb-3"><span style="font-family: 'El Messiri', serif; font-size: 2.6rem; font-weight: 700; color: var(--dm-navy)">A</span><span class="chip" style="font-size: 0.85rem; background: var(--dm-surface); color: var(--dm-muted)">84/86, same tests</span></div>
<div v-click="1" class="stack45"><div class="panel big"><div class="panel-h"><span>migration_tool.py</span><span class="tag">run()</span></div>

```python
for op in m["operations"]:
    t = op["type"]
    if t == "create_table":
        do_create(conn, op)
    elif t == "add_column":
```

<div class="band45"><div v-click="3" class="flex items-center justify-between" style="background: #f3f1fd; border-top: 1px dashed #b3a7f2; padding: 0.35rem 0.8rem; font-family: ui-monospace, Menlo, monospace; font-size: 0.85rem; font-weight: 700; color: #543edc; white-space: pre"><span>    elif t == "new_kind":</span><span class="chip" style="background: #543edc; color: #fff; font-family: 'DM Sans', sans-serif">+1 branch</span></div></div>
</div><div class="mt-4 text-center lbl45" style="font-family: 'El Messiri', serif; font-size: 1.6rem; font-weight: 700; color: var(--dm-navy)">one 103-line function</div></div>
</div>
<div class="col45">
<div class="flex items-baseline gap-3 mb-3"><span style="font-family: 'El Messiri', serif; font-size: 2.6rem; font-weight: 700; color: var(--dm-navy)">B</span><span class="chip" style="font-size: 0.85rem; background: var(--dm-surface); color: var(--dm-muted)">84/86, same tests</span></div>
<div v-click="2" class="stack45"><div class="panel big"><div class="panel-h"><span>migration/operations.py</span><span class="tag">table</span></div>

```python
HANDLERS = {
    CreateTable: create_table,
    AddColumn: add_column,
    ...
```

<div class="band45"><div v-click="3" class="flex items-center justify-between" style="background: #f3f1fd; border-top: 1px dashed #b3a7f2; padding: 0.35rem 0.8rem; font-family: ui-monospace, Menlo, monospace; font-size: 0.85rem; font-weight: 700; color: #543edc; white-space: pre"><span>    NewKind: new_kind,</span><span class="chip" style="background: #543edc; color: #fff; font-family: 'DM Sans', sans-serif">+ new_kind.py</span></div></div>
</div><div class="mt-4 text-center lbl45" style="font-family: 'El Messiri', serif; font-size: 1.6rem; font-weight: 700; color: var(--dm-navy)">a table of small handlers</div></div>
</div>
</div>

<style>
.col45, .stack45 { display: flex; flex-direction: column; }
.stack45 { flex: 1; }
.band45 { background: #faf9ff; }
.lbl45 { margin-top: auto; padding-top: 1rem; }
</style>

<!--
Earlier I promised you two versions of the same tool. Here they are. They come from our own dry run: before the course we ran this exercise with agents alone, one run each, so they are examples, and no statistics. Both pass the same tests, 84 of 86: tests that run the tool from the outside, the way a user would. Who wrote those tests, and why nobody gets to see them, comes in a minute.

[click] A: one run function of 103 lines, with a branch for every kind of change.

[click] B: the same behaviour, split up. A small table points each kind of change to a handler, a small function that does one kind of change, and each handler lives in a module of its own.

[click] Now one more requirement arrives; after today's three checkpoints there is always a next one. In A, it's one more branch inside that same long function, next to all the others. In B, it's one new row in the table and one new file. Which one would you rather open? Keep that question in mind; you'll answer it in a minute, and the debrief tells you who wrote which. The difference you just felt has a name.

VERIFY: the dry-run numbers may be stale since Wout got a better prompt (84 of 86; the 103-line function); check the A excerpt still matches Wout's default just-solve run. Code: dry-run branch dry-run/oneshot-vs-workflow, runs/database_migration/oneshot-sonnet/ and structured-sonnet/, checkpoint 3.
-->
