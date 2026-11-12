---
layout: default
outline: 63
tag: 'Debrief'
practice: true
clicks: 5
source: 'Our dry run, Nov 2026, one run each; checkpoint 3 review of Bram''s run'
---

# A reviewer who didn't write it found the bug

<div class="grid mt-6" style="grid-template-columns: 1.3fr 1fr; gap: 2.5rem; align-items: center">
<div v-click="1"><div :class="{ 'dg-dim': $clicks >= 4 }" style="transition: opacity 0.3s">
<svg class="dg" viewBox="0 0 500 300" style="width: 100%">
  <defs>
    <marker id="arr-76" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" style="fill: #4a4868" /></marker>
    <marker id="arr-76c" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" style="fill: #c4432c" /></marker>
  </defs>
  <g v-for="t in [{ x: 20, name: 'users', col: 'id', like: 'like routes' }, { x: 310, name: 'posts', col: 'user_id', like: 'like parcels' }]" :key="t.name">
    <text :x="t.x + 85" y="24" text-anchor="middle" style="font-size: 16px; fill: #8a88a3">{{ t.like }}</text>
    <rect :x="t.x" y="36" width="170" height="40" rx="4" style="fill: #e8e8f0; stroke: #080635; stroke-width: 1.5" />
    <text :x="t.x + 85" y="62" text-anchor="middle" style="font-size: 20px; font-weight: 700; fill: #080635">{{ t.name }}</text>
    <rect :x="t.x" y="76" width="170" height="34" style="fill: #fff; stroke: #b4b2c6; stroke-width: 1.5" />
    <text :x="t.x + 85" y="99" text-anchor="middle" style="font-family: ui-monospace, Menlo, monospace; font-size: 16px; fill: #4a4868">{{ t.col }}</text>
    <rect :x="t.x" y="110" width="170" height="46" style="fill: #fff; stroke: #b4b2c6; stroke-width: 1.5" />
  </g>
  <text x="105" y="141" text-anchor="middle" :style="{ fontSize: '22px', fontWeight: 700, fill: '#080635', opacity: $clicks >= 2 ? 0 : 1 }">1</text>
  <text x="105" y="141" text-anchor="middle" :style="{ fontSize: '22px', fontWeight: 700, fill: '#080635', opacity: $clicks >= 2 ? 1 : 0, transition: 'opacity 0.3s' }">99</text>
  <text x="395" y="141" text-anchor="middle" style="font-size: 22px; font-weight: 700; fill: #080635">1</text>
  <path d="M306 133 H196" :style="{ stroke: '#4a4868', strokeWidth: 2, fill: 'none', opacity: $clicks >= 2 ? 0 : 1, transition: 'opacity 0.3s' }" marker-end="url(#arr-76)" />
  <g v-click="2">
    <path d="M306 140 C 250 150, 240 222, 196 222" style="stroke: #c4432c; stroke-width: 2; fill: none" marker-end="url(#arr-76c)" />
    <rect x="20" y="198" width="170" height="46" rx="4" style="fill: none; stroke: #c4432c; stroke-width: 2; stroke-dasharray: 6 4" />
    <text x="105" y="228" text-anchor="middle" style="font-size: 18px; font-weight: 700; fill: #c4432c">user 1: gone</text>
    <text x="395" y="184" text-anchor="middle" style="font-size: 18px; font-weight: 700; fill: #c4432c">orphaned</text>
    <rect x="320" y="226" width="150" height="40" rx="20" style="fill: none; stroke: #c4432c; stroke-width: 2.5" />
    <text x="395" y="252" text-anchor="middle" style="font-family: ui-monospace, Menlo, monospace; font-size: 17px; font-weight: 700; fill: #c4432c">exit 0, saved</text>
  </g>
</svg>
</div></div>
<div class="flex flex-col gap-5">
  <div v-click="3"><div :class="{ 'dg-dim': $clicks >= 4 }" class="card" style="border-color: var(--dm-coral); color: #b8361f">Foreign keys off</div></div>
  <div v-click="4"><div :class="{ 'dg-dim': $clicks >= 5 }" class="card" style="border-color: var(--dm-purple); color: var(--dm-purple)">No hidden test caught it</div></div>
  <div v-click="5" class="card" style="border-color: var(--dm-navy); color: var(--dm-navy)">Fix: check, then save</div>
</div>
</div>

<style>
.card { border-left: 5px solid; background: var(--dm-surface); padding: 0.9rem 1.1rem; font-size: 1.25rem; font-weight: 700; line-height: 1.3; transition: opacity 0.3s; }
</style>

<!--
My favourite result from the dry run. Remember finance at month-end: 212 invoiced parcels pointing at routes that don't exist. Our dry run found the same kind of bug in its own tool.

[click] At checkpoint 3, the fresh reviewer in Bram's run didn't only read the code, it probed it. It made up two small tables to test with, users and posts, where each post points at its user. Read them as this checkpoint's routes and parcels.

[click] Then it ran a backfill that changed the user's id from 1 to 99. Exit code 0, the program's "I didn't crash", and the database saved the change. The post still points at user 1, who no longer exists: an orphaned row, a parcel on a route that's gone.

[click] The cause: the link from a post to its user is called a foreign key, and the database can guard it, so the post follows or the change is refused. To rebuild a table the tool switches that guard off, and it kept it off for the whole migration. So nothing followed and nothing complained.

[click] None of the hidden tests caught it. Remember the two reports from earlier that look the same: this is that, inside your own tool.

[click] The fix step added one check before the database saves the change, and a test that pins it. Still 84 of 86: the hidden tests didn't see the bug, and they didn't see the fix either. It took a reviewer who didn't write the code: that's what a fresh review is for.
-->
