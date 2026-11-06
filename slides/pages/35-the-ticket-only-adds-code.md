---
layout: default
outline: 35
tag: Who checks the checker
source: 'Our dry run, database problem, Sonnet'
---

# The ticket only <span class="dm-accent">adds code</span>

<!--
Erosion tells you the code got tangled. Churn tells you how it got there: bolted on, or reshaped. Here it is from our dry run: lines added and lines removed at each checkpoint. [click] The ticket added 100 lines and removed one, then added 271 and removed one. Every new requirement gets bolted on, and nothing that's there is touched. [click] The workshop removed 15 lines at checkpoint 2 and 202 at checkpoint 3. It reshapes the code when the spec changes. What does your churn column say?

Sources: Our dry run, results-table.md (database problem, Sonnet); Hannes's page 47-only-adds.md.
-->

<div class="g2 mt-2">
<div v-click>
  <div><Lane lane="ticket" /></div>
  <svg class="dg" viewBox="0 0 400 290" style="margin-top: 0.4rem">
    <path d="M10 195 H390" stroke="#4a4868"/>
    <rect x="70" y="175" width="80" height="20" rx="3" fill="#7b74b8"/>
    <text x="110" y="167" text-anchor="middle" style="font-size:15px;font-weight:700">+100</text>
    <rect x="70" y="197" width="80" height="3" rx="3" fill="#7b74b8" opacity="0.5"/>
    <text x="110" y="218" text-anchor="middle" style="font-size:15px;font-weight:700">−1</text>
    <text x="110" y="278" text-anchor="middle" class="dg-cap">CHECKPOINT 2</text>
    <rect x="240" y="141" width="80" height="54" rx="3" fill="#7b74b8"/>
    <text x="280" y="133" text-anchor="middle" style="font-size:15px;font-weight:700">+271</text>
    <rect x="240" y="197" width="80" height="3" rx="3" fill="#7b74b8" opacity="0.5"/>
    <text x="280" y="218" text-anchor="middle" style="font-size:15px;font-weight:700">−1</text>
    <text x="280" y="278" text-anchor="middle" class="dg-cap">CHECKPOINT 3</text>
  </svg>
</div>
<div v-click>
  <div><Lane lane="workshop" /></div>
  <svg class="dg" viewBox="0 0 400 290" style="margin-top: 0.4rem">
    <path d="M10 195 H390" stroke="#4a4868"/>
    <rect x="70" y="157" width="80" height="38" rx="3" fill="#080635"/>
    <text x="110" y="149" text-anchor="middle" style="font-size:15px;font-weight:700">+191</text>
    <rect x="70" y="197" width="80" height="3" rx="3" fill="#080635" opacity="0.5"/>
    <text x="110" y="218" text-anchor="middle" style="font-size:15px;font-weight:700">−15</text>
    <text x="110" y="278" text-anchor="middle" class="dg-cap">CHECKPOINT 2</text>
    <rect x="240" y="33" width="80" height="162" rx="3" fill="#080635"/>
    <text x="280" y="25" text-anchor="middle" style="font-size:15px;font-weight:700">+811</text>
    <rect x="240" y="197" width="80" height="40" rx="3" fill="#080635" opacity="0.5"/>
    <text x="280" y="256" text-anchor="middle" style="font-size:15px;font-weight:700">−202</text>
    <text x="280" y="278" text-anchor="middle" class="dg-cap">CHECKPOINT 3</text>
  </svg>
</div>
</div>
<p class="small">Lines added (solid) and removed (faded) per checkpoint, database problem. Tests and docs not counted.</p>
