---
layout: default
outline: 61
tag: 'Debrief'
clicks: 1
---

# Where were you wrong?

<div class="flex justify-center gap-10 mt-8">
  <div v-for="p in [{ n: 'Wout', i: 'i-ph-ticket-bold', t: 'rotate(-2deg)' }, { n: 'Bram', i: 'i-ph-factory-bold', t: 'translateY(1.2rem) rotate(1.5deg)' }, { n: 'You', i: 'i-ph-users-bold', t: 'translateY(0.4rem) rotate(-1deg)' }]" :key="p.n" class="bet" :style="{ transform: p.t }">
    <div :class="p.i" style="font-size: 2.6rem" />
    <div class="font-bold mt-2" style="font-size: 1.3rem">{{ p.n }}</div>
    <div class="slot" />
  </div>
</div>

<div v-click="1" class="live">
  <div class="flex items-center gap-3" style="font-size: 1.4rem; font-weight: 700; color: var(--dm-navy); white-space: nowrap"><span class="i-ph-table-bold" style="color: var(--dm-purple)"></span>Live board</div>
  <div style="flex: 1">
    <div class="cols"><div>hidden tests</div><div>erosion</div><div>churn</div></div>
    <svg viewBox="0 0 400 20" style="width: 100%; margin-top: 0.3rem"><path d="M10 10 H380" style="stroke: #543edc; stroke-width: 2.5; fill: none" /><path d="M380 4 L392 10 L380 16 Z" style="fill: #543edc" /></svg>
  </div>
</div>

<style>
.bet { display: flex; flex-direction: column; align-items: center; width: 11rem; padding: 1.2rem 0 1.4rem; background: var(--dm-surface); border-top: 4px solid #8a88a3; border-radius: 4px; color: #8a88a3; }
.bet .slot { margin-top: 1rem; width: 3.2rem; height: 3.2rem; border: 2px dashed #b4b2c6; border-radius: 6px; background: #fff; }
.live { display: flex; align-items: center; gap: 2.5rem; width: 38rem; margin: 3.2rem auto 0; border: 2px dashed #b4b2c6; border-radius: 10px; padding: 1rem 1.6rem; }
.live .cols { display: grid; grid-template-columns: repeat(3, 1fr); gap: 0.8rem; }
.live .cols > div { font-family: ui-monospace, Menlo, monospace; font-size: 0.9rem; letter-spacing: 0.06em; color: var(--dm-navy); border-bottom: 2px solid var(--dm-lavender); padding-bottom: 0.4rem; }
</style>

<!--
Take out the bet you wrote before the first checkpoint. The question was: whose code would you rather inherit, Wout's, Bram's or your own? The room's bets are on the whiteboard. Before we look at any number: where do you think you were wrong? [pause]

[click] Here's the room's board after checkpoint 3. [switch to the live board] Read it left to right: hidden tests first, then erosion, then churn. Who has the lowest erosion? Who deleted the most lines? [pause] The board tells you how your own run went. To see whose code you'd inherit, go back to the two versions from the start of the exercise.
-->
