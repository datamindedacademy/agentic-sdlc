---
layout: default
outline: 44
tag: Debrief
source: Dry run, 2026-11-05
---

# Pass rates tie, <span class="dm-accent">the code doesn't</span>

<!--
We ran this ourselves before the course. Database problem, after checkpoint 3. Look at the hidden tests: all three runs pass 84 of 86. If you only looked at tests, you'd call it a tie.

[click] Now the rest. Erosion 0.82 and 0.81 for the one-shot runs, 0.23 for the structured one. Longest function over a hundred lines against 39. Seven test files against none.

[click] And the bigger model doesn't save you: Opus erodes as much as Sonnet. The ETL problem shows the same picture. Now compare with your own board.
-->

<p class="lead">Friday: who won Wout's bet? First our own dry run before the course, agents only, database problem after checkpoint 3. The structured run followed your loop with fixed prompts instead of a person.</p>
<div class="cmp mt-2" style="--cols: 1.3fr 1fr 1fr 1fr 1.2fr 1fr"><div class="cmp-row"><div class="cmp-h">RUN</div><div class="cmp-h">HIDDEN TESTS</div><div class="cmp-h">EROSION</div><div class="cmp-h">VERBOSITY</div><div class="cmp-h">LONGEST FUNCTION</div><div class="cmp-h">OWN TESTS</div></div><div class="cmp-row"><div class="cmp-l">One-shot Sonnet</div><div class="cmp-n">84/86</div><div class="cmp-n">0.82</div><div class="cmp-n">0.48</div><div class="cmp-n">103 lines</div><div class="cmp-n">0 files</div></div><div class="cmp-row"><div class="cmp-l">One-shot Opus</div><div class="cmp-n">84/86</div><div class="cmp-n">0.81</div><div class="cmp-n">0.38</div><div class="cmp-n">135 lines</div><div class="cmp-n">0 files</div></div><div class="cmp-row"><div class="cmp-r" style="color:var(--dm-navy)">Structured Sonnet</div><div class="cmp-n">84/86</div><div v-click class="cmp-r">0.23</div><div v-after class="cmp-r">0.28</div><div v-after class="cmp-r">39 lines</div><div v-after class="cmp-r">7 files</div></div></div><div v-click class="callout mt-6">Same tests passing, very different code to live with. The bigger model doesn't fix it: Opus one-shot erodes as much as Sonnet. <b>The ETL problem shows the same: erosion 0.91 / 0.80 vs 0.20.</b></div>
