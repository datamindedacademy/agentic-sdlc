---
layout: default
outline: 14
tag: 'What a change needs'
whatif: true
clicks: 4
---

# Two weeks later: back to Decide

<svg class="dg" viewBox="0 0 860 300" style="margin-top: 0.6rem">
  <defs>
    <marker id="arr-14" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
    <marker id="arr-14c" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#fc6b51"/></marker>
    <marker id="arr-14n" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <!-- Fatima's finance export: one row with no delivery date -->
  <g :class="$clicks >= 2 ? 'dg-dim' : ''">
    <Glyph kind="head" :x="22" :y="64" :s="1.4" />
    <text x="22" y="98" text-anchor="middle" style="font-size: 14px; font-weight: 700">Fatima</text>
    <g transform="translate(50 20)">
      <rect x="0" y="0" width="240" height="112" rx="6" style="fill: #fff; stroke: #080635; stroke-width: 2"/>
      <path d="M0 26 V6 A6 6 0 0 1 6 0 H234 A6 6 0 0 1 240 6 V26 Z" style="fill: #080635"/>
      <text x="120" y="18" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #fff">finance export</text>
      <path d="M80 26 V112 M160 26 V112 M0 50 H240 M0 80 H240" style="stroke: #b4b2c6; stroke-width: 1.5"/>
      <g text-anchor="middle" style="font-size: 13px; font-family: ui-monospace, Menlo, monospace">
        <text x="40" y="43">promised</text>
        <text x="120" y="43">delivered</text>
        <text x="200" y="43">days_late</text>
      </g>
      <g text-anchor="middle" style="font-size: 16px; fill: #8a88a3">
        <text x="40" y="71">Fri</text>
        <text x="120" y="71">Mon</text>
        <text x="200" y="71">1</text>
      </g>
      <g text-anchor="middle" style="font-size: 16px; font-weight: 700">
        <text x="40" y="102">Tue</text>
        <text x="120" y="102" :style="{ fill: $clicks === 1 ? '#543edc' : '#080635' }">—</text>
        <text x="200" y="102" style="fill: #fc6b51">6</text>
      </g>
      <ellipse cx="200" cy="96" rx="17" ry="13" style="fill: none; stroke: #fc6b51; stroke-width: 2.5"/>
    </g>
    <!-- 1: why: cancelled, so it counts to today -->
    <g v-click="1">
      <rect x="84" y="148" width="172" height="30" rx="4" :style="{ fill: $clicks === 1 ? '#f3f1fd' : '#f2f2f4', stroke: $clicks === 1 ? '#543edc' : '#b4b2c6', strokeWidth: 1.5 }"/>
      <text x="170" y="168" text-anchor="middle" :style="{ fontSize: '14px', fontWeight: 700, fill: $clicks === 1 ? '#543edc' : '#8a88a3' }">cancelled by customer</text>
      <path d="M60 206 H280" style="stroke: #fc6b51; stroke-width: 2" marker-end="url(#arr-14c)"/>
      <text x="170" y="232" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #fc6b51">still counting to today</text>
    </g>
  </g>
  <!-- 2: the ticket never decided this case -->
  <g v-click="2" :class="$clicks >= 4 ? 'dg-dim' : ''">
    <rect x="330" y="20" width="240" height="214" rx="6" style="fill: #fff; stroke: #b4b2c6; stroke-width: 2"/>
    <text x="346" y="44" style="font-family: ui-monospace, Menlo, monospace; font-size: 13px; letter-spacing: 0.14em; fill: #8a88a3">TICKET</text>
    <path d="M330 56 H570" style="stroke: #b4b2c6; stroke-width: 1.5; stroke-dasharray: 4 4"/>
    <text v-for="(l, i) in ['Goal: working days late', 'Context: delivery table', 'Keep: existing columns', 'Done when: Fri → Mon shows 1']" :key="l" x="346" :y="84 + i * 30" style="font-size: 15px; fill: #8a88a3">{{ l }}</text>
    <g v-if="$clicks === 2">
      <rect x="342" y="190" width="216" height="32" rx="4" style="fill: none; stroke: #543edc; stroke-width: 2; stroke-dasharray: 6 4"/>
      <text x="450" y="213" text-anchor="middle" style="font-size: 20px; font-weight: 700; fill: #543edc">?</text>
      <text x="450" y="266" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #543edc">never decided</text>
    </g>
    <text v-if="$clicks >= 3" x="346" y="212" :style="{ fontSize: '16px', fontWeight: 700, fill: $clicks === 3 ? '#543edc' : '#8a88a3' }">Leave out: cancelled</text>
  </g>
  <!-- 4: one edit to the shared table, three readers update -->
  <g v-click="4">
    <path d="M540 206 C 590 206, 568 60, 604 60" style="fill: none; stroke: #543edc; stroke-width: 2.5" marker-end="url(#arr-14)"/>
    <text x="590" y="122" style="font-size: 15px; font-weight: 700; fill: #543edc">one</text>
    <text x="590" y="140" style="font-size: 15px; font-weight: 700; fill: #543edc">edit</text>
    <g transform="translate(612 20)">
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
    <path d="M640 100 V256" style="fill: none; stroke: #080635; stroke-width: 2"/>
    <g v-for="(r, i) in ['Lien’s Monday report', 'depot dashboard', 'finance export']" :key="r">
      <path :d="`M640 ${142 + i * 50} H656`" style="stroke: #080635; stroke-width: 2" marker-end="url(#arr-14n)"/>
      <rect x="662" :y="122 + i * 50" width="190" height="40" rx="6" style="fill: #fff; stroke: #080635; stroke-width: 2"/>
      <text x="757" :y="148 + i * 50" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #080635">{{ r }}</text>
    </g>
  </g>
</svg>

<!--
Two weeks later Fatima goes through the finance export and finds a parcel six days late. Look at the row: no delivery date.

[click] The customer cancelled it. With no delivery date, the formula did what it was told: it counted up to today, and the number grows every night.

[click] That's the new thing. Nothing broke. The ticket never said what late means for a parcel that never arrives, so no test could ask. No line in the ticket, no test. Hold on to that. Running a change shows you what you didn't decide.

[click] So it goes back to the first step, decide: Lien and Fatima agree on one more line, leave out cancelled parcels.

[click] And here option 2 pays back. days_late lives in one shared table, so the fix is one edit, and all three readers change together: the report, the dashboard and the finance export. Hold on to that trip, from running it all the way back to deciding. In a minute it gets a name.
-->
