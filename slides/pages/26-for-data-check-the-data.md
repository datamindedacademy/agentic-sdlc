---
layout: default
outline: 26
tag: 'Where agents fit'
whatif: true
clicks: 4
---

# For data, check the data

<svg class="dg" viewBox="0 0 860 325" style="margin-top: 0.2rem">
  <defs>
    <marker id="arr-26" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>

  <!-- the shared table, grey, and a green run beside it -->
  <g transform="translate(10 8)">
    <rect x="0" y="0" width="240" height="80" rx="6" style="fill: #fff; stroke: #b4b2c6; stroke-width: 2" />
    <path d="M0 26 V6 A6 6 0 0 1 6 0 H234 A6 6 0 0 1 240 6 V26 Z" style="fill: #b4b2c6" />
    <text x="120" y="18" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #fff">shared table</text>
    <path d="M80 26 V80 M160 26 V80 M0 50 H240" style="stroke: #b4b2c6; stroke-width: 1.5" />
    <g text-anchor="middle" style="font-size: 13px; font-family: ui-monospace, Menlo, monospace; fill: #8a88a3">
      <text x="40" y="43">promised</text>
      <text x="120" y="43">delivered</text>
      <text x="200" y="43">days_late</text>
    </g>
    <path d="M14 61 H66 M94 61 H146 M174 61 H226 M14 71 H66 M94 71 H146 M174 71 H226" style="stroke: #ebeaf3; stroke-width: 5" />
  </g>
  <circle cx="276" cy="48" r="10" style="fill: #8fdb3d" />
  <path d="M271 48 L274.5 51.5 L281 44" style="fill: none; stroke: #080635; stroke-width: 2" />
  <text x="294" y="54" style="font-size: 15px; font-weight: 700; fill: #8a88a3">green run</text>

  <!-- 1: the rail, and the first card on it -->
  <g v-click="1">
    <path d="M10 264 H850" style="stroke: #b4b2c6; stroke-width: 2" />
    <path d="M140 250 V264" style="stroke: #b4b2c6; stroke-width: 2" />
    <rect x="20" y="100" width="240" height="150" rx="6" :style="{ fill: '#fff', stroke: $clicks === 1 ? '#543edc' : '#b4b2c6', strokeWidth: 2, transition: 'stroke 0.3s' }" />
    <text x="38" y="132" :style="{ fontSize: '20px', fontWeight: 700, fill: $clicks === 1 ? '#543edc' : '#8a88a3', transition: 'fill 0.3s' }">Example</text>
    <text x="38" y="160" :style="{ fontSize: '16px', fill: $clicks === 1 ? '#543edc' : '#8a88a3', transition: 'fill 0.3s' }">Fri → Mon shows 1</text>
  </g>

  <!-- 2: property -->
  <g v-click="2">
    <path d="M430 250 V264" style="stroke: #b4b2c6; stroke-width: 2" />
    <rect x="310" y="100" width="240" height="150" rx="6" :style="{ fill: '#fff', stroke: $clicks === 2 ? '#543edc' : '#b4b2c6', strokeWidth: 2, transition: 'stroke 0.3s' }" />
    <text x="328" y="132" :style="{ fontSize: '20px', fontWeight: 700, fill: $clicks === 2 ? '#543edc' : '#8a88a3', transition: 'fill 0.3s' }">Property</text>
    <text x="328" y="160" :style="{ fontSize: '16px', fill: $clicks === 2 ? '#543edc' : '#8a88a3', transition: 'fill 0.3s' }">never below zero</text>
    <text x="328" y="184" :style="{ fontSize: '16px', fill: $clicks === 2 ? '#543edc' : '#8a88a3', transition: 'fill 0.3s' }">run it twice and compare</text>
  </g>

  <!-- 3: data diff, new against the old reports, one row differs by the rule -->
  <g v-click="3">
    <path d="M725 250 V264" style="stroke: #b4b2c6; stroke-width: 2" />
    <rect x="600" y="100" width="250" height="150" rx="6" :style="{ fill: '#fff', stroke: $clicks === 3 ? '#543edc' : '#b4b2c6', strokeWidth: 2, transition: 'stroke 0.3s' }" />
    <g :style="{ fill: $clicks === 3 ? '#543edc' : '#8a88a3', transition: 'fill 0.3s' }">
      <text x="616" y="128" style="font-size: 20px; font-weight: 700; fill: inherit">Data diff</text>
      <text x="616" y="150" style="font-size: 15px; fill: inherit">new vs last month’s 3 reports</text>
      <text x="616" y="170" style="font-size: 15px; fill: inherit">each difference:</text>
      <text x="616" y="190" style="font-size: 15px; fill: inherit">the rule, or a bug</text>
      <text x="657" y="206" text-anchor="middle" style="font-size: 13px; fill: inherit">new</text>
      <text x="793" y="206" text-anchor="middle" style="font-size: 13px; fill: inherit">old</text>
      <text x="725" y="231" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: inherit">rule</text>
    </g>
    <!-- the differing row, joined to "rule" -->
    <path d="M686 227 H704 M746 227 H764" :style="{ stroke: $clicks === 3 ? '#543edc' : '#b4b2c6', strokeWidth: 1.5 }" />
    <g v-for="x in [630, 766]" :key="x">
      <rect :x="x" y="221" width="54" height="11" :style="{ fill: $clicks === 3 ? '#e4dffb' : '#ebeaf3' }" />
      <g style="fill: none; stroke: #b4b2c6; stroke-width: 1">
        <rect v-for="i in 9" :key="i" :x="x + ((i - 1) % 3) * 18" :y="210 + Math.floor((i - 1) / 3) * 11" width="18" height="11" />
      </g>
    </g>
  </g>

  <!-- 4: who wrote the answer -->
  <g v-click="4">
    <Glyph kind="head" :x="44" :y="288" />
    <text x="62" y="294" style="font-size: 15px; font-weight: 700; fill: #080635">you</text>
    <Glyph kind="head" :x="334" :y="288" />
    <text x="352" y="294" style="font-size: 15px; font-weight: 700; fill: #080635">one line, you</text>
    <g transform="translate(624 288)" style="fill: #fff; stroke: #080635; stroke-width: 2">
      <path d="M-9 -7 V7 A9 3.5 0 0 0 9 7 V-7" />
      <ellipse cx="0" cy="-7" rx="9" ry="3.5" />
    </g>
    <text x="642" y="294" style="font-size: 15px; font-weight: 700; fill: #080635">the old system</text>
    <path d="M10 264 H846" style="stroke: #543edc; stroke-width: 3" marker-end="url(#arr-26)" />
    <text x="850" y="320" text-anchor="end" style="font-size: 16px; font-weight: 700; fill: #543edc">less of the answer from the author</text>
  </g>
</svg>

<!--
A hook runs your tests every time. But in data the run can be green and the numbers still wrong, so the tests have to look at the data itself. Three kinds, and each one takes a bit more of the answer out of the author's hands.

[click] An example, as before: one case with its answer. A parcel promised on Friday and delivered on Monday shows 1. You've had that one since the ticket.

[click] A property: something that holds for every row, whatever the input. days_late is never below zero. And a load should give the same result when it runs again: run the nightly load twice and compare. The second run doesn't add a single row. You don't need to know the answer for each parcel; you write one line that must always be true.

[click] A data diff: run the new code and the old way on the same data, and compare them row by row. A data diff package does the comparison for you: rows only in the new, rows only in the old, rows that match. For days_late, the old way is last month's three reports, each counting late its own way. Put the new shared table next to them. Every difference must be either the rule you decided, like Friday to Monday now showing 1 where the finance export said 3, or a bug. Nothing else is allowed to differ.

[click] Now look at who wrote the answer. The example: you, one row at a time. The property: one line, also you. The data diff: the old system wrote the answer, before the agent arrived. Further along, less of the answer comes from whoever wrote the code, and it costs more to set up. Three checks on the data, and none of them takes the author's word for it. One kind of check is still missing: someone who reads the code.
-->
