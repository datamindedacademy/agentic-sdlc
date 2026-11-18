---
layout: default
outline: 33
tag: 'How much to hand over'
whatif: true
clicks: 5
---

# One field, two axes

<div style="position: relative; width: 70%; margin: 0.4rem 0 0 9%">
<Field card-w="12rem" :axes="Math.min($clicks, 2)" :stair="$clicks >= 1" :lit="$clicks === 1 ? ['x'] : $clicks === 2 ? ['y'] : []" :shade="$clicks >= 3" :cards="$clicks >= 4 ? [
  { label: 'Lien\'s ticket', icon: 'i-ph-ticket-bold', note: 'done when · checks', x: 0.66, y: 0.78, tone: $clicks === 4 ? 'violet' : 'grey' },
  { label: 'rename a column', x: 0.80, y: 0.55, tone: $clicks === 4 ? 'violet' : 'grey' },
  { label: 'change how the nightly sync works', x: 0.20, y: 0.26, tone: $clicks === 4 ? 'violet' : 'grey' },
] : []" />
<div v-click="5" class="held">held constant:<br>what a mistake costs</div>
</div>

<style>
.held { position: absolute; left: 101%; top: 38%; width: max-content; border: 2px dashed #b4b2c6; border-radius: 8px; padding: 0.4rem 0.6rem; color: #8a88a3; font-weight: 700; font-size: 0.95rem; line-height: 1.3; }
</style>

<!--
Put those two on one picture, not the change map: we call it the field.

[click] Across: checks that run without you. That's the second habit you held on to, checks that run every time, and it's the stair from this morning lying on its side: by hand, versioned, test, review, CI, alerts.

[click] Up: how well it's written down. That's the first habit: decide what done means.

[click] The further up and to the right a change sits, the more you can hand over. No borders, no lanes, just a shade that gets darker. That answers the trade-off from the start of this part: hand over more and you see less, so something else has to look for you, a change that's written down and checks that run without you.

[click] Now put that week's changes on it. Lien's days_late, the way we built it this morning: her ticket with its done-when line, and under it version control, a test, a review, CI and an alert. Top right, and what moved it there is everything from the first part of the day. The rename goes top right too: one line says what done means, and the checks catch every miss. The nightly sync stays bottom left: nobody wrote it down, and wrong looks right. Each change gets its own spot.

[click] One thing the field doesn't show: what a mistake costs. A wrong column name in a dev schema is not a broken finance export. The field holds that constant, and it gets a question of its own. Here are all four.
-->
