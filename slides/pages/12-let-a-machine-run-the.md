---
layout: default
outline: 12
tag: 'What a change needs'
whatif: true
clicks: 4
---

# Let a machine run the checks, every time

<svg class="dg" viewBox="0 0 860 330" style="display: block; width: 94%; margin: 0.2rem auto 0">
  <defs>
    <marker id="arr-11" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#b4b2c6"/></marker>
    <marker id="arr-11n" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <!-- the branch and pull request path from before, in grey -->
  <path d="M20 290 H840" style="stroke: #b4b2c6; stroke-width: 4; stroke-linecap: round"/>
  <text x="20" y="318" style="font-size: 16px; font-weight: 700; fill: #8a88a3">main line</text>
  <path d="M120 290 C 160 290, 160 190, 200 190 H690" style="fill: none; stroke: #b4b2c6; stroke-width: 3"/>
  <path v-if="$clicks < 4" d="M690 190 C 730 190, 730 290, 770 290" style="fill: none; stroke: #b4b2c6; stroke-width: 3; stroke-dasharray: 6 5" marker-end="url(#arr-11)"/>
  <path v-else d="M690 190 C 730 190, 730 290, 770 290" style="fill: none; stroke: #080635; stroke-width: 3" marker-end="url(#arr-11n)"/>
  <g :style="{ transform: $clicks >= 4 ? 'translate(300px, 0)' : $clicks >= 3 ? 'translate(40px, 0)' : 'none', transition: 'transform 0.6s' }">
    <rect x="184" y="158" width="214" height="64" rx="6" :style="{ fill: '#fff', stroke: $clicks === 3 ? '#fc6b51' : $clicks >= 4 ? '#543edc' : '#b4b2c6', strokeWidth: 2, transition: 'stroke 0.3s' }"/>
    <text x="198" y="181" :style="{ fontSize: '14px', fontWeight: 700, fill: $clicks >= 4 ? '#543edc' : '#8a88a3', transition: 'fill 0.3s' }">pull request · shared table</text>
    <text x="198" y="207" style="font-size: 15px; font-family: ui-monospace, Menlo, monospace; fill: #8a88a3">+ days_late</text>
  </g>
  <!-- the wiki rule: a suggestion -->
  <g v-click="1"><g :class="$clicks >= 2 ? 'dg-dim' : ''">
    <g transform="rotate(-4 200 70)">
      <rect x="110" y="16" width="170" height="100" rx="3" style="fill: #f2f2f4; stroke: #b4b2c6; stroke-width: 1.5"/>
      <text x="195" y="60" text-anchor="middle" :style="{ fontSize: '18px', fill: $clicks === 1 ? '#543edc' : '#8a88a3' }">please run</text>
      <text x="195" y="84" text-anchor="middle" :style="{ fontSize: '18px', fill: $clicks === 1 ? '#543edc' : '#8a88a3' }">the tests</text>
    </g>
  </g></g>
  <!-- the gate: navy, then coral, then navy with a tick -->
  <g v-click="2">
    <rect x="464" y="146" width="14" height="88" rx="5" :style="{ fill: $clicks === 3 ? '#fc6b51' : '#080635', transition: 'fill 0.3s' }"/>
    <text x="471" y="132" text-anchor="middle" :style="{ fontSize: '20px', fontWeight: 700, fill: $clicks === 3 ? '#fc6b51' : '#080635', transition: 'fill 0.3s' }">CI</text>
  </g>
  <g v-click="2"><g v-if="$clicks === 2">
    <text x="471" y="268" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #543edc">runs every test</text>
  </g></g>
  <g v-click="3"><g v-if="$clicks === 3">
    <path d="M422 258 L432 268 M432 258 L422 268" style="stroke: #fc6b51; stroke-width: 3; stroke-linecap: round"/>
    <text x="440" y="269" style="font-size: 16px; font-weight: 700; fill: #fc6b51">never below zero</text>
  </g></g>
  <g v-click="4">
    <circle cx="500" cy="125" r="12" style="fill: #8fdb3d"/>
    <path d="M494 125 L498 129 L506 120" style="fill: none; stroke: #fff; stroke-width: 2.5"/>
  </g>
  <g v-click="3">
    <text x="471" y="322" text-anchor="middle" :style="{ fontSize: '17px', fontWeight: 700, fill: $clicks === 3 ? '#543edc' : '#8a88a3', transition: 'fill 0.3s' }">gate = a check that blocks</text>
  </g>
</svg>

<div v-click="4" class="text-center" style="color: var(--dm-muted); font-size: 0.95rem; margin-top: -0.1rem">Cost: set up once, minutes per change</div>

<!--
The tests from a minute ago only help if someone runs them, on every change, also on a Friday afternoon. Your pull request now only adds days_late; you dropped the rename Fatima flagged.

[click] Many teams write the rule on a wiki page: please run the tests before you merge. That's a suggestion, and in a busy week it gets skipped.

[click] CI, continuous integration, is a machine that runs every test on every pull request, by itself, as soon as the pull request is opened. Integration means merging everyone's changes into the main line, and continuous means on every change.

[click] Say a slip in your line makes some parcels negative: the never-below-zero rule fails, the pull request turns red and can't be merged, before anyone else sees the minus four hundred. A check that blocks like this is called a gate.

[click] Fix it, the run passes, and the change can go in. A good CI setup builds and tests only what your pull request changed, in a separate copy, so your real tables are never touched. In the kitchen, this is the pass, the counter between the kitchen and the dining room: no plate leaves without crossing it, even on the busiest night. The cost: setting it up once, and a few minutes of waiting per change. Now several people can change the code safely. The change is tested, reviewed and merged. It still has to reach Lien, every Monday.
-->
