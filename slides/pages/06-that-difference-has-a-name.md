---
layout: default
outline: 6
tag: The big picture
source: '<a href="https://arxiv.org/abs/2603.24755">SlopCodeBench, arXiv 2603.24755</a>; our dry run'
---

# That difference has a name: <span class="dm-accent">erosion</span>

<!--
The benchmark measures it. Erosion is how much of the code lives in functions too tangled to change safely. Tangled means a function with many branching paths, so a change can break a path you didn't look at. Zero means none tangled, one means all tangled. [click] A scores 0.82. [click] B scores 0.23. It's computed from the code itself, with no AI judging AI. You'll see your own erosion after every checkpoint, and so will the people next to you.

Sources: dry run RESULTS.md.
-->

<svg class="dg mt-6" viewBox="0 0 860 300">
<text x="430" y="40" text-anchor="middle" style="font-size:17px;font-weight:700">Share of the code in functions too tangled to change safely</text>
<rect x="60" y="150" width="740" height="12" rx="6" fill="#cacdf9"/>
<path d="M60 140 V172 M800 140 V172" class="dg-line"/>
<text x="60" y="198" text-anchor="middle" style="font-size:20px;font-weight:700">0</text>
<text x="60" y="220" text-anchor="middle" class="dg-note" style="font-size:13px">none tangled</text>
<text x="800" y="198" text-anchor="middle" style="font-size:20px;font-weight:700">1</text>
<text x="800" y="220" text-anchor="middle" class="dg-note" style="font-size:13px">all tangled</text>
<g v-click>
<circle cx="666.8" cy="156" r="15" fill="#fc6b51"/>
<path d="M666.8 138 V100" stroke="#fc6b51" stroke-width="2"/>
<text x="666.8" y="82" text-anchor="middle" style="font-size:30px;font-weight:700;fill:#c4432c">A  0.82</text>
</g>
<g v-click>
<circle cx="230.2" cy="156" r="15" fill="#8a88a3"/>
<path d="M230.2 138 V100" stroke="#8a88a3" stroke-width="2"/>
<text x="230.2" y="82" text-anchor="middle" style="font-size:30px;font-weight:700;fill:#4a4868">B  0.23</text>
</g>
</svg>
