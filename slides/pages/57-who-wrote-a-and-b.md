---
layout: default
outline: 57
tag: 'Debrief'
practice: true
clicks: 3
source: 'Our dry run, Nov 2026, one run each'
---

# Who wrote A and B

<div class="g2" style="gap: 2.5rem">
<div>
<div class="flex items-center gap-4 mb-2" style="min-height: 2.4rem"><span class="ab">A</span><span v-if="$clicks < 1" class="chip" style="white-space: nowrap; font-size: 0.85rem; background: var(--dm-surface); color: var(--dm-muted)">84/86 hidden tests</span><span v-click="1" class="badge" style="color: #7b74b8; border-color: #7b74b8"><span class="i-ph-ticket-bold"></span>Wout</span></div>
<div class="dg-dim"><div class="panel big"><div class="panel-h"><span>migration_tool.py</span><span class="tag">run()</span></div>

```python
for op in m["operations"]:
    t = op["type"]
    if t == "create_table":
        do_create(conn, op)
    elif t == "add_column":
```

</div></div>
</div>
<div style="position: relative; align-self: start">
<div class="flex items-center gap-4 mb-2" style="min-height: 2.4rem"><span class="ab">B</span><span v-if="$clicks < 2" class="chip" style="white-space: nowrap; font-size: 0.85rem; background: var(--dm-surface); color: var(--dm-muted)">84/86 hidden tests</span><span v-click="2" class="badge" style="color: var(--dm-navy); border-color: var(--dm-navy)"><span class="i-ph-factory-bold"></span>structured run</span></div>
<div class="dg-dim"><div class="panel big"><div class="panel-h"><span>migration/operations.py</span><span class="tag">table</span></div>

```python
HANDLERS = {
    CreateTable: create_table,
    AddColumn: add_column,
    ...
```

</div></div>
<div v-click="2" style="position: absolute; right: 0; top: 100%; margin-top: 0.6rem"><span class="rv">agent review only<br>no human review</span></div>
</div>
</div>

<svg class="dg mt-4" viewBox="0 0 860 150">
  <!-- the erosion scale from the A/B slide, in grey and unnamed; each marker takes its author's colour on that author's click -->
  <text x="20" y="22" style="font-family: ui-monospace, Menlo, monospace; font-size: 13px; letter-spacing: 0.14em; fill: #8a88a3">EROSION</text>
  <rect x="60" y="76" width="740" height="10" rx="5" style="fill: #e5e4f0" />
  <path d="M60 66 V96 M800 66 V96" style="stroke: #b4b2c6; stroke-width: 2" />
  <text x="60" y="118" text-anchor="middle" style="font-size: 18px; font-weight: 700; fill: #8a88a3">0</text>
  <text x="800" y="118" text-anchor="middle" style="font-size: 18px; font-weight: 700; fill: #8a88a3">1</text>
  <text x="80" y="142" style="font-size: 15px; fill: #8a88a3">← lower is better</text>
  <circle cx="666.8" cy="81" r="13" :style="{ fill: $clicks >= 1 ? '#7b74b8' : '#b4b2c6', transition: 'fill 0.3s' }" />
  <text x="666.8" y="52" text-anchor="middle" :style="{ fontSize: '24px', fontWeight: 700, fill: $clicks >= 1 ? '#7b74b8' : '#8a88a3', transition: 'fill 0.3s' }">A 0.82</text>
  <circle cx="230.2" cy="81" r="13" :style="{ fill: $clicks >= 2 ? '#080635' : '#b4b2c6', transition: 'fill 0.3s' }" />
  <text x="230.2" y="52" text-anchor="middle" :style="{ fontSize: '24px', fontWeight: 700, fill: $clicks >= 2 ? '#080635' : '#8a88a3', transition: 'fill 0.3s' }">B 0.23</text>
  <g v-click="3">
    <circle cx="548.4" cy="81" r="12" style="fill: #fff; stroke: #7b74b8; stroke-width: 2.5; stroke-dasharray: 4 3" />
    <text x="548.4" y="122" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #7b74b8">Wout + B’s AGENTS.md</text>
  </g>
</svg>

<style>
.ab { font-family: 'El Messiri', serif; font-size: 2.2rem; font-weight: 700; color: #8a88a3; line-height: 1; }
.rv { display: inline-block; background: #ececf0; color: var(--dm-muted); border-radius: 10px; padding: 0.25rem 0.8rem; font-size: 0.85rem; line-height: 1.3; text-align: center; }
.badge { display: inline-flex; align-items: center; gap: 0.4rem; font-weight: 700; font-size: 1.05rem; border: 2px solid; border-radius: 999px; padding: 0.15rem 0.8rem; }
</style>

<!--
At the start of the exercise I showed you two versions of this tool and asked which one you'd rather change next week. Both pass 84 of 86 hidden tests. If you only looked at the tests, you'd call it a tie. The difference is in what the next person inherits. You've seen their erosion scores already. What you didn't know is who wrote which.

[click] A, the one long run function with a branch for every operation, was Wout's dry run, the same way of working you watched today: one prompt per checkpoint. Erosion 0.82.

[click] B, the small handlers, was a structured run we did before the course: the same steps as your loop, with gates and an agent reviewer, but nobody at the keyboard. Erosion 0.23.

[click] A fair question: The structured run had an AGENTS.md asking for small modules, and Wout's run had none. So is it the steps or the instruction file? We gave Wout's run that instruction file, AGENTS.md, and ran it again: 0.66. The instruction file helps, from 0.82 to 0.66. The steps and the checks do the rest. Now think of the next requirement. In A you'd touch the long function and every branch. In B you'd add one row in the table and one new file. Now look at the ranking you wrote down. If you put Wout's code first, that's where you were wrong: the tests tie, and the code you'd inherit doesn't. And there was one bug the hidden tests never saw at all.

TODO: VERIFY dry-run numbers may be stale since Wout got a better prompt (erosion 0.82, 0.66 with the notes, 0.23 for the structured run).
-->
