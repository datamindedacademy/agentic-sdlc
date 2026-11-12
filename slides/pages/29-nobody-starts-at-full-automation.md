---
layout: default
outline: 29
tag: 'How much to hand over'
clicks: 3
source: '<a href="https://dora.dev/research/2025/dora-report/">DORA, 2025 report</a>'
---

# Nobody starts at full automation

<div style="width: 92%; margin: 1.6rem auto 0">
<Stairs variant="habits" heads :tone="$clicks >= 1 ? 'navy' : 'grey'" :climb="$clicks === 2 ? [1, 6] : undefined" :leap="$clicks === 2">
  <text v-if="$clicks === 2" x="420" y="140" text-anchor="end" style="font-size: 17px; font-weight: 700; fill: #543edc">you climb, you don't jump</text>
  <g v-if="$clicks >= 3">
    <Glyph kind="agent" :x="249" :y="218" />
    <path d="M249 148 V200" style="stroke: #543edc; stroke-width: 2; fill: none" />
    <text x="150" y="140" style="font-size: 17px; font-weight: 700; fill: #543edc">the agent stands where you stand</text>
  </g>
</Stairs>
</div>

<!--
Remember the stairs from the start of the day, when you kept your hand up while each step was true for you? Here they are again.

[click] Now in navy, because these are the foundations: the things that keep working whether anyone remembers them or not. [speaker: read back the room's counts from the whiteboard, step by step] Most of the room dropped its hand somewhere in the middle, and that's normal.

[click] Teams climb these one step at a time. First version control, then tests, review and CI, then automatic deploys and alerts. You climb, you don't jump. Full automation exists, and nobody starts there.

[click] And this matters for agents. Google's DORA research surveyed nearly 5,000 people in 2025, and its main finding is that AI is an amplifier: it magnifies a team's existing strengths and weaknesses. It's a survey about AI tools in general, not agents only, and it shows a link, not a cause. Put an agent on a team that stands on the second step, and it amplifies the second step. The report also says what the gains depend on: foundations like version control, small batches and a good internal platform; without them, the gains stall. Which gives a rule: an agent can't stand higher than your own stairs. If nothing in your repo runs the checks without you, the agent can't work alone, because nothing would catch what it gets wrong. Driver assistance again: the car drives itself only on roads mapped and marked for it. So which of your changes would you hand over?

TODO: [speaker: whether you mention that the room's counts match or differ from your own team's starting point] The MLOps levels were cut from the notes; the link stays as background in the outline.
-->
