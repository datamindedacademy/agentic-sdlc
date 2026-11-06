---
layout: default
outline: 25
tag: The colleague's desk
clicks: 1
---

# Question 1: is the task clear enough to write down?

<!--
Today you build a checklist, one question per act. It's how you'll decide, at the end, which lane a change needs. [click] The first question: is the task clear enough to write down? If you can't write it down, the colleague will guess, and in the ticket lane nobody is there to notice.
-->

<div class="mt-4" style="max-width: 40rem; margin-left: auto; margin-right: auto">
<Checklist :show="$clicks >= 1 ? 1 : 0" :active="$clicks >= 1 ? [1] : []" />
</div>
