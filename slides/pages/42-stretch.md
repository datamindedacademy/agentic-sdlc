---
layout: default
outline: 42
tag: Hands-on
---

# Finished early? <span class="dm-accent">Bram is on call.</span>

<!--
If you finish early, Bram is on call. Friday, 18:04: a migration broke two depots and he needs it undone before the evening shift.

[click] That's Act 4, rollback. Before you start, count how many places rollback touches in your code, and in Wout's.

[click] Act 5: three teams writing migrations, so dependencies and a validate command.

[click] Or the ETL track: same company, the nightly scan feed.

[click] Or measure a context tool, or try another workflow on a fresh track.
-->

<div class="g2 mt-2" style="grid-template-columns: 1.3fr 1fr"><div class="channel"><div class="channel-h"># incidents</div><div class="msg"><div class="av" style="background:#36288f">BR</div><div><div class="who">Bram<span>Friday 18:04</span></div><div class="txt">Migration 0012 went out to all depots at 17:30. Liège and Namur scanners now fail on <code>no such column: route_code</code>.</div></div></div><div class="msg"><div class="av" style="background:#36288f">BR</div><div><div class="who">Bram<span>18:05</span></div><div class="txt">I need 0012 <b>undone</b> there. Not a new migration that hopefully reverses it. The evening shift loads vans at 19:00.</div></div></div></div><div class="rows"><div v-click><span class="n">01</span><div><b>Act 4: rollback</b><p><code>make next</code>. Count the places rollback touches in your code, and in Wout's.</p></div></div><div v-click><span class="n">02</span><div><b>Act 5: three teams, one schema</b><p>Dependencies between migrations and a <code>validate</code> command for CI.</p></div></div><div v-click><span class="n">03</span><div><b>The ETL track</b><p><code>make start TRACK=etl</code>: Zending's nightly scan feed, five dialects of "delivered".</p></div></div><div v-click><span class="n">04</span><div><b>Measure, or try another workflow</b><p>RTK on and off, or superpowers / pstack on a fresh track.</p></div></div></div></div>
