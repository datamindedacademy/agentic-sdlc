---
layout: default
outline: 39
tag: Who checks the checker
clicks: 1
---

# Question 2: can a machine check "done"?

<!--
That gives the second question. [click] Can a machine check "done"? If it can, the colleague can work alone for longer, because something catches the mistakes. If it can't, someone has to look.
-->

<div class="mt-6" style="max-width: 44rem; margin: 0 auto">
  <Checklist :show="$clicks >= 1 ? 2 : 1" :active="$clicks >= 1 ? [2] : []" />
</div>
