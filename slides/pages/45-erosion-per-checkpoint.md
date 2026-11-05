---
layout: default
outline: 45
tag: Debrief
source: Dry run, 2026-11-05
---

# One-shot starts eroded and <span class="dm-accent">stays that way</span>

<!--
Here's erosion per checkpoint for the same two Sonnet runs. The one-shot code starts at 0.91 and stays there: every new requirement lands in the same big functions.

[click] The structured run starts low and stays low, with a small bump at checkpoint 3 when the spec got harder. The gap isn't something that slowly builds up. It's there from the first checkpoint, and you pay for it at every change after. For comparison: the benchmark's own reference solution scores 0.54 at checkpoint 1.
-->

<div>
<svg class="dg" viewBox="0 0 860 310" style="margin-top: 0.6rem">
<defs><marker id="a32" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker><marker id="p32" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker></defs>
<path d="M100 212.5 H740" stroke="#f2f2f4"/><text x="90" y="216.5" text-anchor="end" class="dg-note">0.25</text><path d="M100 155.0 H740" stroke="#f2f2f4"/><text x="90" y="159.0" text-anchor="end" class="dg-note">0.50</text><path d="M100 97.5 H740" stroke="#f2f2f4"/><text x="90" y="101.5" text-anchor="end" class="dg-note">0.75</text><path d="M100 40.0 H740" stroke="#f2f2f4"/><text x="90" y="44.0" text-anchor="end" class="dg-note">1.00</text><path d="M100 270 H740" stroke="#4a4868"/><text x="120" y="296" text-anchor="middle" style="font-size:14px;font-weight:700">Checkpoint 1</text><text x="420" y="296" text-anchor="middle" style="font-size:14px;font-weight:700">Checkpoint 2</text><text x="720" y="296" text-anchor="middle" style="font-size:14px;font-weight:700">Checkpoint 3</text>
<text x="44" y="20" class="dg-note" style="font-size:12px">erosion (lower is better)</text>
<rect x="560" y="6" width="14" height="14" rx="3" fill="#7b74b8"/><text x="580" y="18" style="font-size:13px">One-shot Sonnet</text>
<g v-click="1"><rect x="700" y="6" width="14" height="14" rx="3" fill="#543edc"/><text x="720" y="18" style="font-size:13px">Structured Sonnet</text></g>
<path d="M120 60.7 L420 67.6 L720 81.4" stroke="#7b74b8" stroke-width="2" fill="none"/><circle cx="120" cy="60.7" r="6" fill="#7b74b8" stroke="#fff" stroke-width="2"/><text x="120" y="46.7" text-anchor="middle" style="font-size:14px;font-weight:700">0.91</text><circle cx="420" cy="67.6" r="6" fill="#7b74b8" stroke="#fff" stroke-width="2"/><text x="420" y="53.6" text-anchor="middle" style="font-size:14px;font-weight:700">0.88</text><circle cx="720" cy="81.4" r="6" fill="#7b74b8" stroke="#fff" stroke-width="2"/><text x="720" y="67.4" text-anchor="middle" style="font-size:14px;font-weight:700">0.82</text><text x="744" y="86.4" style="font-size:14px;font-weight:700">One-shot</text>
<g v-click="1"><path d="M120 237.8 L420 244.7 L720 217.1" stroke="#543edc" stroke-width="2" fill="none"/><circle cx="120" cy="237.8" r="6" fill="#543edc" stroke="#fff" stroke-width="2"/><text x="120" y="223.8" text-anchor="middle" style="font-size:14px;font-weight:700">0.14</text><circle cx="420" cy="244.7" r="6" fill="#543edc" stroke="#fff" stroke-width="2"/><text x="420" y="230.7" text-anchor="middle" style="font-size:14px;font-weight:700">0.11</text><circle cx="720" cy="217.1" r="6" fill="#543edc" stroke="#fff" stroke-width="2"/><text x="720" y="203.1" text-anchor="middle" style="font-size:14px;font-weight:700">0.23</text><text x="744" y="222.1" style="font-size:14px;font-weight:700">Structured</text></g>
</svg>
</div>
<p class="small">Our dry run, database problem, Sonnet, erosion after each checkpoint. Lower is better. Reference solution for checkpoint 1: 0.54.</p>
