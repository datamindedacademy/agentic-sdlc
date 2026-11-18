---
layout: default
outline: 8
tag: 'What a change needs'
whatif: true
clicks: 2
---

# Friday it shipped. Tuesday it broke.

<svg class="dg" viewBox="0 0 860 300" style="margin-top: 0.6rem">
  <defs>
    <marker id="arr-08" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
    <marker id="arr-08g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#b4b2c6"/></marker>
  </defs>
  <g transform="translate(0 40)">
  <!-- you -->
  <Glyph kind="head" :x="44" :y="96" :s="1.6" />
  <text x="44" y="136" text-anchor="middle" style="font-size: 16px; font-weight: 700">you</text>
  <!-- the shared-table card, with its SQL under it -->
  <g transform="translate(100 40)">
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
  <rect x="100" y="128" width="240" height="64" rx="4" style="fill: #f7f7fa; stroke: #b4b2c6; stroke-width: 1.5"/>
  <text x="114" y="153" style="font-size: 14px; font-weight: 700; font-family: ui-monospace, Menlo, monospace; fill: #543edc">+ days_late: working days</text>
  <path d="M340 80 H428" :style="{ stroke: $clicks >= 1 ? '#b4b2c6' : '#080635', strokeWidth: 2.5 }" :marker-end="$clicks >= 1 ? 'url(#arr-08g)' : 'url(#arr-08)'"/>
  <!-- the report -->
  <rect x="440" y="20" width="220" height="122" rx="6" style="fill: #fff; stroke: #080635; stroke-width: 2"/>
  <text x="550" y="42" text-anchor="middle" style="font-size: 14px; font-weight: 700">Lien’s Monday report</text>
  <rect x="454" y="70" width="70" height="10" rx="2" style="fill: #e3e2ec"/>
  <rect x="454" y="96" width="70" height="10" rx="2" style="fill: #e3e2ec"/>
  <rect x="454" y="122" width="70" height="10" rx="2" style="fill: #e3e2ec"/>
  <rect x="540" y="52" width="106" height="84" rx="3" :style="{ fill: $clicks >= 1 ? '#fff' : '#f3f1fd', stroke: $clicks >= 1 ? '#e3e2ec' : '#543edc', strokeWidth: 1.5 }"/>
  <text x="593" y="66" text-anchor="middle" :style="{ fontSize: '13px', fontWeight: 700, fontFamily: 'ui-monospace, Menlo, monospace', fill: $clicks >= 1 ? '#080635' : '#543edc' }">days_late</text>
  <g v-for="(v, i) in ($clicks >= 1 ? ['−400', '1', '−400'] : ['1', '0', '2'])" :key="i">
    <text x="593" :y="84 + i * 22" text-anchor="middle" :style="{ fontSize: '16px', fontWeight: 700, fill: v === '−400' ? '#fc6b51' : $clicks >= 1 ? '#8a88a3' : '#543edc' }">{{ v }}</text>
  </g>
  <rect x="680" y="66" width="56" height="28" rx="14" style="fill: #f2f2f4"/>
  <text x="708" y="86" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #8a88a3">{{ $clicks >= 1 ? 'Tue' : 'Fri' }}</text>
  <text x="550" y="166" text-anchor="middle" style="font-size: 15px; fill: #8a88a3">10 rows look fine</text>
  <path v-if="$clicks >= 1" d="M486 161 H614" style="stroke: #8a88a3; stroke-width: 1.5"/>
  <!-- something else changed too: whose line? -->
  <g v-click="2">
    <text x="114" y="179" style="font-size: 14px; font-family: ui-monospace, Menlo, monospace; fill: #8a88a3">~ ???</text>
    <path d="M348 136 H356 V184 H348" style="fill: none; stroke: #543edc; stroke-width: 2"/>
    <text x="364" y="172" style="font-size: 28px; font-weight: 700; fill: #543edc">?</text>
    <text x="220" y="226" text-anchor="middle" style="font-size: 18px; font-weight: 700; fill: #543edc">yours or someone else’s?</text>
  </g>
  </g>
</svg>

<!--
You write it: one line in the shared table's SQL that counts the working days between the promised date and the delivery date. You run it, look at ten rows, they look right, and it ships on Friday afternoon: it goes live for everyone who reads the shared table.

[click] Tuesday morning Lien opens the refreshed report, and days_late says minus four hundred for half the depots.

[click] Something in the shared table's SQL changed since Friday. Was it your line, or someone else's edit? All you have is today's version, so nobody can say. What you need is its history.
-->
