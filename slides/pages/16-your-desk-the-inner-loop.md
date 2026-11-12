---
layout: default
outline: 16
tag: 'What a change needs'
clicks: 2
source: '<a href="https://learn.microsoft.com/en-us/training/modules/implement-tools-track-usage-flow/2-understand-inner-loop">Microsoft Learn, understand the inner loop</a>, 2026'
---

# Your desk: the inner loop

<div style="width: 92%; margin: 0.6rem auto 0">
<Loops icons ring :inner="$clicks >= 1 ? 2 : 0" :outer="0" :lit="[[], ['inner'], ['check']][$clicks]">
  <circle v-for="x in [210, 450, 540, 700]" :key="x" :cx="x" cy="240" r="7" style="fill: #b4b2c6" />
</Loops>
</div>

<!--
Remember Tuesday's fix. You went back to Friday, worked out where the date column went wrong, changed one line, ran the tests, saw never-below-zero fail, fixed it and ran them again. It took minutes, and nobody else saw any of it.

[click] That's the inner loop: design, write, test, round and round, on your own machine, a few minutes per round, dozens of times a day. In the kitchen it's tasting at the stove: taste, add salt, taste again, before any plate goes out.

[click] Notice that Check splits in two here. Your own tests run inside the loop; review and CI wait outside, because they happen after you share the change. So what happens after you share it?
-->
