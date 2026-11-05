---
layout: default
outline: 18
tag: Why
---

# The board scores <span class="dm-accent">what the next person inherits</span>

<!--
After each checkpoint you run make score.

[click] It runs the hidden tests for this checkpoint and all earlier ones.

[click] It computes erosion and verbosity.

[click] It counts churn: how much you added and removed.

[click] And it records minutes and, for the one-shot, the cost.

[click] This is real output from checkpoint 1: our structured code in the 'you' slot and a fresh one-shot Sonnet run next to it. Both pass 39 of 39. Erosion 0.14 against 0.77. Expect the test columns to look alike; watch the others.
-->

<div class="g2 mt-4" style="grid-template-columns: 1fr 1.25fr"><div class="rows"><div v-click><span class="n">01</span><div><b>Hidden tests</b><p>Passed out of total for checkpoints 1 to N, and how many earlier ones still pass</p></div></div><div v-click><span class="n">02</span><div><b>Erosion and verbosity</b><p>How hard your code will be to change, lower is better</p></div></div><div v-click><span class="n">03</span><div><b>Churn</b><p>Lines added and removed since the last checkpoint. One-shot tends to only add.</p></div></div><div v-click><span class="n">04</span><div><b>Minutes and cost</b><p>Your time on the checkpoint; the agent's run time and cost for the one-shot</p></div></div></div><div v-click><div class="panel big"><div class="panel-h"><span>make score</span><span class="tag">REAL OUTPUT · CHECKPOINT 1</span></div>

```text
$ make score
Scoring checkpoint 1 of track 'db' (hidden tests 1..1) ...
| run      | hidden | erosion | verbosity | LOC | churn    | cost $ |
| you      | 39/39  | 0.14    | 0.31      | 335 | +443/-6  | -      |
| one-shot | 39/39  | 0.77    | 0.50      | 225 | -        | 0.29   |
core 4/4, functionality 17/17, error 18/18
Next: `make next TRACK=db`. Board: BOARD.md
```

</div><p class="small mt-2">Columns trimmed to fit. "you" is our structured dry-run code; the one-shot is a live Sonnet run.</p></div></div>
