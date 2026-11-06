---
layout: default
outline: 11
tag: The big picture
clicks: 4
---

# Go right, and machines have to do the checking

<!--
Now the three lanes. [click] Pairing sits top left: you're there for every step, and you check as it happens. [click] The ticket sits bottom right: the agent does everything alone, and little is checked. [click] The workshop sits top right: the agent works alone, and machines do the checking a person did in pairing. [click] That's the one sentence as a picture. Every step you hand over removes a person who used to catch mistakes. You only stay high on the right if something else catches them. That's why the companies that let agents work alone built their checks first.

Sources: research note B, patterns across companies.
-->

<div style="width: 88%; margin: 0 auto">
<LaneMap :lanes="['pairing', 'ticket', 'workshop'].slice(0, $clicks)" :arrow="$clicks >= 4" />
</div>
