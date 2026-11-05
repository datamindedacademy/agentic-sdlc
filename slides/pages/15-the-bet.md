---
layout: default
outline: 15
tag: Why
---

# Wout's bet: <span class="dm-accent">one prompt against your loop</span>

<!--
On your first day with the tool, Wout makes you an offer.

[click] He'll paste each spec into an agent, one prompt, no fiddling, and on Friday you compare whose version you'd rather maintain.

[click] That's make oneshot: Wout's agent, running in the background on the same spec.

[click] The hidden tests are the depots' acceptance tests.

[click] And 'rather maintain' is the rest of the board: erosion, verbosity, churn, and the explain test. Let's see who wins.
-->

<div class="g2 mt-2" style="grid-template-columns: 1.3fr 1fr"><div class="channel"><div class="channel-h"># data-team</div><div class="msg"><div class="av" style="background:#080635">WD</div><div><div class="who">Wout<span>Monday 09:12</span></div><div class="txt">Tell you what. I'll paste each spec into an agent, one prompt, no fiddling, and let it run. You do your thing with your design docs and your reviews.</div></div></div><div v-click class="msg"><div class="av" style="background:#080635">WD</div><div><div class="who">Wout<span>09:12</span></div><div class="txt">Friday we look at whose version we'd rather maintain. ☕</div></div></div></div><div class="rows"><div v-click><span class="n">01</span><div><b>Wout's agent = <code>make oneshot</code></b><p>Each spec as one prompt, in the background, no AGENTS.md, nobody steering.</p></div></div><div v-click><span class="n">02</span><div><b>The depot's acceptance = hidden tests</b><p>Does it do what the spec says, and does everything from before still work?</p></div></div><div v-click><span class="n">03</span><div><b>"Rather maintain" = the other columns</b><p>Erosion, verbosity, churn, and whether you can explain the code.</p></div></div></div></div>
