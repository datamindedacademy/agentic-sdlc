---
layout: default
outline: 37
tag: Review and gates
---

# A rule in the prompt is a suggestion, <span class="dm-accent">CI is a law</span>

<!--
Same idea as in the agents-in-production module.

[click] A rule in AGENTS.md is a suggestion. The agent follows it most of the time.

[click] A rule in CI is a law: lint and your tests run on every push, and red means it doesn't merge.

[click] And when it's red, the agent can read the failure and fix it itself, before anyone looks. Notice CI runs your tests, not the hidden ones. Writing tests is part of the work.
-->

<div class="g2 mt-4"><div v-click class="tb ghost"><div class="cap">IN AGENTS.md</div><h3>"Keep modules small. Run the tests."</h3><p>Followed most of the time. An agent in a hurry only needs the other times.</p></div><div v-click class="tb v"><div class="cap">IN CI</div><h3>make check on every push</h3><p>Lint plus <i>your own</i> tests. Red means it doesn't merge, whoever wrote it.</p></div></div><div style="width: 90%; margin: 0 auto"><div>
<svg class="dg" viewBox="0 0 860 240" style="margin-top: 0.6rem">
<defs><marker id="a27" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker><marker id="p27" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker></defs>
<text x="20" y="60" text-anchor="start" class="dg-cap" style="font-size:12px">CI · SAME CHECKS FOR PEOPLE AND AGENTS</text><g class="dg-node"><rect x="20" y="90" width="160" height="54" rx="4"/><text x="100.0" y="122.0" text-anchor="middle" style="font-size:15px;font-weight:700">git push</text></g><path d="M180 117 L228 117" class="dg-line" marker-end="url(#a27)"/><g class="dg-node"><rect x="230" y="90" width="160" height="54" rx="4"/><text x="310.0" y="122.0" text-anchor="middle" style="font-size:15px;font-weight:700">ruff check</text></g><path d="M390 117 L438 117" class="dg-line" marker-end="url(#a27)"/><g class="dg-node"><rect x="440" y="90" width="160" height="54" rx="4"/><text x="520.0" y="122.0" text-anchor="middle" style="font-size:15px;font-weight:700">pytest tests/</text></g><path d="M600 117 L648 117" class="dg-line" marker-end="url(#a27)"/><g class="dg-solid"><rect x="650" y="90" width="160" height="54" rx="4"/><text x="730.0" y="122.0" text-anchor="middle" style="font-size:15px;font-weight:700">merge</text></g>
<g v-click><path d="M520 144 V200 H100 V146" class="dg-line" stroke="#fc6b51" style="stroke:#fc6b51" marker-end="url(#a27)"/><text x="310" y="222" text-anchor="middle" style="font-size:13px;font-weight:700;fill:#fc6b51">red: the agent reads the failure and fixes it, no human needed</text></g>
</svg>
</div>
</div><p class="small mt-4">CI runs your tests, not the hidden ones: writing the tests is part of the work, the same as in your own repos.</p>
