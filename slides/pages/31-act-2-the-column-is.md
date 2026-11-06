---
layout: default
outline: 31
tag: Hands-on
clicks: 4
---

# Act 2: the column is there, <span class="dm-accent">the data isn't</span>

<!--
Act 2. [click] Your tool worked: every depot has the new column. It's also empty everywhere: 41,000 parcels without a delivery window. [click] Antwerp tried to fix it by hand and stopped halfway. [click] Wout: transform, move, backfill, all or nothing. His is already done. [click] Your focus: the spec changes under you for the first time. Check where the new operations go before you let the agent loose.

Sources: story act_2.md (hidden branch); Hannes's page 33-act-2.md.
-->

<div class="g2 mt-2" style="grid-template-columns: 1.45fr 1fr">
<div class="channel"><div class="channel-h"># data-team</div>
<div v-click="1" class="msg"><div class="av" style="background:#36288f">LV</div><div><div class="who">Lien<span>Tuesday 10:05</span></div><div class="txt">Every depot has <code>delivery_window</code> now. It's also empty everywhere: "no delivery window" on 41,000 parcels. The old values are still in <code>window_text</code>.</div></div></div>
<div v-click="2" class="msg"><div class="av" style="background:#36288f">LV</div><div><div class="who">Lien<span>10:06</span></div><div class="txt">And Antwerp: someone added the column by hand, then the copy failed halfway. For an hour the scanners refused to load the route. I never want "halfway" again.</div></div></div>
<div v-click="3" class="msg"><div class="av" style="background:#7b74b8">WD</div><div><div class="who">Wout<span>10:20</span></div><div class="txt">Data migrations: transform, move, backfill. All or nothing. Mine already does it, 40 seconds.</div></div></div>
</div>
<div v-click="4" class="tb v auto" style="align-self:center"><div class="cap">Focus this checkpoint</div><h3>Check where the new operations go before the agent starts</h3></div>
</div>
