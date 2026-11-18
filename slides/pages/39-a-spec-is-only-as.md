---
layout: default
outline: 39
tag: 'Spec-driven development'
whatif: true
clicks: 4
source: '<a href="https://martinfowler.com/bliki/GivenWhenThen.html">Given When Then: Fowler, 2013</a>'
---

# Lien's ticket, split in two

<svg class="dg" viewBox="0 0 860 328" style="margin-top: 0">
  <defs>
    <marker id="arr-33" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" style="fill: #b4b2c6"/></marker>
  </defs>
  <g>
    <!-- Lien's ticket, grey (callback); on click 1 it tears: the prose part keeps a zigzag bottom edge -->
    <rect x="40" y="2" width="320" height="200" rx="6" :style="{ fill: '#fff', stroke: '#b4b2c6', strokeWidth: 2, opacity: $clicks >= 1 ? 0 : 1, transition: 'opacity 0.4s' }"/>
    <path d="M40 8 A6 6 0 0 1 46 2 H354 A6 6 0 0 1 360 8 V172 L350 165 L340 172 L330 165 L320 172 L310 165 L300 172 L290 165 L280 172 L270 165 L260 172 L250 165 L240 172 L230 165 L220 172 L210 165 L200 172 L190 165 L180 172 L170 165 L160 172 L150 165 L140 172 L130 165 L120 172 L110 165 L100 172 L90 165 L80 172 L70 165 L60 172 L50 165 L40 172 Z" :style="{ fill: '#fff', stroke: '#b4b2c6', strokeWidth: 2, strokeLinejoin: 'round', opacity: $clicks >= 1 ? 1 : 0, transition: 'opacity 0.4s' }"/>
    <text x="62" y="30" style="font-family: ui-monospace, Menlo, monospace; font-size: 14px; letter-spacing: 0.14em; fill: #8a88a3">TICKET</text>
    <path d="M40 44 H360" style="stroke: #b4b2c6; stroke-width: 1.5; stroke-dasharray: 4 4"/>
    <text v-for="(l, i) in ['Goal: working days late', 'Context: delivery table', 'Keep: existing columns']" :key="l" x="62" :y="72 + i * 28" style="font-size: 17px; fill: #8a88a3">{{ l }}</text>
    <g :style="{ transform: $clicks >= 1 ? 'translate(0px, -28px)' : 'none', transition: 'transform 0.6s' }">
      <text x="62" y="184" style="font-size: 17px; fill: #8a88a3">Leave out: cancelled</text>
    </g>
    <g v-click="1">
      <path d="M360 86 H384" style="stroke: #b4b2c6; stroke-width: 1.5"/>
      <text x="392" y="92" style="font-size: 18px; font-weight: 700; fill: #8a88a3">prose: the what and the why</text>
    </g>
    <!-- 1: the done-when line tears off as a strip with the matching edge; 2: the strip gives way to the table -->
    <g :style="{ opacity: $clicks === 1 ? 1 : 0, transition: 'opacity 0.4s' }">
      <path d="M55 192 L65 185 L75 192 L85 185 L95 192 L105 185 L115 192 L125 185 L135 192 L145 185 L155 192 L165 185 L175 192 L185 185 L195 192 L205 185 L215 192 L225 185 L235 192 L245 185 L255 192 L265 185 L275 192 L285 185 L295 192 L305 185 L315 192 L325 185 L335 192 L345 185 L355 192 L365 185 L375 192 V228 H55 Z" style="fill: #fff; stroke: #543edc; stroke-width: 2; stroke-linejoin: round"/>
      <path d="M366 164 C 394 166 400 184 388 200" style="fill: none; stroke: #b4b2c6; stroke-width: 2; stroke-dasharray: 2 5; stroke-linecap: round" marker-end="url(#arr-33)"/>
    </g>
    <g :style="{ transform: $clicks >= 1 ? 'translate(15px, 60px)' : 'none', opacity: $clicks >= 2 ? 0 : 1, transition: 'transform 0.6s, opacity 0.3s' }">
      <text x="62" y="156" :style="{ fontSize: '17px', fontWeight: $clicks === 1 ? 700 : 400, fill: $clicks === 1 ? '#543edc' : '#8a88a3' }">Done when: Fri → Mon shows 1</text>
    </g>
    <!-- 3: a person owns the examples -->
    <g v-click="3">
      <Glyph kind="head" :x="440" :y="268" :s="1.4" :tone="$clicks === 3 ? 'violet' : 'grey'" />
      <text x="440" y="302" text-anchor="middle" style="font-size: 13px; fill: #8a88a3">Lien</text>
      <text x="466" y="274" :style="{ fontSize: '17px', fontWeight: 700, fill: $clicks === 3 ? '#543edc' : '#8a88a3', transition: 'fill 0.3s' }">a person owns them</text>
    </g>
    <!-- 4: the hook gate from the Check station, grey, same pieces and words: gate bar, padlock, two-line label, and a small copy of the sticky note against the gate -->
    <g v-click="4">
      <rect x="392" y="186" width="12" height="98" rx="5" style="fill: #b4b2c6"/>
      <g>
        <path d="M40 324 H104" style="stroke: #b4b2c6; stroke-width: 2"/>
        <g transform="rotate(-4 64 304)">
          <rect x="42" y="290" width="44" height="28" rx="2" style="fill: #f2f2f4; stroke: #b4b2c6; stroke-width: 1.5"/>
          <path d="M50 300 H78 M50 309 H72" style="stroke: #b4b2c6; stroke-width: 2.5; stroke-linecap: round"/>
        </g>
        <rect x="92" y="290" width="8" height="34" rx="3" style="fill: #b4b2c6"/>
      </g>
      <text x="116" y="304" style="font-size: 15px; font-weight: 700; fill: #8a88a3">hook: tests run when it stops</text>
      <text x="116" y="322" style="font-size: 15px; font-weight: 700; fill: #8a88a3">· edits to the examples refused</text>
      <text x="424" y="322" style="font-size: 17px; font-weight: 700; fill: #543edc">where the agent can't change them</text>
    </g>
  </g>
  <!-- 2: examples that run -->
  <g v-click="2">
    <rect x="40" y="190" width="340" height="90" rx="5" :style="{ fill: '#fff', stroke: $clicks === 2 ? '#543edc' : '#080635', strokeWidth: 2, transition: 'stroke 0.3s' }"/>
    <path d="M40 220 H380 M40 250 H380 M116 190 V280" style="stroke: #d9d3f8; stroke-width: 1.5"/>
    <text v-for="(l, i) in ['Given', 'When', 'Then']" :key="l" x="54" :y="211 + i * 30" :style="{ fontFamily: 'ui-monospace, Menlo, monospace', fontSize: '15px', fontWeight: 700, fill: $clicks === 2 ? '#543edc' : '#080635' }">{{ l }}</text>
    <text v-for="(l, i) in ['promised Fri, delivered Mon', 'days_late runs', '1']" :key="l" x="130" :y="211 + i * 30" :style="{ fontSize: '16px', fontWeight: i === 2 ? 700 : 400, fill: '#080635' }">{{ l }}</text>
    <text x="424" y="214" :style="{ fontSize: '17px', fontWeight: 700, fill: $clicks === 2 ? '#543edc' : '#8a88a3', transition: 'fill 0.3s' }">examples that run</text>
  </g>
  <!-- 4: the padlock at the table's corner, grey, drawn over the table -->
  <g v-click="4">
    <Glyph kind="lock" :x="40" :y="190" tone="grey" />
  </g>
</svg>

<!--
Here's our view; it's an opinion, not a study. Take Lien's ticket.

[click] Split it in two. The top half, the goal, the context, what to keep, what to leave out, stays prose: the what and the why, for people and the agent to read.

[click] The done-when line becomes examples that run: given a parcel promised on Friday and delivered on Monday, when days_late runs, then it shows 1. Given, when, then is a format Martin Fowler describes for writing a behaviour as an example: the state before, the thing that happens, what you expect after. Dave Farley calls these executable specifications, "tests, if you like, that both specify what we want and also verify that we got it." Leave out cancelled could become a second example the same way.

[click] A person owns those examples: Lien decides what right means, not the agent. You saw that at the Check station: a test nobody specified won't exist, and the examples belong to a person.

[click] And they run where the agent can't change them: the hook from earlier runs them every time the agent stops, and refuses edits to the examples. Nothing new here; it joins two things you saw at Check into one spec. Our own summary: executable by the agent, not alterable by it. So where does each half move a change?
-->
