---
layout: default
outline: 26
tag: Review and gates
---

# A rule in the prompt is a suggestion, <span class="dm-accent">CI is a law</span>

<!--
Same idea as in the agents-in-production module.

[click] A rule in AGENTS.md is a suggestion. The agent follows it most of the time.

[click] A rule in CI is a law: lint and your own tests run on every push, and red means it doesn't merge. The agent can't argue with a pipeline. Notice that CI runs your tests, not the hidden ones: writing the tests is part of the work.
-->

<div class="grid grid-cols-2 gap-6 mt-24">
<div v-click><DmCard header="In AGENTS.md" tone="navy"><div class="text-lg">"Keep functions short. Run the tests."</div><div class="text-sm mt-2" style="color: var(--dm-muted)">Followed most of the time</div></DmCard></div>
<div v-click><DmCard header="In CI" tone="violet"><div class="text-lg">make check: lint and your tests, on every push</div><div class="text-sm mt-2" style="color: var(--dm-muted)">Enforced every time</div></DmCard></div>
</div>
