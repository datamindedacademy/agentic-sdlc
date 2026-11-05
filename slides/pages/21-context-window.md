---
layout: default
outline: 21
tag: Design before code
---

# The agent only knows <span class="dm-accent">what's in its context</span>

<!--
An agent has no memory between sessions and can't ask a colleague. All it knows is what's in its context window. The harness puts its own instructions at the top.

[click] Then your AGENTS.md, which is loaded every time.

[click] Skills: only their name and a one-line description are always there; the full skill loads when the task needs it.

[click] The spec for this checkpoint.

[click] And everything it reads and runs along the way: code, test output, lint output. That last part grows with every step. And more context is not better context: Chroma tested 18 models and all of them got worse as the input grew.
-->

<div style="width: 92%; margin: 0 auto"><div>
<svg class="dg" viewBox="0 0 860 300" style="margin-top: 0.6rem">
<defs><marker id="a16" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker><marker id="p16" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker></defs>
<rect x="30" y="16" width="420" height="280" rx="6" fill="none" stroke="#080635" stroke-width="1.5"/><rect x="40" y="286" width="400" height="14" rx="3" fill="none"/><text x="30" y="10" text-anchor="start" class="dg-cap" style="font-size:12px">THE AGENT'S CONTEXT WINDOW, TOP TO BOTTOM</text><rect x="40" y="26" width="400" height="30" rx="3" fill="#f2f2f4"/><text x="56" y="46.0" style="font-size:13px;font-weight:700;fill:#080635">Harness instructions and tool list</text><path d="M448 41.0 H470" stroke="#4a4868"/><text x="478" y="45.0" class="dg-note" style="font-size:13px">comes with OpenCode or Claude Code</text><g v-click><rect x="40" y="60" width="400" height="34" rx="3" fill="#080635"/><text x="56" y="82.0" style="font-size:13px;font-weight:700;fill:#fff">AGENTS.md</text><path d="M448 77.0 H470" stroke="#4a4868"/><text x="478" y="81.0" class="dg-note" style="font-size:13px">always loaded · keep it short</text></g><g v-click><rect x="40" y="98" width="400" height="22" rx="3" fill="#cacdf9"/><text x="56" y="114.0" style="font-size:13px;font-weight:700;fill:#080635">Skill names and descriptions</text><path d="M448 109.0 H470" stroke="#4a4868"/><text x="478" y="113.0" class="dg-note" style="font-size:13px">always loaded · a line each</text><rect x="40" y="124" width="400" height="40" rx="3" fill="none" stroke="#543edc" stroke-dasharray="4 3"/><text x="56" y="149.0" style="font-size:13px;font-weight:700;fill:#080635">Skill body: grilling, explain-the-code …</text><path d="M448 144.0 H470" stroke="#4a4868"/><text x="478" y="148.0" class="dg-note" style="font-size:13px">loaded only when the task needs it</text></g><g v-click><rect x="40" y="168" width="400" height="40" rx="3" fill="#543edc"/><text x="56" y="193.0" style="font-size:13px;font-weight:700;fill:#fff">The spec for this checkpoint</text><path d="M448 188.0 H470" stroke="#4a4868"/><text x="478" y="192.0" class="dg-note" style="font-size:13px">what to build</text></g><g v-click><rect x="40" y="212" width="400" height="70" rx="3" fill="#cacdf9"/><text x="56" y="252.0" style="font-size:13px;font-weight:700;fill:#080635">Code it read, test and lint output</text><path d="M448 247.0 H470" stroke="#4a4868"/><text x="478" y="251.0" class="dg-note" style="font-size:13px">grows with every step: keep it relevant</text></g>
</svg>
</div>
</div><div class="callout mt-2"><b>Garbage in, garbage out</b>: what isn't in the context doesn't exist, and what's stale gets built on. <b>More is not better</b>: Chroma tested 18 models, all got worse as the input grew.</div>
