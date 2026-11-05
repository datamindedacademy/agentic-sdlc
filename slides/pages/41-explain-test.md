---
layout: default
outline: 41
tag: Hands-on
---

# Can you explain your code <span class="dm-accent">faster than the one-shot's?</span>

<!--
Pair up and swap screens. Three questions.

[click] Structure: where does a new operation go, and how many places do you touch?

[click] An edge case: what if the second operation fails, what's left in the database?

[click] The future: checkpoint 4 adds rollback, where would that land?

[click] Then ask the same three about the one-shot code. Time the answers. That difference is what you feel in maintenance.
-->

<p class="lead">Pair up and swap screens. Ask each other three questions about your code, then the same three about the one-shot code in <code>oneshot/db/checkpoint_3/</code>.</p>
<div class="g3 mt-4"><div v-click class="tb "><div class="i-ph-tree-structure-bold icon"></div><div class="cap">QUESTION 1 · STRUCTURE</div><h3>Where does a new operation go?</h3><p>Point to the file and function. How many places do you touch?</p></div><div v-click class="tb "><div class="i-ph-warning-circle-bold icon"></div><div class="cap">QUESTION 2 · EDGE CASE</div><h3>What if the second operation fails?</h3><p>What's left in the database, and which test proves it?</p></div><div v-click class="tb v"><div class="i-ph-arrow-u-up-left-bold icon"></div><div class="cap">QUESTION 3 · THE FUTURE</div><h3>Where would rollback land?</h3><p>Checkpoint 4 adds rollback. What would you change, and what can stay?</p></div></div><div v-click class="callout mt-5">Time the answers. The difference between your code and the one-shot's is the difference you'll feel in maintenance.</div>
