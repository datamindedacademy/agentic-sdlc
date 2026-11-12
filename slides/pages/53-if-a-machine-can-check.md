---
layout: default
outline: 53
tag: 'Who checks the checker'
clicks: 4
source: '<a href="https://martinfowler.com/articles/harness-engineering.html">Birgitta Böckeler, harness engineering for coding agent users, martinfowler.com, 2026</a>'
---

# If a machine can check it, make it a gate

<div v-if="$clicks < 4">
<svg class="dg" viewBox="0 0 860 330" style="margin-top: 0.2rem">
  <defs>
    <marker id="arr-66" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>

  <!-- the path -->
  <path d="M40 190 H820" style="stroke:#b4b2c6;stroke-width:3" />
  <path d="M816 182 L830 190 L816 198 Z" style="fill:#b4b2c6" />

  <!-- the sticky note from the CI slide, same geometry, grey; relabelled on click 1 -->
  <g transform="rotate(-4 200 70)">
    <rect x="110" y="16" width="170" height="100" rx="3" :style="{ fill: '#f2f2f4', stroke: $clicks === 1 ? '#543edc' : '#b4b2c6', strokeWidth: 1.5, transition: 'stroke 0.3s' }" />
    <g :style="{ opacity: $clicks >= 1 ? 0 : 1, transition: 'opacity 0.3s' }">
      <text x="195" y="60" text-anchor="middle" style="font-size:18px;fill:#8a88a3">please run</text>
      <text x="195" y="84" text-anchor="middle" style="font-size:18px;fill:#8a88a3">the tests</text>
    </g>
    <g :style="{ opacity: $clicks >= 1 ? 1 : 0, transition: 'opacity 0.3s' }">
      <text x="195" y="58" text-anchor="middle" :style="{ fontSize: '18px', fontWeight: 700, fill: $clicks === 1 ? '#543edc' : '#8a88a3' }">AGENTS.md:</text>
      <text x="195" y="84" text-anchor="middle" :style="{ fontSize: '18px', fill: $clicks === 1 ? '#543edc' : '#8a88a3' }">run the tests</text>
    </g>
  </g>

  <!-- the gate from the CI slide, same bar and label: grey, navy on click 2, the bar lifts on click 3 -->
  <g class="gate-bar" :style="{ transform: $clicks >= 3 ? 'rotate(-90deg)' : 'none', transitionDelay: $clicks >= 3 ? '0.9s' : '0s' }">
    <rect x="464" y="146" width="14" height="88" rx="5" :style="{ fill: $clicks >= 2 ? '#080635' : '#b4b2c6', transition: 'fill 0.4s' }" />
  </g>
  <text x="471" y="132" text-anchor="middle" :style="{ fontSize: '20px', fontWeight: 700, fill: '#8a88a3', opacity: $clicks >= 2 ? 0 : 1, transition: 'opacity 0.3s' }">CI</text>
  <g :style="{ opacity: $clicks >= 2 ? 1 : 0, transition: 'opacity 0.3s' }">
    <text x="471" y="132" text-anchor="middle" style="font-size:20px;font-weight:700;font-family:ui-monospace,Menlo,monospace;fill:#080635">make check</text>
    <text x="490" y="228" style="font-size:16px;fill:#4a4868">lint + tests</text>
    <!-- status badge: red cross, then green tick once the agent has fixed it -->
    <g transform="translate(552 120)">
      <circle r="11" :style="{ fill: $clicks >= 3 ? '#8fdb3d' : '#fc6b51', transition: 'fill 0.4s', transitionDelay: $clicks >= 3 ? '0.9s' : '0s' }" />
      <path v-if="$clicks < 3" d="M-4 -4 L4 4 M4 -4 L-4 4" style="fill:none;stroke:#fff;stroke-width:2.5;stroke-linecap:round" />
      <path v-else d="M-5 0 L-1.5 4 L5 -4" style="fill:none;stroke:#fff;stroke-width:2.5;stroke-linecap:round;stroke-linejoin:round" />
    </g>
  </g>

  <!-- click 3: reads, fixes, tries again -->
  <g v-click="3">
    <Glyph kind="agent" tone="grey" :x="420" :y="166" :s="1.8" />
    <path d="M471 240 C 471 300, 420 300, 420 196" style="fill:none;stroke:#543edc;stroke-width:3" marker-end="url(#arr-66)" />
    <text x="446" y="322" text-anchor="middle" style="font-size:18px;font-weight:700;fill:#543edc">reads, fixes, tries again</text>
  </g>

  <!-- the agent: appears on click 1, walks past the note, stops at the gate, passes -->
  <g v-click="1">
    <g class="walker" :style="{ transform: `translate(${$clicks >= 3 ? 730 : $clicks >= 2 ? 420 : $clicks >= 1 ? 330 : 90}px, 166px)`, transitionDelay: $clicks >= 3 ? '1.3s' : '0s' }">
      <Glyph kind="agent" :s="1.8" />
    </g>
  </g>
</svg>
</div>
<div v-else style="width: 84%; margin: 1.4rem auto 0; font-size: 1.15rem">
  <Checklist :show="4" :active="[2]" />
</div>

<style>
.gate-bar { transform-box: fill-box; transform-origin: 50% 0; transition: transform 0.6s; }
.walker { transition: transform 1s ease-in-out; }
</style>

<!--
Remember the sticky note and the gate from the first part: a rule on a wiki page is a suggestion, and a check that blocks is a gate.

[click] For an agent, the sticky note is a line in AGENTS.md: "run the tests before you say done". It follows that most of the time, and "most of the time" is what a suggestion means.

[click] The gate is a check that must pass before the work moves on. In your repo that's make check: lint, which catches style slips and obvious errors, and your own tests, the same ones CI runs on every pull request. Red means the work stops there.

[click] And here's what changes with an agent: when the gate is red, the agent reads the failure, fixes it and tries again, before you even look. Notice the gate runs tests the agent wrote. So a gate doesn't make the tests better. It makes sure they run every time, and that "done" isn't the agent's word. It can't stop the agent editing a test until it's green; that's why the undo stays yours, and why a later part is about a reviewer. Birgitta Böckeler calls checks like tests and linters the "deterministic and fast" kind: they give the same answer every time, so the agent can't talk its way past them. No plate leaves the kitchen without crossing the pass.

[click] That's the second question on the hand-over checklist from the first part: can a machine check done? If it can, make it a gate. Which raises the question: in data, what can a machine check?
-->
