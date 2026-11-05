---
layout: default
outline: 2
tag: Why
source: SlopCodeBench, arXiv 2603.24755
---

# Agents ace the benchmark, then <span class="dm-accent">the spec changes</span>

<!--
Coding agents score very well on the benchmarks you read about. Those benchmarks give the agent one issue and check one patch.

[click] Real code lives longer than that. SlopCodeBench builds one tool over several checkpoints, and every checkpoint changes the spec, the way requirements change at work.

[click] So the agent has to extend its own code, again and again.

[click] And then the scores drop hard: the best model in the paper passes every test of every checkpoint in 14.8% of the problems. Core tests pass around 67% of the time. It's not that agents can't code. It's that they write code that's hard to change.
-->

<div class="grid grid-cols-3 gap-6 mt-24">
<div v-click><DmCard header="SWE-bench style" tone="navy"><div class="text-lg">One issue, one patch, tests pass</div><div class="text-sm mt-2" style="color: var(--dm-muted)">What most leaderboards measure</div></DmCard></div>
<div v-click><DmCard header="SlopCodeBench" tone="navy"><div class="text-lg">One tool, built over 3–8 checkpoints</div><div class="text-sm mt-2" style="color: var(--dm-muted)">The spec changes, the code has to keep up</div></DmCard></div>
<div v-click><DmCard header="Best strict solve" tone="violet"><div class="text-lg">14.8%</div><div class="text-sm mt-2" style="color: var(--dm-muted)">Every test of every checkpoint, best model in the paper</div></DmCard></div>
</div>
