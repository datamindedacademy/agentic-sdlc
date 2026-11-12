---
layout: default
outline: 48
tag: 'The agent''s desk'
clicks: 4
---

# Your loop: every step leaves something you can check

<svg class="dg" viewBox="0 50 860 316" style="margin-top: 1.2rem">
  <!-- callback: the inner loop from Part 1, grey -->
  <path d="M260 130 H520 A65 65 0 0 1 520 260 H260 A65 65 0 0 1 260 130 Z" style="fill:#f7f7fa;stroke:#b4b2c6;stroke-width:3"/>
  <path d="M452 123 L465 130 L452 137 Z" style="fill:#b4b2c6"/>
  <path d="M60 195 H186" style="stroke:#b4b2c6;stroke-width:2.5"/>
  <path d="M184 188 L196 195 L184 202 Z" style="fill:#b4b2c6"/>
  <path d="M272 253 L259 260 L272 267 Z" style="fill:#b4b2c6"/>
  <rect x="260" y="175" width="100" height="40" rx="5" :style="{ fill: '#fff', stroke: $clicks === 2 ? '#543edc' : '#b4b2c6', strokeWidth: 2, transition: 'all 0.3s' }"/>
  <text x="310" y="201" text-anchor="middle" style="font-size:17px;font-weight:700;fill:#8a88a3">Design</text>
  <rect x="408" y="175" width="100" height="40" rx="5" :style="{ fill: '#fff', stroke: $clicks === 3 ? '#543edc' : '#b4b2c6', strokeWidth: 2, transition: 'all 0.3s' }"/>
  <text x="458" y="201" text-anchor="middle" style="font-size:17px;font-weight:700;fill:#8a88a3">Write</text>
  <text x="600" y="112" text-anchor="middle" style="font-size:14px;fill:#8a88a3">Inner loop · you · minutes</text>
  <!-- 1 Explain, on the entry arrow -->
  <g v-click="1"><g :class="$clicks === 1 ? 'cur61' : 'done61'">
    <path d="M60 195 H186" class="k61"/>
    <path d="M184 188 L196 195 L184 202 Z" class="f61"/>
    <path d="M120 210 V246" class="c61"/>
    <rect x="72" y="180" width="96" height="30" rx="15" class="p61"/>
    <text x="120" y="201" text-anchor="middle" class="w61">Explain</text>
    <rect x="52" y="246" width="136" height="28" rx="4" class="r61"/>
    <text x="120" y="266" text-anchor="middle" class="t61">your 3 answers</text>
  </g></g>
  <!-- 2 Grill, on the loop at Design -->
  <g v-click="2"><g :class="$clicks === 2 ? 'cur61' : 'done61'">
    <path d="M310 90 V115" class="c61"/>
    <rect x="222" y="62" width="176" height="28" rx="4" class="r61"/>
    <text x="310" y="82" text-anchor="middle" class="t61">decisions · glossary</text>
    <rect x="270" y="115" width="80" height="30" rx="15" class="p61"/>
    <text x="310" y="136" text-anchor="middle" class="w61">Grill</text>
  </g></g>
  <!-- 3 Implement, from Write round to the test -->
  <g v-click="3"><g :class="$clicks === 3 ? 'cur61' : 'done61'">
    <path d="M468 130 H520 A65 65 0 0 1 520 260 H446" class="k61 arc61"/>
    <path d="M641 195 H664" class="c61"/>
    <rect x="529" y="180" width="112" height="30" rx="15" class="p61"/>
    <text x="585" y="201" text-anchor="middle" class="w61">Implement</text>
    <rect x="664" y="181" width="190" height="28" rx="4" class="r61"/>
    <text x="759" y="201" text-anchor="middle" class="t61">green checks · review</text>
  </g></g>
  <!-- the test pill on the loop (drawn after the overlay so it stays on top) -->
  <rect x="378" y="248" width="66" height="24" rx="12" :style="{ fill: '#fff', stroke: $clicks === 3 ? '#543edc' : '#b4b2c6', strokeWidth: 2, transition: 'all 0.3s' }"/>
  <path d="M390 258 L394 262 L401 254" style="fill:none;stroke:#8a88a3;stroke-width:2"/>
  <text x="406" y="265" style="font-size:15px;fill:#8a88a3">test</text>
  <!-- 4 Retro, on the way back -->
  <g v-click="4"><g class="cur61">
    <path d="M376 260 H260 A65 65 0 0 1 195 195" class="k61 arc61"/>
    <path d="M273 252 L259 260 L273 268 Z" class="f61"/>
    <path d="M318 275 V300" class="c61"/>
    <rect x="278" y="245" width="80" height="30" rx="15" class="p61"/>
    <text x="318" y="266" text-anchor="middle" class="w61">Retro</text>
    <rect x="230" y="300" width="176" height="28" rx="4" class="r61"/>
    <text x="318" y="320" text-anchor="middle" class="t61">notes for next time</text>
  </g></g>
</svg>

<style>
.cur61 { --a: #543edc; --pf: #543edc; --pt: #fff; --rc: #543edc; }
.done61 { --a: #b4b2c6; --pf: #fff; --pt: #8a88a3; --rc: #080635; }
.cur61 *, .done61 * { transition: all 0.3s; }
.k61 { stroke: var(--a); stroke-width: 2.5; }
.arc61 { stroke-width: 5; fill: none; }
.done61 .arc61 { stroke-width: 3; }
.f61 { fill: var(--a); }
.c61 { stroke: var(--a); stroke-width: 1.5; stroke-dasharray: 3 3; }
.p61 { fill: var(--pf); stroke: var(--a); stroke-width: 2; }
.w61 { font-size: 16px; font-weight: 700; fill: var(--pt); }
.r61 { fill: #fff; stroke: var(--rc); stroke-width: 1.5; }
.t61 { font-size: 15px; font-weight: 700; fill: var(--rc); }
.done61 .t61 { fill: #8a88a3; font-weight: 600; }
</style>

<!--
Here's your loop: the inner loop from the first part, with four steps on it, and each step is one command in the README.

[click] Explain: the agent walks you through the new spec and your own code, then asks you three questions. It leaves three answers only you can give: if you can't answer them, you don't know your own code well enough to steer yet.

[click] Grill: the design settled by interview, as you just saw. It leaves decisions and terms in files.

[click] Implement: the agent writes code and tests together and runs make check, which runs the linter, a tool that flags sloppy code, and the tests, until everything is green. Then two reviewer agents that didn't write the code start with a clean desk and read it: one against good practice, one against the spec. Why that matters comes after the second checkpoint. It leaves green checks and a list of findings.

[click] Retro: before you close the session, the agent reads it back and suggests what to change in the instruction file, the checks or the review. It leaves a better desk, the notes for the next morning shift. In the first part, every step of the team's loop left a record someone could check without asking you. Same here: if a step leaves nothing you can check, you skipped it.
-->
