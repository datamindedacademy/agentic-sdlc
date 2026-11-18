---
layout: default
outline: 60
tag: 'Close Part 2'
clicks: 5
---

# Back on the map: your change

<script setup>
// The Swiss cheese as on 58: 18's geometry and size (viewBox 860 x 260 at 84% wide; slices x 40 + i·165, 110 wide, y 20-200), two thin slices between write and check.
const slices = [
  { l: 'decide', h: [[95, 110, 17], [72, 48, 11], [118, 166, 13]] },
  { l: 'design', h: [[260, 110, 17], [286, 56, 12], [232, 170, 11]] },
  { l: 'write', h: [[425, 110, 17], [400, 50, 10], [452, 168, 13]] },
  { l: 'check', h: [[566, 48, 12], [618, 176, 11]] },
  { l: 'ship and run', h: [[752, 66, 13], [784, 132, 11], [738, 174, 10]] },
]
const thin = [{ x: 486, w: 12, h: [492, 110, 4.5] }, { x: 512, w: 14, h: [519, 160, 5] }]
const cut = (x, w, r, holes) => `M${x + r} 20 H${x + w - r} A${r} ${r} 0 0 1 ${x + w} ${20 + r} V${200 - r} A${r} ${r} 0 0 1 ${x + w - r} 200 H${x + r} A${r} ${r} 0 0 1 ${x} ${200 - r} V${20 + r} A${r} ${r} 0 0 1 ${x + r} 20 Z ` +
  holes.map(([cx, cy, hr]) => `M${cx - hr} ${cy} a${hr} ${hr} 0 1 0 ${2 * hr} 0 a${hr} ${hr} 0 1 0 ${-2 * hr} 0 Z`).join(' ')
</script>

<div v-if="$clicks < 2" class="mt-4">
<Loops :lit="$clicks >= 1 ? ['inner'] : []" :on="['outer']">
  <g v-if="$clicks >= 1">
    <path d="M118 64 L90 126" style="stroke: #543edc; stroke-width: 1.5; stroke-dasharray: 3 3" />
    <rect x="30" y="26" width="220" height="38" rx="19" style="fill: #f3f1fd; stroke: #543edc; stroke-width: 2" />
    <text x="140" y="51" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #543edc">decisions written down</text>
    <path d="M367 64 V104" style="stroke: #543edc; stroke-width: 1.5; stroke-dasharray: 3 3" />
    <rect x="262" y="26" width="210" height="38" rx="19" style="fill: #f3f1fd; stroke: #543edc; stroke-width: 2" />
    <text x="367" y="51" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #543edc">a test you’ve seen fail</text>
    <path d="M540 64 L470 116" style="stroke: #543edc; stroke-width: 1.5; stroke-dasharray: 3 3" />
    <rect x="490" y="26" width="150" height="38" rx="19" style="fill: #f3f1fd; stroke: #543edc; stroke-width: 2" />
    <text x="565" y="51" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #543edc">a fresh review</text>
  </g>
</Loops>
</div>

<div v-else-if="$clicks < 3">
  <div style="width: 34%; margin: -0.6rem auto 0"><Loops corner :lit="['inner']" :on="['outer']" /></div>
  <!-- the Swiss cheese from 58 (18's geometry and size), in grey; the new part in colour is your two checks -->
  <svg class="dg" viewBox="0 0 860 260" style="display: block; width: 84%; margin: 2.4rem auto 0; overflow: visible">
    <defs>
      <marker id="arr-60c" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="3.4" markerHeight="3.4" orient="auto"><path d="M0 0 L10 5 L0 10 z" style="fill:#b4b2c6" /></marker>
    </defs>
    <path d="M-40 110 H511" style="fill:none;stroke:#b4b2c6;stroke-width:3" marker-end="url(#arr-60c)" />
    <g v-for="(sl, i) in slices" :key="sl.l">
      <path :d="cut(40 + i * 165, 110, 8, sl.h)" fill-rule="evenodd" style="fill:#f7f7fa" />
      <rect :x="40 + i * 165" y="20" width="110" height="180" rx="8" style="fill:none;stroke:#b4b2c6;stroke-width:2" />
      <circle v-for="(h, j) in sl.h" :key="j" :cx="h[0]" :cy="h[1]" :r="h[2]" style="fill:none;stroke:#e3e2ec;stroke-width:1.5" />
      <text :x="95 + i * 165" y="230" text-anchor="middle" style="font-size:17px;font-weight:700;fill:#8a88a3">{{ sl.l }}</text>
    </g>
    <text x="590" y="252" text-anchor="middle" style="font-size:16px;fill:#8a88a3">team review · CI</text>
    <g v-for="(t, k) in thin" :key="t.x">
      <path :d="cut(t.x, t.w, 3, [t.h])" fill-rule="evenodd" style="fill:#f3f1fd" />
      <rect :x="t.x" y="20" :width="t.w" height="180" rx="3" style="fill:none;stroke:#543edc;stroke-width:2.5" />
    </g>
    <path d="M478 -8 L490 16" style="stroke:#543edc;stroke-width:1.5;stroke-dasharray:3 3;fill:none" />
    <text x="482" y="-16" text-anchor="end" style="font-size:17px;font-weight:700;fill:#543edc">a test you’ve seen fail</text>
    <path d="M532 -8 L521 16" style="stroke:#543edc;stroke-width:1.5;stroke-dasharray:3 3;fill:none" />
    <text x="528" y="-16" style="font-size:17px;font-weight:700;fill:#543edc">fresh review</text>
  </svg>
</div>

<div v-else class="flex items-start" style="gap: 1.2rem; margin-top: 0.6rem">
  <div v-if="$clicks >= 5" class="flex items-center gap-2" style="position: absolute; top: -0.4rem; right: 0; color: var(--dm-purple); font-weight: 700; font-size: 1.05rem">
    <div class="i-ph-timer-bold text-2xl" /> 3 minutes, in pairs
  </div>
  <div :style="{ width: $clicks >= 4 ? '54%' : '70%', marginLeft: $clicks >= 4 ? '0' : '9%', flex: 'none', transition: 'all 0.4s' }">
    <Field grey :cards="[{ label: 'your change', x: 0.5, y: 0.55, tone: $clicks === 3 ? 'violet' : 'grey' }]">
      <g v-if="$clicks >= 5">
        <defs><marker id="arr-60" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" style="fill:#543edc" /></marker></defs>
        <path d="M485 118 V40" marker-end="url(#arr-60)" style="stroke:#543edc;stroke-width:4;fill:none" />
        <text x="502" y="80" style="font-size:30px;font-weight:700;fill:#543edc">Q1</text>
        <path d="M600 158 H740" marker-end="url(#arr-60)" style="stroke:#543edc;stroke-width:4;fill:none" />
        <text x="666" y="142" text-anchor="middle" style="font-size:30px;font-weight:700;fill:#543edc">Q2, Q3</text>
      </g>
    </Field>
    <div v-if="$clicks >= 5" class="font-bold" style="margin-top: 2.4rem; color: var(--dm-purple); font-size: 1.35rem">How many yeses? What gets you one more?</div>
  </div>
  <div v-if="$clicks >= 4" style="flex: 1; font-size: 14px; margin-top: 0.6rem">
    <Checklist :show="4" :tone="$clicks >= 5 ? 'grey' : 'navy'" />
  </div>
</div>

<!--
Back to the map from this morning.

[click] The exercise ran the inner loop: design, write, test, with an agent in it, and Decide in front of it. And you added three things: the decisions written down at checkpoint 1, a test you've seen fail at checkpoint 2, and a fresh review you triaged at checkpoint 3. Put together, that's the sentence of the day: the decisions are how well it's written down, and a test you've seen fail and a fresh review are what checks itself.

[click] Now the Swiss cheese from this morning. Your two checks, a test you've seen fail and a fresh review, are extra slices in front of the team's review and CI, not instead of them. Each has holes too, just not in the same places: what slips through one stops at the next. What reaches the team has already passed a few slices whose holes don't line up. The rest of the outer loop is where agents are starting to show up too, and the same questions apply there.

[click] So take one of your own changes through those questions: take out the card you placed at the end of the first part.

[click] Run the four questions on it. Is it clear enough to write down? Can a machine check done? Is that check independent of whoever wrote the code? Is a mistake small and easy to undo?

[click] Three minutes, in pairs. How many yeses do you have, and what would you build first to get one more? A yes on the first question moves your card up. A yes on the second or third moves it right. The fourth doesn't move it: it tells you how far along the card must be before you hand over. [pause, 3 minutes, take two answers] So what do you take home for Monday?
-->
