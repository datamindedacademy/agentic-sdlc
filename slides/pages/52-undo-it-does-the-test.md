---
layout: default
outline: 52
tag: 'Who checks the checker'
clicks: 4
source: '<a href="https://simonwillison.net/2025/Dec/18/code-proven-to-work/">Simon Willison, 2025</a>'
---

# Undo it: does the test go red?

<svg class="dg mt-2" viewBox="0 0 860 340" style="max-height: 21rem">
  <defs>
    <marker id="arr-65" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
    <marker id="arr-65g" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#b4b2c6"/></marker>
  </defs>

  <!-- click 3: you undo the change, applied to both cards; grey once the verdicts show -->
  <g v-click="3">
    <Glyph kind="head" :tone="$clicks >= 4 ? 'navy' : 'violet'" :x="334" :y="32" :s="1.3" />
    <text x="312" y="40" text-anchor="end" :style="{ fontSize: '16px', fontWeight: 700, fill: $clicks >= 4 ? '#080635' : '#543edc' }">you</text>
    <text x="440" y="38" text-anchor="middle" :style="{ fontSize: '18px', fontWeight: 700, fill: $clicks >= 4 ? '#8a88a3' : '#543edc' }">undo the change</text>
    <path d="M400 48 L240 94" :style="{ fill: 'none', stroke: $clicks >= 4 ? '#b4b2c6' : '#543edc', strokeWidth: 3 }" :marker-end="$clicks >= 4 ? 'url(#arr-65g)' : 'url(#arr-65)'" />
    <path d="M480 48 L620 94" :style="{ fill: 'none', stroke: $clicks >= 4 ? '#b4b2c6' : '#543edc', strokeWidth: 3 }" :marker-end="$clicks >= 4 ? 'url(#arr-65g)' : 'url(#arr-65)'" />
  </g>

  <!-- click 1: the exit-code test -->
  <g v-click="1">
    <rect x="50" y="100" width="340" height="190" rx="8" style="fill:#fff;stroke:#b4b2c6;stroke-width:2" />
    <text x="78" y="136" style="font-size:22px;font-weight:700">runs the migration</text>
    <rect x="78" y="160" width="96" height="32" rx="4" style="fill:#f2f2f4" />
    <text x="126" y="182" text-anchor="middle" style="font-size:16px;font-family:ui-monospace,Menlo,monospace;fill:#4a4868">exit 0</text>
    <g transform="translate(352 100)">
      <circle r="24" :style="{ fill: $clicks >= 4 ? '#fc6b51' : '#8fdb3d', transition: 'fill 0.4s' }" />
      <path d="M-10 0 L-3 8 L11 -8" style="fill:none;stroke:#fff;stroke-width:4;stroke-linecap:round;stroke-linejoin:round" />
    </g>
    <text x="78" y="270" style="font-size:15px;fill:#8a88a3">written by</text>
    <Glyph kind="agent" tone="grey" :x="172" :y="265" :s="1.1" />
  </g>

  <!-- click 2: the before-and-after test -->
  <g v-click="2">
    <rect x="470" y="100" width="340" height="190" rx="8" :style="{ fill: '#fff', stroke: $clicks >= 4 ? '#543edc' : '#b4b2c6', strokeWidth: $clicks >= 4 ? 3 : 2, transition: 'all 0.4s' }" />
    <text x="500" y="136" style="font-size:22px;font-weight:700">looks at the rows</text>
    <text x="500" y="160" style="font-size:15px;fill:#8a88a3">before</text>
    <g style="fill:#f2f2f4;stroke:#b4b2c6;stroke-width:1">
      <rect x="500" y="170" width="40" height="26" /><rect x="540" y="170" width="40" height="26" />
      <rect x="500" y="196" width="40" height="26" /><rect x="540" y="196" width="40" height="26" />
      <rect x="500" y="222" width="40" height="26" /><rect x="540" y="222" width="40" height="26" />
    </g>
    <path d="M598 209 H632" style="stroke:#4a4868;stroke-width:2" />
    <path d="M630 203 L640 209 L630 215 Z" style="fill:#4a4868" />
    <text x="656" y="160" style="font-size:15px;fill:#8a88a3">after</text>
    <g style="fill:#f2f2f4;stroke:#b4b2c6;stroke-width:1">
      <rect x="656" y="170" width="40" height="26" /><rect x="696" y="170" width="40" height="26" />
      <rect x="656" y="196" width="40" height="26" /><rect x="696" y="196" width="40" height="26" />
      <rect x="656" y="222" width="40" height="26" /><rect x="696" y="222" width="40" height="26" />
    </g>
    <!-- the new column: filled with values, empty and missing after the undo -->
    <g v-for="y in [170, 196, 222]" :key="y">
      <rect x="736" :y="y" width="40" height="26" :style="{ fill: $clicks >= 4 ? '#fff' : '#ebe8fb', stroke: '#543edc', strokeWidth: 1.5, strokeDasharray: $clicks >= 4 ? '4 3' : 'none', transition: 'fill 0.4s' }" />
      <rect x="745" :y="y + 10" width="22" height="6" rx="2" :style="{ fill: '#543edc', opacity: $clicks >= 4 ? 0 : 1, transition: 'opacity 0.4s' }" />
    </g>
    <text x="500" y="270" style="font-size:15px;fill:#8a88a3">written by</text>
    <Glyph kind="agent" tone="grey" :x="594" :y="265" :s="1.1" />
    <text x="756" y="270" text-anchor="middle" style="font-size:14px;fill:#543edc">{{ $clicks >= 4 ? 'missing' : 'new' }}</text>
    <g transform="translate(772 100)">
      <g :style="{ opacity: $clicks >= 4 ? 0 : 1, transition: 'opacity 0.4s' }">
        <circle r="24" style="fill:#8fdb3d" />
        <path d="M-10 0 L-3 8 L11 -8" style="fill:none;stroke:#fff;stroke-width:4;stroke-linecap:round;stroke-linejoin:round" />
      </g>
      <g :style="{ opacity: $clicks >= 4 ? 1 : 0, transition: 'opacity 0.4s' }">
        <circle r="24" style="fill:#543edc" />
        <path d="M-8 -8 L8 8 M8 -8 L-8 8" style="fill:none;stroke:#fff;stroke-width:4;stroke-linecap:round" />
      </g>
    </g>
  </g>

  <!-- click 4: the verdicts -->
  <g v-click="4">
    <text x="220" y="324" text-anchor="middle" style="font-size:20px;font-weight:700;fill:#fc6b51">still passes</text>
    <text x="640" y="324" text-anchor="middle" style="font-size:20px;font-weight:700;fill:#543edc">fails: good</text>
  </g>
</svg>

<!--
Here are two tests for the same migration, the kind your agent writes.

[click] The first runs the migration and checks that the command exited cleanly. Exit code 0, the program's way of saying "I didn't crash". A green tick. Your agent wrote it.

[click] The second looks at the database before and after: the rows that were there are still there, the new column exists, and it holds what the spec says. The agent wrote this one too.

[click] Here's a cheap check, from Simon Willison: "That test should fail if you revert the implementation." That's a revert test: undo the change. You put the old code back and run both tests again. It's dropping the thermometer in boiling water: you check that it can move.

[click] The first one is still green. It passes for almost any code, including code that does nothing, so it checks nothing. The second one fails, because the column it looks for is missing, which is exactly what you want. Look at who wrote both tests: the agent. What told them apart wasn't a better author. It was a check the agent didn't run: you, putting the old code back. The agent's "green" is its word; the undo is yours. The further a check sits from the author, the more its green is worth. Today the hidden tests sit furthest away. At work, the next question is how to make a check run every time, without anyone asking.
-->
