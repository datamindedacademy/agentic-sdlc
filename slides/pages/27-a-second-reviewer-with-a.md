---
layout: default
outline: 27
tag: 'Where agents fit'
whatif: true
clicks: 5
source: '<a href="https://code.claude.com/docs/en/best-practices">Anthropic, best practices</a>'
---

# A second reviewer with a clean desk

<svg class="dg" viewBox="0 0 860 340" style="margin-top: 0.2rem">
  <!-- callback: Fatima and the pull request she read, grey, small -->
  <Glyph kind="head" tone="grey" :x="20" :y="30" />
  <text x="38" y="36" style="font-size: 14px; font-weight: 700; fill: #8a88a3">Fatima</text>
  <rect x="98" y="8" width="196" height="66" rx="5" style="fill: #fff; stroke: #b4b2c6; stroke-width: 1.5" />
  <text x="110" y="27" style="font-size: 13px; font-weight: 700; fill: #8a88a3">pull request · shared table</text>
  <g style="font-size: 13px; font-family: ui-monospace, Menlo, monospace">
    <text x="116" y="46" style="fill: #8a88a3">+ days_late</text>
    <text x="116" y="64" style="fill: #8a88a3">depot → depot_id</text>
  </g>
  <ellipse cx="179" cy="60" rx="76" ry="12" style="fill: none; stroke: #b4b2c6; stroke-width: 2" />

  <!-- 1: the author at its desk, the desk piled with what it went through -->
  <g v-click="1">
    <Glyph kind="agent" :tone="$clicks >= 2 ? 'grey' : 'violet'" :x="141" :y="108" :s="1.8" />
    <g transform="translate(0 150) scale(0.6)" style="stroke: #b4b2c6; stroke-width: 3.3">
      <path d="M50 20 H430 L470 110 H10 Z" style="fill: #f7f7fa" />
      <rect x="10" y="110" width="460" height="12" rx="2" style="fill: #e4e3ec" />
      <rect x="34" y="122" width="12" height="46" style="fill: #e4e3ec" />
      <rect x="434" y="122" width="12" height="46" style="fill: #e4e3ec" />
    </g>
    <g v-for="c in [{ t: 'failed attempts', y: 150, r: -4 }, { t: 'plans', y: 176, r: 2 }, { t: 'conversation', y: 202, r: -2 }]" :key="c.t" :transform="`rotate(${c.r} 141 ${c.y})`">
      <rect x="76" :y="c.y - 12" width="130" height="24" rx="4" :style="{ fill: $clicks >= 2 ? '#f2f2f4' : '#ece9fc', stroke: $clicks >= 2 ? '#b4b2c6' : '#543edc', strokeWidth: 1.5, transition: 'all 0.3s' }" />
      <text x="141" :y="c.y + 5" text-anchor="middle" :style="{ fontSize: '14px', fill: $clicks >= 2 ? '#8a88a3' : '#543edc', transition: 'fill 0.3s' }">{{ c.t }}</text>
    </g>
  </g>

  <!-- 2: the reviewer at a clean desk: three cards lying flat, it reads and runs, it can't edit -->
  <g v-click="2"><g :class="$clicks >= 3 ? 'dg-dim' : ''" style="transition: opacity 0.3s">
    <Glyph kind="agent" :x="441" :y="108" :s="1.8" />
    <rect x="482" y="90" width="44" height="22" rx="4" style="fill: #f2f2f4; stroke: #b4b2c6; stroke-width: 1.5" />
    <text x="504" y="106" text-anchor="middle" style="font-size: 13px; fill: #8a88a3">edit</text>
    <Glyph kind="lock" :x="530" :y="90" :s="0.8" />
    <g transform="translate(300 150) scale(0.6)" style="stroke: #b4b2c6; stroke-width: 3.3">
      <path d="M50 20 H430 L470 110 H10 Z" style="fill: #f7f7fa" />
      <rect x="10" y="110" width="460" height="12" rx="2" style="fill: #e4e3ec" />
      <rect x="34" y="122" width="12" height="46" style="fill: #e4e3ec" />
      <rect x="434" y="122" width="12" height="46" style="fill: #e4e3ec" />
    </g>
    <g v-for="(t, i) in ['ticket', 'design', 'code']" :key="t">
      <rect :x="336 + i * 75" y="174" width="66" height="30" rx="4" style="fill: #fff; stroke: #543edc; stroke-width: 1.5" />
      <text :x="369 + i * 75" y="194" text-anchor="middle" style="font-size: 14px; fill: #543edc">{{ t }}</text>
    </g>
    <rect x="330" y="264" width="222" height="28" rx="14" style="fill: #e9edff" />
    <text x="441" y="283" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #543edc">clean desk · reads and runs</text>
  </g></g>

  <!-- 3: what comes back is a list of claims -->
  <g v-click="3"><g :class="$clicks >= 5 ? 'dg-dim' : ''" style="transition: opacity 0.3s">
    <rect x="600" y="20" width="256" height="190" rx="6" style="fill: #fff; stroke: #080635; stroke-width: 2" />
    <path d="M600 48 V26 A6 6 0 0 1 606 20 H850 A6 6 0 0 1 856 26 V48 Z" style="fill: #080635" />
    <text x="616" y="39" style="font-family: ui-monospace, Menlo, monospace; font-size: 13px; letter-spacing: 0.14em; fill: #fff">REVIEW</text>
    <g :style="{ fill: $clicks >= 4 ? '#8a88a3' : '#080635', transition: 'fill 0.3s' }">
      <text x="616" y="74" style="font-size: 15px; fill: inherit">depot → depot_id breaks</text>
      <text x="616" y="94" style="font-size: 15px; fill: inherit">the finance export</text>
    </g>
    <g transform="rotate(-6 814 93)" :style="{ fill: 'none', stroke: $clicks >= 4 ? '#b4b2c6' : '#543edc', transition: 'stroke 0.3s' }">
      <rect x="792" y="80" width="44" height="26" rx="4" style="stroke-width: 2" />
      <text x="814" y="99" text-anchor="middle" :style="{ fontSize: '15px', fontWeight: 700, fill: $clicks >= 4 ? '#8a88a3' : '#543edc', stroke: 'none' }">fix</text>
    </g>
    <path d="M612 110 H844" style="stroke: #ebeaf3; stroke-width: 1.5" />
    <g v-click="4">
      <text x="616" y="134" style="font-size: 15px; fill: #080635">public holidays not handled</text>
      <text x="616" y="156" style="font-size: 14px; fill: #8a88a3">hard-code a holiday list</text>
      <path d="M614 151 H776" style="stroke: #8a88a3; stroke-width: 1.5" />
      <g transform="rotate(-3 700 186)">
        <rect x="614" y="172" width="166" height="26" rx="4" style="fill: none; stroke: #543edc; stroke-width: 2" />
        <text x="697" y="190" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #543edc">back to Decide · Lien</text>
      </g>
      <text x="600" y="236" style="font-size: 15px; font-weight: 700; fill: #080635">overreach: right gap, wrong fix</text>
    </g>
  </g></g>

  <!-- 5: a person decides -->
  <g v-click="5">
    <Glyph kind="head" :x="600" :y="296" :s="1.2" />
    <text x="620" y="302" style="font-size: 16px; font-weight: 700; fill: #543edc">a person decides what ships</text>
  </g>
</svg>

<!--
Remember Fatima circling depot to depot_id: someone who didn't write the change saw what you no longer could.

[click] The author agent is where you were before Fatima read it, only more so. Its desk is full: the whole conversation, its plans, its failed attempts. It reads the code as it meant it.

[click] So the review runs in a second agent with a clean desk: it gets the ticket, the design and the code, and nothing else. The tools call what's on the desk the context, so you'll hear this called a fresh context, or a fresh review. It can read the code and run it, but it can't edit it: a reviewer that fixes the code becomes a second author. Yes, it's often the same model, so it won't catch everything. What it doesn't share is the author's reasoning: it hasn't talked itself into this code.

[click] What comes back is a list of claims, not a verdict. Say the agent's version tidied depot to depot_id again. Finding one: that rename breaks the finance export. True, and you fix it.

[click] Finding two: public holidays aren't handled. Also true: a parcel promised just before a public holiday counts the holiday as a working day. But the suggested fix is to hard-code a list of holidays into the shared table's SQL. That's overreach: the right gap, with a confident fix that's wrong. Which holidays count, and for which depots, is a question for Lien, so it goes back to Decide. Going through the list and deciding per finding, fix it, send it back, or reject it with a reason, is called triage. Anthropic's docs put it this way: "A reviewer that's asked to find problems will always find something."

[click] The reviewer advises; a person decides what ships. So, after all of this: what got cheap, and what didn't?
-->
