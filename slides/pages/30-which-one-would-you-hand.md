---
layout: default
outline: 30
tag: 'How much to hand over'
whatif: true
clicks: 3
---

# Which one would you hand over?

<div class="flex justify-center items-start" style="gap: 2.4rem; margin-top: 2.6rem">
  <div class="hw-col">
    <div class="hw-card" :class="$clicks === 1 ? 'v' : 'g'"><div class="i-ph-cursor-text-bold hw-ic" />rename a column</div>
    <div class="hw-tags" :style="{ opacity: $clicks >= 1 ? 1 : 0 }">
      <span class="hw-tag" :class="$clicks === 1 ? 'n' : 'g'">done is obvious</span>
      <span class="hw-tag" :class="$clicks === 1 ? 'n' : 'g'">checks catch misses</span>
    </div>
  </div>
  <div class="hw-mid">
    <div class="hw-q" :style="{ opacity: $clicks === 0 ? 1 : $clicks >= 3 ? 0 : 0.35 }">?</div>
    <div class="hw-rows" :style="{ opacity: $clicks >= 3 ? 1 : 0 }"><span>decided?</span><span>checks itself?</span></div>
  </div>
  <div class="hw-col">
    <div class="hw-card" :class="$clicks === 2 ? 'v' : 'g'"><div class="i-ph-moon-stars-bold hw-ic" />change how the nightly sync works</div>
    <div class="hw-tags" :style="{ opacity: $clicks >= 2 ? 1 : 0 }">
      <span class="hw-tag miss" :class="$clicks === 2 ? 'v' : 'g'">nobody wrote it down</span>
      <span class="hw-tag miss" :class="$clicks === 2 ? 'v' : 'g'">wrong looks right</span>
    </div>
  </div>
</div>

<div v-click="3" class="text-center font-bold" style="margin-top: 2.6rem; font-size: 1.5rem; color: var(--dm-purple)">Two differences: what's decided, and what checks itself.</div>

<style>
.hw-col { width: 19rem; display: flex; flex-direction: column; align-items: center; }
.hw-card { width: 100%; height: 8.6rem; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 0.5rem; text-align: center; font-weight: 700; font-size: 1.45rem; line-height: 1.25; padding: 1rem 1.2rem; border: 2.5px solid; border-radius: 10px; background: #fff; transition: all 0.4s; }
.hw-card.v { color: #543edc; border-color: #543edc; background: #f3f1fd; }
.hw-card.g { color: #8a88a3; border-color: #b4b2c6; }
.hw-ic { font-size: 2rem; }
.hw-tags { display: flex; flex-direction: column; align-items: center; gap: 0.5rem; margin-top: 1rem; transition: opacity 0.4s; }
.hw-tag { font-size: 1.1rem; font-weight: 700; border: 2px solid; border-radius: 999px; padding: 0.2rem 0.9rem; background: #fff; transition: all 0.4s; }
.hw-tag.n { color: #080635; border-color: #080635; }
.hw-tag.g { color: #8a88a3; border-color: #b4b2c6; }
.hw-tag.miss { border-style: dashed; border-color: #b4b2c6; }
.hw-tag.miss.v { color: #543edc; }
.hw-mid { position: relative; width: 9rem; height: 14.6rem; display: flex; justify-content: center; }
.hw-q { font-size: 3.4rem; font-weight: 700; color: #8a88a3; margin-top: 2.2rem; transition: opacity 0.4s; }
.hw-rows { position: absolute; left: 0; right: 0; top: 9.6rem; transition: opacity 0.4s; }
.hw-rows span { display: block; text-align: center; font-size: 1.05rem; font-weight: 700; color: #543edc; height: 2.65rem; line-height: 2.2rem; white-space: nowrap; }
</style>

<!--
Two changes from the same week at Zending. Which one would you hand to an agent?

[click] Renaming a column. What done means is obvious, and the tests and CI catch every place that still uses the old name.

[click] Changing how the nightly sync works: the nightly load that brings every depot's data to headquarters, the same load that once failed for a week before anyone noticed. Nobody has written down how it should behave, and when it goes wrong the numbers still look right, like the agent's calendar-days report that came out green. [pause, take two answers]

[click] Two differences: what's decided, and what checks itself. They're the two you held on to after we built the map: decide what done means first, and have checks that run every time. They become the two dials of the next picture.
-->
