---
layout: default
outline: 42
tag: 'Close Part 1'
clicks: 5
---

# Where does your change sit?

<div class="flex items-center gap-2" :class="$clicks >= 4 ? 'dg-dim' : ''" style="position: absolute; top: -0.4rem; right: 0; color: var(--dm-navy); font-weight: 700; font-size: 1.05rem">
  <div class="i-ph-timer-bold text-2xl" /> 3 minutes, in pairs
</div>

<div class="flex items-start" style="gap: 1.4rem; margin-top: 0.2rem">
  <div style="width: 54%">
    <div :class="$clicks >= 4 ? 'dg-dim' : ''">
    <Field grey card-w="14rem" :cards="$clicks >= 1 && $clicks < 4 ? [{ label: 'your change, last month', x: 0.5, y: 0.55, tone: $clicks === 1 ? 'violet' : 'grey' }] : []" />
    <div v-click="3" class="flex items-center justify-center gap-2" style="margin-top: 0.3rem">
      <span style="font-family: ui-monospace, Menlo, monospace; font-size: 0.75rem; letter-spacing: 0.14em; color: var(--dm-muted)">SPARES</span>
      <span class="sp">rename a column</span><span class="sp">Lien's ticket</span><span class="sp">nightly sync</span>
    </div>
    </div>
    <div v-click="4" style="margin-top: 1.2rem; text-align: center"><span class="font-bold" :style="{ fontSize: '1.3rem', color: $clicks === 4 ? 'var(--dm-purple)' : '#8a88a3', transition: 'color 0.3s' }">Two versions, same tests. One is a trap.</span></div>
  </div>
  <div v-click="2" :class="$clicks >= 4 ? 'dg-dim' : ''" style="flex: 1; font-size: 15px">
    <Checklist :show="4" tone="navy" />
    <div class="font-bold" :style="{ color: $clicks >= 3 ? '#8a88a3' : 'var(--dm-purple)', fontSize: '1.1rem', lineHeight: 1.3, marginTop: '0.6rem', transition: 'color 0.3s' }">Which question stops it?</div>
  </div>
</div>

<div v-click="5" class="brk"><div class="i-ph-timer-bold" style="font-size: 1.6rem" /> Break, 10 minutes: start your workspace</div>

<style>
.sp { border: 2px solid var(--dm-navy); border-radius: 8px; padding: 0.15rem 0.6rem; color: var(--dm-navy); font-weight: 700; font-size: 0.85rem; background: #fff; white-space: nowrap; }
.brk { position: absolute; left: 50%; top: 11rem; transform: translateX(-50%); display: flex; align-items: center; gap: 0.6rem; background: var(--dm-navy); color: #fff; font-weight: 700; font-size: 1.4rem; border-radius: 999px; padding: 0.6rem 1.6rem; white-space: nowrap; }
</style>

<!--
Your turn, three minutes, in pairs.

[click] Pick one change you made last month: a fix, a new table, a report. Write it on a card and place it on the field. How well was it written down, and which checks run without you?

[click] Then ask the four questions. Which one stops it from moving further toward the top right?

[click] No change of your own to hand? Take one of Zending's: the column rename, Lien's ticket, or the nightly sync. [pause, 3 minutes, take two answers] Keep that card; we pick it up again at the end of the day.

[click] And one teaser for after the break: you'll see two versions of the same tool. Both pass the same tests, and one of them is a trap.

[click] Break, ten minutes. Open your Codespace now; it builds while you get coffee.
-->
