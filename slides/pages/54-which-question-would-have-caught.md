---
layout: default
outline: 54
tag: Debrief
clicks: 2
---

# Which question would have caught the 212 orphans?

<!--
Fatima's 212 orphans are the same kind of bug: child rows pointing at a parent that doesn't exist. We never probed Wout's code for it. Which of our three questions would have caught it? [pause] [click] Question 3: a check independent of whoever wrote the code. [click] And question 2 for what came after: the test that keeps it fixed. Did any of your reviews find it?
-->

<div class="mt-6 mx-auto" style="max-width: 44rem">
  <Checklist :show="3" tone="navy" :active="$clicks === 1 ? [3] : $clicks >= 2 ? [2] : []" />
</div>
