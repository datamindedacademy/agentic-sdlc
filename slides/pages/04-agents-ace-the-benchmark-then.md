---
layout: default
outline: 4
tag: The big picture
source: '<a href="https://arxiv.org/abs/2603.24755">SlopCodeBench, arXiv 2603.24755</a>, v2 (May 2026)'
---

# Agents ace the benchmark, then <span class="dm-accent">the spec changes</span>

<!--
The benchmarks you read about give an agent one issue. It writes one patch, the tests decide, done. [click] Real code lives longer. SlopCodeBench builds one tool over several checkpoints, and each checkpoint changes the spec, the way requirements change at work. The agent has to extend its own code. [click] The best model in the paper fully solves only 14.8% of the checkpoints, about one in seven. And separately, its code gets harder to change with every checkpoint.

Sources: Hannes's page 03-benchmarks.md (theory-slides).
-->

<div class="grid gap-5 mt-4" style="grid-template-columns: 0.8fr 1.9fr 1fr; align-items: center">
<div>
<svg class="dg" viewBox="0 0 220 270">
<defs><marker id="arr-04" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker></defs>
<g class="dg-group"><rect x="0" y="10" width="220" height="250" rx="6"/></g>
<text x="14" y="34" class="dg-cap">ONE ISSUE</text>
<g class="dg-node"><rect x="25" y="56" width="170" height="40" rx="4"/><text x="110" y="81" text-anchor="middle" style="font-size:14px;font-weight:700">Issue</text></g>
<path d="M110 96 V122" class="dg-line" marker-end="url(#arr-04)"/>
<g class="dg-node"><rect x="25" y="124" width="170" height="40" rx="4"/><text x="110" y="149" text-anchor="middle" style="font-size:14px;font-weight:700">Patch</text></g>
<path d="M110 164 V190" class="dg-line" marker-end="url(#arr-04)"/>
<g class="dg-solid"><rect x="25" y="192" width="170" height="40" rx="4"/><text x="110" y="217" text-anchor="middle" style="font-size:14px;font-weight:700">Tests pass</text></g>
</svg>
<div class="text-center mt-1"><span class="i-ph-check-circle-bold text-5xl" style="color: var(--dm-green)"></span></div>
</div>
<div v-click>
<svg class="dg" viewBox="0 0 560 270">
<g class="dg-group"><rect x="0" y="10" width="560" height="250" rx="6"/></g>
<text x="16" y="34" class="dg-cap">ONE TOOL, THE SPEC KEEPS CHANGING</text>
<rect x="24" y="190" width="90" height="40" rx="3" fill="#cacdf9"/><rect x="24" y="190" width="90" height="10" rx="3" fill="#543edc"/><text x="69" y="250" text-anchor="middle" style="font-size:12px;font-weight:700">checkpoint 1</text>
<rect x="132" y="160" width="90" height="70" rx="3" fill="#cacdf9"/><rect x="132" y="160" width="90" height="26" rx="3" fill="#543edc"/><text x="177" y="250" text-anchor="middle" style="font-size:12px;font-weight:700">checkpoint 2</text>
<rect x="240" y="130" width="90" height="100" rx="3" fill="#cacdf9"/><rect x="240" y="130" width="90" height="49" rx="3" fill="#543edc"/><text x="285" y="250" text-anchor="middle" style="font-size:12px;font-weight:700">checkpoint 3</text>
<rect x="348" y="100" width="90" height="130" rx="3" fill="#cacdf9"/><rect x="348" y="100" width="90" height="79" rx="3" fill="#543edc"/><text x="393" y="250" text-anchor="middle" style="font-size:12px;font-weight:700">checkpoint 4</text>
<rect x="456" y="70" width="90" height="160" rx="3" fill="#cacdf9"/><rect x="456" y="70" width="90" height="117" rx="3" fill="#543edc"/><text x="501" y="250" text-anchor="middle" style="font-size:12px;font-weight:700">checkpoint 5</text>
<rect x="24" y="46" width="12" height="12" rx="2" fill="#543edc"/><text x="42" y="57" style="font-size:12px">hard-to-change code</text><text x="536" y="57" text-anchor="end" style="font-size:12px;font-style:italic;fill:#4a4868">illustrative</text>
</svg>
</div>
<div v-click><Stat value="14.8%" label="of checkpoints passed, best model" /></div>
</div>
