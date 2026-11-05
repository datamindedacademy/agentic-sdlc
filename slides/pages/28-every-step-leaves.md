---
layout: default
outline: 28
tag: Design before code
---

# Every step leaves <span class="dm-accent">something you can check</span>

<!--
Put together, this is the default loop for each checkpoint. What matters is what each step leaves behind.

[click] After understanding, you can answer three questions.

[click] After design, there's a DESIGN.md.

[click] After implementing, your tests are green and make check passes.

[click] After review, there's a REVIEW.md and the real findings are fixed.

[click] If a step leaves nothing you can check, you skipped it. That rule holds whatever framework you pick.
-->

<div class="g4 mt-6"><div v-click class="tb "><div class="i-ph-question-bold icon"></div><div class="cap">UNDERSTAND</div><h3>3 answers</h3><p>You can answer the quiz from explain-the-code. If not, ask again before you design.</p></div><div v-click class="tb "><div class="i-ph-file-text-bold icon"></div><div class="cap">DESIGN</div><h3>DESIGN.md</h3><p>The decisions of this checkpoint, short, with the questions they answer.</p></div><div v-click class="tb "><div class="i-ph-check-circle-bold icon"></div><div class="cap">IMPLEMENT</div><h3>Green checks</h3><p>Your tests in <code>tests/</code> pass and <code>make check</code> is green.</p></div><div v-click class="tb v"><div class="i-ph-magnifying-glass-bold icon"></div><div class="cap">REVIEW</div><h3>REVIEW.md</h3><p>Findings from a fresh reviewer, and the real ones fixed.</p></div></div><div v-click class="callout mt-6">If a step leaves nothing you can check, <b>you skipped it</b>. That holds whatever workflow or framework you use.</div>
