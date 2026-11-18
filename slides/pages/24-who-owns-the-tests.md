---
layout: default
outline: 24
tag: 'Where agents fit'
whatif: true
clicks: 4
source: '<a href="https://martinfowler.com/articles/exploring-gen-ai/tdd-in-the-agent-loop.html">Böckeler, martinfowler.com, 2026</a>'
---

# Who owns the tests

<svg class="dg" viewBox="0 0 860 340" style="margin-top: 0.2rem">
  <defs>
    <marker id="arr-24c" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#fc6b51"/></marker>
    <marker id="arr-24g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#8fdb3d"/></marker>
    <marker id="arr-24n" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>

  <!-- Lien's ticket from two weeks later, grey, its fifth line still undecided -->
  <g :class="$clicks >= 2 ? 'dg-dim' : ''" style="transition: opacity 0.3s">
    <rect x="10" y="20" width="240" height="214" rx="6" style="fill: #fff; stroke: #b4b2c6; stroke-width: 2" />
    <text x="26" y="44" style="font-family: ui-monospace, Menlo, monospace; font-size: 13px; letter-spacing: 0.14em; fill: #8a88a3">TICKET</text>
    <path d="M10 56 H250" style="stroke: #b4b2c6; stroke-width: 1.5; stroke-dasharray: 4 4" />
    <text v-for="(l, i) in ['Goal: working days late', 'Context: delivery table', 'Keep: existing columns', 'Done when: Fri → Mon shows 1']" :key="l" x="26" :y="84 + i * 30" style="font-size: 15px; fill: #8a88a3">{{ l }}</text>
    <rect x="22" y="190" width="216" height="32" rx="4" style="fill: none; stroke: #b4b2c6; stroke-width: 1.5; stroke-dasharray: 6 4" />
    <text x="34" y="212" style="font-size: 15px; fill: #b4b2c6">Leave out: cancelled</text>
    <!-- 1: no line, no test -->
    <g v-click="1">
      <path d="M240 206 H262" style="stroke: #b4b2c6; stroke-width: 1.5; stroke-dasharray: 4 3" />
      <rect x="264" y="182" width="96" height="48" rx="5" style="fill: #fff; stroke: #543edc; stroke-width: 2; stroke-dasharray: 6 4" />
      <text x="312" y="211" text-anchor="middle" style="font-family: ui-monospace, Menlo, monospace; font-size: 13px; letter-spacing: 0.14em; fill: #b4b2c6">TEST</text>
      <text x="10" y="266" style="font-size: 17px; font-weight: 700; fill: #543edc">not in the ticket, no test</text>
    </g>
  </g>

  <!-- 2: test-first, the agent alone -->
  <g v-click="2"><g :class="$clicks >= 3 ? 'dg-dim' : ''" style="transition: opacity 0.3s">
    <path d="M458 92 A44 44 0 0 1 540 70" style="fill: none; stroke: #fc6b51; stroke-width: 3" marker-end="url(#arr-24c)" />
    <path d="M542 76 A44 44 0 0 1 460 98" style="fill: none; stroke: #8fdb3d; stroke-width: 3" marker-end="url(#arr-24g)" />
    <text x="446" y="44" text-anchor="end" style="font-size: 16px; font-weight: 700; fill: #080635">red</text>
    <text x="556" y="136" style="font-size: 16px; font-weight: 700; fill: #4f9a1c">green</text>
    <Glyph kind="agent" :x="500" :y="84" :s="1.3" />
    <text x="500" y="160" text-anchor="middle" style="font-size: 17px; font-weight: 700">test-first, alone</text>
    <text x="500" y="186" text-anchor="middle" style="font-size: 15px; fill: #8a88a3">same quality, 3x the tokens</text>
  </g></g>

  <!-- 3: a person writes the example first, the agent writes code to pass it -->
  <g v-click="3"><g :class="$clicks >= 4 ? 'dg-dim' : ''" style="transition: opacity 0.3s">
    <Glyph kind="head" :x="700" :y="28" :s="1.1" />
    <text x="718" y="34" style="font-size: 15px; font-weight: 700">Lien</text>
    <rect x="622" y="48" width="234" height="40" rx="5" style="fill: #080635" />
    <text x="739" y="74" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #fff">Done when: Fri → Mon shows 1</text>
    <path d="M739 90 V136" style="stroke: #080635; stroke-width: 2.5" marker-end="url(#arr-24n)" />
    <Glyph kind="agent" :x="739" :y="160" :s="1.4" />
    <rect x="772" y="144" width="78" height="32" rx="4" style="fill: #fff; stroke: #080635; stroke-width: 2" />
    <text x="811" y="165" text-anchor="middle" style="font-size: 14px; font-family: ui-monospace, Menlo, monospace">code</text>
    <text x="739" y="206" text-anchor="middle" :style="{ fontSize: '17px', fontWeight: 700, fill: $clicks === 3 ? '#543edc' : '#8a88a3', transition: 'fill 0.3s' }">a person owns the examples</text>
  </g></g>

  <!-- 4: find the gaps together -->
  <g v-click="4">
    <Glyph kind="agent" :x="430" :y="262" :s="1.4" />
    <path d="M450 262 H460" style="stroke: #543edc; stroke-width: 2" />
    <rect x="462" y="220" width="176" height="86" rx="5" style="fill: #fff; stroke: #543edc; stroke-width: 2" />
    <g style="font-size: 15px; font-weight: 700">
      <text x="476" y="244">Saturday delivery?</text>
      <text x="476" y="268">delivered early?</text>
      <text x="476" y="292" style="fill: #8a88a3">long depot name?</text>
    </g>
    <path d="M474 287 H604" style="stroke: #8a88a3; stroke-width: 2" />
    <g v-for="y in [239, 263]" :key="y">
      <circle cx="620" :cy="y" r="8" style="fill: #8fdb3d" />
      <path :d="`M616 ${y} L619 ${y + 3} L624 ${y - 3}`" style="fill: none; stroke: #080635; stroke-width: 2" />
    </g>
    <Glyph kind="head" :x="664" :y="262" :s="1.3" />
    <text x="690" y="256" style="font-size: 15px; font-weight: 700; fill: #543edc">find the gaps together;</text>
    <text x="690" y="278" style="font-size: 15px; font-weight: 700; fill: #543edc">you decide what’s right</text>
  </g>
</svg>

<!--
Remember the cancelled parcel. Two weeks in, everything ran, and a cancelled parcel still counted as late. No test had caught it.

[click] No line in the ticket said what to do with it, and a test nobody specified won't exist. That's as true for an agent as for you: it tests what the ticket says, plus whatever it guesses. A gap in the ticket is a gap in the tests.

[click] You may have heard of test-first: write the test before the code, watch it fail, that's red, then write code until it passes, green. So can't we just tell the agent to work that way? Birgitta Böckeler tried, on a small set of small, new tasks. She saw no clear difference in quality, for at least three times the tokens, the text the model reads and writes. That's one small study, so one data point. Her own question: without a human checkpoint between the test and the code, is there any purpose left to writing the test first?

[click] Her question points at what makes test-first worth it: a person between the test and the code. Lien's done-when line was written first, by a person, before any code, and the agent writes the code to pass it. That line is an example: one case with its answer, this parcel, this many days late. A person owns the examples; the agent works to them.

[click] That doesn't mean you write every test alone. Ask the agent which cases are missing and it drafts a list in seconds: a parcel delivered on a Saturday, a parcel delivered early, a very long depot name. You tick the two that matter for late parcels and cross the one that doesn't. Find the gaps together; you decide what's right. Over time you build a nose for filler tests, with the test card in your hand. So a person owns the examples. Who makes sure they run every time, and that the agent can't change them?
-->
