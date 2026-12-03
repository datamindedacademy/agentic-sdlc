---
layout: default
outline: 59
tag: 'Debrief'
practice: true
clicks: 4
source: 'Our dry run, Nov 2026, one run each; cost from the agent sessions at API prices'
---

# Before you tell your team “The structured way wins”

<div class="scene">
  <svg viewBox="0 0 80 80" style="position: absolute; left: 0; top: 8.2rem; width: 5rem"><Glyph kind="head" :x="40" :y="44" :s="2.6" /></svg>
  <svg viewBox="0 0 60 40" style="position: absolute; left: 4.6rem; top: 9.6rem; width: 2.6rem"><path d="M60 4 L4 30 L60 26" style="fill: #fff; stroke: #080635; stroke-width: 3; stroke-linejoin: round" /></svg>
  <div class="bubble"><span :class="{ struck: $clicks >= 4 }">The structured way wins!</span></div>
  <div v-for="(n, i) in [{ i: 'i-ph-dice-one-bold', t: 'One run each', s: 'left: 29.5rem; top: 0.4rem; transform: rotate(-4deg)' }, { i: 'i-ph-coins-bold', t: 'About 6x the cost', s: 'left: 38rem; top: 4.4rem; transform: rotate(3deg)' }, { i: 'i-ph-eye-slash-bold', t: 'No human review', s: 'left: 30.5rem; top: 10.4rem; transform: rotate(-2deg)' }]" :key="n.t" class="sticky" :style="n.s + `; opacity: ${$clicks > i ? 1 : 0}; border-color: ${$clicks === i + 1 ? '#543edc' : '#b4b2c6'}`">
    <span :class="n.i" />
    <div>{{ n.t }}</div>
  </div>
</div>

<div v-click="4" class="text-center" style="margin-top: 1.4rem; font-size: 2rem; font-weight: 700; color: var(--dm-purple)">Signals. Measure at work too.</div>

<style>
.scene { position: relative; width: 50rem; height: 16.5rem; margin: 1.6rem auto 0; }
.bubble { position: absolute; left: 7rem; top: 4.2rem; width: 21rem; height: 7.6rem; border: 3px solid #080635; border-radius: 2.4rem; background: #fff; display: flex; align-items: center; justify-content: center; font-size: 2rem; font-weight: 700; color: var(--dm-navy); }
.bubble .struck { color: #8a88a3; text-decoration: line-through; text-decoration-thickness: 3px; transition: color 0.3s; }
.sticky { position: absolute; width: 12rem; height: 5.6rem; background: #f7f7fa; border: 2px solid; border-radius: 3px; display: flex; align-items: center; gap: 0.7rem; padding: 0 1rem; font-size: 1.2rem; font-weight: 700; line-height: 1.2; color: var(--dm-navy); box-shadow: 0 2px 6px rgba(8, 6, 53, 0.08); transition: opacity 0.3s, border-color 0.3s; }
.sticky > span { flex: none; font-size: 2rem; color: #8a88a3; }
</style>

<!--
So, the structured way wins? That's the easy takeaway. Here's the honest one.

[click] It was one run per way of working, on one model and one track. A single run of a few hundred lines can swing either way, so a test or two is noise. And, as we said when we met erosion, low erosion can still miss half the spec.

[click] It cost about six times more, and took about eight times as long. That's what the agent sessions report at API prices.

[click] And no person reviewed it. At work someone would, and their time isn't in that cost.

[click] That's the trade-off from the start of the exercise. Wout's run was fast, and the next person pays, in the code it leaves behind. The structured run paid up front, in minutes and dollars for the checks. So read these numbers as signals, and measure at work too. Going slower at the start to end up faster is fine, and only measurement tells you whether that trade pays off where you work. So step back: where does the exercise sit on the map?

TODO: VERIFY dry-run numbers may be stale since Wout got a better prompt (about 6x the cost and 8x the time; three minutes and under a dollar against 26 minutes and about five dollars). The README says Wout's agent takes about 5 minutes per checkpoint, which doesn't match "three checkpoints in about three minutes"; re-run or re-read RESULTS.md.
-->
