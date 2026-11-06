---
layout: default
outline: 65
clicks: 4
tag: Which lane
source: '<a href="https://claude.com/blog/how-anthropic-teams-use-claude-code">How Anthropic teams use Claude Code</a>'
---

# The map, <span class="dm-accent">filled in</span>

<!--
Back to the map from this morning.

[click] Stripe's Minions sit next to the workshop.

[click] Spotify's fleet maintenance too, further up the auto-merge path.

[click] An engineer steering an agent turn by turn, as Anthropic and OpenAI's Codex team describe, sits next to pairing.

[click] And PocketOS sits in the ticket's corner: alone, with nothing checking before the action ran. Where do your four cards sit?

Sources: research notes A and B.
-->

<div style="width:76%;margin:-0.5rem auto 0"><LaneMap muted arrow :lanes="['ticket', 'workshop', 'pairing']" :dots="[
  { label: 'Stripe Minions', x: 0.56, y: 0.6 },
  { label: 'Spotify fleet, auto-merge', x: 0.7, y: 0.95 },
  { label: 'Engineer steering an agent', x: 0.2, y: 0.55 },
  { label: 'PocketOS', x: 0.72, y: 0.08, bad: true },
].slice(0, $clicks)" />
</div>
