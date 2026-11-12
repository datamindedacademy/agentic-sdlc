---
layout: default
outline: 31
tag: 'How much to hand over'
clicks: 5
---

# Two dials, set per change

<div v-click="4" class="dm-agent-tag" style="position: absolute; top: -2.68rem; right: 10.3rem">WHAT IF · ZENDING</div>

<div class="kn-col">
  <div v-for="(k, i) in ['checks', 'decisions']" :key="k" class="kn" :class="$clicks === i + 1 ? 'v' : 'g'">
    <svg viewBox="0 0 60 60" width="56" height="56"><circle cx="30" cy="30" r="24" style="fill: #fff; stroke: currentColor; stroke-width: 3" /><path d="M30 30 L44 16" style="stroke: currentColor; stroke-width: 4; stroke-linecap: round" /></svg>
    <div :style="{ opacity: $clicks > i ? 1 : 0 }">{{ k }}</div>
  </div>
</div>

<div style="width: 76%; margin: 0.6rem auto 0">
<Field card-w="13rem" :axes="Math.min($clicks, 2)" :lit="$clicks === 1 ? ['x'] : $clicks === 2 ? ['y'] : []" :shade="$clicks >= 3" :stair="$clicks >= 1" :ends="$clicks >= 2" :cards="[
  { label: 'rename a column', x: 0.8, y: 0.82, tone: $clicks === 4 ? 'violet' : 'grey' },
  { label: 'change how the nightly sync works', x: 0.22, y: 0.3, tone: $clicks === 4 ? 'violet' : 'grey' },
  { label: 'Lien\'s days_late', x: 0.72, y: 0.5, tone: 'violet' },
].slice(0, $clicks >= 5 ? 3 : $clicks >= 4 ? 2 : 0)" />
</div>

<div v-click="5" class="text-center font-bold" style="margin-top: 0.1rem; font-size: 1.35rem; color: var(--dm-navy)">Each change gets its own spot.</div>

<style>
.kn-col { position: absolute; left: 0; top: 6.2rem; display: flex; flex-direction: column; gap: 1.6rem; }
.kn { display: flex; flex-direction: column; align-items: center; gap: 0.2rem; font-weight: 700; font-size: 1rem; transition: color 0.4s; }
.kn.v { color: #543edc; }
.kn.g { color: #b4b2c6; }
.kn div { color: inherit; transition: opacity 0.4s; }
</style>

<!--
Here's the picture for this part; we call it the field. Think of a mixing desk: two dials you turn up, with no on/off switch. Each dial is one direction on the field. Turn the checks dial up and a change moves right; turn the decisions dial up and it moves up.

[click] Across: checks that run without you. The thermometer on the wall, not the cook's own tongue. That's the stair you raised your hands for at the start, turned on its side: on the left, you check it by hand; then version control, which isn't a check itself but every check after it needs it; then a test, a review, CI and alerts on the right.

[click] Up: decisions made on purpose. At the bottom, nobody decided, so the agent guesses quietly, the way it picks a design when nobody writes one down. At the top, what done means and how it should be built are written down before the agent starts, like Lien's ticket.

[click] The further up and to the right you are, the more you can hand over. There are no borders, just a shade that gets darker. That answers the trade-off from the start of this part. Hand over more and you see less, so something else has to look for you: decisions written down before it starts, and checks that run without you.

[click] The two changes land. The rename goes top right: done is obvious and the checks catch every miss, so an agent can take it a long way. The nightly sync stays close to you, bottom left: nobody wrote it down, and wrong looks right. The software factory from the staircase sits out in that far corner.

[click] And Lien's days_late sits here. The checks are all there now: a test, a review, CI and an alert, so it's far to the right. What holds it lower is the decisions dial: the working-days rule is written down, but whether a public holiday counts isn't. Hand over the writing, keep the deciding. Each change gets its own spot. You let the dishwasher run on its own, and you stay near the oven with the Sunday roast, in the same kitchen, on the same evening.

TODO: The factory is spoken as the far corner only; nothing is drawn there. Source: https://www.danshapiro.com/blog/2026/01/the-five-levels-from-spicy-autocomplete-to-the-software-factory/
-->
