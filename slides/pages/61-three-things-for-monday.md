---
layout: default
outline: 61
tag: 'Close Part 2'
clicks: 4
---

# Three things for Monday

<div v-if="$clicks < 4" style="margin-top: 2rem">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">REMEMBER</div>
  <p class="font-bold" style="font-size: 2rem; line-height: 1.3; margin-top: 0.6rem; color: var(--dm-navy)">Write it down. Let something else check.</p>
  <div class="grid grid-cols-3 gap-6 mt-12">
    <div v-for="(c, i) in things" :key="c.icon" v-click="i + 1">
      <div class="px-5 py-5 rounded-lg h-full" :style="{ background: 'var(--dm-surface)', color: $clicks === i + 1 ? '#543edc' : '#8a88a3', transition: 'color 0.3s' }"><div :class="c.icon" style="font-size: 2rem"></div><div class="font-bold mt-2" style="font-size: 1.25rem"><template v-for="(l, j) in c.t" :key="j"><br v-if="j">{{ l }}</template></div></div>
    </div>
  </div>
</div>
<div v-else>
  <!-- same geometry as the opening stair on slide 2: its cue row, then the stair at the same width -->
  <div class="flex items-center gap-2" style="color: var(--dm-purple); font-weight: 700; font-size: 1.05rem; margin-top: -0.4rem"><div class="i-ph-hand-bold text-2xl" /> Pick one step up</div>
  <!-- the remember line and the three things stay on screen, dimmed, in the free corner above the low steps -->
  <div class="dg-dim rem61">
    <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.7rem; letter-spacing: 0.14em; color: var(--dm-purple)">REMEMBER</div>
    <div class="font-bold" style="font-size: 1.2rem; margin-top: 0.15rem; color: var(--dm-navy)">Write it down. Let something else check.</div>
    <div v-for="c in things" :key="c.icon" class="flex items-center gap-2 font-bold" style="margin-top: 0.35rem; font-size: 0.95rem; color: #8a88a3"><span :class="c.icon" style="font-size: 1.15rem" />{{ c.t.join(' ') }}</div>
  </div>
  <div style="width: 92%; margin: 1.2rem auto 0"><Stairs variant="habits" heads :climb="[2, 3]" /></div>
</div>

<script setup>
const things = [{ icon: 'i-ph-list-checks-bold', t: ['Ask the four questions'] }, { icon: 'i-ph-barricade-bold', t: ['A test you’ve seen fail,', 'in a hook'] }, { icon: 'i-ph-eye-bold', t: ['A fresh review', 'before merge'] }]
</script>

<style>
.rem61 { position: absolute; left: 0; top: 5.2rem; }
</style>

<!--
Three things for Monday, and one idea under all three: write it down, and let something that didn't write the code check it. That's the second half of the sentence. None of them needs a platform or a budget.

[click] Ask the four questions before you hand a change over.

[click] Watch each check go red once, then let a hook run it. Stronger still: write the done-when as examples a person owns, and let the hook run those.

[click] Get a fresh review before you merge an agent's change.

[click] And the stairs from the very start of the day. Look where you dropped your hand. Pick one step up, just one, and build that first. For many of you that's from version control to a test; for you it may be a different step. One last look at the question we started with.
-->
