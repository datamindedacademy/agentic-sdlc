---
layout: default
outline: 67
tag: 'Close Part 2'
clicks: 2
---

# Your change, four questions

<div class="flex items-center" style="gap: 2rem; margin-top: 0.4rem">
  <div style="width: 62%; flex: none">
    <Field grey :cards="[{ label: 'your change', x: 0.4, y: 0.4, tone: $clicks >= 1 ? 'grey' : 'violet' }]">
      <defs><marker id="arr-80" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" style="fill: #543edc" /></marker></defs>
      <g v-click="2" style="stroke: #543edc">
        <path d="M414 172 V64" style="stroke-width: 4; fill: none" marker-end="url(#arr-80)" />
        <text x="430" y="112" style="stroke: none; fill: #543edc; font-size: 28px; font-weight: 700">Q1</text>
        <path d="M518 208 H716" style="stroke-width: 4; fill: none" marker-end="url(#arr-80)" />
        <text x="612" y="194" text-anchor="middle" style="stroke: none; fill: #543edc; font-size: 28px; font-weight: 700">Q2, Q3</text>
      </g>
    </Field>
  </div>
  <div v-click="1" style="flex: 1; font-size: 12px"><Checklist :show="4" :tone="$clicks >= 2 ? 'grey' : 'navy'" /></div>
</div>

<div v-click="2" class="flex items-center gap-2" style="position: absolute; top: 0.2rem; right: 3.2rem; color: var(--dm-purple); font-weight: 700; font-size: 1.05rem">
  <div class="i-ph-timer-bold text-2xl" /> 5 minutes, in pairs
</div>

<div v-click="2" class="text-center" style="margin-top: 1.4rem">
  <span style="font-size: 1.5rem; font-weight: 700; color: var(--dm-purple)">How many yeses? What gets you one more?</span>
</div>

<!--
Take out the card you placed at the end of the first part, with one of your own changes on the field.

[click] Run the four questions on it. Is it clear enough to write down? Can a machine check done? Is that check independent of whoever wrote the code? Is a mistake small and easy to undo?

[click] Five minutes, in pairs. How many yeses do you have, and what would you build first to get one more? A yes on the first question moves your card up. A yes on the second or third moves it right. The fourth doesn't move it: it tells you how far along the card must be before you hand over. A small mistake you can undo needs less in place. [pause, 5 minutes, take two answers]
-->
