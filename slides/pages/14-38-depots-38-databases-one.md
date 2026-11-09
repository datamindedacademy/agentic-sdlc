---
layout: default
outline: 14
tag: Zending
clicks: 3
---

# 38 depots, 38 databases, one wiki page

<div class="g2 mt-4" style="grid-template-columns: 1fr 1fr; align-items: center">
  <div>
    <div v-click class="g2">
      <Stat value="38" label="depots" />
      <Stat value="120,000" label="parcels a day" />
    </div>
    <div v-click class="tb c mt-6">
      <div class="i-ph-warning-bold icon" style="color:var(--dm-coral)" />
      <div class="cap" style="color:#b8361f">The weak spot</div>
      <h3>Every schema change is someone running sqlite3 over SSH</h3>
      <p>One depot ran a script twice, another never got it.</p>
    </div>
  </div>
  <div v-click class="channel mt-2">
    <div class="channel-h"># data-team</div>
    <div class="msg"><div class="av" style="background:#36288f">LV</div><div><div class="who">Lien<span>depot operations</span></div><div class="txt">I need every depot to have the same tables, and to know which change ran where.</div></div></div>
  </div>
</div>

<!--
You're the new data engineer at Zending, a parcel company in Ghent. Made up, but you'll recognise it.

[click] 38 depots, each with its own SQLite database, 120,000 parcels a day. Local, because half the depots lose their internet several times a day, and a scanner that can't scan stops a van.

[click] The weak spot: every schema change is someone running sqlite3 over SSH, following a wiki page. Last month one depot got a script twice and another never got it.

[click] Lien runs depot operations, and she wants one thing: the same schema everywhere, and a record of what ran where.

Sources: README.md, section 1; Hannes's page 13-meet-zending.
-->
