---
layout: default
outline: 34
tag: Debrief
---

# Structure costs more, and is <span class="dm-accent">still far faster than you</span>

<!--
The fair question: isn't one-shot just faster? Yes.

[click] One-shot did three checkpoints in three minutes for under a dollar.

[click] Structured took 26 minutes and five dollars: six times the cost, eight times the time.

[click] And a person writing this by hand? The benchmark sizes a full problem at about 40 hours. Both are far faster than us. The question isn't one-shot versus human, it's what you pay at the next change. One-shot looks faster at the moment you ship, and sends the bill later.
-->

<div class="grid grid-cols-3 gap-6 mt-24">
<div v-click><Stat value="3 min" label="one-shot Sonnet, 3 checkpoints, $0.89" /></div>
<div v-click><Stat value="26 min" label="structured Sonnet, 3 checkpoints, $5.15" /></div>
<div v-click><Stat value="~40 h" label="a person, per full problem (SCB estimate)" /></div>
</div>
