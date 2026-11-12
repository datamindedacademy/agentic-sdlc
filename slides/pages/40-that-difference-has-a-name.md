---
layout: default
outline: 40
clicks: 3
tag: 'Easy to change'
practice: true
source: '<a href="https://arxiv.org/pdf/2603.24755">SlopCodeBench, 2026</a> · Our dry run, Nov 2026, one run each'
---

# That difference has a name

<svg class="dg mt-6" viewBox="0 0 860 360">
  <text x="430" y="24" text-anchor="middle" style="font-family:ui-monospace,Menlo,monospace;font-size:14px;letter-spacing:0.14em;fill:#543edc">EROSION</text>
  <text x="430" y="58" text-anchor="middle" style="font-size:22px;font-weight:700">share of the code in tangled functions</text>
  <rect x="60" y="200" width="740" height="14" rx="7" style="fill:#e4e3ec"/>
  <path d="M60 188 V226 M800 188 V226" style="stroke:#080635;stroke-width:2"/>
  <text x="60" y="256" text-anchor="middle" style="font-size:22px;font-weight:700">0 none</text>
  <text x="800" y="256" text-anchor="middle" style="font-size:22px;font-weight:700">1 all</text>
  <text x="60" y="300" style="font-size:16px;fill:#8a88a3">← lower is better</text>
  <g v-click="1">
    <circle cx="666.8" cy="207" r="16" :style="{ fill: $clicks >= 2 ? '#8a88a3' : '#543edc', transition: 'fill 0.3s' }"/>
    <path d="M666.8 188 V150" :style="{ stroke: $clicks >= 2 ? '#8a88a3' : '#543edc', strokeWidth: 2, transition: 'stroke 0.3s' }"/>
    <text x="666.8" y="120" text-anchor="middle" :style="{ fontSize: '34px', fontWeight: 700, fill: $clicks >= 2 ? '#4a4868' : '#543edc', transition: 'fill 0.3s' }">0.82</text>
    <text x="666.8" y="142" text-anchor="middle" style="font-size:16px;fill:#4a4868">A · one long function</text>
  </g>
  <g v-click="2">
    <circle cx="230.2" cy="207" r="16" :style="{ fill: $clicks >= 3 ? '#8a88a3' : '#543edc', transition: 'fill 0.3s' }"/>
    <path d="M230.2 188 V150" :style="{ stroke: $clicks >= 3 ? '#8a88a3' : '#543edc', strokeWidth: 2, transition: 'stroke 0.3s' }"/>
    <text x="230.2" y="120" text-anchor="middle" :style="{ fontSize: '34px', fontWeight: 700, fill: $clicks >= 3 ? '#4a4868' : '#543edc', transition: 'fill 0.3s' }">0.23</text>
    <text x="230.2" y="142" text-anchor="middle" style="font-size:16px;fill:#4a4868">B · small handlers</text>
  </g>
  <g v-click="3">
    <text x="430" y="342" text-anchor="middle" style="font-size:24px;font-weight:700;fill:#543edc">Easy to change: a new requirement adds one small piece.</text>
  </g>
</svg>

<!--
Same tests, very different code to live with. Remember the tangled bars at the Write station earlier? That tangle has a name: erosion. Back to the last shift's station: erosion is the share of drawers labelled "misc". In code, it's the share of the code that sits in tangled functions. A path is one way through a function, and a tangled function has more than ten of them, like a CASE WHEN with more than ten WHENs. A change there can break a path you didn't look at. The benchmark's authors say code like that piles up, edit after edit, until it becomes too large to work on. Zero means nothing tangled, one means everything; we read lower as better.

[click] A scores 0.82.

[click] B scores 0.23. It's computed from the code itself, with no AI judging AI, and it comes from the benchmark I showed you earlier, the one where the spec keeps changing. The formula is in the README if you want it. Read it as a signal: code can score low on erosion and still miss half the spec. That's why we never read it alone. That's the cost from the start of this part: whoever opens A next pays it.

[click] So what makes code easy to change next week? Small pieces with one job each, where a new requirement adds a new piece and leaves the old ones alone. So how do you keep erosion low for three hours? Here's what you'll build.

TODO: [verify] dry-run numbers may be stale since Wout got a better prompt (0.82, 0.23). [verify] scb-check: the README (section 3) says make score runs scb-check, "the authors' own tool", and links https://github.com/gabeorlanski/scb-check (public, "Slop checker CLI for improving agent code", created 23 April 2026, account name matches the first author); the speaker confirms authorship before saying so aloud. Never say "too tangled to change safely": the paper's words are "too large to work on".
-->
