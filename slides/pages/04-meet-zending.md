---
layout: default
outline: 4
tag: 'What a change needs'
whatif: true
clicks: 3
---

# Meet Zending

<svg class="dg" viewBox="0 0 860 345" style="margin-top: 0.4rem">
  <defs>
    <marker id="arr-04" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#b4b2c6"/></marker>
    <marker id="arr-04v" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>
  <!-- the depots, unlabelled -->
  <g style="fill: #ebeaf3; stroke: #b4b2c6; stroke-width: 1.5">
    <template v-for="r in 3" :key="r"><rect v-for="c in 4" :key="c" :x="20 + (c - 1) * 52" :y="60 + (r - 1) * 52" width="36" height="36" rx="4"/></template>
  </g>
  <text x="116" y="230" text-anchor="middle" style="font-size: 15px; fill: #8a88a3">depots</text>
  <!-- one parcel with its promised day -->
  <g :style="{ stroke: $clicks >= 1 ? '#b4b2c6' : '#543edc', transition: 'stroke 0.3s' }">
    <path d="M200 66 L226 40" style="fill: none; stroke-width: 1.5"/>
    <path d="M226 26 H330 V54 H226 L214 40 Z" style="fill: #fff; stroke-width: 2"/>
    <circle cx="226" cy="40" r="3" style="fill: #fff; stroke-width: 1.5"/>
  </g>
  <text x="280" y="46" text-anchor="middle" :style="{ fontSize: '15px', fontWeight: 700, fill: $clicks >= 1 ? '#8a88a3' : '#543edc', transition: 'fill 0.3s' }">promised Fri</text>
  <!-- the nightly load into the warehouse -->
  <g v-click="1">
    <g :style="{ stroke: $clicks >= 2 ? '#b4b2c6' : '#543edc', fill: 'none', strokeWidth: 1.5, transition: 'stroke 0.3s' }">
      <path d="M222 92 C 262 92, 272 128, 302 132" :marker-end="$clicks >= 2 ? 'url(#arr-04)' : 'url(#arr-04v)'"/>
      <path d="M222 144 H302" :marker-end="$clicks >= 2 ? 'url(#arr-04)' : 'url(#arr-04v)'"/>
      <path d="M222 196 C 262 196, 272 160, 302 156" :marker-end="$clicks >= 2 ? 'url(#arr-04)' : 'url(#arr-04v)'"/>
    </g>
    <text x="262" y="82" text-anchor="middle" :style="{ fontSize: '15px', fontWeight: 700, fill: $clicks >= 2 ? '#8a88a3' : '#543edc', transition: 'fill 0.3s' }">nightly load</text>
    <path d="M310 110 V180 A50 13 0 0 0 410 180 V110" style="fill: #080635"/>
    <ellipse cx="360" cy="110" rx="50" ry="13" style="fill: #2a2860"/>
    <text x="360" y="158" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #fff">warehouse</text>
  </g>
  <!-- three readers -->
  <g v-click="2">
    <g v-for="(r, i) in ['Lien’s Monday report', 'depot dashboard', 'finance export']" :key="r">
      <path :d="`M414 145 C 440 145, 440 ${64 + i * 80}, 462 ${64 + i * 80}`" :style="{ fill: 'none', stroke: $clicks >= 3 ? '#b4b2c6' : '#543edc', strokeWidth: 1.5, transition: 'stroke 0.3s' }" :marker-end="$clicks >= 3 ? 'url(#arr-04)' : 'url(#arr-04v)'"/>
      <rect x="470" :y="40 + i * 80" width="196" height="48" rx="6" :style="{ fill: '#fff', stroke: $clicks >= 3 ? '#b4b2c6' : '#543edc', strokeWidth: 2, transition: 'stroke 0.3s' }"/>
      <text x="568" :y="70 + i * 80" text-anchor="middle" :style="{ fontSize: '16px', fontWeight: 700, fill: $clicks >= 3 ? '#8a88a3' : '#543edc', transition: 'fill 0.3s' }">{{ r }}</text>
    </g>
  </g>
  <!-- the people, each beside what they own -->
  <g v-click="3">
    <Glyph kind="head" :x="700" :y="64" :s="1.3" tone="grey" />
    <text x="724" y="60" style="font-size: 16px; font-weight: 700; fill: #8a88a3">Lien</text>
    <text x="724" y="80" style="font-size: 14px; fill: #8a88a3">depot operations</text>
    <Glyph kind="head" :x="700" :y="224" :s="1.3" tone="grey" />
    <text x="724" y="220" style="font-size: 16px; font-weight: 700; fill: #8a88a3">Fatima</text>
    <text x="724" y="240" style="font-size: 14px; fill: #8a88a3">finance</text>
    <Glyph kind="head" :x="360" :y="262" :s="1.4" tone="violet" />
    <text x="360" y="302" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #543edc">you · data</text>
    <text x="360" y="324" text-anchor="middle" style="font-size: 15px; fill: #8a88a3">builds what they read</text>
  </g>
</svg>

<!--
Meet Zending, an invented company, and we stay with it all day. Zending is a parcel company in Ghent: 38 depots, 900 drivers, about 120,000 parcels a day. A depot is a local hub where parcels arrive and vans leave, and every parcel gets a promised day.

[click] Every night each depot's data goes to headquarters, into the warehouse: one database where all the data comes together for reporting. That trip is the nightly load.

[click] Three readers use those numbers: Lien's Monday report, the depot dashboard on the wall of every depot, and the finance export.

[click] And three people you'll meet today. Lien is head of depot operations. Fatima is an analyst in finance, and the finance export is hers. And you, the data engineer who builds what they read. So what did Zending realise?
-->
