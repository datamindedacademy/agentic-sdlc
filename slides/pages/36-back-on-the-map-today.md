---
layout: default
outline: 36
tag: 'Easy to change'
clicks: 3
---

# Back on the map: today is the inner loop

<div style="position: absolute; transition: all 0.6s ease" :style="$clicks < 2 ? { top: '4.4rem', left: '8%', width: '84%' } : { top: '2.6rem', left: '62%', width: '36%' }">
<Loops :corner="$clicks >= 2" :lit="$clicks >= 1 ? ['inner'] : []" :zoom="$clicks >= 1" />
</div>

<div v-click="2" style="margin-top: 5rem; max-width: 55%">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">GOAL</div>
  <p class="font-bold" style="font-size: 2rem; line-height: 1.3; margin-top: 0.6rem; color: var(--dm-navy)">Keep a tool easy to change while the requirements move.</p>
</div>
<div v-click="3" style="margin-top: 2rem; max-width: 55%">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">TRADE-OFF</div>
  <p style="font-size: 1.25rem; margin-top: 0.4rem; color: var(--dm-navy)">Steering costs you now. Handing over costs whoever comes next.</p>
</div>

<!--
Here's the same map as in the first part: five steps, and two loops. Quick question before we zoom in: where on this map was your last change hardest? [pause, take two answers]

[click] Now we walk one street of that city: the inner loop, you at the stove, tasting and adjusting, in minutes. Walk the street first and you learn the shops, and still can't say where you are; that's why the map came first. The outer loop is still there, with the team's review, CI and shipping, and today we leave it in grey.

[click] The goal for the exercise: keep a tool easy to change through three changing requirements, with an agent at your side.

[click] And the trade-off: steering every step costs your minutes now. Handing it all over, with nothing in place, costs whoever changes the code next. So what makes code easy to change next week? Here's how the three hours go.
-->
