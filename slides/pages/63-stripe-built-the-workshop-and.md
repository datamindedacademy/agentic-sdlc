---
layout: default
outline: 63
tag: Which lane
source: '<a href="https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents">Stripe Minions, part 1</a>; <a href="https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents-part-2">part 2</a>; <a href="https://engineering.atspotify.com/2025/11/spotifys-background-coding-agent-part-1">Spotify, part 1</a>'
---

# Stripe built the workshop, and <span class="dm-accent">a person still reviews</span>

<!--
What does the workshop look like for real? Stripe's Minions.

[click] The agent works on a devbox: the same machine engineers use, with no production access, no real user data and no internet.

[click] Lint runs locally, then CI against more than three million tests, with a hard cap of two CI rounds.

[click] Then a person reviews every PR.

[click] That's over 1,300 merged PRs a week in February 2026, company-reported. What gets automated away first elsewhere is the review of cheap, low-risk changes: Spotify's fleet tooling auto-merges maintenance PRs, many of them not written by an LLM. Code an agent writes from a ticket still gets a person.
-->

<div class="mt-8" style="display:grid;grid-template-columns:1fr 1.4rem 1fr 1.4rem 1fr 1.4rem 1fr;align-items:stretch;gap:0.4rem">
<div v-click="1" class="tb"><div class="i-ph-desktop-tower-bold icon" /><div class="cap">DEVBOX</div><h3>A sandbox</h3><p>No prod, no user data, no internet</p></div>
<div v-click="2" class="i-ph-arrow-right-bold self-center" style="color:var(--dm-muted)" />
<div v-click="2" class="tb"><div class="i-ph-checks-bold icon" /><div class="cap">LINT AND CI</div><h3>Max 2 rounds</h3><p>3 million+ tests</p></div>
<div v-click="3" class="i-ph-arrow-right-bold self-center" style="color:var(--dm-muted)" />
<div v-click="3" class="tb v"><div class="i-ph-user-bold icon" /><div class="cap">HUMAN REVIEW</div><h3>Every PR</h3></div>
<div v-click="4" class="i-ph-arrow-right-bold self-center" style="color:var(--dm-muted)" />
<div v-click="4" class="tb"><div class="i-ph-git-merge-bold icon" /><div class="cap">MERGED</div><Stat value="1,300+" label="PRs a week" /><div class="small">company-reported, Feb 2026</div></div>
</div>
