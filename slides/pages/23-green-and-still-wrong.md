---
layout: default
outline: 23
tag: 'Where agents fit'
whatif: true
clicks: 3
---

# Green, and still wrong

<svg class="dg" viewBox="0 0 860 330" style="margin-top: 0.6rem">
  <defs>
    <marker id="arr-23c" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#fc6b51"/></marker>
    <marker id="arr-23n" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
    <pattern id="hatch-23" patternUnits="userSpaceOnUse" width="10" height="10" patternTransform="rotate(45)"><rect width="10" height="10" fill="#f7f7fa"/><path d="M0 0 V10" style="stroke: #dedde8; stroke-width: 4"/></pattern>
  </defs>

  <!-- the agent writes the code and the test that grades it -->
  <Glyph kind="agent" :x="52" :y="150" :s="2.2" />
  <path d="M84 136 L116 92 M84 164 L116 186" style="stroke: #b4b2c6; stroke-width: 2" />
  <rect x="120" y="54" width="240" height="64" rx="6" style="fill: #fff; stroke: #080635; stroke-width: 2" />
  <text x="134" y="72" style="font-family: ui-monospace, Menlo, monospace; font-size: 12px; letter-spacing: 0.14em; fill: #8a88a3">CODE</text>
  <text x="296" y="100" text-anchor="end" style="font-size: 18px; font-weight: 700; font-family: ui-monospace, Menlo, monospace">Fri → Mon =</text>
  <text x="318" y="100" text-anchor="middle" :style="{ fontSize: '18px', fontWeight: 700, fontFamily: 'ui-monospace, Menlo, monospace', fill: $clicks >= 1 ? '#fc6b51' : '#080635' }">3</text>
  <circle v-if="$clicks >= 1" cx="318" cy="94" r="15" style="fill: none; stroke: #fc6b51; stroke-width: 2.5" />
  <g :class="$clicks >= 3 ? 'dg-dim' : ''">
    <rect x="120" y="164" width="240" height="64" rx="6" style="fill: #fff; stroke: #080635; stroke-width: 2" />
    <text x="134" y="182" style="font-family: ui-monospace, Menlo, monospace; font-size: 12px; letter-spacing: 0.14em; fill: #8a88a3">TEST</text>
    <text x="134" y="210" style="font-size: 18px; font-weight: 700; font-family: ui-monospace, Menlo, monospace">expects <tspan :style="{ fill: $clicks >= 2 ? '#fc6b51' : '#080635' }">3</tspan></text>
    <circle cx="326" cy="200" r="15" style="fill: #8fdb3d" />
    <path d="M319 200 L324 205 L333 195" style="fill: none; stroke: #080635; stroke-width: 2.5" />
  </g>

  <!-- 01: one parcel, in grey -->
  <g v-if="$clicks === 0">
    <rect x="440" y="104" width="320" height="76" rx="6" style="fill: #f7f7fa; stroke: #b4b2c6; stroke-width: 2" />
    <text x="600" y="134" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #8a88a3">one parcel</text>
    <text x="600" y="162" text-anchor="middle" style="font-size: 16px; fill: #8a88a3">promised Fri · delivered Mon</text>
  </g>

  <!-- 1: the week from slide 5: three calendar days against Lien's one working day -->
  <g v-if="$clicks === 1 || $clicks === 2" :class="$clicks === 2 ? 'dg-dim' : ''" transform="translate(408 26) scale(0.85)">
    <g v-for="(d, i) in ['Fri', 'Sat', 'Sun', 'Mon']" :key="d">
      <rect :x="20 + i * 130" y="90" width="122" height="100" rx="6" :style="{ fill: i === 1 || i === 2 ? 'url(#hatch-23)' : '#fff', stroke: i === 1 || i === 2 ? '#b4b2c6' : '#080635', strokeWidth: 2 }" />
      <text :x="81 + i * 130" y="126" text-anchor="middle" :style="{ fontSize: '22px', fontWeight: 700, fill: i === 1 || i === 2 ? '#8a88a3' : '#080635' }">{{ d }}</text>
    </g>
    <path v-for="i in 3" :key="'h' + i" :d="`M${81 + (i - 1) * 130} 86 Q${146 + (i - 1) * 130} 40 ${207 + (i - 1) * 130} 84`" style="fill: none; stroke: #fc6b51; stroke-width: 2.5" marker-end="url(#arr-23c)" />
    <text x="276" y="22" text-anchor="middle" style="font-size: 22px; font-weight: 700; fill: #fc6b51">agent: 3</text>
    <path d="M81 194 C 91 246, 461 246, 469 198" style="fill: none; stroke: #080635; stroke-width: 2.5" marker-end="url(#arr-23n)" />
    <text x="276" y="272" text-anchor="middle" style="font-size: 22px; font-weight: 700">Lien’s ticket: 1</text>
  </g>

  <!-- 2: the same author wrote both -->
  <g v-click="2">
    <text x="120" y="268" :style="{ fontSize: '18px', fontWeight: 700, fill: $clicks === 2 ? '#543edc' : '#8a88a3', transition: 'fill 0.3s' }">same author, same blind spot</text>
  </g>

  <!-- 3: Lien's done-when line, written by a person, run on the agent's code -->
  <g v-click="3">
    <text x="610" y="60" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #543edc">a check it didn’t write</text>
    <rect x="430" y="72" width="360" height="56" rx="6" style="fill: #080635" />
    <text x="610" y="106" text-anchor="middle" style="font-size: 18px; font-weight: 700; fill: #fff">Done when: Fri → Mon shows 1</text>
    <path d="M428 94 H370" style="stroke: #080635; stroke-width: 2.5" marker-end="url(#arr-23n)" />
    <path d="M374 142 L386 154 M386 142 L374 154" style="stroke: #fc6b51; stroke-width: 3; stroke-linecap: round" />
    <text x="396" y="155" style="font-size: 18px; font-weight: 700; fill: #fc6b51">fails: shows 3</text>
  </g>
</svg>

<!--
Back to Lien's change. Say an agent took it without the ticket, just "add days_late". It writes the code, Friday to Monday comes out as 3, and it writes a test that expects 3. Green.

[click] Put that parcel on the week from this morning. The agent counted every day: three. Lien's ticket says working days: one. Its Monday report would look just as plausible, same columns, every parcel that crosses a weekend off by two. In data, wrong output looks like right output.

[click] And the test didn't catch it, because the same author wrote both. It counted calendar days, so its test checks calendar days, and passes. Same author, same blind spot. A 2026 study saw the same thing: tests written from the code tend to confirm the code, bugs included. The revert doesn't help here: undo this code and its test goes red, exactly as it should. It's a real test of the wrong rule.

[click] For that you need a check the agent didn't write: the done-when line on Lien's ticket, Friday to Monday shows 1, written by a person. Run it on the agent's code and it fails: it shows 3. That's why the ticket came first. And it only worked because Lien had written that line down. What about a case nobody wrote down?
-->
