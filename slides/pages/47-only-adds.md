---
layout: default
outline: 47
tag: Debrief
---

# One-shot only <span class="dm-accent">adds code</span>

<!--
Here's how you get there. This is churn: lines added and removed per checkpoint.

[click] The one-shot run added 100 lines and removed one, then added 271 and removed one. It bolts each new requirement on and never touches what's there.

[click] The structured run removed 15 lines at checkpoint 2 and 202 at checkpoint 3. It reshapes the code when the spec changes. That's refactoring paying down erosion. What does your churn column say?
-->

<div>
<svg class="dg" viewBox="0 0 860 320" style="margin-top: 0.6rem">
<defs><marker id="a33" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker><marker id="p33" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker></defs>
<rect x="560" y="2" width="14" height="14" rx="3" fill="#543edc"/><text x="580" y="14" style="font-size:13px">lines added</text><rect x="680" y="2" width="14" height="14" rx="3" fill="#7b74b8"/><text x="700" y="14" style="font-size:13px">lines removed</text><path d="M40 201 H840" stroke="#4a4868"/><g v-click><rect x="90" y="180.0" width="64" height="20.0" rx="3" fill="#543edc"/><text x="122" y="172.0" text-anchor="middle" style="font-size:14px;font-weight:700">+100</text><rect x="90" y="202" width="64" height="1.5" rx="3" fill="#7b74b8"/><text x="122" y="221.5" text-anchor="middle" style="font-size:14px;font-weight:700">−1</text><text x="122" y="282" text-anchor="middle" class="dg-note" style="font-size:12px">cp 2</text><rect x="180" y="145.8" width="64" height="54.2" rx="3" fill="#543edc"/><text x="212" y="137.8" text-anchor="middle" style="font-size:14px;font-weight:700">+271</text><rect x="180" y="202" width="64" height="1.5" rx="3" fill="#7b74b8"/><text x="212" y="221.5" text-anchor="middle" style="font-size:14px;font-weight:700">−1</text><text x="212" y="282" text-anchor="middle" class="dg-note" style="font-size:12px">cp 3</text><text x="167" y="304" text-anchor="middle" style="font-size:15px;font-weight:700">One-shot Sonnet</text></g><g v-click><rect x="510" y="161.8" width="64" height="38.2" rx="3" fill="#543edc"/><text x="542" y="153.8" text-anchor="middle" style="font-size:14px;font-weight:700">+191</text><rect x="510" y="202" width="64" height="3.0" rx="3" fill="#7b74b8"/><text x="542" y="223.0" text-anchor="middle" style="font-size:14px;font-weight:700">−15</text><text x="542" y="282" text-anchor="middle" class="dg-note" style="font-size:12px">cp 2</text><rect x="600" y="37.8" width="64" height="162.2" rx="3" fill="#543edc"/><text x="632" y="29.8" text-anchor="middle" style="font-size:14px;font-weight:700">+811</text><rect x="600" y="202" width="64" height="40.4" rx="3" fill="#7b74b8"/><text x="632" y="260.4" text-anchor="middle" style="font-size:14px;font-weight:700">−202</text><text x="632" y="282" text-anchor="middle" class="dg-note" style="font-size:12px">cp 3</text><text x="587" y="304" text-anchor="middle" style="font-size:15px;font-weight:700">Structured Sonnet</text></g>
</svg>
</div>
<p class="small">Lines of program code added and removed per checkpoint, database problem. Tests and docs not counted.</p>
