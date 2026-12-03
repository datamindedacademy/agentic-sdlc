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

<div v-if="$clicks >= 3" class="ff43">
<svg viewBox="0 0 320 230" style="width: 100%">
  <path d="M40 10 V190 H310" style="fill:none;stroke:#080635;stroke-width:2"/>
  <text x="30" y="100" text-anchor="end" transform="rotate(-90 22 100)" style="font-family:ui-monospace,Menlo,monospace;font-size:13px;letter-spacing:0.1em;fill:#080635">FUTURES</text>
  <text x="175" y="215" text-anchor="middle" style="font-family:ui-monospace,Menlo,monospace;font-size:13px;letter-spacing:0.1em;fill:#080635">FEATURES</text>
  <path d="M52 80 C 110 86, 150 110, 175 140 S 205 178, 210 190" style="fill:none;stroke:#7b74b8;stroke-width:4;stroke-linecap:round"/>
  <g style="fill:#7b74b8"><circle cx="52" cy="80" r="6"/><circle cx="110" cy="90" r="6"/><circle cx="152" cy="116" r="6"/><circle cx="186" cy="156" r="6"/><circle cx="210" cy="190" r="6"/></g>
  <path d="M52 72 L95 72 L95 52 L140 62 L140 40 L185 50 L185 28 L230 38 L230 18 L280 28" style="fill:none;stroke:#543edc;stroke-width:4;stroke-linejoin:round;stroke-linecap:round"/>
  <g style="fill:#543edc"><circle cx="52" cy="72" r="6"/><circle cx="95" cy="72" r="6"/><circle cx="95" cy="52" r="6"/><circle cx="140" cy="62" r="6"/><circle cx="140" cy="40" r="6"/><circle cx="185" cy="50" r="6"/><circle cx="185" cy="28" r="6"/><circle cx="230" cy="38" r="6"/><circle cx="230" cy="18" r="6"/><circle cx="280" cy="28" r="6"/></g>
  <text x="220" y="150" style="font-size:14px;font-weight:700;fill:#7b74b8">only features</text>
  <text x="312" y="58" text-anchor="end" style="font-size:14px;font-weight:700;fill:#543edc">feature, tidy</text>
</svg>
<div style="font-size: 0.75rem; color: #8a88a3; margin-top: 0.2rem">After Kent Beck: features and futures</div>
</div>

<style>
.cap43 { font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple); }
.map43 { position: absolute; top: 4.4rem; left: 4%; width: 92%; transition: all 0.6s; }
.map43.corner { top: 1.2rem; left: 66%; width: 34%; }
.ff43 { position: absolute; right: 0; top: 9.2rem; width: 34%; }
</style>

<!--
Part two: the exercise. The first part ended with one sentence, and here it is again: an agent can run more of the loop, and how much you hand over depends on how well it's written down and what checks itself. Now you test that sentence with your own hands, on one tool, with an agent next to you.

[click] Here's the map from this morning: five steps, two loops. This afternoon we zoom in on one part of it: the inner loop, you at your desk with an agent, designing, writing and testing in minutes. The outer loop is still there, with the team's review, CI and shipping; today it stays grey.

[click] The goal for the afternoon: keep a tool easy to change through three changing requirements, with an agent at your side. Three checkpoints: three rounds, each with a new requirement that changes the last one.

[click] And the trade-off: steering every step costs your minutes now. Handing it all over, with nothing in place, costs whoever changes the code next. Kent Beck draws it like this: across, the features you ship; up, the futures you keep, how many next changes are still cheap. Ship only features and the futures drop, until the next feature costs everything. Ship a feature, then tidy, and both keep growing. That's what the checkpoints test. The afternoon runs in three checkpoints, then an explain test, then a debrief where we put your results next to a run we did before the course. So what makes code easy to change next week? Start with where the tool comes from.

TODO: The sentence of the day waits on the speaker's final wording (story, open question 1).
-->
