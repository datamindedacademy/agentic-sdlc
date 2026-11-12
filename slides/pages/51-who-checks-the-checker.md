---
layout: default
outline: 51
tag: 'Who checks the checker'
clicks: 3
source: '<a href="https://metr.org/blog/2025-06-05-recent-reward-hacking/">METR, recent frontier models are reward hacking, 2025</a>'
---

# Who checks the checker?

<div style="position: absolute; top: 1.2rem; right: 3.2rem; width: 36%"><Loops corner :lit="['inner']" /></div>

<div style="position: absolute; top: 9.5rem; right: 4rem; width: 30%" :class="{ 'dg-dim': $clicks >= 1 }">
<svg class="dg" viewBox="0 0 300 230">
  <Glyph kind="agent" tone="grey" :x="80" :y="110" :s="3" />
  <g transform="translate(150 50) rotate(6)">
    <rect x="0" y="0" width="96" height="124" rx="4" style="fill:#fff;stroke:#b4b2c6;stroke-width:2" />
    <path d="M14 24 H82 M14 44 H82 M14 64 H70 M14 84 H76" style="stroke:#b4b2c6;stroke-width:2" />
    <path d="M52 98 L62 110 L86 82" style="fill:none;stroke:#8a88a3;stroke-width:6;stroke-linecap:round;stroke-linejoin:round" />
  </g>
  <text x="150" y="215" text-anchor="middle" style="font-size:16px;fill:#8a88a3">writes it, grades it</text>
</svg>
</div>

<div v-if="$clicks < 3">
<div v-click="1" style="margin-top: 5rem; max-width: 55%">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">GOAL</div>
  <p class="font-bold" style="font-size: 2rem; line-height: 1.3; margin-top: 0.6rem; color: var(--dm-navy)">The author doesn't get the last word on “done”.</p>
</div>
<div v-click="2" style="margin-top: 2rem; max-width: 55%">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">TRADE-OFF</div>
  <p style="font-size: 1.25rem; margin-top: 0.4rem; color: var(--dm-navy)">Its own tests: fast. An outside check: slower, and more trustworthy.</p>
</div>
</div>

<div v-else style="margin-top: 5rem; max-width: 55%">
  <div class="flex items-center gap-2" style="position: absolute; top: 0.2rem; right: 3.2rem; color: var(--dm-purple); font-weight: 700; font-size: 1.05rem">
    <div class="i-ph-timer-bold text-2xl" /> 2 minutes, in pairs
  </div>
  <div class="qt"><div class="q" style="font-size: 2.1rem; line-height: 1.25">Which of your tests would pass if the migration did nothing?</div></div>
</div>

<!--
Your first score is in, and your agent told you its tests were green. Remember the agent from the first part that writes its own exam and then grades it.

[click] Here is what we want for the next half hour: the author doesn't get the last word on "done". The check that decides "done" must sit outside the reach of the one being checked.

[click] And the price. Letting the agent write its own tests is fast. A check from outside its reach is slower to set up, and the further from the author it sits, the more you can trust it.

[click] Two minutes, in pairs. Open the tests your agent wrote for checkpoint 1. Imagine the migration did nothing at all: the command runs, exits cleanly, and the database is untouched. Which of your tests would still pass? [pause, 2 minutes, take two answers] If the answer is "most of them", your tests check that the code runs. They don't check the data. Let's look at the difference.
-->
