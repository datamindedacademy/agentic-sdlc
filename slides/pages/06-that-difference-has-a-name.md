---
layout: default
outline: 6
tag: The big picture
source: '<a href="https://arxiv.org/abs/2603.24755">SlopCodeBench, arXiv 2603.24755</a>; our dry run'
---

# That difference has a name: <span class="dm-accent">erosion</span>

<!--
The benchmark measures it. Erosion is how much of the code lives in functions too tangled to change safely. Tangled means a function with many branching paths, so a change can break a path you didn't look at. Zero means none tangled, one means all tangled. [click] A scores 0.82. [click] B scores 0.23. It's computed from the code itself, with no AI judging AI. [click] And we didn't invent it. It's from the SlopCodeBench paper, and make score runs the authors' own tool, scb-check. Three steps. Every function gets a cyclomatic complexity: the number of paths through it, one plus one for every if, loop, except, and, or. Above 10 counts as high. Each function gets a mass: that complexity times the square root of its lines, so a long simple function doesn't weigh as much as a tangled one. Erosion is the mass in the high-complexity functions divided by all the mass. One run function of 100 lines with complexity 15 next to three small handlers: 0.81. You'll see your own erosion after every checkpoint, and so will the people next to you.

Sources: dry run RESULTS.md; SlopCodeBench section 2.3 (erosion, equations 2 and 3); scb-check 0.1.3, reporting/score.py.
-->

<svg class="dg mt-2" viewBox="0 0 860 330">
<text x="430" y="22" text-anchor="middle" style="font-size:16px;font-weight:700">Share of the code in functions too tangled to change safely</text>
<rect x="60" y="100" width="740" height="10" rx="5" fill="#cacdf9"/>
<path d="M60 90 V120 M800 90 V120" class="dg-line"/>
<text x="60" y="140" text-anchor="middle" style="font-size:17px;font-weight:700">0</text>
<text x="160" y="140" text-anchor="middle" class="dg-note" style="font-size:12px">none tangled</text>
<text x="800" y="140" text-anchor="middle" style="font-size:17px;font-weight:700">1</text>
<text x="710" y="140" text-anchor="middle" class="dg-note" style="font-size:12px">all tangled</text>
<g v-click>
<circle cx="666.8" cy="105" r="12" fill="#fc6b51"/>
<path d="M666.8 90 V68" stroke="#fc6b51" stroke-width="2"/>
<text x="666.8" y="58" text-anchor="middle" style="font-size:26px;font-weight:700;fill:#c4432c">A  0.82</text>
</g>
<g v-click>
<circle cx="230.2" cy="105" r="12" fill="#8a88a3"/>
<path d="M230.2 90 V68" stroke="#8a88a3" stroke-width="2"/>
<text x="230.2" y="58" text-anchor="middle" style="font-size:26px;font-weight:700;fill:#4a4868">B  0.23</text>
</g>
<g v-click>
<text x="40" y="186" style="font-family:ui-monospace,Menlo,monospace;font-size:11px;letter-spacing:0.14em;fill:#543edc">HOW IT'S CALCULATED · SLOPCODEBENCH §2.3, RUN BY SCB-CHECK</text>
<rect x="40" y="200" width="245" height="112" rx="6" fill="#f6f5ff" stroke="#cacdf9"/>
<text x="56" y="226" style="font-size:15px;font-weight:700;fill:#080635">1 · Complexity per function</text>
<text x="56" y="250" style="font-size:13px;fill:#4a4868">paths through it: 1 + every if,</text>
<text x="56" y="268" style="font-size:13px;fill:#4a4868">loop, except, and, or</text>
<text x="56" y="295" style="font-size:14px;font-weight:700;fill:#543edc">above 10 counts as high</text>
<rect x="307" y="200" width="245" height="112" rx="6" fill="#f6f5ff" stroke="#cacdf9"/>
<text x="323" y="226" style="font-size:15px;font-weight:700;fill:#080635">2 · Mass per function</text>
<text x="323" y="262" style="font-size:19px;font-weight:700;fill:#543edc">complexity × √lines</text>
<text x="323" y="295" style="font-size:13px;fill:#4a4868">long but simple weighs less</text>
<rect x="574" y="200" width="246" height="112" rx="6" fill="#f6f5ff" stroke="#543edc" stroke-width="2"/>
<text x="590" y="226" style="font-size:15px;font-weight:700;fill:#080635">3 · Erosion</text>
<text x="697" y="258" text-anchor="middle" style="font-size:15px;font-weight:700;fill:#543edc">mass in functions above 10</text>
<path d="M600 268 H794" stroke="#543edc" stroke-width="1.5"/>
<text x="697" y="290" text-anchor="middle" style="font-size:15px;font-weight:700;fill:#543edc">mass in all functions</text>
</g>
</svg>
