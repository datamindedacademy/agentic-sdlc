---
layout: default
outline: 30
tag: 'How much to hand over'
clicks: 5
source: '<a href="https://www.anthropic.com/research/AI-assistance-coding-skills">Anthropic, randomised trial</a>, Jan 2026'
---

# Cognitive debt

<svg class="dg" viewBox="0 0 860 352" style="margin-top: -0.4rem">
  <defs>
    <marker id="arr-36" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" style="fill:#543edc" /></marker>
    <marker id="arr-36n" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" style="fill:#080635" /></marker>
  </defs>
  <!-- state 01: the trade-off from the goal slide, as a grey strip -->
  <rect x="312" y="0" width="280" height="32" rx="16" style="fill:#f7f7fb; stroke:#b4b2c6; stroke-width:1.5" />
  <text x="372" y="22" text-anchor="end" style="font-size:18px; fill:#8a88a3">“you</text>
  <text x="412" y="22" text-anchor="middle" :style="{ fontSize: '18px', fontWeight: $clicks >= 1 ? 700 : 400, fill: $clicks === 1 ? '#543edc' : $clicks >= 2 ? '#080635' : '#8a88a3', transition: 'all 0.3s' }">see less</text>
  <text x="452" y="22" style="font-size:18px; fill:#8a88a3">of what it did”</text>
  <!-- 1: the name -->
  <g v-click="1">
    <path d="M412 36 V52" :marker-end="$clicks === 1 ? 'url(#arr-36)' : 'url(#arr-36n)'" :style="{ stroke: $clicks === 1 ? '#543edc' : '#080635', strokeWidth: 2.5, fill: 'none' }" />
    <text x="412" y="80" text-anchor="middle" :style="{ fontSize: '24px', fontWeight: 700, fill: $clicks === 1 ? '#543edc' : '#080635' }">cognitive debt</text>
  </g>
  <!-- 2: not new. Replaced by the study on 4 -->
  <g v-if="$clicks >= 2 && $clicks < 4">
    <rect x="70" y="108" width="140" height="82" rx="6" style="fill:#fff; stroke:#b4b2c6; stroke-width:2" />
    <path d="M86 126 H170 M86 140 H190 M98 154 H160 M98 168 H184" style="stroke:#dcdbe8; stroke-width:5; stroke-linecap:round" />
    <Glyph kind="head" :x="42" :y="126" tone="grey" />
    <Glyph kind="head" :x="42" :y="174" tone="grey" />
    <Glyph kind="head" :x="238" :y="114" tone="grey" />
    <rect x="262" y="134" width="110" height="48" rx="6" style="fill:#fff; stroke:#b4b2c6; stroke-width:2" />
    <text x="317" y="154" text-anchor="middle" style="font-size:13px; fill:#8a88a3">pull request</text>
    <path d="M305 166 L313 173 L329 160" style="stroke:#8a88a3; stroke-width:2.5; fill:none; stroke-linecap:round; stroke-linejoin:round" />
    <text x="210" y="216" text-anchor="middle" :style="{ fontSize: '16px', fontWeight: $clicks === 2 ? 700 : 400, fill: $clicks === 2 ? '#080635' : '#8a88a3' }">not new: approving isn't understanding</text>
  </g>
  <!-- 4: the study replaces the team picture; dims on 5 -->
  <g v-if="$clicks >= 4" :class="{ 'dg-dim': $clicks >= 5 }">
    <path d="M60 98 V196" style="stroke:#dcdbe8; stroke-width:2" />
    <text x="64" y="110" style="font-size:15px; font-weight:700; fill:#8a88a3">with an assistant</text>
    <rect x="60" y="117" width="150" height="24" rx="3" style="fill:#b4b2c6" />
    <text x="220" y="136" style="font-size:20px; font-weight:700; fill:#8a88a3">50%</text>
    <text x="64" y="162" style="font-size:15px; font-weight:700; fill:#543edc">by hand</text>
    <rect x="60" y="169" width="201" height="24" rx="3" style="fill:#543edc" />
    <text x="271" y="188" style="font-size:20px; font-weight:700; fill:#543edc">67%</text>
    <text x="60" y="218" style="font-size:16px; font-weight:700; fill:#080635">quiz score on a new library</text>
  </g>
  <!-- 3: before and now; grey from 4 -->
  <g v-click="3">
    <text x="540" y="100" text-anchor="middle" style="font-family:ui-monospace, Menlo, monospace; font-size:13px; letter-spacing:0.14em; fill:#8a88a3">BEFORE</text>
    <rect x="470" y="108" width="140" height="82" rx="6" style="fill:#fff; stroke-width:2" :style="{ stroke: $clicks >= 4 ? '#b4b2c6' : '#080635' }" />
    <path d="M486 124 H570 M486 136 H594" style="stroke:#dcdbe8; stroke-width:5; stroke-linecap:round" />
    <Glyph kind="head" :x="540" :y="166" :s="1.1" :tone="$clicks >= 4 ? 'grey' : 'violet'" />
    <text x="540" y="216" text-anchor="middle" :style="{ fontSize: '16px', fontWeight: 700, fill: $clicks >= 4 ? '#8a88a3' : '#080635' }">one person understood it</text>
    <text x="750" y="100" text-anchor="middle" style="font-family:ui-monospace, Menlo, monospace; font-size:13px; letter-spacing:0.14em; fill:#8a88a3">NOW</text>
    <rect x="680" y="108" width="140" height="82" rx="6" style="fill:#fff; stroke-width:2" :style="{ stroke: $clicks >= 4 ? '#b4b2c6' : '#fc6b51' }" />
    <path d="M696 124 H780 M696 136 H804" style="stroke:#dcdbe8; stroke-width:5; stroke-linecap:round" />
    <Glyph kind="slot" :x="750" :y="164" />
    <Glyph kind="agent" :x="820" :y="108" :tone="$clicks >= 4 ? 'grey' : 'violet'" />
    <text x="750" y="216" text-anchor="middle" :style="{ fontSize: '16px', fontWeight: 700, fill: $clicks >= 4 ? '#8a88a3' : '#fc6b51' }">now it can be nobody</text>
  </g>
  <!-- 5: the dark factory, and the antidote -->
  <g v-click="5">
    <rect x="110" y="252" width="640" height="58" rx="8" style="fill:#fff; stroke:#b4b2c6; stroke-width:2; stroke-dasharray:6 5" />
    <text x="136" y="288" style="font-size:20px; font-weight:700; fill:#8a88a3">dark factory</text>
    <text x="300" y="276" style="font-size:16px; fill:#8a88a3">cognitive debt matters less, with heavy engineering</text>
    <text x="300" y="298" style="font-size:16px; fill:#8a88a3">most teams aren't there</text>
    <text x="430" y="342" text-anchor="middle" style="font-size:21px; font-weight:700; fill:#080635">Either way: know what to test.</text>
  </g>
</svg>

<!--
[click] That last part has a name: cognitive debt. Margaret-Anne Storey defines it as the erosion of shared understanding across a team over time. Code that works, and that nobody holds in their head any more: what it does, why it's built that way, where the next change should go. You don't pay it on the day you hand over. You pay it the first time something breaks and nobody can say why.

[click] To be fair, this isn't new. In any team most of the code was written by someone else. Review helps spread understanding, but approving a change is not the same as understanding it. At team level, this debt always existed.

[click] What's new is how far it can go. Before, at least one person understood each line: the one who wrote it. Now, if an agent wrote it and someone skimmed and approved it, that person can be nobody.

[click] There's one careful study on this. Anthropic ran a randomised trial in January 2026 with 52 mostly junior engineers learning a new Python library. Afterwards, the group that used an AI assistant averaged 50% on a quiz about it; the group that coded by hand averaged 67%. And the assistant group was only about two minutes faster, not a significant difference. How they used it mattered: the patterns that handed the code over scored under 40%, the ones that kept asking to understand it scored 65% or more. A small study, one library, a chat assistant rather than an agent, published by the model provider itself.

[click] You'll hear that this matters less in a dark factory, Dan Shapiro's name for a setup where a ticket goes in, a finished change comes out, and nobody writes or reads the code. Maybe, but only with a lot of engineering around it, mostly tests and simulations, and Shapiro knows only a handful of people doing it, in teams of fewer than five. Most teams aren't there, and nobody in this room is. Either way the antidote is the same: knowing what to test. If you know what to test, you can check code you didn't write and don't fully hold in your head. That's the part of understanding you can't hand over. This afternoon the explain test measures exactly this debt, on your own code. So how far do teams actually hand over today?
-->
