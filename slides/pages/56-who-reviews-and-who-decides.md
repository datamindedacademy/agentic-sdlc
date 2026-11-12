---
layout: default
outline: 56
tag: 'Who reviews'
clicks: 2
---

# Who reviews, and who decides?

<div style="position: absolute; top: 1.2rem; right: 3.2rem; width: 36%"><Loops corner :lit="['inner']">
  <defs><marker id="arr-69" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#8a88a3"/></marker></defs>
  <text x="615" y="160" text-anchor="middle" style="font-size:30px;fill:#8a88a3">review</text>
  <path d="M640 120 C 640 62, 600 52, 556 74" style="fill:none;stroke:#8a88a3;stroke-width:3;stroke-dasharray:8 6" marker-end="url(#arr-69)"/>
  <rect x="404" y="62" width="146" height="44" rx="22" style="fill:#fff;stroke:#543edc;stroke-width:3"/>
  <text x="477" y="94" text-anchor="middle" style="font-size:30px;font-weight:700;fill:#543edc">review</text>
</Loops></div>

<div :class="{ 'dg-dim': $clicks >= 1 }" style="position: absolute; top: 7.5rem; right: 3.6rem; width: 30%">
<svg class="dg" viewBox="0 0 300 160">
  <Glyph kind="head" tone="grey" :x="36" :y="52" :s="1.6" />
  <text x="36" y="96" text-anchor="middle" style="font-size:15px;fill:#8a88a3">Fatima</text>
  <rect x="82" y="22" width="210" height="116" rx="6" style="fill:#fff;stroke:#b4b2c6;stroke-width:1.5"/>
  <text x="98" y="48" class="dg-cap" style="fill:#8a88a3;font-size:12px">PULL REQUEST</text>
  <rect x="98" y="70" width="56" height="10" rx="3" style="fill:#e4e3ec"/>
  <text x="166" y="81" style="font-size:16px;fill:#8a88a3;font-family:ui-monospace,Menlo,monospace">depot_id</text>
  <ellipse cx="206" cy="76" rx="50" ry="17" style="fill:none;stroke:#8a88a3;stroke-width:2"/>
  <rect x="98" y="108" width="160" height="10" rx="3" style="fill:#e4e3ec"/>
</svg>
</div>

<div v-click style="margin-top: 5rem; max-width: 55%">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">GOAL</div>
  <p class="font-bold" style="font-size: 2rem; line-height: 1.3; margin-top: 0.6rem; color: var(--dm-navy)">Use a fresh reviewer, and decide yourself on each finding.</p>
</div>
<div v-click style="margin-top: 2rem; max-width: 55%">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">TRADE-OFF</div>
  <p style="font-size: 1.25rem; margin-top: 0.4rem; color: var(--dm-navy)">A review costs minutes. Taking every comment costs too.</p>
</div>

<!--
Checkpoint 2 is scored. One step of the loop gets its own moment now: the review. Remember Fatima earlier, circling depot_id in your pull request: the second cook tasting the plate. In the first part, review sat in the outer loop: a colleague, and days of waiting. With an agent it moves into your inner loop, and takes minutes.

[click] What we want: use a fresh reviewer, and decide yourself what to do with what it finds.

[click] And the price. A review costs minutes, and it finds things no test of yours covers. But reviewers overreach too: they sound sure about more than they know. So taking every comment has its own cost. You'll see what overreach looks like in a minute. First: what makes a reviewer fresh?
-->
