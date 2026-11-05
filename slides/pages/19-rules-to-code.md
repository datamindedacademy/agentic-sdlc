---
layout: default
outline: 19
tag: Design before code
---

# Judgement to the model, <span class="dm-accent">rules to code</span>

<!--
Birgitta Böckeler at Thoughtworks has two useful words.

[click] Computational checks: lint, type checks, tests. Milliseconds, free, same answer every time. Run them on every edit, and let the agent fix what they flag.

[click] Inferential: asking a model. Use it for what needs judgement: design, naming, review. Anything you can write down as a rule belongs in code, not in a prompt.
-->

<div class="grid grid-cols-2 gap-6 mt-24">
<div v-click><DmCard header="Computational" tone="navy"><div class="text-lg">Lint, type check, tests, make check</div><div class="text-sm mt-2" style="color: var(--dm-muted)">Fast · cheap · same answer every time</div></DmCard></div>
<div v-click><DmCard header="Inferential" tone="violet"><div class="text-lg">Design, naming, review, "is this what we meant?"</div><div class="text-sm mt-2" style="color: var(--dm-muted)">Slower · costs tokens · varies</div></DmCard></div>
</div>
