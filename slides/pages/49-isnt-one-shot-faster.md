---
layout: default
outline: 49
tag: Debrief
---

# Structure costs more, and is <span class="dm-accent">still far faster than you</span>

<!--
The fair question: isn't one-shot just faster? Yes.

[click] One-shot did three checkpoints in three minutes for under a dollar.

[click] Structured took 26 minutes and five dollars: six times the cost, eight times the time.

[click] And a person writing this by hand? The benchmark sizes a full problem at about 40 hours. On this scale both agent runs are a rounding error.

[click] So the question isn't one-shot versus human. It's what you pay at the next change.
-->

<div>
<svg class="dg" viewBox="0 0 860 280" style="margin-top: 0.6rem">
<defs><marker id="a35" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker><marker id="p35" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker></defs>
<text x="20" y="20" text-anchor="start" class="dg-cap" style="font-size:12px">THREE CHECKPOINTS OF THE DATABASE PROBLEM, WALL-CLOCK TIME</text><g v-click><text x="20" y="66" style="font-size:15px;font-weight:700">One-shot Sonnet</text><rect x="210" y="46" width="4.0" height="30" rx="4" fill="#7b74b8"/><text x="224.0" y="67" style="font-size:14px;font-weight:700;fill:#080635">3 min · $0.89</text></g><g v-click><text x="20" y="146" style="font-size:15px;font-weight:700">Structured Sonnet</text><rect x="210" y="126" width="6.5" height="30" rx="4" fill="#543edc"/><text x="226.4" y="147" style="font-size:14px;font-weight:700;fill:#080635">26 min · $5.15</text></g><g v-click><text x="20" y="226" style="font-size:15px;font-weight:700">A person, by hand</text><rect x="210" y="206" width="600.0" height="30" rx="4" fill="#080635"/><text x="220.0" y="227" style="font-size:14px;font-weight:700;fill:#fff">≈ 40 hours (benchmark's estimate)</text></g>
</svg>
</div>
<div v-click class="callout mt-2">The real comparison isn't one-shot versus structured, it's <b>what you pay at the next change</b>. One-shot looks faster on the day you ship and sends the bill later.</div>
