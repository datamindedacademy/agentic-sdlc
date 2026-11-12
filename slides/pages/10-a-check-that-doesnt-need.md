---
layout: default
outline: 10
tag: 'What a change needs'
whatif: true
clicks: 4
---

# A test that runs by itself

<svg class="dg" viewBox="0 0 860 300" style="margin-top: 0.6rem">
  <!-- Lien's ticket, small and grey -->
  <rect x="0" y="0" width="236" height="118" rx="5" style="fill: #fff; stroke: #b4b2c6; stroke-width: 1.5"/>
  <text x="12" y="20" style="font-family: ui-monospace, Menlo, monospace; font-size: 13px; letter-spacing: 0.14em; fill: #8a88a3">TICKET</text>
  <text v-for="(l, i) in ['Goal: working days late', 'Context: delivery table', 'Keep: existing columns', 'Done when: Fri → Mon shows 1']" :key="l" x="12" :y="44 + i * 20" style="font-size: 13px; fill: #8a88a3">{{ l }}</text>
  <!-- the shared-table card, grey -->
  <g transform="translate(0 160)">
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
  <!-- 1: the code card, first line from the done-when line -->
  <g v-click="1">
    <path d="M214 104 C 256 104, 256 92, 290 92" style="fill: none; stroke: #b4b2c6; stroke-width: 1.5; stroke-dasharray: 4 3"/>
    <path d="M240 200 H290" style="stroke: #b4b2c6; stroke-width: 1.5"/>
    <rect x="290" y="30" width="390" height="180" rx="6" style="fill: #f7f7fa; stroke: #080635; stroke-width: 2"/>
    <text x="310" y="58" style="font-family: ui-monospace, Menlo, monospace; font-size: 13px; letter-spacing: 0.14em; fill: #8a88a3">AUTOMATED TEST</text>
    <text x="310" y="100" :style="{ fontFamily: 'ui-monospace, Menlo, monospace', fontSize: '18px', fontWeight: 700, fill: $clicks === 1 ? '#543edc' : '#080635' }">expect days_late(Fri → Mon) = 1</text>
  </g>
  <!-- 2: the second line -->
  <text v-click="2" x="310" y="150" :style="{ fontFamily: 'ui-monospace, Menlo, monospace', fontSize: '18px', fontWeight: 700, fill: $clicks === 2 ? '#543edc' : '#080635' }">expect days_late >= 0</text>
  <!-- 3: one command runs them, pass and fail -->
  <g v-click="3">
    <rect x="290" y="232" width="390" height="44" rx="6" style="fill: #080635"/>
    <text x="485" y="261" text-anchor="middle" style="font-size: 18px; font-weight: 700; fill: #fff">▶ runs by itself</text>
    <circle cx="710" cy="94" r="13" style="fill: #8fdb3d"/>
    <path d="M704 94 L708.5 98.5 L716 90" style="fill: none; stroke: #fff; stroke-width: 2.5; stroke-linecap: round; stroke-linejoin: round"/>
    <text x="732" y="100" style="font-size: 17px; font-weight: 700">pass</text>
    <circle cx="710" cy="144" r="13" style="fill: #fc6b51"/>
    <path d="M705 139 L715 149 M715 139 L705 149" style="stroke: #fff; stroke-width: 2.5; stroke-linecap: round"/>
    <text x="732" y="150" style="font-size: 17px; font-weight: 700; fill: #fc6b51">fail · −400</text>
  </g>
</svg>

<div v-click="4" class="text-center" style="color: var(--dm-muted); font-size: 0.95rem; margin-top: 0.2rem">Cost: a few lines</div>

<!--
So how would anyone have known it was wrong? You looked at ten rows, once, last week. And this isn't only a Monday-meeting problem. In 1999 NASA lost the Mars Climate Orbiter because two teams read the same number differently: one side's software sent thrust in pound-force seconds, the navigation side assumed newton-seconds. The written interface said newton-seconds; nobody checked that it was followed.

[click] An automated test is that check, written as code: a few lines next to the shared table's SQL that set up a case and say what the answer must be. The first one is already written: the done-when line from Lien's ticket. A parcel promised on Friday and delivered on Monday shows 1.

[click] The second: days_late is never below zero.

[click] One command runs them all and answers pass or fail, without anyone reading rows. The first passes. The second fails on Tuesday's minus four hundred, before Lien ever sees it. The kitchen version is a thermometer: the chicken is done at the same temperature whoever cooks it, so nobody has to trust anyone's eye.

[click] The cost: a few lines, written once. From then on anyone can rerun them, and later today that includes an agent. But a test only helps if it runs, and this week two people are editing the shared table's SQL.
-->
