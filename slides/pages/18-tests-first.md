---
layout: default
outline: 18
tag: Design before code
---

# Tests first give the agent <span class="dm-accent">a target it can't fake</span>

<!--
Step three: implement, tests first.

[click] Red, green, refactor. A failing test is a target the agent can run itself, a hundred times, without you. And the refactor step is where erosion gets paid down.

[click] One warning: agents are very good at making tests pass. Sometimes by writing tests that test nothing. Read the tests, not only the code.
-->

<div class="grid grid-cols-2 gap-6 mt-24">
<div v-click><DmCard header="Red → green → refactor" tone="navy"><div class="text-lg">Write the failing test, make it pass, clean up while it's green</div></DmCard></div>
<div v-click><DmCard header="Watch for" tone="violet"><div class="text-lg">Tests that return constants, or mock away what they should test</div></DmCard></div>
</div>
