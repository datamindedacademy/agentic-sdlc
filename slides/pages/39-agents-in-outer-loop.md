---
layout: default
outline: 39
tag: Beyond the inner loop
---

# Agents take <span class="dm-accent">the first pass</span> in the outer loop too

<!--
The same pattern, agent first and person on the risk, shows up in the outer loop.

[click] Review agents in CI.

[click] Agents started from a Slack thread that open a PR: Stripe merges over a thousand of those a week.

[click] And triage: an alert fires, an agent arrives with a diagnosis and a proposed fix, and a person approves it. All of it rests on the same foundations: CI, tests, a review habit.
-->

<div class="grid grid-cols-3 gap-6 mt-24">
<div v-click><DmCard header="Review" tone="navy"><div class="text-lg">An agent reviews every PR from a workflow in the repo</div><div class="text-sm mt-2" style="color: var(--dm-muted)">Uber: 90%+ of diffs</div></DmCard></div>
<div v-click><DmCard header="Build from chat" tone="navy"><div class="text-lg">Start an agent from a thread, get a PR in the team template</div><div class="text-sm mt-2" style="color: var(--dm-muted)">Stripe: 1,000+ merged PRs a week</div></DmCard></div>
<div v-click><DmCard header="Triage" tone="navy"><div class="text-lg">An alert fires, an agent posts a diagnosis and a fix PR</div><div class="text-sm mt-2" style="color: var(--dm-muted)">A person approves</div></DmCard></div>
</div>
