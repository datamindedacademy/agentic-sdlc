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

[click] And it records your minutes, and the one-shot's run time and cost.

[click] The output puts your row next to the one-shot's and appends both to BOARD.md, so the whole room can compare. Expect the test columns to look alike. Watch the other columns.
-->

<div class="g2 mt-4" style="grid-template-columns: 1fr 1.15fr"><div class="rows"><div v-click><span class="n">01</span><div><b>Hidden tests</b><p>Passed out of total for checkpoints 1 to N, and how many earlier ones still pass</p></div></div><div v-click><span class="n">02</span><div><b>Erosion and verbosity</b><p>How hard your code will be to change, lower is better</p></div></div><div v-click><span class="n">03</span><div><b>Churn</b><p>Lines added and removed since the last checkpoint. One-shot tends to only add.</p></div></div><div v-click><span class="n">04</span><div><b>Minutes and cost</b><p>Your time on the checkpoint; the agent's run time and cost for the one-shot</p></div></div></div><div v-click><div class="panel big"><div class="panel-h"><span>make score</span><span class="tag">EXAMPLE OUTPUT</span></div>

```text
checkpoint 1  db  opencode / sonnet
                you        one-shot
hidden tests    39/39      39/39
erosion         0.18       0.91
verbosity       0.27       0.61
churn           +312/-0    +233/-0
minutes         27         0.8
→ BOARD.md updated
```

</div></div></div>
