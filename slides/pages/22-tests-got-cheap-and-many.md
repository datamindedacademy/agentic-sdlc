---
layout: default
outline: 22
tag: 'Where agents fit'
whatif: true
clicks: 4
source: '<a href="https://simonwillison.net/2025/Dec/18/code-proven-to-work/">Willison, 2025</a>'
---

# Tests got cheap, and many can't fail

<svg class="dg" viewBox="0 0 860 345" style="margin-top: 0.2rem">
  <defs>
    <marker id="arr-22" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>

  <!-- the list of tests; dims on click 4 -->
  <g :class="$clicks >= 4 ? 'dg-dim' : ''" style="transition: opacity 0.3s">
    <rect x="130" y="76" width="310" rx="6" :style="{ height: ($clicks >= 1 ? 242 : 96) + 'px', fill: '#fff', stroke: '#080635', strokeWidth: 2, transition: 'height 0.9s ease-out' }" />
    <text x="148" y="100" style="font-family: ui-monospace, Menlo, monospace; font-size: 13px; letter-spacing: 0.14em; fill: #080635">TESTS</text>
    <g v-for="(t, i) in [
        { l: 'never below zero', c: 0 }, { l: 'Fri → Mon shows 1', c: 0 },
        { l: 'same-day shows 0', c: 1 }, { l: 'missing date: no error', c: 1 }, { l: 'returns a number', c: 1 }, { l: 'expected = days_late(row)', c: 1 },
      ]" :key="i" :style="{ opacity: $clicks >= t.c ? 1 : 0, transition: `opacity 0.3s ${t.c ? 0.4 + (i - 2) * 0.2 : 0}s` }">
      <!-- the tick; Lien's done-when line turns into a coral cross on the revert -->
      <g v-if="i === 1 && $clicks >= 3">
        <circle cx="154" :cy="120 + i * 30" r="9" style="fill: #fc6b51" />
        <path :d="`M150 ${116 + i * 30} L158 ${124 + i * 30} M158 ${116 + i * 30} L150 ${124 + i * 30}`" style="fill: none; stroke: #fff; stroke-width: 2.2; stroke-linecap: round" />
      </g>
      <g v-else>
        <circle cx="154" :cy="120 + i * 30" r="9" style="fill: #8fdb3d" />
        <path :d="`M150 ${120 + i * 30} L153 ${123 + i * 30} L159 ${116 + i * 30}`" style="fill: none; stroke: #080635; stroke-width: 2" />
      </g>
      <text x="172" :y="126 + i * 30" :style="{ fontSize: '16px', fontWeight: 700, fill: t.c && $clicks === 1 ? '#543edc' : '#080635', fontFamily: i === 5 ? 'ui-monospace, Menlo, monospace' : 'inherit' }">{{ t.l }}</text>
    </g>
    <text x="172" y="304" :style="{ fontSize: '15px', fontStyle: 'italic', fill: $clicks === 1 ? '#543edc' : '#8a88a3', opacity: $clicks >= 1 ? 1 : 0, transition: 'opacity 0.3s 1.3s' }">… and dozens more</text>
  </g>

  <!-- 1: the agent writes them -->
  <g v-click="1">
    <g :class="$clicks >= 4 ? 'dg-dim' : ''" style="transition: opacity 0.3s">
      <Glyph kind="agent" :x="44" :y="216" :s="1.8" :tone="$clicks === 1 ? 'violet' : 'grey'" />
      <path d="M74 216 H124" :style="{ stroke: $clicks === 1 ? '#543edc' : '#b4b2c6', strokeWidth: 2 }" marker-end="url(#arr-22)" />
      <text x="99" y="204" text-anchor="middle" :style="{ fontSize: '15px', fill: $clicks === 1 ? '#543edc' : '#8a88a3' }">writes</text>
    </g>
  </g>

  <!-- 2: revert: there was no days_late before, so a placeholder that returns 0 goes back in -->
  <g v-click="2">
    <g :class="$clicks >= 4 ? 'dg-dim' : ''" style="transition: opacity 0.3s">
      <rect x="130" y="18" width="140" height="38" rx="5" style="fill: #fff; stroke: #080635; stroke-width: 2" />
      <text x="200" y="43" text-anchor="middle" style="font-size: 15px; font-weight: 700">working days</text>
      <path d="M272 30 Q 306 2, 340 30" :style="{ fill: 'none', stroke: $clicks === 2 ? '#543edc' : '#b4b2c6', strokeWidth: 2.5 }" marker-end="url(#arr-22)" />
      <text x="306" y="58" text-anchor="middle" :style="{ fontSize: '15px', fontWeight: 700, fill: $clicks === 2 ? '#543edc' : '#8a88a3' }">revert</text>
      <rect x="344" y="18" width="210" height="38" rx="5" style="fill: #f2f2f4; stroke: #b4b2c6; stroke-width: 2" />
      <text x="449" y="43" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #8a88a3">placeholder · returns 0</text>
    </g>
  </g>

  <!-- 3: every test re-runs on the placeholder -->
  <g v-click="3">
    <g :class="$clicks >= 4 ? 'dg-dim' : ''" style="transition: opacity 0.3s">
      <rect v-for="i in [4, 5]" :key="'o' + i" x="140" :y="104 + i * 30" width="292" height="28" rx="4" style="fill: none; stroke: #fc6b51; stroke-width: 1.5" />
      <path d="M438 226 H446 V280 H438" style="fill: none; stroke: #fc6b51; stroke-width: 2" />
      <text x="456" y="248" style="font-size: 16px; font-weight: 700; fill: #fc6b51">passes for</text>
      <text x="456" y="270" style="font-size: 16px; font-weight: 700; fill: #fc6b51">any code</text>
      <text x="330" y="156" style="font-size: 16px; font-weight: 700; fill: #fc6b51">shows 0</text>
      <text x="130" y="338" style="font-size: 13px; fill: #8a88a3">illustrative</text>
    </g>
  </g>

  <!-- 1: our own run, cut down, not reworded; dims on click 2, gives way to the test card on click 4 -->
  <g v-click="1">
    <g v-if="$clicks < 4" :class="$clicks >= 2 ? 'dg-dim' : ''">
      <rect x="616" y="96" width="234" height="122" rx="6" style="fill: #080635" />
      <g style="font-family: ui-monospace, Menlo, monospace; font-size: 13px">
        <text x="630" y="120" style="fill: #fff">before: 2 tests</text>
        <text x="630" y="142" style="fill: #fff">● Edit test_days_late.py</text>
        <text x="630" y="162" style="fill: #8fdb3d">+ 12 cases</text>
        <text x="630" y="184" style="fill: #fff">$ uvx pytest -q</text>
        <text x="630" y="204" style="fill: #8fdb3d">14 passed in 0.01s</text>
      </g>
      <text x="616" y="238" style="font-size: 12px; fill: #8a88a3">Our run of a coding agent on a toy</text>
      <text x="616" y="254" style="font-size: 12px; fill: #8a88a3">days_late, Nov 2026</text>
    </g>
  </g>

  <!-- 4: the test card, drawn for the first time -->
  <g v-click="4">
    <rect x="546" y="90" width="312" height="214" rx="8" style="fill: #fff; stroke: #080635; stroke-width: 2" />
    <text x="566" y="124" style="font-size: 18px; font-weight: 700; fill: #543edc">Could this test ever fail?</text>
    <path d="M546 142 H858" style="stroke: #b4b2c6; stroke-width: 1.5" />
    <g v-for="(r, i) in ['Expected value copied from the code?', 'Ever seen it red?', 'Repeats the code’s logic?', 'Fails when the rule changes?']" :key="r">
      <rect x="566" :y="160 + i * 36" width="12" height="12" rx="2" style="fill: none; stroke: #080635; stroke-width: 1.5" />
      <text x="586" :y="171 + i * 36" style="font-size: 14px; fill: #080635">{{ r }}</text>
    </g>
  </g>
</svg>

<!--
Check. Here something really changed: writing tests got cheap too. Remember Lien's two tests: days_late is never below zero, and Friday to Monday shows 1. Lien decided what they check, the team wrote them by hand, and each one took some thought.

[click] Ask an agent for tests and you get dozens, in a minute: a same-day delivery, a missing delivery date, a check that the answer is a number. The terminal on the right is our own run of a coding agent on a toy days_late: it added twelve cases in one edit, and all fourteen tests passed the first time. It never saw one fail. And a test you've never seen fail may check nothing.

[click] Here's a cheap way to find out. This one isn't from our run; it's from Simon Willison: "That test should fail if you revert the implementation." To revert is to undo the change. There was no days_late before, so put back a placeholder that returns 0 for every parcel, and run every test again.

[click] Say we do that with these tests; the outcome is drawn to show the idea, not taken from our run. Most of them stay green. Two of them pass for any code: one checks that days_late is a number, one works out its expected value by calling days_late itself. Never below zero stays green, fairly: zero isn't below zero, and it still caught Tuesday's minus four hundred. Only Lien's done-when line goes red: Friday to Monday shows 0. That one is worth keeping.

[click] So when an agent hands you tests, ask four things about each one. Is the expected value copied from the code? Have you ever seen it red? Does it repeat the code's logic? Would it fail if the rule changed? We'll call this the test card, and it comes back this afternoon. The revert catches tests that check nothing. What about a test that checks the wrong thing?
-->
