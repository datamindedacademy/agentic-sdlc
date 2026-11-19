---
layout: default
outline: 15
tag: 'What a change needs'
clicks: 5
source: '<a href="https://aws.amazon.com/what-is/sdlc/">AWS, what is the SDLC</a>, retrieved 2026'
---

# Every change takes the same five steps

<div style="width: 92%; margin: 0.6rem auto 0">
<Loops icons ring :show="$clicks" :inner="0" :outer="0" :lit="[['base', 'decide', 'design', 'write', 'check', 'ship'][$clicks]]" :on="$clicks >= 5 ? ['base', 'decide', 'design', 'write', 'check'] : []">
  <circle v-for="x in [80, 250, 370, 615, 796]" :key="x" :cx="x" cy="240" r="7" style="fill: #b4b2c6" />
</Loops>
</div>

<!--
Now let's name what we just did. Every habit belongs to one of five steps, and every change takes the same five, in the same order. Under all of them runs version control: every step leaves a commit you can go back to.

[click] Decide: what we want, and what done means; Lien's ticket.

[click] Design: where it lives and how the pieces fit; the one shared table.

[click] Write: the code itself, that one line of SQL.

[click] Check: three different things that can say no, a test, a review and CI.

[click] Ship and run: it goes live the same way every time, and the alert watches it. If you've seen the textbook version, AWS lists six common phases: plan, design, implement, test, deploy and maintain. Same steps, folded into five. This is the map for the whole day, and it still misses one thing, which is why there's a gap after Write: a change doesn't walk through it once, from left to right.
-->
