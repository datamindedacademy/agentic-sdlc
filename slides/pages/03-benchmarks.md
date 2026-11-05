---
layout: default
outline: 3
tag: Why
source: SlopCodeBench, arXiv 2603.24755
---

# Agents ace the benchmark, then <span class="dm-accent">the spec changes</span>

<!--
Coding agents score very well on the benchmarks you read about.

[click] Those benchmarks give the agent one issue, it writes one patch, and the tests decide. Done.

[click] Real code lives longer than that. SlopCodeBench builds one tool over several checkpoints. Each checkpoint changes the spec, the way requirements change at work, and the agent has to extend the code it wrote itself. Watch the purple part grow: that's code that's getting hard to change.

[click] And then the scores drop. About two thirds of the core tests pass, so the happy path mostly works. But the best model in the paper passes every test of every checkpoint for only 14.8% of the problems. Agents can code. They write code that's hard to change.
-->

<p class="lead">Most benchmarks check one patch for one issue. SlopCodeBench builds one tool over several checkpoints, each changing the spec, so the agent keeps extending its own code.</p>
<div style="width: 86%; margin: 0 auto"><div>
<svg class="dg" viewBox="0 0 860 270" style="margin-top: 0.6rem">
<defs><marker id="a3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker><marker id="p3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker></defs>
<g v-click><g class="dg-group"><rect x="10" y="10" width="270" height="250" rx="6"/></g>
<text x="26" y="36" text-anchor="start" class="dg-cap" style="font-size:12px">SWE-BENCH STYLE</text>
<g class="dg-node"><rect x="40" y="60" width="210" height="40" rx="4"/><text x="145.0" y="84.66666666666667" text-anchor="middle" style="font-size:14px;font-weight:700">One issue</text></g><path d="M145 100 L145 122" class="dg-line" marker-end="url(#a3)"/>
<g class="dg-node"><rect x="40" y="124" width="210" height="40" rx="4"/><text x="145.0" y="148.66666666666666" text-anchor="middle" style="font-size:14px;font-weight:700">One patch</text></g><path d="M145 164 L145 186" class="dg-line" marker-end="url(#a3)"/>
<g class="dg-solid"><rect x="40" y="188" width="210" height="40" rx="4"/><text x="145" y="213" text-anchor="middle" style="font-size:14px;font-weight:700">Tests pass · done</text></g></g>
<g v-click><g class="dg-group"><rect x="310" y="10" width="540" height="250" rx="6"/></g>
<text x="326" y="36" text-anchor="start" class="dg-cap" style="font-size:12px">SLOPCODEBENCH · ONE TOOL, THE SPEC KEEPS CHANGING</text>
<rect x="340" y="190" width="80" height="40" rx="3" fill="#cacdf9"/><rect x="340" y="190" width="80" height="10" rx="3" fill="#543edc"/><text x="380" y="250" text-anchor="middle" style="font-size:13px;font-weight:700">cp 1</text><text x="431" y="174" text-anchor="middle" class="dg-note" style="font-size:10px">new</text><text x="431" y="186" text-anchor="middle" class="dg-note" style="font-size:10px">spec</text><rect x="442" y="160" width="80" height="70" rx="3" fill="#cacdf9"/><rect x="442" y="160" width="80" height="26" rx="3" fill="#543edc"/><text x="482" y="250" text-anchor="middle" style="font-size:13px;font-weight:700">cp 2</text><text x="533" y="144" text-anchor="middle" class="dg-note" style="font-size:10px">new</text><text x="533" y="156" text-anchor="middle" class="dg-note" style="font-size:10px">spec</text><rect x="544" y="130" width="80" height="100" rx="3" fill="#cacdf9"/><rect x="544" y="130" width="80" height="49" rx="3" fill="#543edc"/><text x="584" y="250" text-anchor="middle" style="font-size:13px;font-weight:700">cp 3</text><text x="635" y="114" text-anchor="middle" class="dg-note" style="font-size:10px">new</text><text x="635" y="126" text-anchor="middle" class="dg-note" style="font-size:10px">spec</text><rect x="646" y="100" width="80" height="130" rx="3" fill="#cacdf9"/><rect x="646" y="100" width="80" height="79" rx="3" fill="#543edc"/><text x="686" y="250" text-anchor="middle" style="font-size:13px;font-weight:700">cp 4</text><text x="737" y="84" text-anchor="middle" class="dg-note" style="font-size:10px">new</text><text x="737" y="96" text-anchor="middle" class="dg-note" style="font-size:10px">spec</text><rect x="748" y="70" width="80" height="160" rx="3" fill="#cacdf9"/><rect x="748" y="70" width="80" height="117" rx="3" fill="#543edc"/><text x="788" y="250" text-anchor="middle" style="font-size:13px;font-weight:700">cp 5</text>
<rect x="700" y="44" width="12" height="12" rx="2" fill="#543edc"/><text x="718" y="55" style="font-size:12px">hard-to-change code</text></g>
</svg>
</div>
</div><div v-click class="g2 mt-4"><div class="callout"><b>~67%</b> of core tests pass: the happy path mostly works.</div><div class="callout"><b>14.8%</b> of problems fully solved, by the best model in the paper.</div></div>
