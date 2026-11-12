---
layout: default
outline: 68
tag: 'Close Part 2'
clicks: 4
---

# Three things for Monday

<div v-if="$clicks < 4" style="margin-top: 2rem">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">REMEMBER</div>
  <p class="font-bold" style="font-size: 2rem; line-height: 1.3; margin-top: 0.6rem; color: var(--dm-navy)">None of it needs a platform or a budget.</p>
  <div class="grid grid-cols-3 gap-6 mt-12">
    <div v-for="(c, i) in [{ icon: 'i-ph-list-checks-bold', t: ['Ask the four questions'] }, { icon: 'i-ph-note-pencil-bold', t: ['A short AGENTS.md,', 'by hand'] }, { icon: 'i-ph-eye-bold', t: ['A fresh review', 'before you merge'] }]" :key="c.icon" v-click="i + 1">
      <div class="px-5 py-5 rounded-lg h-full" :style="{ background: 'var(--dm-surface)', color: $clicks === i + 1 ? '#543edc' : '#8a88a3', transition: 'color 0.3s' }"><div :class="c.icon" style="font-size: 2rem"></div><div class="font-bold mt-2" style="font-size: 1.25rem"><template v-for="(l, j) in c.t" :key="j"><br v-if="j">{{ l }}</template></div></div>
    </div>
  </div>
</div>
<div v-else>
  <!-- same geometry as the opening stair on slide 2: an invisible copy of its hands-up row, then the stair at the same width -->
  <div class="flex items-center gap-2" style="visibility: hidden; font-size: 1.05rem; margin-top: -0.4rem"><div class="i-ph-hand-bold text-2xl" /> .</div>
  <div style="width: 92%; margin: 1.2rem auto 0"><Stairs variant="habits" heads :climb="[2, 3]" /></div>
</div>

<!--
Three things for Monday, and none of them needs a platform or a budget.

[click] Before you hand your next change to an agent, ask the four questions.

[click] Write a short AGENTS.md by hand, for one repo.

[click] Get a review in a fresh context before you merge an agent's change.

[click] And the stairs from the very start of the day. Look where you dropped your hand. Pick one step up, just one, and build that first. For many of you that's from version control to a test; for you it may be a different step.
-->
