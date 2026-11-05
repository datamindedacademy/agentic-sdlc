---
layout: default
outline: 54
tag: Beyond the inner loop
---

# Agents take <span class="dm-accent">the first pass</span> in the outer loop too

<!--
The same pattern, agent first and a person on the risk, shows up in the outer loop.

[click] Review agents in CI: Uber runs one on over 90 percent of its diffs.

[click] Agents started from a chat thread that open a PR in the team template: Stripe merges over a thousand of those a week.

[click] And triage: an alert fires, an agent arrives with a diagnosis and a proposed fix, and a person approves. All of it rests on the same foundations: CI, tests, a review habit.
-->

<div class="g3 mt-6"><div v-click class="tb "><div class="i-ph-git-pull-request-bold icon"></div><div class="cap">REVIEW</div><h3>An agent on every PR</h3><p>A review agent runs from a workflow file in the repo, on every change, before a person looks.</p><div class="mt-3"><Stat value="90%+" label="of Uber's ~65,000 weekly diffs" /></div></div><div v-click class="tb v"><div class="i-ph-chat-circle-text-bold icon"></div><div class="cap">BUILD FROM A THREAD</div><h3>From chat message to PR</h3><p>Engineers start an agent from a Slack thread; it opens a PR in the team's template.</p><div class="mt-3"><Stat value="1,000+" label="merged PRs a week at Stripe" /></div></div><div v-click class="tb "><div class="i-ph-siren-bold icon"></div><div class="cap">TRIAGE</div><h3>An alert arrives with a diagnosis</h3><p>An agent investigates every incident and proposes a fix; a person approves it. Recurring issues become checks.</p><div class="mt-3 small">Monte Carlo, AI SRE tools, AWS DevOps agent</div></div></div>
