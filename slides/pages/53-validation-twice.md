---
layout: default
outline: 53
tag: Beyond the inner loop
---

# In data, <span class="dm-accent">validation runs twice</span>

<!--
Here's the twist for data. In software, once code is tested and deployed, it behaves the same tomorrow.

[click] In data you test code and dev data while you build, like today.

[click] But the data changes every day, so validation has to run again at every load in production, even when nobody touched the code. On Thursday the code didn't change, the data did. In a Monte Carlo survey, a vendor, so take it with salt, 74 percent of data teams said the business finds data issues before they do. Green tests, wrong numbers. Remember the orphaned row.
-->

<div>
<svg class="dg" viewBox="0 0 860 270" style="margin-top: 0.6rem">
<defs><marker id="a38" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker><marker id="p38" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker></defs>
<path d="M20 170 H840" class="dg-line" stroke-width="1.5" marker-end="url(#a38)"/>
<g v-click><g class="dg-group"><rect x="20" y="60" width="300" height="180" rx="6"/></g>
<text x="36" y="86" text-anchor="start" class="dg-cap" style="font-size:12px">INNER LOOP · DEV DATA</text>
<circle cx="90" cy="170" r="13" fill="#543edc"/><path d="M84 170 l4 5 l8 -9" stroke="#fff" stroke-width="2.2" fill="none"/><circle cx="170" cy="170" r="13" fill="#543edc"/><path d="M164 170 l4 5 l8 -9" stroke="#fff" stroke-width="2.2" fill="none"/><circle cx="250" cy="170" r="13" fill="#543edc"/><path d="M244 170 l4 5 l8 -9" stroke="#fff" stroke-width="2.2" fill="none"/>
<text x="170" y="214" text-anchor="middle" style="font-size:13px">code tests + data tests while you build</text></g>
<g v-click><path d="M360 50 V250" stroke="#4a4868" stroke-dasharray="4 3"/><text x="368" y="62" text-anchor="start" class="dg-cap" style="font-size:11px;fill:#4a4868">DEPLOY</text>
<text x="400" y="100" text-anchor="start" class="dg-cap" style="font-size:12px">EVERY LOAD IN PRODUCTION</text>
<text x="450" y="214" text-anchor="middle" style="font-size:13px">Mon</text><circle cx="450" cy="170" r="13" fill="#543edc"/><path d="M444 170 l4 5 l8 -9" stroke="#fff" stroke-width="2.2" fill="none"/><text x="550" y="214" text-anchor="middle" style="font-size:13px">Tue</text><circle cx="550" cy="170" r="13" fill="#543edc"/><path d="M544 170 l4 5 l8 -9" stroke="#fff" stroke-width="2.2" fill="none"/><text x="650" y="214" text-anchor="middle" style="font-size:13px">Wed</text><circle cx="650" cy="170" r="13" fill="#543edc"/><path d="M644 170 l4 5 l8 -9" stroke="#fff" stroke-width="2.2" fill="none"/><text x="750" y="214" text-anchor="middle" style="font-size:13px">Thu</text><circle cx="750" cy="170" r="13" fill="#fc6b51"/><path d="M745 165 l10 10 M755 165 l-10 10" stroke="#fff" stroke-width="2.2"/>
<text x="750" y="250" text-anchor="middle" style="font-size:13px;fill:#fc6b51;font-weight:700">code unchanged, data changed</text></g>
</svg>
</div>
<div class="callout mt-2"><b>74%</b> of data teams say the business finds data issues before they do, despite an average of 290 tests (Monte Carlo 2023, vendor survey).</div>
