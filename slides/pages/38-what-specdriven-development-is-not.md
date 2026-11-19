---
layout: default
outline: 38
tag: 'Spec-driven development'
clicks: 5
---

# What spec-driven development is not

<svg class="dg" viewBox="0 0 860 270" style="margin-top: 1.4rem">
  <g :class="$clicks >= 5 ? 'dg-dim' : ''">
    <g v-for="(n, i) in [
      { t: ['a good spec', 'is all you need'], w: [122, 140], r: -2, u: ['the agent still', 'ignored parts'], s: 'Böckeler, 2025' },
      { t: ['more is safer'], w: [130], r: 1.5, u: ['16 criteria for', 'one small bug'], s: 'Böckeler, 2025' },
      { t: ['settled', 'practice'], w: [70, 84], r: -1, u: ['Radar: Assess'], s: 'Thoughtworks, Nov 2025' },
      { t: ['write it', 'all first'], w: [70, 66], r: 2, u: ['specify, learn, repeat'], s: 'after Farley, 2026' },
    ]" :key="i">
      <g :transform="`rotate(${n.r} ${110 + i * 214} 89)`">
        <rect :x="20 + i * 214" y="24" width="180" height="130" rx="3" style="fill: #f2f2f4; stroke: #b4b2c6; stroke-width: 1.5"/>
        <text v-for="(l, j) in n.t" :key="l" :x="110 + i * 214" :y="(n.t.length === 1 ? 96 : 82) + j * 30" text-anchor="middle" :style="{ fontSize: '21px', fontWeight: 700, fill: $clicks > i + 1 ? '#8a88a3' : '#080635', transition: 'fill 0.3s' }">{{ l }}</text>
        <g v-click="i + 1">
          <path v-for="(w, j) in n.w" :key="j" :d="`M${110 + i * 214 - w / 2 - 4} ${(n.t.length === 1 ? 90 : 76) + j * 30} H${110 + i * 214 + w / 2 + 4}`" :style="{ stroke: $clicks === i + 1 ? '#543edc' : '#b4b2c6', strokeWidth: 3.5, strokeLinecap: 'round', transition: 'stroke 0.3s' }"/>
        </g>
      </g>
      <g v-click="i + 1" text-anchor="middle">
        <text v-for="(l, j) in n.u" :key="l" :x="110 + i * 214" :y="196 + j * 22" :style="{ fontSize: '16px', fontWeight: 700, fill: $clicks === i + 1 ? '#4a4868' : '#8a88a3' }">{{ l }}</text>
        <text :x="110 + i * 214" y="244" style="font-size: 13px; fill: #8a88a3">{{ n.s }}</text>
      </g>
    </g>
  </g>
</svg>

<div v-click="5" class="text-center font-bold" style="margin-top: 0.6rem; font-size: 1.6rem; color: var(--dm-navy)">Size the spec to the change.</div>

<!--
Four things you'll hear about spec-driven development: a good spec is all you need, more is safer, it's settled practice, and you write it all first.

[click] A good spec is all you need. Böckeler tried the tools: agents ignored parts of the spec, or followed one instruction far too eagerly. A spec on its own doesn't give you control; we'll get to what does.

[click] More is safer. In the same trials, one tool turned a small bug into four user stories with 16 acceptance criteria. Colin Eberhardt at Scott Logic built the same app with spec-kit and with plain prompting. The spec route wrote several times more markdown than code, took hours of review, and a small, obvious bug still got through, one the spec had no words for. By his own estimate, prompting plus review got there much faster. A 2026 ETH Zurich study of instruction files found the same: more text costs more and doesn't buy more.

[click] Settled practice. Thoughtworks put spec-driven development at Assess on its Technology Radar in November 2025: worth exploring, not a default, with workflows they called "elaborate and opinionated". It hasn't been re-rated since, and a year later the Radar warns against AI-driven documentation sprawl.

[click] Write it all first. Writing every requirement before any code is the old way people call waterfall. Dave Farley calls software development profoundly exploratory: you specify something, learn from it, then specify something new. That's what this afternoon's checkpoints make you do.

[click] So size the spec to the change. Renaming a column needs one line. Lien's days_late needs her ticket. A small bug doesn't need 16 acceptance criteria. And whatever its size, which part of it actually checks the agent?
-->
