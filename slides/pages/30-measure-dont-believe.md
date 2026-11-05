---
layout: default
outline: 30
tag: Design before code
---

# Measure tools, <span class="dm-accent">don't believe their README</span>

<!--
A word on the token savers and context tools you'll see on LinkedIn.

[click] Caveman claims 65 percent fewer tokens.

[click] An independent test on 86 paired tasks found about eight and a half percent fewer output tokens, and no quality gain.

[click] So measure on your own work. That's one of today's stretch exercises: run a checkpoint with and without RTK and compare.

[click] What holds up is plain: lint on every edit, short context, fresh review.
-->

<div class="g2 mt-6" style="grid-template-columns: 1fr 1.2fr; align-items:center"><div class="g2"><div v-click><Stat value="65%" label="fewer tokens, claimed by caveman" /></div><div v-click><Stat value="~8.5%" label="fewer output tokens, measured on 86 paired tasks" /></div></div><div class="flex flex-col gap-4"><div v-click class="tb "><div class="cap">TRY IT TODAY · STRETCH</div><h3>Run a checkpoint with and without</h3><p>RTK trims shell output and shows its savings with <code>rtk gain</code>. Compare token use in your agent's session stats.</p></div><div v-click class="tb v"><div class="cap">WHAT HOLDS UP</div><h3>The plain habits</h3><p>Lint on every edit, trim output to what failed, a short hand-written context, review in a fresh one. "Answer concisely" gets most of caveman's effect.</p></div></div></div>
