---
layout: default
outline: 43
tag: 'The exercise'
clicks: 3
---

<div class="cap43" style="position: absolute; top: -1.9rem; left: 0">PART 2</div>

# The exercise

<p v-if="$clicks < 1" style="margin-top: 3.4rem; max-width: 40rem; font-size: 1.6rem; line-height: 1.4; font-weight: 700; color: var(--dm-navy)">An agent can run more of the loop. How much you hand over depends on how well it's written down and what checks itself.</p>

<div v-if="$clicks >= 1" class="map43" :class="{ corner: $clicks >= 2 }"><Loops :corner="$clicks >= 2" :lit="['inner']" /></div>

<div v-if="$clicks >= 2" style="margin-top: 3.4rem; max-width: 55%">
  <div class="cap43">GOAL</div>
  <p class="font-bold" style="font-size: 2rem; line-height: 1.3; margin-top: 0.6rem; color: var(--dm-navy)">Keep a tool easy to change while the requirements move.</p>
</div>
<div v-if="$clicks >= 2" style="margin-top: 2rem; max-width: 55%; transition: opacity 0.3s" :style="{ opacity: $clicks >= 3 ? 1 : 0 }">
  <div class="cap43">TRADE-OFF</div>
  <p style="font-size: 1.25rem; margin-top: 0.4rem; color: var(--dm-navy)">Steering costs you now.<br>Handing over costs whoever comes next.</p>
</div>

<style>
.cap43 { font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple); }
.map43 { position: absolute; top: 4.4rem; left: 4%; width: 92%; transition: all 0.6s; }
.map43.corner { top: 1.2rem; left: 66%; width: 34%; }
</style>

<!--
Part two: the exercise. The first part ended with one sentence, and here it is again: an agent can run more of the loop, and how much you hand over depends on how well it's written down and what checks itself. Now you test that sentence with your own hands, on one tool, with an agent next to you.

[click] Here's the map from this morning: five steps, two loops. This afternoon we zoom in on one part of it: the inner loop, you at your desk with an agent, designing, writing and testing in minutes. The outer loop is still there, with the team's review, CI and shipping; today it stays grey.

[click] The goal for the afternoon: keep a tool easy to change through three changing requirements, with an agent at your side. Three checkpoints: three rounds, each with a new requirement that changes the last one.

[click] And the trade-off: steering every step costs your minutes now. Handing it all over, with nothing in place, costs whoever changes the code next. The afternoon runs in three checkpoints, then an explain test, then a debrief where we put your results next to a run we did before the course. So what makes code easy to change next week? Start with where the tool comes from.

TODO: The sentence of the day waits on the speaker's final wording (story, open question 1).
-->
