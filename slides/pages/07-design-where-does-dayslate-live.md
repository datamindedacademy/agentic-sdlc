---
layout: default
outline: 7
tag: 'What a change needs'
whatif: true
clicks: 3
source: '<a href="https://www.getdbt.com/blog/semantic-layer-introduction">dbt Labs, semantic layer</a>, 2024'
---

# Design: where does days_late live?

<script setup>
const shapes = [
  'M20 206 c 10 -16, 18 16, 28 0 s 18 16, 28 0 s 18 16, 28 0 s 12 12, 20 0',
  'M20 206 l 10 -11 l 10 22 l 10 -22 l 10 22 l 10 -22 l 10 22 l 10 -22 l 10 22 l 4 -5',
  'M20 212 c 4 -22, 24 -22, 18 -2 c -4 12, 14 12, 18 -6 c 4 -18, 24 -18, 18 2 c -4 12, 14 12, 18 -6 c 2 -8, 8 -10, 12 -8',
  'M20 214 h 12 v -16 h 14 v 16 h 14 v -16 h 14 v 16 h 14 v -16 h 14 v 16 h 8',
]
</script>

<svg class="dg" viewBox="0 0 860 330" style="margin-top: 0.2rem">
  <defs>
    <marker id="arr-07" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>
  <!-- today, then option 1: a formula inside each report -->
  <g :class="$clicks >= 3 ? 'dg-dim' : ''">
    <text x="186" y="34" text-anchor="middle" :style="{ fontSize: '19px', fontWeight: 700, fill: $clicks === 1 ? '#543edc' : '#8a88a3', transition: 'fill 0.3s' }">{{ $clicks >= 1 ? 'Option 1 · in each report' : 'today · a formula in each report' }}</text>
    <g v-for="(c, i) in [['Lien’s', 'Monday report', 'from depot'], ['depot', 'dashboard', 'working days'], ['finance', 'export', 'calendar']]" :key="i">
      <rect :x="i * 136" y="166" width="124" height="114" rx="6" style="fill: #fff; stroke: #b4b2c6; stroke-width: 2"/>
      <text :x="i * 136 + 62" y="190" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #8a88a3">{{ c[0] }}</text>
      <text :x="i * 136 + 62" y="209" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #8a88a3">{{ c[1] }}</text>
      <path :transform="`translate(${i * 136} 28)`" :d="$clicks >= 1 && i < 2 ? shapes[3] : shapes[i]" :style="{ fill: 'none', stroke: $clicks === 1 && i < 2 ? '#543edc' : '#b4b2c6', strokeWidth: 2.5, strokeLinejoin: 'round', transition: 'stroke 0.3s' }"/>
      <text :x="i * 136 + 62" y="266" text-anchor="middle" :style="{ fontSize: '15px', fontWeight: 700, fill: $clicks === 1 && i < 2 ? '#543edc' : '#8a88a3', transition: 'fill 0.3s' }">{{ $clicks >= 1 ? (i < 2 ? 'new rule' : 'old rule') : c[2] }}</text>
    </g>
    <g v-click="1">
      <rect x="276" y="290" width="116" height="30" rx="15" style="fill: #fff; stroke: #fc6b51; stroke-width: 2"/>
      <text x="334" y="310" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #fc6b51">still 3 days</text>
    </g>
  </g>
  <!-- option 2: one shared table before all three -->
  <g v-click="2">
    <path d="M428 20 V310" style="stroke: #ebeaf3; stroke-width: 2; stroke-dasharray: 5 5"/>
    <text x="654" y="30" text-anchor="middle" style="font-size: 19px; font-weight: 700; fill: #543edc">Option 2 · one shared table</text>
    <!-- the shared-table card (the same card on 8, 9, 10, 11 and 14) -->
    <g transform="translate(534 44)">
      <path d="M160 26 H240 V74 A6 6 0 0 1 234 80 H160 Z" style="fill: #f3f1fd"/>
      <rect x="0" y="0" width="240" height="80" rx="6" style="fill: none; stroke: #080635; stroke-width: 2"/>
      <path d="M0 26 V6 A6 6 0 0 1 6 0 H234 A6 6 0 0 1 240 6 V26 Z" style="fill: #080635"/>
      <text x="120" y="18" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #fff">shared table</text>
      <path d="M80 26 V80 M160 26 V80 M0 50 H240" style="stroke: #b4b2c6; stroke-width: 1.5"/>
      <g text-anchor="middle" style="font-size: 13px; font-family: ui-monospace, Menlo, monospace">
        <text x="40" y="43" style="fill: #080635">promised</text>
        <text x="120" y="43" style="fill: #080635">delivered</text>
        <text x="200" y="43" style="fill: #543edc; font-weight: 700">days_late</text>
      </g>
      <path d="M14 61 H66 M94 61 H146 M14 71 H66 M94 71 H146" style="stroke: #ebeaf3; stroke-width: 5"/>
      <path d="M174 61 H226 M174 71 H226" style="stroke: #d9d3f8; stroke-width: 5"/>
    </g>
    <text x="654" y="144" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #543edc; font-family: ui-monospace, Menlo, monospace">days_late, once</text>
    <path d="M654 150 V154 C 654 160, 512 154, 512 162 M654 154 C 654 160, 784 154, 784 162 M654 154 V162" style="fill: none; stroke: #543edc; stroke-width: 2"/>
    <path d="M512 166 l-5 -9 h10 z M654 166 l-5 -9 h10 z M784 166 l-5 -9 h10 z" style="fill: #543edc"/>
    <g v-for="(c, i) in [['Lien’s', 'Monday report'], ['depot', 'dashboard'], ['finance', 'export']]" :key="'b' + i">
      <rect :x="450 + i * 136" y="166" width="124" height="114" rx="6" style="fill: #fff; stroke: #080635; stroke-width: 2"/>
      <text :x="512 + i * 136" y="190" text-anchor="middle" style="font-size: 15px; font-weight: 700">{{ c[0] }}</text>
      <text :x="512 + i * 136" y="209" text-anchor="middle" style="font-size: 15px; font-weight: 700">{{ c[1] }}</text>
      <text :x="512 + i * 136" y="240" text-anchor="middle" style="font-size: 15px; fill: #8a88a3">reads</text>
      <text :x="512 + i * 136" y="262" text-anchor="middle" style="font-size: 14px; fill: #8a88a3; font-family: ui-monospace, Menlo, monospace">days_late</text>
    </g>
  </g>
  <g v-click="3">
    <circle cx="808" cy="28" r="13" style="fill: #543edc"/>
    <path d="M801 28 L806 33 L815 22" style="fill: none; stroke: #fff; stroke-width: 2.5"/>
    <text x="654" y="314" text-anchor="middle" style="font-size: 18px; font-weight: 700; fill: #543edc">design = deciding where it lives</text>
  </g>
</svg>

<!--
Where does the rule live? Today every reader works out lateness in its own query, each with its own formula: from depot arrival, working days, calendar days. That's why there are three answers.

[click] Option 1: put the new rule in each report, three copies of the same formula. Copies drift: you update two, miss the finance export, and finance still shows 3 days. The same thing happens every time the rule changes.

[click] Option 2: one shared table that sits before all three readers. The shared table reads the promised and delivered dates from the delivery table and adds days_late once. Every report just reads it, with no formula of its own.

[click] We pick option 2. Deciding where a calculation lives and how the pieces fit, before you write the code, is design. In the kitchen it's one stock pot for three dishes, instead of three cooks each making their own stock, each tasting a little different. The trade-off: one shared table means everyone edits the same table, and that brings its own trouble. The cost: thinking before typing. Now you write it.
-->
