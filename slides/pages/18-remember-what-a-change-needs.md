---
layout: default
outline: 18
tag: 'What a change needs'
clicks: 3
---

# Remember: what a change needs

<div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple); margin-top: 2rem">REMEMBER</div>
<p class="font-bold" style="font-size: 2rem; line-height: 1.3; margin-top: 0.6rem; color: var(--dm-navy)">Each step catches a mistake the others miss.</p>
<div class="grid grid-cols-3 gap-4 mt-12">
  <div v-for="(c, i) in ['decide what done means first', 'checks that run every time', 'someone else looks']" :key="c" v-click="i + 1" style="height: 100%">
    <div class="px-4 py-4 rounded-lg font-bold" :style="{ height: '100%', background: 'var(--dm-surface)', fontSize: '1.15rem', color: $clicks === i + 1 ? '#543edc' : '#8a88a3', transition: 'color 0.3s' }">{{ c }}</div>
  </div>
</div>

<!--
If you keep one thing from this part: each step catches a mistake the others miss.

[click] Decide what done means first: Lien's done-when line became the first test, and the cancelled parcel went back to Decide.

[click] Have checks that run every time, because a check that depends on someone remembering gets skipped on a Friday.

[click] Let someone else look, because the cook who made it no longer tastes the salt. Design and watching it run matter too; these three are the ones people skip. Hold the first two: by the end of this part they decide how much of a change you can hand to an agent. So where do coding agents come into this map?
-->
