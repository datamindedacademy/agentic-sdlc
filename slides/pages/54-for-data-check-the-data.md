---
layout: default
outline: 54
tag: 'Who checks the checker'
whatif: true
clicks: 4
source: '<a href="https://www.getdbt.com/blog/ecolab-ai-agent-legacy-sql-migration">dbt Labs, 2026</a>'
---

# For data, check the data itself

<svg class="dg mt-2" viewBox="0 0 860 370" style="max-height: 23.5rem">
  <defs>
    <marker id="arr-67" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>

  <!-- callback: the two Monday depot reports from the slide on wrong data, same layout, in grey; depot 1 shows 1 against 3 -->
  <g transform="translate(-7.5 -60) scale(0.75)">
    <g v-for="(cx, k) in [10, 310]" :key="k">
      <rect :x="cx" y="80" width="270" height="220" rx="5" style="fill:#fff;stroke:#b4b2c6;stroke-width:1.5"/>
      <text :x="cx + 16" y="108" style="font-size:16px;font-weight:700;fill:#8a88a3">Monday depot report</text>
      <text :x="cx + 16" y="140" style="font-size:14px;fill:#8a88a3">depot</text>
      <text :x="cx + 254" y="140" text-anchor="end" style="font-size:14px;fill:#8a88a3">days late</text>
      <path :d="`M${cx + 16} 150 H${cx + 254}`" style="stroke:#e6e4f2;stroke-width:1.5"/>
      <g v-for="(row, i) in [['depot 1', k ? '3' : '1'], ['depot 2', '2'], ['depot 3', '2'], ['depot 4', '0']]" :key="i">
        <text :x="cx + 16" :y="178 + i * 32" style="font-size:16px;fill:#8a88a3">{{ row[0] }}</text>
        <text :x="cx + 254" :y="178 + i * 32" text-anchor="end" :style="{ fontSize: '16px', fill: k && !i ? '#fc6b51' : '#8a88a3' }">{{ row[1] }}</text>
      </g>
    </g>
    <circle cx="559" cy="172" r="16" style="fill:none;stroke:#fc6b51;stroke-width:2.5"/>
  </g>

  <!-- the three steps, lower right -->
  <g transform="translate(10 40)">
  <!-- click 1: Example, input rows to output rows with a new column -->
  <g v-click="1">
    <rect x="180" y="200" width="220" height="120" rx="4" :style="{ fill: $clicks === 1 ? '#543edc' : '#f2f2f4', transition: 'fill 0.4s' }" />
    <text x="198" y="230" :style="{ fontSize: '22px', fontWeight: 700, fill: $clicks === 1 ? '#fff' : '#8a88a3' }">Example</text>
    <text x="198" y="256" :style="{ fontSize: '16px', fill: $clicks === 1 ? '#fff' : '#8a88a3' }">this input, this output</text>
    <g :style="{ fill: '#fff', stroke: $clicks === 1 ? '#543edc' : '#b4b2c6', strokeWidth: 1 }">
      <rect v-for="i in 6" :key="'in' + i" :x="200 + ((i - 1) % 2) * 20" :y="270 + Math.floor((i - 1) / 2) * 13" width="20" height="13" />
      <rect v-for="i in 9" :key="'out' + i" :x="280 + ((i - 1) % 3) * 20" :y="270 + Math.floor((i - 1) / 3) * 13" width="20" height="13" />
    </g>
    <rect x="318" y="267" width="24" height="45" rx="2" :style="{ fill: 'none', stroke: $clicks === 1 ? '#fff' : '#8a88a3', strokeWidth: 2 }" />
    <path d="M248 289 H266" :style="{ stroke: $clicks === 1 ? '#fff' : '#8a88a3', strokeWidth: 2 }" />
    <path d="M264 284 L272 289 L264 294 Z" :style="{ fill: $clicks === 1 ? '#fff' : '#8a88a3' }" />
  </g>

  <!-- click 2: Property, with the Mechelen cylinder from the depot slide -->
  <g v-click="2">
    <rect x="400" y="170" width="220" height="150" rx="4" :style="{ fill: $clicks === 2 ? '#543edc' : '#f2f2f4', transition: 'fill 0.4s' }" />
    <text x="418" y="202" :style="{ fontSize: '22px', fontWeight: 700, fill: $clicks === 2 ? '#fff' : '#8a88a3' }">Property</text>
    <text x="418" y="230" :style="{ fontSize: '16px', fill: $clicks === 2 ? '#fff' : '#8a88a3' }">run it twice:</text>
    <text x="418" y="252" :style="{ fontSize: '16px', fill: $clicks === 2 ? '#fff' : '#8a88a3' }">nothing changes</text>
    <g transform="translate(434 287)" :style="{ fill: '#fff', stroke: $clicks === 2 ? '#543edc' : '#b4b2c6', strokeWidth: 2 }">
      <path d="M-14 -12 V12 A14 5 0 0 0 14 12 V-12" />
      <ellipse cx="0" cy="-12" rx="14" ry="5" />
    </g>
    <text x="456" y="293" :style="{ fontSize: '16px', fill: $clicks === 2 ? '#fff' : '#8a88a3' }">Mechelen · twice</text>
  </g>

  <!-- click 3: Data diff, new and old compared row by row -->
  <g v-click="3">
    <rect x="620" y="100" width="220" height="220" rx="4" :style="{ fill: $clicks === 3 ? '#543edc' : '#f2f2f4', transition: 'fill 0.4s' }" />
    <text x="638" y="132" :style="{ fontSize: '22px', fontWeight: 700, fill: $clicks === 3 ? '#fff' : '#8a88a3' }">Data diff</text>
    <text x="638" y="158" :style="{ fontSize: '16px', fill: $clicks === 3 ? '#fff' : '#8a88a3' }">new against old,</text>
    <text x="638" y="180" :style="{ fontSize: '16px', fill: $clicks === 3 ? '#fff' : '#8a88a3' }">row by row</text>
    <text x="680" y="226" text-anchor="middle" :style="{ fontSize: '14px', fill: $clicks === 3 ? '#fff' : '#8a88a3' }">new</text>
    <text x="790" y="226" text-anchor="middle" :style="{ fontSize: '14px', fill: $clicks === 3 ? '#fff' : '#8a88a3' }">old</text>
    <g :style="{ fill: '#fff', stroke: $clicks === 3 ? '#543edc' : '#b4b2c6', strokeWidth: 1 }">
      <rect v-for="i in 9" :key="'n' + i" :x="650 + ((i - 1) % 3) * 20" :y="236 + Math.floor((i - 1) / 3) * 18" width="20" height="18" />
      <rect v-for="i in 9" :key="'o' + i" :x="760 + ((i - 1) % 3) * 20" :y="236 + Math.floor((i - 1) / 3) * 18" width="20" height="18" />
    </g>
    <text v-for="r in 3" :key="'eq' + r" x="735" :y="250 + (r - 1) * 18" text-anchor="middle" :style="{ fontSize: '16px', fontWeight: 700, fill: $clicks === 3 ? '#fff' : '#8a88a3' }">=</text>
  </g>

  </g>

  <!-- click 4: who wrote the answer at each step, inside each step's title row; a rail rises over the steps -->
  <g v-click="4">
    <Glyph kind="agent" tone="navy" :x="340" :y="264" :s="0.9" />
    <text x="355" y="270" style="font-size:15px;font-weight:700;fill:#080635">agent</text>
    <Glyph kind="head" :x="566" :y="236" :s="0.9" />
    <text x="580" y="242" style="font-size:15px;font-weight:700;fill:#080635">you</text>
    <g transform="translate(756 167)" style="fill:#fff;stroke:#080635;stroke-width:2">
      <path d="M-9 -7 V7 A9 3.5 0 0 0 9 7 V-7" />
      <ellipse cx="0" cy="-7" rx="9" ry="3.5" />
    </g>
    <text x="771" y="172" style="font-size:14px;font-weight:700;fill:#080635">old system</text>
    <path d="M200 226 H396 L424 196 H616 L644 126 H836" style="fill:none;stroke:#543edc;stroke-width:3" marker-end="url(#arr-67)" />
    <text x="680" y="82" style="font-size:17px;font-weight:700;fill:#543edc">less of the answer</text>
    <text x="680" y="104" style="font-size:17px;font-weight:700;fill:#543edc">from the author</text>
  </g>
</svg>

<!--
In data, what can a machine check? Earlier you saw two reports that look the same, and one is wrong. A green run doesn't tell you which. So check the data itself, in three steps that each check a bit more.

[click] An example: this input gives this output. Three rows go in, three rows and a new column come out. That's the row test from a minute ago.

[click] A property: something that holds for any input. Run the same migration twice, and the second run changes nothing. Remember Mechelen, the depot that got the same script twice? With that property, getting the script twice would have done no harm, and you can write it as a plain test.

[click] A data diff: run the new code and the old way on the same copy of real data, and compare them row by row. For your tool, the old way is the wiki page: apply the change by hand to a copy of one depot, run your tool on another copy, compare. In industry, when Ecolab moved its legacy SQL to dbt with an agent, every translated table was checked against production data through automated data diffing. That's from dbt Labs' own blog, so a vendor's account.

[click] Now look at who wrote the answer at each step. An example: the agent, unless you write the expected rows yourself. A property: one line, so you can write it. A data diff: the old system wrote the answer. The higher you go, the less of the answer comes from the author, and the more it costs to set up: a sliding scale, not a switch. A green run tells you the thermometer works in boiling water. These three put it in the meat.
-->
