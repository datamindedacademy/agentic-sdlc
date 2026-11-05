---
layout: default
outline: 16
tag: Why
---

# You and a one-shot agent build <span class="dm-accent">the same tool</span>

<!--
Here's the game.

[click] You get a spec, one checkpoint at a time.

[click] You build it with your agent in the loop we just saw, and every step leaves something behind.

[click] At the same time a one-shot agent gets each spec as one prompt and runs on its own: no instructions file, no steering.

[click] After each checkpoint, make score puts both on the board: hidden tests, erosion, verbosity, churn. Pick any model and harness you like; the board records which one.
-->

<div>
<svg class="dg" viewBox="0 0 860 320" style="margin-top: 0.6rem">
<defs><marker id="a11" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker><marker id="p11" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker></defs>
<g v-click><g class="dg-solid"><rect x="10" y="110" width="170" height="90" rx="4"/><text x="95.0" y="153.33333333333334" text-anchor="middle" style="font-size:16px;font-weight:700">Spec</text><text x="95.0" y="177.0" text-anchor="middle" class="dg-note" style="font-size:12px">checkpoint N, one at a time</text></g></g>
<g v-click><g class="dg-group"><rect x="210" y="20" width="490" height="120" rx="6"/></g>
<text x="226" y="42" text-anchor="start" class="dg-cap" style="font-size:12px">YOU + YOUR AGENT · STEERED</text>
<g class="dg-node"><rect x="250" y="52" width="100" height="46" rx="4"/><text x="300.0" y="79.66666666666667" text-anchor="middle" style="font-size:14px;font-weight:700">Understand</text></g><path d="M350 75 L362 75" class="dg-line" marker-end="url(#a11)"/><g class="dg-node"><rect x="362" y="52" width="100" height="46" rx="4"/><text x="412.0" y="79.66666666666667" text-anchor="middle" style="font-size:14px;font-weight:700">Design</text></g><path d="M462 75 L474 75" class="dg-line" marker-end="url(#a11)"/><g class="dg-node"><rect x="474" y="52" width="100" height="46" rx="4"/><text x="524.0" y="79.66666666666667" text-anchor="middle" style="font-size:14px;font-weight:700">Implement</text></g><path d="M574 75 L586 75" class="dg-line" marker-end="url(#a11)"/><g class="dg-node"><rect x="586" y="52" width="100" height="46" rx="4"/><text x="636.0" y="79.66666666666667" text-anchor="middle" style="font-size:14px;font-weight:700">Review</text></g>
<text x="226" y="128" text-anchor="start" class="dg-cap" style="font-size:10px;fill:#4a4868">LEAVES DESIGN.md, TESTS, REVIEW.md</text>
<path d="M180 140 L208 90" class="dg-line" marker-end="url(#a11)"/></g>
<g v-click><g class="dg-group"><rect x="210" y="180" width="490" height="120" rx="6"/></g>
<text x="226" y="202" text-anchor="start" class="dg-cap" style="font-size:12px">ONE-SHOT · IN THE BACKGROUND</text>
<g class="dg-node"><rect x="250" y="222" width="412" height="46" rx="4"/><text x="456.0" y="249.66666666666666" text-anchor="middle" style="font-size:14px;font-weight:700">Same spec as one prompt · no steering · no AGENTS.md</text></g>
<path d="M180 170 L208 230" class="dg-line" marker-end="url(#a11)"/></g>
<g v-click><g class="dg-solid"><rect x="730" y="110" width="125" height="90" rx="4"/><text x="792.5" y="153.33333333333334" text-anchor="middle" style="font-size:16px;font-weight:700">Board</text><text x="792.5" y="177.0" text-anchor="middle" class="dg-note" style="font-size:12px">tests · erosion</text></g>
<path d="M700 80 L728 140" class="dg-line" marker-end="url(#a11)"/><path d="M700 240 L728 172" class="dg-line" marker-end="url(#a11)"/></g>
</svg>
</div>
<p class="small mt-2">The one-shot gets each checkpoint as a single prompt with no AGENTS.md, no skills and nobody steering. It finishes all three checkpoints in a few minutes, in the background.</p>
