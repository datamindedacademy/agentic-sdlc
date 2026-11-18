---
layout: default
outline: 56
tag: 'Debrief'
clicks: 3
---

# Where were you wrong?

<div class="flex justify-center gap-10 mt-6" :class="{ 'dg-dim': $clicks >= 1 }" style="transition: opacity 0.3s">
  <div v-for="p in [{ n: 'Wout', i: 'i-ph-ticket-bold', t: 'rotate(-2deg)' }, { n: 'Bram', i: 'i-ph-factory-bold', t: 'translateY(1.2rem) rotate(1.5deg)' }, { n: 'You', i: 'i-ph-users-bold', t: 'translateY(0.4rem) rotate(-1deg)' }]" :key="p.n" class="bet" :style="{ transform: p.t }">
    <div :class="p.i" style="font-size: 2.6rem" />
    <div class="font-bold mt-2" style="font-size: 1.3rem">{{ p.n }}</div>
    <div class="slot" />
  </div>
</div>

<div v-if="$clicks >= 1 && $clicks < 3" class="over56">
  <div class="flex justify-center" style="gap: 2.4rem" :class="{ 'dg-dim': $clicks >= 2 }">
    <div class="badge56" style="border-color: #543edc; color: #543edc"><span class="i-ph-users-bold"></span>your code<span class="sec56">seconds</span></div>
    <div class="badge56" style="border-color: #7b74b8; color: #7b74b8"><span class="i-ph-ticket-bold"></span>Wout’s code<span class="sec56">seconds</span></div>
  </div>
  <div class="text-center" :class="{ 'dg-dim': $clicks >= 2 }" style="margin-top: 0.9rem; font-size: 1.2rem; color: #8a88a3">You know your own code best.</div>
  <div v-if="$clicks >= 2" class="flex justify-center" style="margin-top: 1.2rem"><div class="tf56">test first: what did the agent do when the lock fired?</div></div>
</div>

<div v-click="3" class="live">
  <div class="flex items-center gap-3" style="font-size: 1.4rem; font-weight: 700; color: var(--dm-navy); white-space: nowrap"><span class="i-ph-table-bold" style="color: var(--dm-purple)"></span>Live board</div>
  <div style="flex: 1">
    <div class="cols"><div>hidden tests</div><div>erosion</div><div>churn</div></div>
    <svg viewBox="0 0 400 20" style="width: 100%; margin-top: 0.3rem"><path d="M10 10 H380" style="stroke: #543edc; stroke-width: 2.5; fill: none" /><path d="M380 4 L392 10 L380 16 Z" style="fill: #543edc" /></svg>
  </div>
</div>

<style>
.bet { display: flex; flex-direction: column; align-items: center; width: 11rem; padding: 1.2rem 0 1.4rem; background: var(--dm-surface); border-top: 4px solid #8a88a3; border-radius: 4px; color: #8a88a3; }
.bet .slot { margin-top: 1rem; width: 3.2rem; height: 3.2rem; border: 2px dashed #b4b2c6; border-radius: 6px; background: #fff; }
.over56 { position: absolute; left: 0; right: 0; top: 15.6rem; }
.badge56 { display: flex; align-items: center; gap: 0.6rem; padding: 0.5rem 0.8rem 0.5rem 1rem; border: 2px solid; border-radius: 10px; background: #fff; font-weight: 700; font-size: 1.25rem; transition: opacity 0.3s; }
.badge56 > span:first-child { font-size: 1.5rem; }
.sec56 { margin-left: 0.6rem; padding: 0.3rem 0.7rem; border: 2px dashed #b4b2c6; border-radius: 6px; font-family: ui-monospace, Menlo, monospace; font-weight: 400; font-size: 0.85rem; color: #8a88a3; }
.tf56 { padding: 0.5rem 1.1rem; border: 2px dashed #543edc; border-radius: 999px; color: #543edc; font-weight: 700; font-size: 1.15rem; white-space: nowrap; background: #fff; }
.live { display: flex; align-items: center; gap: 2.5rem; width: 44rem; margin: 3.2rem auto 0; border: 2px dashed #b4b2c6; border-radius: 10px; padding: 1rem 1.6rem; }
.live .cols { display: grid; grid-template-columns: repeat(3, 1fr); gap: 0.8rem; }
.live .cols > div { font-family: ui-monospace, Menlo, monospace; font-size: 0.9rem; letter-spacing: 0.06em; white-space: nowrap; color: var(--dm-navy); border-bottom: 2px solid var(--dm-lavender); padding-bottom: 0.4rem; }
</style>

<!--
Take out the bet you wrote before the first checkpoint: whose code would you rather inherit, Wout's, Bram's or your own? The room's bets are on the whiteboard. Before we look at any number: where do you think you were wrong? [pause]

[click] First, the explain test. How fast could you answer your neighbour's questions about your own code? And about Wout's? [pause, take three or four answers and write the times on the badges] Same honesty here: you always know your own code best, because you were there for every decision. So this doesn't prove your code is easier to take over than Wout's; it shows how much of your own code you still carry in your head.

[click] For anyone who took the test-first option: what did the agent do when the lock fired? Did it stop, ask, or look for another way round? [pause, take one or two answers]

[click] Here's the room's board after checkpoint 3. [switch to the live board] Read it left to right: hidden tests first, then erosion, then churn. Who has the lowest erosion? Who deleted the most lines? [pause] Read churn together with erosion. Lots of lines changed while erosion climbs means the new cases were piled into the old functions. Lots of lines changed while erosion stays flat means the change went into new pieces. The board tells you how your own run went. To see whose code you'd inherit, go back to the two versions from the start of the exercise.

TODO: Skip click 2 if nobody took the test-first option. VERIFY repo support for the examples folder and the lock hook.
-->
