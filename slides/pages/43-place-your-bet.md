---
layout: default
outline: 43
tag: 'Easy to change'
clicks: 1
---

# Place your bet

<div class="lead">On paper</div>

<div v-click="1" class="mt-10">
<p class="font-bold text-center" style="font-size: 1.6rem; color: var(--dm-navy)">Whose code would you rather inherit?</p>
<div class="flex justify-center gap-10 mt-8">
  <div v-for="p in [{ n: 'Wout', i: 'i-ph-ticket-bold', c: '#7b74b8', t: 'rotate(-2deg)' }, { n: 'Bram', i: 'i-ph-factory-bold', c: '#080635', t: 'translateY(1.2rem) rotate(1.5deg)' }, { n: 'You', i: 'i-ph-users-bold', c: '#543edc', t: 'translateY(0.4rem) rotate(-1deg)' }]" :key="p.n" class="flex flex-col items-center" style="width: 11rem; padding: 1.2rem 0 1.4rem; background: var(--dm-surface); border-top: 4px solid; border-radius: 4px" :style="{ borderTopColor: p.c, transform: p.t }">
    <div :class="p.i" style="font-size: 2.6rem" :style="{ color: p.c }" />
    <div class="font-bold mt-2" style="font-size: 1.3rem" :style="{ color: p.c }">{{ p.n }}</div>
    <div class="mt-4" style="width: 3.2rem; height: 3.2rem; border: 2px dashed #b4b2c6; border-radius: 6px; background: #fff"></div>
  </div>
</div>
</div>

<!--
Before you start, a bet, on paper.

[click] After three checkpoints, whose code would you rather inherit: Wout's, Bram's, or your own? Write your ranking down. Hands up: who has their own first? Bram's? Wout's? I'm writing the room's answers on the whiteboard, and we come back to them in the debrief. Now, let's get your machine ready.
-->
