---
layout: default
outline: 45
tag: Hands-on
---

# The explain test: three questions, three codebases

<!--
The explain test: can you explain code you didn't type? Pair up and swap screens. Three questions. [click] Where does a new operation go, and how many places do you touch? [click] If the second operation fails, what's left in the database? [click] Checkpoint 4 adds rollback: where would it land? [click] Ask them about your own code, about Wout's, and about one module from Bram's workshop run. Time the answers.

Sources: README.md, explain test; Hannes's page 41-explain-test.md.

TODO: How participants get the workshop module (a file in the repo or on the slide).
-->

<div class="g3 mt-4" :style="{opacity: $clicks >= 4 ? 0.35 : 1, transition: 'opacity 0.3s'}">
  <div v-click><div class="tb"><div class="i-ph-tree-structure-bold icon"></div><div class="cap">1 · STRUCTURE</div><h3>Where does a new operation go?</h3><p>How many places do you touch?</p></div></div>
  <div v-click><div class="tb"><div class="i-ph-warning-circle-bold icon"></div><div class="cap">2 · EDGE CASE</div><h3>If the second operation fails?</h3><p>What's left in the database?</p></div></div>
  <div v-click><div class="tb v"><div class="i-ph-arrow-u-up-left-bold icon"></div><div class="cap">3 · THE FUTURE</div><h3>Checkpoint 4 adds rollback</h3><p>Where would it land?</p></div></div>
</div>
<div v-click class="mt-8 flex items-center justify-center gap-10" style="font-size: 1.05rem">
  <Lane lane="pairing" who /><Lane lane="ticket" who /><Lane lane="workshop" who />
  <span class="i-ph-timer-bold" style="display:inline-block;font-size: 2rem; color: var(--dm-purple)"></span><span class="small">time each answer</span>
</div>
