---
layout: default
outline: 50
tag: Debrief
---

# Match the effort <span class="dm-accent">to how long the code lives</span>

<!--
So when do you one-shot?

[click] When you'll throw it away: a spike, a one-off analysis, a prototype to look at. Fine, go fast.

[click] When the code lives, changes and others build on it, run the loop. Especially when it touches data you can't easily restore.

[click] Most of what a data team ships lives for years. In the loop, people spend their time on judgement, not on typing. That's speed and control together.
-->

<div class="g2 mt-6"><div v-click class="tb ghost"><div class="i-ph-lightning-bold icon"></div><div class="cap">ONE-SHOT IS FINE</div><h3>Code you'll throw away</h3><ul><li>A spike to see if an idea works</li><li>A one-off analysis or data fix</li><li>A prototype to react to, not to keep</li></ul></div><div v-click class="tb v"><div class="i-ph-arrows-clockwise-bold icon"></div><div class="cap">RUN THE LOOP</div><h3>Code that lives and changes</h3><ul><li>Pipelines and tools others build on</li><li>Anything that gets a next checkpoint</li><li>Anything touching data you can't easily restore</li></ul></div></div><div v-click class="callout mt-6">Most of what a data team ships lives for years. People spend their time on <b>judgement</b>, not on typing, and the code stays changeable.</div>
