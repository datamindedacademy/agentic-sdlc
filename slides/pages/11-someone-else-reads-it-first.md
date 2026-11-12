---
layout: default
outline: 11
tag: 'What a change needs'
whatif: true
clicks: 3
---

# Someone else reads it first

<svg class="dg" viewBox="0 0 860 334" style="display: block; width: 94%; margin: 0.2rem auto 0">
  <defs>
    <marker id="arr-10" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
    <marker id="arr-10g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#b4b2c6"/></marker>
  </defs>
  <!-- the main line and the shared table on it -->
  <path d="M20 290 H840" style="stroke: #b4b2c6; stroke-width: 4; stroke-linecap: round"/>
  <text x="20" y="318" style="font-size: 16px; font-weight: 700; fill: #8a88a3">main line</text>
  <g transform="translate(596 250)">
    <rect x="0" y="0" width="240" height="80" rx="6" style="fill: #fff"/>
    <path d="M160 26 H240 V74 A6 6 0 0 1 234 80 H160 Z" :style="{ fill: $clicks >= 1 ? '#fff' : '#f3f1fd' }"/>
    <rect x="0" y="0" width="240" height="80" rx="6" :style="{ fill: 'none', stroke: $clicks >= 1 ? '#b4b2c6' : '#080635', strokeWidth: 2 }"/>
    <path d="M0 26 V6 A6 6 0 0 1 6 0 H234 A6 6 0 0 1 240 6 V26 Z" :style="{ fill: $clicks >= 1 ? '#b4b2c6' : '#080635' }"/>
    <text x="120" y="18" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #fff">shared table</text>
    <path d="M80 26 V80 M160 26 V80 M0 50 H240" style="stroke: #b4b2c6; stroke-width: 1.5"/>
    <g text-anchor="middle" style="font-size: 13px; font-family: ui-monospace, Menlo, monospace">
      <text x="40" y="43" :style="{ fill: $clicks >= 1 ? '#8a88a3' : '#080635' }">promised</text>
      <text x="120" y="43" :style="{ fill: $clicks >= 1 ? '#8a88a3' : '#080635' }">delivered</text>
      <text x="200" y="43" :style="{ fill: $clicks >= 1 ? '#8a88a3' : '#543edc', fontWeight: $clicks >= 1 ? 400 : 700 }">days_late</text>
    </g>
    <path d="M14 61 H66 M94 61 H146 M14 71 H66 M94 71 H146" style="stroke: #ebeaf3; stroke-width: 5"/>
    <path d="M174 61 H226 M174 71 H226" :style="{ stroke: $clicks >= 1 ? '#ebeaf3' : '#d9d3f8', strokeWidth: 5 }"/>
  </g>
  <!-- both edit the one shared copy, until the branches replace this -->
  <g v-if="$clicks < 1" style="fill: none; stroke: #b4b2c6; stroke-width: 2; stroke-dasharray: 6 5">
    <path d="M396 40 C 600 40, 690 120, 700 242" marker-end="url(#arr-10g)"/>
    <path d="M360 160 C 520 160, 630 190, 650 242" marker-end="url(#arr-10g)"/>
  </g>
  <!-- two branches -->
  <g v-click="1">
    <path d="M120 290 C 160 290, 160 190, 200 190 H380" :style="{ fill: 'none', stroke: $clicks >= 3 ? '#8a88a3' : '#543edc', strokeWidth: 3, transition: 'stroke 0.3s' }"/>
    <path d="M40 290 C 90 290, 90 70, 140 70 H380" :style="{ fill: 'none', stroke: $clicks === 1 ? '#543edc' : '#8a88a3', strokeWidth: 3, transition: 'stroke 0.3s' }"/>
    <text x="250" y="216" :style="{ fontSize: '15px', fill: $clicks >= 3 ? '#8a88a3' : '#543edc', transition: 'fill 0.3s' }">branch</text>
    <text x="250" y="96" :style="{ fontSize: '15px', fill: $clicks === 1 ? '#543edc' : '#8a88a3', transition: 'fill 0.3s' }">branch</text>
  </g>
  <!-- you -->
  <Glyph kind="head" :x="300" :y="160" :s="1.6" />
  <text x="326" y="168" style="font-size: 16px; font-weight: 700">you</text>
  <!-- the pull request -->
  <g v-click="2">
    <path d="M380 190 H408" :style="{ fill: 'none', stroke: $clicks >= 3 ? '#8a88a3' : '#543edc', strokeWidth: 3, transition: 'stroke 0.3s' }"/>
    <rect x="410" y="148" width="240" height="84" rx="6" :style="{ fill: '#fff', stroke: $clicks >= 3 ? '#b4b2c6' : '#543edc', strokeWidth: 2, transition: 'stroke 0.3s' }"/>
    <text x="424" y="170" :style="{ fontSize: '14px', fontWeight: 700, fill: $clicks >= 3 ? '#8a88a3' : '#543edc', transition: 'fill 0.3s' }">pull request · shared table</text>
    <text x="424" y="196" style="font-size: 15px; font-family: ui-monospace, Menlo, monospace">+ days_late</text>
    <text x="424" y="220" style="font-size: 15px; font-family: ui-monospace, Menlo, monospace">depot → depot_id</text>
    <path d="M652 190 H730 C 756 190, 760 214, 760 242" :style="{ fill: 'none', stroke: $clicks >= 3 ? '#b4b2c6' : '#543edc', strokeWidth: 3, strokeDasharray: '6 5' }" :marker-end="$clicks >= 3 ? 'url(#arr-10g)' : 'url(#arr-10)'"/>
  </g>
  <!-- Fatima, who moves over the card to review it -->
  <g :style="{ transform: $clicks >= 3 ? 'translate(190px, 50px)' : 'none', transition: 'transform 0.6s' }">
    <Glyph kind="head" :x="300" :y="40" :s="1.6" />
    <text x="326" y="48" style="font-size: 16px; font-weight: 700">Fatima</text>
  </g>
  <g v-click="3">
    <ellipse cx="497" cy="215" rx="84" ry="15" style="fill: none; stroke: #fc6b51; stroke-width: 2.5"/>
    <text x="516" y="124" style="font-size: 17px; font-weight: 700; fill: #543edc">review</text>
  </g>
  <!-- the danger before branches -->
  <text v-if="$clicks < 1" x="836" y="236" text-anchor="end" style="font-size: 15px; font-weight: 700; fill: #fc6b51">last save wins</text>
</svg>

<div v-click="3" class="text-center" style="color: var(--dm-muted); font-size: 0.95rem; margin-top: -0.6rem">Cost: someone else's time</div>

<!--
That same week Fatima is still editing the shared table's SQL for her finance export. If you both edit the one shared copy, whoever saves last wins, and the other change quietly disappears.

[click] So each of you works on a branch: your own copy of the code, split off from the main line, where you can change things without touching what others use.

[click] When your change is ready, you open a pull request: a proposal to merge your branch back into the main line, showing exactly which lines changed. On the way you also tidied a column name, depot to depot_id.

[click] And before it goes in, someone else reads it: that's a review. Fatima reads yours and circles that rename: her finance export still reads depot. Branches stop you overwriting each other; review stops you breaking each other. Remember Tuesday: Fatima's date-column change went straight onto the main line, and nobody read it. On a branch, with a pull request, you would have read it first. It's a second cook tasting the plate before it leaves the kitchen: the cook who made it has tasted it so often they no longer taste the salt. The cost is someone else's time, and waiting for it. A person catches what a person can see. Running every test on every change is a job for something that never gets bored.
-->
