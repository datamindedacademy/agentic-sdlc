---
layout: default
outline: 62
clicks: 4
tag: Which lane
source: '<a href="https://tdwi.org/articles/2023/05/04/data-downtime-nearly-doubled-survey.aspx">Monte Carlo survey via TDWI</a>'
---

# Four changes, <span class="dm-accent">three lanes</span>

<!--
In pairs, twelve minutes. Four Zending changes. Place each one on a lane with the four questions, and write down what would have to be true to move it to the workshop.

[click] Roll back 0012 on two depots tonight.

[click] A new returns schema the returns team hasn't specified yet.

[click] Make validate run in CI.

[click] Migrate the 38 depots' data to the new schema. That last one: how do you know the data survived? In data, validation runs twice: once on the code, and once on the data itself, by comparing it with the old system's output.

TODO: Spare cards for fast pairs: add the same index to all 38 depots; a one-off script to count orphaned parcels; rename a column every report uses.

Sources: Hannes's page 53-validation-twice.
-->

<div class="mt-2" style="display:grid;grid-template-columns:1.7fr 1fr 1fr 1fr;gap:0.5rem 0.9rem;align-items:center">
<div />
<div class="text-center"><Lane lane="ticket" /></div>
<div class="text-center"><Lane lane="workshop" /></div>
<div class="text-center"><Lane lane="pairing" /></div>
<template v-for="(c, i) in ['Roll back 0012 on two depots tonight', 'A new returns schema nobody has specified yet', 'Make validate run in CI', 'Migrate the 38 depots\' data to the new schema']" :key="i">
<div v-click="i + 1" class="tb auto" style="grid-column:1;padding-bottom:0.7rem"><p><b>{{ c }}</b></p></div>
<div v-click="i + 1" style="grid-column:2/5;display:grid;grid-template-columns:repeat(3,1fr);gap:0.9rem;height:100%"><div class="dashed" /><div class="dashed" /><div class="dashed" /></div>
</template>
</div>

<div class="callout mt-3">What would have to be true for the workshop?</div>

<style>
.dashed { border: 2px dashed var(--dm-lavender); border-radius: 6px; min-height: 2rem; }
</style>
