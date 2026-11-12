---
layout: default
outline: 37
tag: 'Easy to change'
clicks: 4
---

# Under three hours

<svg class="dg mt-16" viewBox="0 0 860 270">
  <path d="M40 176 H776.5" style="stroke:#b4b2c6;stroke-width:2"/>
  <path d="M40 176 V184 M300 176 V184 M560 176 V184 M776.5 176 V184" style="stroke:#b4b2c6;stroke-width:2"/>
  <text x="40" y="258" text-anchor="middle" style="font-size:14px;fill:#8a88a3">0:00</text>
  <text x="300" y="258" text-anchor="middle" style="font-size:14px;fill:#8a88a3">1:00</text>
  <text x="560" y="258" text-anchor="middle" style="font-size:14px;fill:#8a88a3">2:00</text>
  <text x="776.5" y="258" text-anchor="middle" style="font-size:14px;fill:#8a88a3">2:50</text>
  <rect x="41" y="142" width="72" height="28" rx="3" style="fill:#e4e3ec"/>
  <path d="M69 118 H85 L77 130 Z" style="fill:#543edc"/>
  <text x="77" y="108" text-anchor="middle" style="font-size:14px;font-weight:700;fill:#543edc">now</text>
  <g v-click="1">
    <rect x="114.5" y="100" width="63.5" height="70" rx="4" :style="{ fill: $clicks === 1 ? '#543edc' : '#d9d3fa', transition: 'fill 0.3s' }"/>
    <text x="146" y="140" text-anchor="middle" :style="{ fontSize: '14px', fontWeight: 700, fill: $clicks === 1 ? '#fff' : '#080635', transition: 'fill 0.3s' }">Setup</text>
  </g>
  <g v-click="2">
    <text x="205" y="134" text-anchor="middle" style="font-size:13px;fill:#8a88a3">talk</text>
    <rect x="179.5" y="142" width="50.5" height="28" rx="3" style="fill:#e4e3ec"/>
    <rect x="339.5" y="142" width="33" height="28" rx="3" style="fill:#e4e3ec"/>
    <rect x="482.5" y="142" width="20.5" height="28" rx="3" style="fill:#e4e3ec"/>
    <g v-for="c in [{ x: 231.5, n: 1 }, { x: 374, n: 2 }, { x: 504, n: 3 }]" :key="c.n">
      <rect :x="c.x" y="100" width="107" height="70" rx="4" :style="{ fill: $clicks === 2 ? '#543edc' : '#d9d3fa', transition: 'fill 0.3s' }"/>
      <text :x="c.x + 53.5" y="140" text-anchor="middle" :style="{ fontSize: '13px', fontWeight: 700, fill: $clicks === 2 ? '#fff' : '#080635', transition: 'fill 0.3s' }">Checkpoint {{ c.n }}</text>
    </g>
  </g>
  <g v-click="3">
    <rect x="612.5" y="100" width="42" height="70" rx="4" :style="{ fill: $clicks === 3 ? '#543edc' : '#d9d3fa', transition: 'fill 0.3s' }"/>
    <text x="633.5" y="204" text-anchor="middle" :style="{ fontSize: '14px', fontWeight: 700, fill: $clicks === 3 ? '#543edc' : '#080635', transition: 'fill 0.3s' }">Explain test</text>
  </g>
  <g v-click="4">
    <rect x="656" y="100" width="50.5" height="70" rx="4" style="fill:#e4e3ec"/>
    <rect x="708" y="100" width="42" height="70" rx="4" style="fill:#e4e3ec"/>
    <rect x="751.5" y="142" width="25" height="28" rx="3" style="fill:#e4e3ec"/>
    <path d="M681.5 186 V214" style="stroke:#b4b2c6;stroke-width:1.5"/>
    <text x="681.5" y="230" text-anchor="middle" style="font-size:14px;font-weight:700;fill:#4a4868">Debrief</text>
    <text x="730.5" y="204" text-anchor="middle" style="font-size:14px;font-weight:700;fill:#4a4868">Close</text>
    <g transform="translate(728.5 70) rotate(-6)">
      <rect x="-13" y="-17" width="26" height="34" rx="3" style="fill:#fff;stroke:#543edc;stroke-width:2"/>
      <path d="M-7 -8 H7 M-7 -1 H7 M-7 6 H3" style="stroke:#543edc;stroke-width:2"/>
    </g>
    <text x="728.5" y="36" text-anchor="middle" style="font-size:14px;font-weight:700;fill:#543edc">your card</text>
  </g>
</svg>

<!--
Under three hours, and most of it is yours. The grey bit at the start is us, right now.

[click] First, fifteen minutes of setup, so your machine and your agent are ready.

[click] Then three checkpoints of twenty-five minutes each. Before each one you get a short talk with only what that checkpoint needs.

[click] After the third: the explain test. You explain your own code to your neighbour, without the agent.

[click] Then the debrief, where we put the room's results next to a run we did before the course, and the close, where the card you placed at the end of the first part comes back. Keep it at hand. But first: what are you building, and for whom?
-->
