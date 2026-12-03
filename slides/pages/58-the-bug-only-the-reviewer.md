---
layout: default
outline: 58
tag: 'Debrief'
practice: true
clicks: 3
source: 'Our dry run, Nov 2026, one run each'
---

# The bug only the reviewer found

<!-- callback: the clean-desk reviewer, in grey -->
<svg class="dg" viewBox="0 0 200 120" style="position: absolute; top: -0.6rem; right: 0; width: 10rem">
  <path d="M40 74 H160 L176 100 H24 Z" style="fill:#f7f7fa;stroke:#b4b2c6;stroke-width:2" />
  <Glyph kind="agent" tone="grey" :x="100" :y="52" :s="1.5" />
  <rect x="132" y="8" width="60" height="26" rx="5" style="fill:#fff;stroke:#b4b2c6;stroke-width:1.5" />
  <Glyph kind="lock" tone="grey" :x="146" :y="20" :s="0.7" />
  <text x="172" y="27" text-anchor="middle" style="font-size:15px;fill:#8a88a3">edit</text>
  <text x="100" y="118" text-anchor="middle" style="font-size:17px;fill:#8a88a3">clean desk</text>
</svg>

<script setup>
// The Swiss cheese from 18, same geometry and size (viewBox 860 x 260 at 84% wide; slices x 40 + i·165, 110 wide, y 20-200), in grey. Two thin slices sit between write and check (same block on 60).
const slices = [
  { l: 'decide', h: [[95, 110, 17], [72, 48, 11], [118, 166, 13]] },
  { l: 'design', h: [[260, 110, 17], [286, 56, 12], [232, 170, 11]] },
  { l: 'write', h: [[425, 110, 17], [400, 50, 10], [452, 168, 13]] },
  { l: 'check', h: [[566, 48, 12], [618, 176, 11]] },
  { l: 'ship and run', h: [[752, 66, 13], [784, 132, 11], [738, 174, 10]] },
]
const thin = [{ x: 486, w: 12, h: [492, 110, 4.5] }, { x: 512, w: 14, h: [519, 160, 5] }]
// a slice as one filled path with its holes cut out (evenodd), so the arrow drawn behind shows only in the gaps and through the holes
const cut = (x, w, r, holes) => `M${x + r} 20 H${x + w - r} A${r} ${r} 0 0 1 ${x + w} ${20 + r} V${200 - r} A${r} ${r} 0 0 1 ${x + w - r} 200 H${x + r} A${r} ${r} 0 0 1 ${x} ${200 - r} V${20 + r} A${r} ${r} 0 0 1 ${x + r} 20 Z ` +
  holes.map(([cx, cy, hr]) => `M${cx - hr} ${cy} a${hr} ${hr} 0 1 0 ${2 * hr} 0 a${hr} ${hr} 0 1 0 ${-2 * hr} 0 Z`).join(' ')
</script>

<svg v-if="$clicks < 3" class="dg" viewBox="0 0 860 180" style="margin-top: 0.2rem">
  <defs>
    <marker id="arr-58c" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" style="fill:#c4432c" /></marker>
  </defs>

  <!-- 1: the probe -->
  <g v-click="1">
    <g v-for="t in [{ x: 20, name: 'users', col: 'id', like: 'like routes' }, { x: 270, name: 'posts', col: 'user_id', like: 'like parcels' }]" :key="t.name">
      <text :x="t.x + 70" y="16" text-anchor="middle" style="font-size:16px;fill:#8a88a3">{{ t.like }}</text>
      <rect :x="t.x" y="26" width="140" height="32" rx="4" style="fill:#e8e8f0;stroke:#080635;stroke-width:1.5" />
      <text :x="t.x + 70" y="48" text-anchor="middle" style="font-size:18px;font-weight:700;fill:#080635">{{ t.name }}</text>
      <rect :x="t.x" y="58" width="140" height="28" style="fill:#fff;stroke:#b4b2c6;stroke-width:1.5" />
      <text :x="t.x + 70" y="78" text-anchor="middle" style="font-family:ui-monospace,Menlo,monospace;font-size:15px;fill:#4a4868">{{ t.col }}</text>
      <rect :x="t.x" y="86" width="140" height="38" style="fill:#fff;stroke:#b4b2c6;stroke-width:1.5" />
    </g>
    <text x="70" y="112" text-anchor="middle" style="font-size:20px;font-weight:700;fill:#8a88a3">1</text>
    <path d="M60 116 L80 94" style="stroke:#c4432c;stroke-width:2.5" />
    <text x="110" y="112" text-anchor="middle" style="font-size:20px;font-weight:700;fill:#080635">99</text>
    <text x="340" y="112" text-anchor="middle" style="font-size:20px;font-weight:700;fill:#080635">1</text>
    <path d="M268 112 C 228 124, 220 156, 166 158" style="stroke:#c4432c;stroke-width:2;fill:none" marker-end="url(#arr-58c)" />
    <rect x="20" y="138" width="140" height="38" rx="4" style="fill:none;stroke:#c4432c;stroke-width:2;stroke-dasharray:6 4" />
    <text x="90" y="163" text-anchor="middle" style="font-size:17px;font-weight:700;fill:#c4432c">user 1: gone</text>
    <text x="420" y="111" style="font-size:17px;font-weight:700;fill:#c4432c">orphaned</text>
    <rect x="270" y="140" width="140" height="34" rx="17" style="fill:none;stroke:#c4432c;stroke-width:2.5" />
    <text x="340" y="163" text-anchor="middle" style="font-family:ui-monospace,Menlo,monospace;font-size:15px;font-weight:700;fill:#c4432c">exit 0, saved</text>
  </g>

  <!-- 2: the cause -->
  <g v-click="2">
    <rect x="560" y="44" width="280" height="56" style="fill:#f2f2f4" />
    <rect x="560" y="44" width="5" height="56" style="fill:#c4432c" />
    <text x="584" y="80" style="font-size:22px;font-weight:700;fill:#b8361f">Foreign keys off</text>
    <text x="562" y="130" style="font-size:17px;fill:#8a88a3">no hidden test caught it</text>
  </g>
</svg>

<!-- 3: the probe gives way to the Swiss cheese from 18, in grey; the new part is the two thin slices in front of the team's check -->
<div v-else>
  <svg class="dg" viewBox="0 0 860 260" style="display: block; width: 84%; margin: 3.2rem auto 0; overflow: visible">
    <defs>
      <marker id="arr-58" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="3.4" markerHeight="3.4" orient="auto"><path d="M0 0 L10 5 L0 10 z" style="fill:#543edc" /></marker>
    </defs>
    <path d="M-40 110 H511" style="fill:none;stroke:#543edc;stroke-width:3" marker-end="url(#arr-58)" />
    <g v-for="(s, i) in slices" :key="s.l">
      <path :d="cut(40 + i * 165, 110, 8, s.h)" fill-rule="evenodd" style="fill:#f7f7fa" />
      <rect :x="40 + i * 165" y="20" width="110" height="180" rx="8" style="fill:none;stroke:#b4b2c6;stroke-width:2" />
      <circle v-for="(h, j) in s.h" :key="j" :cx="h[0]" :cy="h[1]" :r="h[2]" style="fill:none;stroke:#e3e2ec;stroke-width:1.5" />
      <text :x="95 + i * 165" y="230" text-anchor="middle" style="font-size:17px;font-weight:700;fill:#8a88a3">{{ s.l }}</text>
    </g>
    <text x="590" y="252" text-anchor="middle" style="font-size:16px;fill:#8a88a3">team review · CI</text>
    <!-- hidden tests: grey, the arrow passes its hole -->
    <path :d="cut(thin[0].x, thin[0].w, 3, [thin[0].h])" fill-rule="evenodd" style="fill:#f7f7fa" />
    <rect :x="thin[0].x" y="20" :width="thin[0].w" height="180" rx="3" style="fill:none;stroke:#b4b2c6;stroke-width:2" />
    <path d="M478 -8 L490 16" style="stroke:#b4b2c6;stroke-width:1.5;stroke-dasharray:3 3;fill:none" />
    <text x="482" y="-16" text-anchor="end" style="font-size:17px;font-weight:700;fill:#8a88a3">hidden tests</text>
    <!-- fresh review: violet, the arrow stops -->
    <path :d="cut(thin[1].x, thin[1].w, 3, [thin[1].h])" fill-rule="evenodd" style="fill:#f3f1fd" />
    <rect :x="thin[1].x" y="20" :width="thin[1].w" height="180" rx="3" style="fill:none;stroke:#543edc;stroke-width:2.5" />
    <path d="M532 -8 L521 16" style="stroke:#543edc;stroke-width:1.5;stroke-dasharray:3 3;fill:none" />
    <text x="528" y="-16" style="font-size:17px;font-weight:700;fill:#543edc">fresh review</text>
  </svg>
  <div class="fix58">Fix: check, then save</div>
</div>

<style>
.fix58 { width: max-content; margin: 1.4rem 0 0 auto; padding: 0.7rem 1.2rem; background: #f2f2f4; border-left: 5px solid #080635; font-size: 1.25rem; font-weight: 700; color: #080635; }
</style>

<!--
My favourite result from the dry run. Remember finance at month-end: 212 invoiced parcels pointing at routes that don't exist. Our dry run found the same kind of bug in its own tool. At checkpoint 3, the fresh reviewer in the structured run, the reviewer with a clean desk from this morning, didn't only read the code, it probed it.

[click] It made up two small tables to test with, users and posts, where each post points at its user; read them as routes and parcels. Then it ran a backfill that changed the user's id from 1 to 99. Exit code 0, the program's "I didn't crash", and the database saved the change. The post still points at user 1, who no longer exists: an orphaned row, a parcel on a route that's gone.

[click] The cause: the link from a post to its user is called a foreign key, and the database can guard it, so the post follows or the change is refused. To rebuild a table the tool switches that guard off, and it kept it off for the whole migration. So nothing followed, nothing complained, and none of the hidden tests caught it.

[click] Remember the Swiss cheese from this morning: no slice catches everything. The hidden tests let this one through a hole; the fresh review stopped it, in front of the team's own review and CI. The fix step added one check before the database saves the change, and a test that pins it. Still 84 of 86: the hidden tests didn't see the bug, and they didn't see the fix either. It took a reviewer who didn't write the code. So should you all go home and let a pipeline do it?

TODO: VERIFY dry-run numbers may be stale since Wout got a better prompt (the foreign-key bug found by the review in the structured run, still 84 of 86 after the fix). VERIFY the 212-parcels line against the current act_3.md, as on 54. VERIFY the probe's users and posts tables read as act 3's routes and parcels.
-->
