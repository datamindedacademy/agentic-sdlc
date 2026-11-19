---
layout: default
outline: 5
tag: 'What a change needs'
whatif: true
clicks: 5
---

# Every Monday, the same argument

<svg class="dg" viewBox="0 0 860 336" style="margin-top: 0.2rem">
  <defs>
    <marker id="arr-05" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#b4b2c6"/></marker>
    <marker id="arr-05v" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
    <pattern id="hatch-05" patternUnits="userSpaceOnUse" width="10" height="10" patternTransform="rotate(45)"><rect width="10" height="10" fill="#f7f7fa"/><path d="M0 0 V10" style="stroke: #dedde8; stroke-width: 4"/></pattern>
  </defs>
  <!-- the four-day strip: cells x 20 + i·130, 122 wide, y 90-190; the weekend hatched (reused on slide 26) -->
  <g v-for="(d, i) in ['Fri', 'Sat', 'Sun', 'Mon']" :key="d">
    <rect :x="20 + i * 130" y="90" width="122" height="100" rx="6" :style="{ fill: i === 1 || i === 2 ? 'url(#hatch-05)' : '#fff', stroke: i === 1 || i === 2 ? '#b4b2c6' : '#080635', strokeWidth: 2 }"/>
    <text :x="81 + i * 130" y="126" text-anchor="middle" :style="{ fontSize: '22px', fontWeight: 700, fill: i === 1 || i === 2 ? '#8a88a3' : '#080635' }">{{ d }}</text>
  </g>
  <circle cx="45" cy="152" r="5" style="fill: #080635"/>
  <text x="56" y="157" style="font-size: 15px">promised</text>
  <circle cx="424" cy="152" r="5" style="fill: #080635"/>
  <text x="434" y="157" style="font-size: 15px">delivered</text>
  <text x="600" y="62" :style="{ fontSize: '28px', fontWeight: 700, fill: $clicks >= 1 ? '#8a88a3' : '#543edc', transition: 'fill 0.3s' }">How late?</text>
  <!-- 1: calendar days, three hops -->
  <g v-click="1">
    <g v-for="i in 3" :key="'h' + i">
      <path :d="`M${81 + (i - 1) * 130} 86 Q${146 + (i - 1) * 130} 40 ${207 + (i - 1) * 130} 84`" :style="{ fill: 'none', stroke: $clicks === 1 ? '#543edc' : '#b4b2c6', strokeWidth: 2 }" :marker-end="$clicks === 1 ? 'url(#arr-05v)' : 'url(#arr-05)'"/>
      <text :x="146 + (i - 1) * 130" y="52" text-anchor="middle" :style="{ fontSize: '15px', fontWeight: 700, fill: $clicks === 1 ? '#543edc' : '#8a88a3' }">{{ i }}</text>
    </g>
    <text x="600" y="120" :style="{ fill: $clicks === 1 ? '#543edc' : '#8a88a3', transition: 'fill 0.3s' }"><tspan style="font-size: 26px; font-weight: 700; fill: inherit">3 days</tspan><tspan dx="8" style="font-size: 15px; fill: #8a88a3">· finance export</tspan></text>
  </g>
  <!-- 2: working days, one hop over the weekend -->
  <g v-click="2">
    <path d="M81 194 C 91 246, 461 246, 469 198" :style="{ fill: 'none', stroke: $clicks === 2 ? '#543edc' : '#b4b2c6', strokeWidth: 2 }" :marker-end="$clicks === 2 ? 'url(#arr-05v)' : 'url(#arr-05)'"/>
    <text x="276" y="254" text-anchor="middle" :style="{ fontSize: '15px', fontWeight: 700, fill: $clicks === 2 ? '#543edc' : '#8a88a3' }">1</text>
    <text x="600" y="170" :style="{ fill: $clicks === 2 ? '#543edc' : '#8a88a3', transition: 'fill 0.3s' }"><tspan style="font-size: 26px; font-weight: 700; fill: inherit">1 day</tspan><tspan dx="8" style="font-size: 15px; fill: #8a88a3">· depot dashboard</tspan></text>
  </g>
  <!-- 3: from depot arrival -->
  <g v-click="3">
    <circle cx="424" cy="174" r="5" :style="{ fill: $clicks === 3 ? '#543edc' : '#8a88a3' }"/>
    <text x="433" y="179" :style="{ fontSize: '12.5px', fontWeight: 700, fill: $clicks === 3 ? '#543edc' : '#8a88a3' }">reached depot</text>
    <text x="600" y="220" :style="{ fill: $clicks === 3 ? '#543edc' : '#8a88a3', transition: 'fill 0.3s' }"><tspan style="font-size: 26px; font-weight: 700; fill: inherit">on time</tspan><tspan dx="8" style="font-size: 15px; fill: #8a88a3">· Lien’s report</tspan></text>
  </g>
  <!-- 4: what Lien wants -->
  <g v-click="4">
    <Glyph kind="head" :x="40" :y="290" :s="1.6" />
    <text x="40" y="328" text-anchor="middle" style="font-size: 15px; font-weight: 700">Lien</text>
    <g :style="{ '--b': $clicks === 4 ? '#543edc' : '#b4b2c6', '--f': $clicks === 4 ? '#f3f1fd' : '#f7f7fa' }">
      <rect x="90" y="268" width="390" height="46" rx="16" style="fill: var(--f); stroke: var(--b); stroke-width: 2; transition: all 0.3s"/>
      <path d="M92 284 L76 292 L93 298" style="fill: var(--f); stroke: var(--b); stroke-width: 2; stroke-linejoin: round"/>
      <path d="M93 286 V296" style="stroke: var(--f); stroke-width: 3"/>
      <text x="285" y="298" text-anchor="middle" :style="{ fontSize: '19px', fontWeight: 700, fill: $clicks === 4 ? '#543edc' : '#8a88a3', transition: 'fill 0.3s' }">Which depots are really late?</text>
    </g>
  </g>
  <!-- 5: the three answers gathered into the one number nobody has yet -->
  <g v-click="5">
    <path d="M600 232 Q600 242 610 242 H678 Q688 242 688 252 Q688 242 698 242 H780 Q790 242 790 232" style="fill: none; stroke: #543edc; stroke-width: 2"/>
    <path d="M688 254 V270" style="stroke: #543edc; stroke-width: 2" marker-end="url(#arr-05v)"/>
    <rect x="600" y="280" width="176" height="36" rx="18" style="fill: #fff; stroke: #543edc; stroke-width: 2; stroke-dasharray: 6 4"/>
    <text x="688" y="304" text-anchor="middle" style="font-size: 17px; font-weight: 700; font-family: ui-monospace, Menlo, monospace; fill: #543edc">days_late = ?</text>
  </g>
</svg>

<!--
Here's what Zending realised. Take one parcel: promised on Friday, delivered on Monday. How late is it?

[click] The finance export says three days: it counts calendar days, Friday to Saturday to Sunday to Monday.

[click] The depot dashboard says one day: depots don't deliver at the weekend, so it counts working days and skips Saturday and Sunday.

[click] And Lien's Monday report says on time, because its query counts from the day the parcel reached the depot. This one only reached the depot on Monday, so it looks on time. So the customer waited three days, and her own report says nothing went wrong. Three readers, three answers, and every Monday the meeting starts with whose number is right.

[click] Lien wants one thing: which depots are really late? With one answer she can see which depots slip, and send them an extra van.

[click] Answering that question once, as one number every report reads, is the change we follow for the rest of this part. We'll call it days_late. What it should count is the next step.
-->
