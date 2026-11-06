---
layout: default
outline: 43
tag: Review
clicks: 1
---

# Question 3: is the check independent of whoever wrote the code?

<!--
The third question. [click] Is the check independent of whoever wrote the code? A fresh reviewer, hidden tests, a person who didn't write it. Before you start checkpoint 3: what would you ask your reviewer to try, not just read?
-->

<div class="mt-2" style="max-width: 44rem; margin: 0 auto">
  <Checklist :show="$clicks >= 1 ? 3 : 2" :active="$clicks >= 1 ? [3] : []" />
  <div v-click class="callout mt-4">What would you ask your reviewer to <b>try</b>, not just read?</div>
</div>
