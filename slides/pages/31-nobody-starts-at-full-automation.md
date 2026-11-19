---
layout: default
outline: 31
tag: 'How much to hand over'
clicks: 3
source: '<a href="https://dora.dev/research/2025/dora-report/">DORA</a>, 2025'
---

# Nobody starts at full automation

<div style="width: 92%; margin: 1.6rem auto 0">
<Stairs variant="habits" :heads="$clicks < 3" :tone="$clicks >= 1 ? 'navy' : 'grey'" :climb="$clicks === 2 ? [1, 6] : undefined">
  <defs>
    <marker id="arr-37g" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" style="fill:#8a88a3" /></marker>
  </defs>
  <g v-if="$clicks === 2">
    <!-- the leap: its own grey arrow, ending short of the climb, crossed out -->
    <g style="fill: none; stroke: #8a88a3; stroke-width: 2">
      <path d="M65 242 Q130 0 700 14" marker-end="url(#arr-37g)" />
      <path d="M236 44 L276 84 M276 44 L236 84" style="stroke-width: 3.5" />
    </g>
    <text x="420" y="140" text-anchor="end" style="font-size: 17px; font-weight: 700; fill: #543edc">you climb, you don't jump</text>
  </g>
  <g v-if="$clicks >= 3">
    <Glyph kind="head" :x="211" :y="218" tone="violet" />
    <Glyph kind="agent" :x="249" :y="218" />
    <path d="M230 148 V196" style="stroke: #543edc; stroke-width: 2; fill: none" />
    <text x="150" y="140" style="font-size: 17px; font-weight: 700; fill: #543edc">the agent stands where you stand</text>
  </g>
</Stairs>
</div>

<!--
Remember the stairs from the start of the day, when you kept your hand up while each step was true for you? Here they are again.

[click] Now in navy, because these are the foundations: the things that keep working whether anyone remembers them or not. [speaker: read back the room's counts from the whiteboard, step by step] Most of the room dropped its hand somewhere in the middle, and that's normal.

[click] Teams climb these one step at a time. First version control, then tests, review and CI, then automatic deploys and alerts. You climb, you don't jump. Full automation exists, the dark factory we just met, and nobody starts there.

[click] And this matters for agents. Google's DORA research surveyed nearly 5,000 people in 2025, and its main finding is that AI is an amplifier: it magnifies a team's existing strengths and weaknesses. It's about AI tools in general, and it shows a link, not a cause. So an agent can't stand higher than your own stairs: if nothing in your repo runs the checks without you, nothing catches what the agent gets wrong. So let's try it on two changes.
-->
