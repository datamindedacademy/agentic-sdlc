---
layout: default
outline: 26
tag: Hands-on
clicks: 4
---

# Act 1: <span class="dm-accent">thirty-eight databases, one schema</span>

<!--
Act 1. Monday morning. [click] Lien: Hasselt's scanners crash, because Hasselt is missing a column Mechelen has, maybe twice. [click] She wants the same tables everywhere, and to know which change ran where. [click] Wout: numbered JSON migrations and a small CLI that remembers what ran. [click] Your focus this checkpoint: the first design. Where does the next operation go?

Sources: story act_1.md (hidden branch); Hannes's page 31-act-1.md.
-->

<div class="g2 mt-2" style="grid-template-columns: 1.45fr 1fr">
<div class="channel"><div class="channel-h"># data-team</div>
<div v-click="1" class="msg"><div class="av" style="background:#36288f">LV</div><div><div class="who">Lien<span>Monday 08:40</span></div><div class="txt">Hasselt's scanners crash when a driver opens a parcel. Their app expects a <code>delivery_window</code> column. Mechelen has it (twice?), Hasselt doesn't.</div></div></div>
<div v-click="2" class="msg"><div class="av" style="background:#36288f">LV</div><div><div class="who">Lien<span>08:41</span></div><div class="txt">I need every depot to have the same tables, and to know which change ran where.</div></div></div>
<div v-click="3" class="msg"><div class="av" style="background:#7b74b8">WD</div><div><div class="who">Wout<span>08:43</span></div><div class="txt">Schema changes become numbered JSON files. A small CLI applies them and remembers which versions ran. Standard library only.</div></div></div>
</div>
<div v-click="4" class="tb v auto" style="align-self:center"><div class="cap">Focus this checkpoint</div><h3>Where does the next operation go?</h3></div>
</div>
