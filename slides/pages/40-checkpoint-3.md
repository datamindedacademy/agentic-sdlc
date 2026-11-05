---
layout: default
outline: 40
tag: Hands-on
---

# Checkpoint 3: <span class="dm-accent">don't skip the review</span>

<!--
Thirty minutes. Checkpoint 3 brings foreign keys and constraints, and table rebuilds. This time don't skip the review: it's where most of the interesting findings show up. Then score, and we do the explain test in pairs.
-->

<div class="g2 mt-4"><div><div class="panel big"><div class="panel-h"><span>your agent</span><span class="tag">30 MINUTES</span></div>

```text
@reviewer review checkpoint 3 of exercise/db

# then, in your main session:
Fix the real findings in REVIEW.md.
Add a test for each fix.
```

</div></div><div class="flex flex-col gap-4"><div class="tb v"><div class="cap">THIS CHECKPOINT</div><h3>Keys, indexes, constraints</h3><p>SQLite can't alter constraints in place, so table rebuilds come in. Expect the review to find something.</p></div><div class="tb "><div class="cap">THEN</div><h3>Score, and the explain test</h3><p><code>make score</code>, then pair up for the explain test.</p></div></div></div>
