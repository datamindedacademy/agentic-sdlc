---
layout: default
outline: 6
tag: 'What a change needs'
whatif: true
clicks: 4
source: '<a href="https://learn.chatgpt.com/guides/best-practices">OpenAI, best practices</a>'
---

# Decide: what does late mean?

<svg class="dg" viewBox="0 0 860 330" style="margin-top: 0.2rem">
  <!-- Lien and you -->
  <Glyph kind="head" :x="130" :y="104" :s="1.6" tone="grey" />
  <text x="130" y="144" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #8a88a3">Lien</text>
  <Glyph kind="head" :x="130" :y="200" :s="1.6" tone="grey" />
  <text x="130" y="240" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #8a88a3">you</text>
  <!-- the ticket -->
  <rect x="220" y="14" width="480" height="266" rx="6" style="fill: #fff; stroke: #080635; stroke-width: 2"/>
  <text x="246" y="44" style="font-family: ui-monospace, Menlo, monospace; font-size: 14px; letter-spacing: 0.14em; fill: #543edc">TICKET</text>
  <path d="M220 60 H700" style="stroke: #b4b2c6; stroke-width: 1.5; stroke-dasharray: 4 4"/>
  <g v-for="(l, i) in [['Goal:', 'working days late'], ['Context:', 'delivery table'], ['Keep:', 'existing columns'], ['Done when:', 'Fri → Mon shows 1']]" :key="l[0]">
    <g v-click="i + 1">
      <text x="246" :y="106 + i * 46" :style="{ fontSize: '22px', fill: $clicks === i + 1 ? '#543edc' : '#080635', transition: 'fill 0.3s' }"><tspan style="font-weight: 700">{{ l[0] }}</tspan> {{ l[1] }}</text>
    </g>
  </g>
  <g v-click="4">
    <text x="460" y="318" text-anchor="middle" style="font-size: 16px; fill: var(--dm-muted)">Cost: ten minutes</text>
  </g>
</svg>

<!--
Before anyone writes a line of SQL, the first step is to decide what we want, and what done means. Lien and you sit down for ten minutes and write it on a ticket: a short written request that says what to build and when it's done. Keep these four lines in mind: OpenAI's own guide for its coding agent asks for the same four things in a task brief, so later today this is also how you brief an agent.

[click] The goal: working days late, so she sees which depots slip and can move vans to them. Working days, because a depot doesn't deliver at the weekend, so the weekend shouldn't count against it. That's days_late: one new column.

[click] The context: the delivery table, which holds the promised date and the delivery date.

[click] What to keep: the existing columns, because three readers depend on them.

[click] And the line that matters most: done when a parcel promised on Friday and delivered on Monday shows 1. This step is called decide. Picture a kitchen, because we'll stay in it all day: this is the order ticket. "Chocolate cake" gets you a cake; "chocolate, no nuts, for twelve, by Saturday" gets you the cake you wanted. The cost: a ten-minute conversation. So now we know what late means. Where does that rule live?
-->
