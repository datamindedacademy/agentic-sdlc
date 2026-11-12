---
layout: default
outline: 34
tag: 'Close Part 1'
clicks: 4
---

# Where does your change sit?

<div class="flex items-center gap-2" :class="$clicks >= 4 ? 'dg-dim' : ''" style="position: absolute; top: 0.2rem; right: 0; color: var(--dm-purple); font-weight: 700; font-size: 1.05rem">
  <div class="i-ph-timer-bold text-2xl" /> 3 minutes, in pairs
</div>

<div style="position: relative" :class="$clicks >= 4 ? 'dg-dim' : ''">
  <div v-click="2" style="position: absolute; left: 0; top: 4.3rem; width: 9.4rem">
    <div style="font-size: 14px"><Checklist :show="4" bare tone="navy" /></div>
    <div class="font-bold" style="color: var(--dm-purple); font-size: 1.1rem; line-height: 1.3; margin-top: 0.7rem">Which question stops it?</div>
  </div>
  <div style="width: 76%; margin: 0.6rem auto 0">
  <Field grey :cards="$clicks >= 1 ? [{ label: 'your change, last month', x: 0.5, y: 0.55, tone: $clicks === 1 ? 'violet' : 'grey' }] : []" />
  </div>
  <div v-click="3" class="flex flex-wrap items-center justify-center gap-2" style="margin-top: 0.5rem">
    <span style="font-family: ui-monospace, Menlo, monospace; font-size: 0.75rem; letter-spacing: 0.14em; color: var(--dm-muted)">SPARES</span>
    <span class="sp">rename a column</span><span class="sp">Lien's days_late</span><span class="sp">change how the nightly sync works</span>
  </div>
</div>

<div v-click="4" class="text-center font-bold" style="position: absolute; left: 6rem; right: 0; top: 6.5rem; font-size: 1.3rem; color: var(--dm-purple)">Two versions pass the same tests. One is a trap.</div>

<style>
.sp { border: 2px solid #b4b2c6; border-radius: 8px; padding: 0.15rem 0.6rem; color: #8a88a3; font-weight: 700; font-size: 0.8rem; background: #fff; white-space: nowrap; }
</style>

<!--
Your turn, three minutes, in pairs.

[click] Pick one change you made last month: a fix, a new table, a report. Write it on a card and place it on the field. How much was decided on purpose, and which checks run without you?

[click] Then ask the four questions. Which one stops it from moving further toward the top right?

[click] No change of your own to hand? Take one of Zending's: the column rename, Lien's days_late, or the nightly sync. [pause, 3 minutes, take two answers] Keep that card; we pick it up again at the end of the day.

[click] And one teaser: you'll see two versions of the same tool. Both pass the same tests, and one of them is a trap. First, a ten-minute break.

TODO: The 10-minute break follows this slide. VERIFY: the teaser says "the same tests", because the dry run's versions pass 84 of 86 hidden tests; check that the dry-run figures still hold after the change that gives Wout a better prompt. Reserve cut, about 2 min: make the pair a 2-minute solo card (each person places their own card, no pair talk, take one answer).
-->
