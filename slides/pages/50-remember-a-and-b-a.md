---
layout: default
outline: 50
tag: Debrief
clicks: 3
source: 'Our dry run, checkpoint 3'
---

# Remember A and B? A was Wout's.

<!--
This morning I showed you two versions. [click] A, the 103-line run function, was the ticket: erosion 0.82. Opus scored 0.81, so the bigger model doesn't save you. [click] B, the small modules, was the workshop: 0.23. [click] Now checkpoint 4 adds rollback. We didn't run it, but the shape tells you: in A you'd touch run and every handler. In B you'd add a module and register it. That's what erosion costs at the next change.

Sources: dry-run/RESULTS.md, oneshot-sonnet/checkpoint_3/migration_tool.py, structured-sonnet/checkpoint_3/migration/operations.py (branch dry-run/oneshot-vs-workflow); theory-slides page 46-what-erosion-looks-like.md.
-->

<div class="g2 mt-2">
<div>
<div v-click class="h-full flex flex-col">
  <div class="flex justify-between items-start mb-1"><Lane lane="ticket" who /><span class="text-right" style="white-space: nowrap"><span class="cap muted">EROSION </span><span class="text-3xl font-bold" style="color: var(--dm-coral)">0.82</span><div class="small" style="color: var(--dm-muted)">lower is better, Opus: 0.81</div></span></div>
  <div class="panel"><div class="panel-h"><span>A · migration_tool.py</span><span class="tag">run()</span></div>

```python
for op in m["operations"]:
    t = op["type"]
    if t == "create_table":
        do_create(conn, op)
    elif t == "add_column":
```

  </div>
  <div class="mt-auto pt-2 text-center" style="font-family: 'El Messiri', serif; font-size: 1.4rem; font-weight: 700; color: var(--dm-navy)">one 103-line function</div>
</div>
</div>
<div>
<div v-click class="h-full flex flex-col">
  <div class="flex justify-between items-start mb-1"><Lane lane="workshop" who /><span class="text-right" style="white-space: nowrap"><span class="cap muted">EROSION </span><span class="text-3xl font-bold" style="color: var(--dm-navy)">0.23</span><div class="small" style="color: var(--dm-muted)">lower is better</div></span></div>
  <div class="panel"><div class="panel-h"><span>B · migration/operations.py</span><span class="tag">registry</span></div>

```python
HANDLERS = {
    CreateTable: create_table,
    AddColumn: add_column,
    **data_ops.HANDLERS,
```

  </div>
  <div class="mt-auto pt-2 text-center" style="font-family: 'El Messiri', serif; font-size: 1.4rem; font-weight: 700; color: var(--dm-navy)">a table of small handlers</div>
</div>
</div>
</div>

<div v-click class="callout mt-1">Next change: A would touch <code>run()</code> and every handler; B would <b>add one module</b>.</div>
