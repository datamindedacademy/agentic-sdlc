---
layout: default
outline: 38
tag: Beyond the inner loop
---

# In data, <span class="dm-accent">validation runs twice</span>

<!--
Here's the twist for data. In software, once code is tested and deployed, it behaves the same tomorrow.

[click] In data you test code and dev data while you build, like today.

[click] But the data changes every day, so validation has to run again at every load in production, even when nobody touched the code. In a Monte Carlo survey, a vendor, so a grain of salt, 74% of data teams said the business finds data issues before they do. Green tests, wrong numbers. Remember the orphaned row.
-->

<div class="grid grid-cols-2 gap-6 mt-24">
<div v-click><DmCard header="Inner loop" tone="navy"><div class="text-lg">Code tests and data tests on dev data, while you build</div></DmCard></div>
<div v-click><DmCard header="Every load in production" tone="violet"><div class="text-lg">Data tests again, even when nobody touched the code</div><div class="text-sm mt-2" style="color: var(--dm-muted)">74% say the business finds data issues first (Monte Carlo 2023, vendor survey)</div></DmCard></div>
</div>
