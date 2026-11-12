---
layout: default
outline: 57
tag: 'Who reviews'
clicks: 3
---

# A fresh context sees what the author can't

<svg class="dg" viewBox="0 40 860 300" style="margin-top: 1.2rem">
  <defs>
    <marker id="arr-70" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>

  <!-- the author's crowded desk -->
  <g v-click="1">
    <Glyph kind="agent" :tone="$clicks >= 2 ? 'grey' : 'violet'" :x="92" :y="168" :s="2.4" />
    <text x="92" y="126" text-anchor="middle" :style="{ fontSize: '16px', fill: $clicks >= 2 ? '#8a88a3' : '#080635' }">author</text>
    <g transform="translate(30 180) scale(0.7)">
      <path d="M50 20 H430 L470 110 H10 Z" style="fill:#f7f7fa;stroke:#b4b2c6;stroke-width:2.8" />
      <rect x="10" y="110" width="460" height="12" rx="2" style="fill:#e4e3ec;stroke:#b4b2c6;stroke-width:2.8" />
      <rect x="34" y="122" width="12" height="46" style="fill:#e4e3ec;stroke:#b4b2c6;stroke-width:2.8" />
      <rect x="434" y="122" width="12" height="46" style="fill:#e4e3ec;stroke:#b4b2c6;stroke-width:2.8" />
    </g>
    <g :style="{ fill: $clicks >= 2 ? '#f2f2f4' : '#ece9fc', stroke: $clicks >= 2 ? '#b4b2c6' : '#543edc', strokeWidth: 1.5, transition: 'all 0.3s' }">
      <rect x="150" y="202" width="160" height="36" rx="5" transform="rotate(-3 230 220)"/>
      <rect x="160" y="164" width="160" height="36" rx="5" transform="rotate(4 240 182)"/>
      <rect x="146" y="126" width="160" height="36" rx="5" transform="rotate(-5 226 144)"/>
    </g>
    <g :style="{ fontSize: '16px', fill: $clicks >= 2 ? '#8a88a3' : '#080635' }">
      <text x="230" y="226" text-anchor="middle" transform="rotate(-3 230 220)" style="fill:inherit">conversation</text>
      <text x="240" y="188" text-anchor="middle" transform="rotate(4 240 182)" style="fill:inherit">plans</text>
      <text x="226" y="150" text-anchor="middle" transform="rotate(-5 226 144)" style="fill:inherit">failed attempts</text>
    </g>
  </g>

  <!-- the reviewer's almost empty desk -->
  <g v-click="2"><g :class="{ 'dg-dim': $clicks >= 3 }" style="transition: opacity 0.3s">
    <Glyph kind="agent" :x="462" :y="168" :s="2.4" />
    <text x="462" y="126" text-anchor="middle" style="font-size:16px">reviewer</text>
    <g transform="translate(400 180) scale(0.7)">
      <path d="M50 20 H430 L470 110 H10 Z" style="fill:#f7f7fa;stroke:#b4b2c6;stroke-width:2.8" />
      <rect x="10" y="110" width="460" height="12" rx="2" style="fill:#e4e3ec;stroke:#b4b2c6;stroke-width:2.8" />
      <rect x="34" y="122" width="12" height="46" style="fill:#e4e3ec;stroke:#b4b2c6;stroke-width:2.8" />
      <rect x="434" y="122" width="12" height="46" style="fill:#e4e3ec;stroke:#b4b2c6;stroke-width:2.8" />
    </g>
    <rect x="452" y="210" width="64" height="36" rx="5" style="fill:#fff;stroke:#543edc;stroke-width:1.5"/>
    <text x="484" y="234" text-anchor="middle" style="font-size:16px">spec</text>
    <rect x="526" y="210" width="72" height="36" rx="5" style="fill:#fff;stroke:#543edc;stroke-width:1.5"/>
    <text x="562" y="234" text-anchor="middle" style="font-size:16px">design</text>
    <rect x="608" y="210" width="64" height="36" rx="5" style="fill:#fff;stroke:#543edc;stroke-width:1.5"/>
    <text x="640" y="234" text-anchor="middle" style="font-size:16px">code</text>
    <rect x="398" y="306" width="340" height="30" rx="15" style="fill:#e9edff;stroke:none"/>
    <text x="568" y="326" text-anchor="middle" style="font-size:14px;fill:#543edc">fresh context · reads and runs, can’t edit</text>
  </g></g>

  <!-- the findings -->
  <g v-click="3">
    <path d="M494 140 C 544 52, 704 52, 752 106" style="stroke:#543edc;stroke-width:2;fill:none" marker-end="url(#arr-70)"/>
    <path d="M758 112 H818 L842 136 V222 H758 Z" style="fill:#fff;stroke:#543edc;stroke-width:2"/>
    <path d="M818 112 V136 H842" style="fill:none;stroke:#543edc;stroke-width:2"/>
    <rect x="770" y="156" width="58" height="7" rx="3" style="fill:#cacdf9"/>
    <rect x="770" y="174" width="46" height="7" rx="3" style="fill:#cacdf9"/>
    <rect x="770" y="192" width="54" height="7" rx="3" style="fill:#cacdf9"/>
    <text x="800" y="250" text-anchor="middle" style="font-size:17px;font-weight:700">REVIEW.md</text>
    <text x="800" y="276" text-anchor="middle" style="font-size:14px;fill:#8a88a3">also runs it on</text>
    <text x="800" y="294" text-anchor="middle" style="font-size:14px;fill:#8a88a3">a real database</text>
  </g>
</svg>

<!--
Who tastes best? A cook who wasn't at the stove. The one who made the sauce has tasted it all evening and stopped noticing the salt. Earlier you saw an agent reviewer as an extra reader next to a person. Today it's yours.

[click] The author agent is in the same spot as that cook. Its desk is full: the whole conversation, its plans, its failed attempts. It reads the code as it meant it.

[click] So the review runs in a second agent with a clean desk. The tools call that desk the context, so a clean desk is a fresh context. You'll see that word in the README. It gets the spec, the design notes and the code, nothing else. That's what the reviewers at the end of implement already are. It can read and run things, but it can't edit them, because a reviewer that fixes the code becomes a second author, grading its own work. Yes, it's the same model, so it won't catch every blind spot. What it doesn't share is the author's reasoning: it hasn't talked itself into this code. That's the why I promised when we walked through your loop.

[click] So why a second review? The review at the end of implement reads the code and answers in the chat. The fresh-review command does more: it also runs your tool on a real database, and writes what it finds to REVIEW.md. Either way you end up with a list of findings. What do you do with it?
-->
