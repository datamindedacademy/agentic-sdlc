---
layout: default
outline: 9
tag: 'What a change needs'
whatif: true
clicks: 3
---

# Version control: every version kept

<svg class="dg" viewBox="0 0 860 300" style="margin-top: 0.6rem">
  <defs>
    <marker id="arr-09" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>
  <!-- the shared-table card, grey -->
  <g transform="translate(20 10)">
    <rect x="0" y="0" width="240" height="80" rx="6" style="fill: none; stroke: #b4b2c6; stroke-width: 2"/>
    <path d="M0 26 V6 A6 6 0 0 1 6 0 H234 A6 6 0 0 1 240 6 V26 Z" style="fill: #b4b2c6"/>
    <text x="120" y="18" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #fff">shared table</text>
    <path d="M80 26 V80 M160 26 V80 M0 50 H240" style="stroke: #b4b2c6; stroke-width: 1.5"/>
    <g text-anchor="middle" style="font-size: 13px; font-family: ui-monospace, Menlo, monospace; fill: #8a88a3">
      <text x="40" y="43">promised</text>
      <text x="120" y="43">delivered</text>
      <text x="200" y="43">days_late</text>
    </g>
    <path d="M14 61 H66 M94 61 H146 M174 61 H226 M14 71 H66 M94 71 H146 M174 71 H226" style="stroke: #ebeaf3; stroke-width: 5"/>
  </g>
  <!-- 1: the commit timeline -->
  <g v-click="1">
    <text x="300" y="56" :style="{ fontSize: '19px', fontWeight: 700, fill: $clicks === 1 ? '#543edc' : '#8a88a3', transition: 'fill 0.3s' }">commit = snapshot + who + when + why</text>
    <path d="M60 190 H800" style="stroke: #080635; stroke-width: 2"/>
    <g v-for="(c, i) in [[150, 'add days_late', 'Fri'], [400, 'add depot filter', 'Fri']]" :key="i">
      <circle :cx="c[0]" cy="190" r="11" style="fill: #080635"/>
      <text :x="c[0]" y="160" text-anchor="middle" style="font-size: 15px; font-family: ui-monospace, Menlo, monospace">{{ c[1] }}</text>
      <text :x="c[0]" y="222" text-anchor="middle" style="font-size: 15px; fill: #8a88a3">{{ c[2] }}</text>
    </g>
    <circle cx="650" cy="190" r="11" :style="{ fill: $clicks >= 2 ? '#fc6b51' : '#080635', transition: 'fill 0.3s' }"/>
    <text x="650" y="160" text-anchor="middle" :style="{ fontSize: '15px', fontFamily: 'ui-monospace, Menlo, monospace', fontWeight: $clicks >= 2 ? 700 : 400, fill: $clicks >= 2 ? '#fc6b51' : '#080635' }">change date column</text>
    <text x="650" y="222" text-anchor="middle" :style="{ fontSize: '15px', fill: $clicks >= 2 ? '#fc6b51' : '#8a88a3' }">{{ $clicks >= 2 ? 'Mon 16:10 · Fatima' : 'Mon' }}</text>
  </g>
  <!-- 3: go back to Friday's last commit -->
  <g v-click="3">
    <path d="M650 234 C 620 296, 430 296, 402 238" style="fill: none; stroke: #543edc; stroke-width: 2.5" marker-end="url(#arr-09)"/>
    <text x="525" y="270" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #543edc">go back</text>
  </g>
</svg>

<div v-click="3" class="text-center" style="color: var(--dm-muted); font-size: 0.95rem; margin-top: 0.1rem">Cost: one line per commit</div>

<!--
Version control answers that. It keeps every saved version of the code,

[click] and each save is a commit: a snapshot with who made it, when, and one line saying why. In the kitchen, version control is a box of dated recipe cards: every time the recipe changes, you write a new card and keep the old one.

[click] Now Tuesday's question has an answer: this commit, Monday afternoon. Fatima, who builds the finance export on the same shared table, changed the date column, and nobody told you.

[click] And while you work out a proper fix, you go back to Friday's last commit. The cost is one line of message every time you save. What version control can't tell you is whether the new version is right.
-->
