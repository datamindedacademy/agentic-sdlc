---
layout: default
outline: 13
tag: Why
---

# Meet Zending: 38 depots, <span class="dm-accent">38 databases</span>

<!--
Let me set the stage. For the next three hours you're the new data engineer at Zending, a parcel company in Ghent. Made up, but you'll recognise it.

[click] 38 depots, each with its own SQLite database, 120,000 parcels a day, and schema changes rolled out from a wiki page.

[click] Why a local database? Because half the depots lose their internet several times a day, and a scanner that can't scan stops a van.

[click] The weak spot: every schema change is someone SSHing into each box. Last month one depot got a script twice, another never got it, and the warehouse load broke for a week.
-->

<p class="lead">For the next three hours you're the new data engineer at Zending, a Ghent parcel-delivery scale-up. A made-up company, a very real problem.</p><div class="g3 mt-4"><div v-click><Stat value="38" label="depots, each with its own SQLite database" /></div><div v-after><Stat value="120,000" label="parcels a day, scanned at the depots" /></div><div v-after><Stat value="1 wiki page" label="the way schema changes are rolled out today" /></div></div><div class="g2 mt-6"><div v-click class="tb "><div class="i-ph-warehouse-bold icon"></div><div class="cap">WHY A LOCAL DATABASE</div><h3>A scanner that can't scan stops a van</h3><p>Half the depots sit on industrial estates where the internet drops several times a day. The handheld scanners write to a SQLite box at the depot, which syncs to the warehouse every night.</p></div><div v-click class="tb c"><div class="i-ph-warning-bold icon"></div><div class="cap">THE WEAK SPOT</div><h3>Schema changes by hand, over SSH</h3><p>Last month Mechelen got the same script twice and Hasselt never got it. The warehouse load failed for a week before anyone knew why.</p></div></div>
