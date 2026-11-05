---
layout: default
outline: 27
tag: Design before code
---

# Judgement to the model, <span class="dm-accent">rules to code</span>

<!--
Birgitta Böckeler at Thoughtworks has two useful words. Computational checks: deterministic code. Inferential: asking a model.

[click] Lint is computational: milliseconds, free, same answer every time. Let the agent run it after every edit.

[click] Tests too, and CI runs them again on every push.

[click] Design is inferential: it needs judgement, so that's you and the agent in grilling.

[click] Review too: a fresh agent first, then you. The rule of thumb: if you can write it down as a rule, it belongs in code, not in the prompt.
-->

<div class="cmp mt-6" style="--cols: 1.4fr 1fr 1.2fr"><div class="cmp-row"><div class="cmp-h">CHECK</div><div class="cmp-h">KIND</div><div class="cmp-h v">WHO RUNS IT, WHEN</div></div><div v-click class="cmp-row"><div class="cmp-n"><b>Lint:</b> unused imports, bugbear patterns, simplifications</div><div class="cmp-l"><span class="i-ph-gear-bold"></span> Computational</div><div class="cmp-n">The agent, after every edit (<code>ruff</code>)</div></div><div v-click class="cmp-row"><div class="cmp-n"><b>Tests:</b> does it still do what we agreed?</div><div class="cmp-l"><span class="i-ph-gear-bold"></span> Computational</div><div class="cmp-n">The agent, before it hands over; CI on every push</div></div><div v-click class="cmp-row"><div class="cmp-n"><b>Design:</b> does this fit what checkpoint 4 will need?</div><div class="cmp-l"><span class="i-ph-brain-bold"></span> Inferential</div><div class="cmp-n">You, with the agent, in grilling</div></div><div v-click class="cmp-row"><div class="cmp-n"><b>Review:</b> is this what we meant? What did we miss?</div><div class="cmp-l"><span class="i-ph-brain-bold"></span> Inferential</div><div class="cmp-n">A fresh reviewer agent, then you</div></div></div><p class="small mt-6">Terms from Birgitta Böckeler, Thoughtworks: computational checks are fast, cheap and give the same answer every time; inferential ones need a model and vary. Anything you can write as a rule belongs in code, not in a prompt.</p>
