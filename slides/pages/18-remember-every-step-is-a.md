---
layout: default
outline: 18
tag: 'What a change needs'
clicks: 4
---

# Remember: every step is a slice

<script setup>
// The Swiss cheese (grey callbacks on 58 and 60 copy this geometry): viewBox 860 x 260, slices x 40 + i·165, 110 wide, y 20-200, labels at y 230. Holes [cx, cy, r]; decide, design and write share one hole on y 110, check has none there.
const slices = [
  { l: 'decide', h: [[95, 110, 17], [72, 48, 11], [118, 166, 13]] },
  { l: 'design', h: [[260, 110, 17], [286, 56, 12], [232, 170, 11]] },
  { l: 'write', h: [[425, 110, 17], [400, 50, 10], [452, 168, 13]] },
  { l: 'check', h: [[566, 48, 12], [618, 176, 11]] },
  { l: 'ship and run', h: [[752, 66, 13], [784, 132, 11], [738, 174, 10]] },
]
// each slice is one filled path with its holes cut out (evenodd), so the −400 arrow drawn behind shows only in the gaps and through the holes
const cut = (s, i) => {
  const x = 40 + i * 165
  return `M${x + 8} 20 H${x + 102} A8 8 0 0 1 ${x + 110} 28 V192 A8 8 0 0 1 ${x + 102} 200 H${x + 8} A8 8 0 0 1 ${x} 192 V28 A8 8 0 0 1 ${x + 8} 20 Z ` +
    s.h.map(([cx, cy, r]) => `M${cx - r} ${cy} a${r} ${r} 0 1 0 ${2 * r} 0 a${r} ${r} 0 1 0 ${-2 * r} 0 Z`).join(' ')
}
</script>

<div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple); margin-top: 0.4rem">REMEMBER</div>
<p class="font-bold" style="font-size: 2rem; line-height: 1.3; margin-top: 0.4rem; color: var(--dm-navy)">Each step catches a mistake the others miss.</p>

<svg class="dg" viewBox="0 0 860 260" style="display: block; width: 84%; margin: 0.4rem auto 0; overflow: visible">
  <defs>
    <marker id="arr-18" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#fc6b51"/></marker>
    <marker id="arr-18g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#b4b2c6"/></marker>
  </defs>
  <!-- 1: Tuesday's −400, drawn behind the slices: it shows through the lined-up holes and stops at the test slice -->
  <g v-click="1">
    <path d="M-70 110 H531" :style="{ fill: 'none', stroke: $clicks >= 2 ? '#b4b2c6' : '#fc6b51', strokeWidth: 3, transition: 'stroke 0.3s' }" :marker-end="$clicks >= 2 ? 'url(#arr-18g)' : 'url(#arr-18)'"/>
    <text x="-34" y="96" text-anchor="middle" :style="{ fontSize: '20px', fontWeight: 700, fill: $clicks >= 2 ? '#8a88a3' : '#fc6b51', transition: 'fill 0.3s' }">−400</text>
  </g>
  <g v-for="(s, i) in slices" :key="s.l">
    <path :d="cut(s, i)" fill-rule="evenodd" :style="{ fill: $clicks === 1 && i === 3 ? '#f3f1fd' : $clicks >= 2 ? '#f7f7fa' : '#f2f2f4', stroke: 'none', transition: 'fill 0.3s' }"/>
    <rect :x="40 + i * 165" y="20" width="110" height="180" rx="8" :style="{ fill: 'none', stroke: $clicks === 1 && i === 3 ? '#543edc' : $clicks >= 2 ? '#b4b2c6' : '#080635', strokeWidth: $clicks === 1 && i === 3 ? 3 : 2, transition: 'all 0.3s' }"/>
    <circle v-for="(h, j) in s.h" :key="j" :cx="h[0]" :cy="h[1]" :r="h[2]" :style="{ fill: 'none', stroke: $clicks >= 2 ? '#e3e2ec' : '#c9c8d8', strokeWidth: 1.5 }"/>
    <text :x="95 + i * 165" y="230" text-anchor="middle" :style="{ fontSize: '17px', fontWeight: 700, fill: $clicks >= 2 ? '#8a88a3' : '#080635', transition: 'fill 0.3s' }">{{ s.l }}</text>
  </g>
  <g v-click="1">
    <text v-for="(t, k) in ['test ·', 'never below', 'zero']" :key="t" x="590" :y="100 + k * 20" text-anchor="middle" :style="{ fontSize: '16px', fontWeight: 700, fill: $clicks >= 2 ? '#8a88a3' : '#080635', transition: 'fill 0.3s' }">{{ t }}</text>
  </g>
</svg>

<div class="grid grid-cols-3 gap-4 mt-3">
  <div v-for="(c, i) in ['decide what done means first', 'checks that run every time', 'someone else looks']" :key="c" v-click="i + 2" style="height: 100%">
    <div class="px-2 py-2 rounded-lg font-bold text-center" :style="{ height: '100%', background: 'var(--dm-surface)', fontSize: '1rem', color: $clicks === i + 2 ? '#543edc' : '#8a88a3', transition: 'color 0.3s' }">{{ c }}</div>
  </div>
</div>

<!--
If you keep one thing from this part: each step catches a mistake the others miss. Think of every step as a slice of Swiss cheese: decide, design, write, check, ship and run. Each slice has holes, in different places, so no slice catches everything. Stacked, they stop most mistakes.

[click] Take Tuesday's minus four hundred. Nobody decided or designed anything about Fatima's date column, and writing it didn't catch it, so it slipped through those holes. With never below zero in place, the same slip now stops at the test slice, before Lien sees a thing.

[click] So: decide what done means first. Lien's done-when line became the first test, and the cancelled parcel went back to Decide.

[click] Have checks that run every time, because a check that depends on someone remembering gets skipped on a Friday.

[click] Let someone else look, because whoever wrote the change reads what they meant, not what's there. Design and watching it run matter too; these three are the ones people skip. Hold the first two: later today they decide how much of a change you can hand to an agent. So where do coding agents come into this map?
-->
