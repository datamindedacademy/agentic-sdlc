---
layout: default
outline: 21
tag: The colleague's desk
clicks: 5
source: 'Chroma: <a href="https://www.trychroma.com/research/context-rot">Context Rot</a>'
---

# They only know <span class="dm-accent">what's on the desk</span>

<!--
The agent has no memory between sessions. All it knows is what's in front of it right now, its context. [click] The tool's own instructions at the top. [click] Then your AGENTS.md, loaded every time. [click] The spec for this checkpoint. [click] And everything it reads and runs along the way: code, test output, lint output. That part grows with every step. [click] And more is not better. Chroma tested 18 models, and all of them got worse as the input grew. They call it context rot.

Sources: Chroma, Context Rot (public link on slide); Hannes's page 21-context-window.md.
-->

<div class="g2 mt-2" style="grid-template-columns: 1.3fr 1fr; align-items: center">
<svg class="dg" viewBox="0 0 520 310">
  <text x="10" y="12" class="dg-cap">CONTEXT: WHAT THE AGENT SEES NOW</text>
  <rect x="10" y="22" width="500" height="284" rx="6" fill="none" stroke="#080635" stroke-width="1.5"/>
  <g v-click="1"><rect x="22" y="34" width="476" height="38" rx="3" fill="#f2f2f4"/><text x="38" y="58" style="font-size:14px;font-weight:700;fill:#080635">Tool instructions</text></g>
  <g v-click="2"><rect x="22" y="78" width="476" height="38" rx="3" fill="#080635"/><text x="38" y="102" style="font-size:14px;font-weight:700;fill:#fff">AGENTS.md</text></g>
  <g v-click="3"><rect x="22" y="122" width="476" height="38" rx="3" fill="#543edc"/><text x="38" y="146" style="font-size:14px;font-weight:700;fill:#fff">Spec for this checkpoint</text></g>
  <g v-click="4"><rect x="22" y="166" width="476" height="128" rx="3" fill="#cacdf9"/><text x="38" y="190" style="font-size:14px;font-weight:700;fill:#080635">Code, test output, lint output</text><text x="38" y="282" class="dg-cap">GROWS WITH EVERY STEP</text></g>
</svg>
<div v-click="5" class="tb c auto"><div class="cap" style="color: var(--dm-coral)">Context rot</div><h3>18 of 18 models got worse with longer input</h3></div>
</div>
