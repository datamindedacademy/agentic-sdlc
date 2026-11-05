---
layout: default
outline: 27
tag: Review and gates
---

# Let the risk of a change <span class="dm-accent">decide who reviews it</span>

<!--
You can't read every line agents write. So decide up front who reviews what, based on risk.

[click] Docs and config with passing checks: an agent review is enough.

[click] A new pipeline or a schema change: a human looks.

[click] Anything touching access or personal data: two people.

[click] Uber runs agent review on over 90% of about 65,000 diffs a week, and engineers rate three quarters of the comments useful. Agents take the first pass, people go where it matters.
-->

<DmSteps dir="horizontal" class="mt-28"><div v-click><DmStep n="1" label="Config, docs">Checks pass → agent review is enough</DmStep></div><div v-click><DmStep n="2" label="New pipeline, schema">One human reviewer</DmStep></div><div v-click><DmStep n="3" label="Access, personal data">Two human reviewers</DmStep></div></DmSteps><div v-click class="mt-6 text-center text-base" style="color: var(--dm-muted)">Uber: agent review on 90%+ of ~65,000 weekly diffs, 75% of comments rated useful</div>
