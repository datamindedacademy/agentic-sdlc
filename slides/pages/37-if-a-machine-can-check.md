---
layout: default
outline: 37
tag: Who checks the checker
source: '<a href="https://martinfowler.com/articles/harness-engineering.html">Böckeler: Harness engineering for coding agent users</a>'
---

# If a machine can check it, <span class="dm-accent">make it a gate</span>

<!--
A rule in AGENTS.md is a suggestion: the agent follows it most of the time. [click] A gate is a check that must pass before work moves on: lint and tests on every push, and red means it doesn't merge. [click] And when it's red, the agent reads the failure and fixes it itself, before anyone looks. Rule of thumb, from Birgitta Böckeler: if you can write it as a rule, put it in code, not in the prompt. Gates are part of the harness from this morning: the notes suggest, the gates enforce.

Sources: .github/workflows/ci.yml; Hannes's page 37-ci-is-a-law.md.
-->

<div class="g2 mt-2">
  <div><div :class="$clicks >= 1 ? 'dg-dim' : ''" style="transition: opacity 0.3s"><div class="tb ghost"><div class="cap muted">IN AGENTS.md</div><h3>Rule in AGENTS.md: a suggestion</h3></div></div></div>
  <div v-click="1"><div class="tb" style="background: var(--dm-navy)"><div class="cap" style="color:#b3a7f2">IN CI</div><h3 style="color:#fff">A gate: must pass</h3></div></div>
</div>

<div v-click="1" class="mt-4">
<svg class="dg" viewBox="0 0 860 220">
  <defs>
    <marker id="arr-37" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
    <marker id="arr-37c" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#fc6b51"/></marker>
  </defs>
  <g class="dg-node"><rect x="20" y="40" width="160" height="54" rx="4"/><text x="100" y="72" text-anchor="middle" style="font-size:15px;font-weight:700">git push</text></g>
  <path d="M180 67 H228" class="dg-line" marker-end="url(#arr-37)"/>
  <g class="dg-node"><rect x="230" y="40" width="160" height="54" rx="4"/><text x="310" y="72" text-anchor="middle" style="font-size:15px;font-weight:700">lint</text></g>
  <path d="M390 67 H438" class="dg-line" marker-end="url(#arr-37)"/>
  <g class="dg-node"><rect x="440" y="40" width="160" height="54" rx="4"/><text x="520" y="72" text-anchor="middle" style="font-size:15px;font-weight:700">tests</text></g>
  <path d="M600 67 H648" class="dg-line" marker-end="url(#arr-37)"/>
  <g class="dg-solid"><rect x="650" y="40" width="160" height="54" rx="4"/><text x="730" y="72" text-anchor="middle" style="font-size:15px;font-weight:700">merge</text></g>
  <g v-click="2"><path d="M520 94 V170 H100 V96" class="dg-line" stroke="#fc6b51" style="stroke:#fc6b51" marker-end="url(#arr-37c)"/><text x="310" y="196" text-anchor="middle" style="font-size:14px;font-weight:700;fill:#fc6b51">RED: THE AGENT READS THE FAILURE AND FIXES IT</text></g>
</svg>
</div>
