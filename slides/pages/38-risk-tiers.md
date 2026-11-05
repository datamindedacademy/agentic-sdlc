---
layout: default
outline: 38
tag: Review and gates
---

# Let the risk of a change <span class="dm-accent">decide who reviews it</span>

<!--
You can't read every line agents write. So decide up front who reviews what, based on risk.

[click] Docs, config and tests with green checks: an agent review is enough.

[click] A new pipeline or a schema change: a person looks too, against the plan.

[click] Anything touching access, personal data or money: two people.

[click] This isn't theory: Uber runs agent review on over 90 percent of about 65,000 diffs a week, and engineers rate three quarters of the comments useful.
-->

<p class="lead">You can't read every line agents write, so decide up front, per type of change, who has to look. Write it down like any other team rule.</p>
<div class="g3 mt-4"><div v-click class="tb "><div class="i-ph-robot-bold icon"></div><div class="cap">TIER 1 · LOW RISK</div><h3>Docs, config, tests</h3><p>Checks green → an agent review is enough to merge.</p><p class="mt-2"><span class="chip">🤖 agent</span></p></div><div v-click class="tb v"><div class="i-ph-user-bold icon"></div><div class="cap">TIER 2 · MEDIUM</div><h3>New pipeline, schema change</h3><p>Agent review first, then one human reviewer who checks it against the plan.</p><p class="mt-2"><span class="chip">🤖 agent</span> <span class="chip navy">1 person</span></p></div><div v-click class="tb c"><div class="i-ph-users-bold icon"></div><div class="cap">TIER 3 · HIGH</div><h3>Access, personal data, money</h3><p>Agent review plus two people. No exceptions for "small" changes.</p><p class="mt-2"><span class="chip">🤖 agent</span> <span class="chip navy">2 people</span></p></div></div><div v-click class="callout mt-5"><b>Uber</b> runs agent review on over 90% of about 65,000 weekly diffs; engineers rate 75% of its comments useful.</div>
