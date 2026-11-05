---
layout: default
outline: 5
tag: Why
---

# Two loops: <span class="dm-accent">the one you run alone</span>, and the one your team runs

<!--
Software engineers talk about two loops.

[click] The inner loop is what you do alone: design a bit, write it, run it, test it, fix it. Dozens of times a day.

[click] The outer loop is everything after you push: review, CI, merge, deploy, monitor, and back to planning. Slower, and shared with your team and the business. The framing is borrowed from software. For data it works the same, with one twist we'll get to at the end.
-->

<div class="grid grid-cols-2 gap-6 mt-24">
<div v-click><DmCard header="Inner loop · you, minutes to hours" tone="navy"><div class="text-lg">Design → implement → validate, on your machine</div><div class="text-sm mt-2" style="color: var(--dm-muted)">Change it, run it, test it, fix it. Dozens of times a day.</div></DmCard></div>
<div v-click><DmCard header="Outer loop · the team, days to weeks" tone="violet"><div class="text-lg">Plan → review → CI → deploy → operate</div><div class="text-sm mt-2" style="color: var(--dm-muted)">Slower, shared, more people involved</div></DmCard></div>
</div>
