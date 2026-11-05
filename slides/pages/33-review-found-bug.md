---
layout: default
outline: 33
tag: Debrief
---

# The review found a bug <span class="dm-accent">the hidden tests missed</span>

<!--
My favourite result. At checkpoint 3, the fresh-context review flagged something.

[click] Foreign keys were only checked from one side.

[click] We probed it: a migration happily left an orphaned child row and exited with code 0. Success.

[click] And the hidden tests, the benchmark's own, were all still green. That's the data engineer's nightmare in one example: green tests, wrong data. The review is where the control comes from.
-->

<DmSteps dir="horizontal" class="mt-28"><div v-click><DmStep n="1" label="Finding">Parent-side foreign key integrity was never checked</DmStep></div><div v-click><DmStep n="2" label="Probe">Migration leaves an orphaned child row, exit code 0</DmStep></div><div v-click><DmStep n="3" label="Hidden tests">Still all green</DmStep></div></DmSteps>
