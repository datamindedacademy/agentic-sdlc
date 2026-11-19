---
layout: default
outline: 40
tag: 'Spec-driven development'
whatif: true
clicks: 5
---

# Where a spec moves you on the field

<div style="position: relative; width: 70%; margin: 0.4rem 0 0 9%">
<Field card-w="12rem" :stair="true" grey :cards="[
  { label: 'written spec', note: 'spec‑first, spec‑anchored', x: 0.17, y: 0.8, tone: $clicks === 2 ? 'violet' : 'grey' },
  { label: 'examples that run', note: 'owned, in a hook', x: 0.565, y: 0.66, tone: $clicks === 3 ? 'violet' : 'navy' },
  { label: 'spec-as-source', note: 'few teams\nare there yet', x: 0.96, y: 0.74, tone: 'grey', dashed: true },
].slice(0, Math.max(0, $clicks - 1))">
  <defs>
    <marker id="arr-34v" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" style="fill: #543edc"/></marker>
    <marker id="arr-34g" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" style="fill: #b4b2c6"/></marker>
  </defs>
  <!-- 1: the prompt bubble from the five meanings, grey (callback) -->
  <g v-click="1">
    <g transform="translate(251 255) scale(1.3) translate(-90 -133)">
      <path d="M24 98 A10 10 0 0 1 34 88 H146 A10 10 0 0 1 156 98 V168 A10 10 0 0 1 146 178 H58 L40 196 V178 H34 A10 10 0 0 1 24 168 Z" style="fill: #f7f7fb; stroke: #b4b2c6; stroke-width: 1.5"/>
      <text v-for="(l, j) in ['create a days_late', 'feature, make no', 'mistakes please']" :key="l" x="90" :y="116 + j * 22" text-anchor="middle" style="font-size: 14px; fill: #8a88a3">{{ l }}</text>
    </g>
  </g>
  <g v-click="2"><path d="M251 188 V134" :style="{ fill: 'none', stroke: $clicks === 2 ? '#543edc' : '#b4b2c6', strokeWidth: 3, strokeDasharray: '1 7', strokeLinecap: 'round' }" :marker-end="`url(#arr-34${$clicks === 2 ? 'v' : 'g'})`"/></g>
  <g v-click="3"><path d="M346 206 L414 168" :style="{ fill: 'none', stroke: $clicks === 3 ? '#543edc' : '#b4b2c6', strokeWidth: 3, strokeDasharray: '1 7', strokeLinecap: 'round' }" :marker-end="`url(#arr-34${$clicks === 3 ? 'v' : 'g'})`"/></g>
</Field>
</div>

<div v-click="5" class="text-center" style="margin-top: 0.4rem">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">REMEMBER</div>
  <div class="font-bold" style="font-size: 1.35rem; color: var(--dm-navy)">A spec is only as strong as the check that runs it.</div>
</div>

<!--
Back on the field. Across, checks that run without you; up, how well it's written down.

[click] Bottom left, the prompt: create a days_late feature, make no mistakes please. Nothing written down, and nothing checks it.

[click] Write a real spec, spec-first or spec-anchored, and the change moves straight up. The agent knows much more. But nothing checks it yet: the agent can read the spec and still ignore part of it, as Böckeler saw.

[click] Turn the done-when into examples that run, owned by a person, run in a hook, and the change moves up and right, as far right as the checks it brings.

[click] Up in the far corner, spec-as-source: both at the maximum, people edit only the spec and the code is regenerated. As far as we can tell, few teams are there yet; in 2025 the one tool exploring it called it more future than product, and Böckeler got different code each time from the same spec.

[click] So remember: a spec is only as strong as the check that runs it. How far up and right a change has to be before you hand it over depends on the change, and the four questions help you decide. Now let's put the whole morning in one picture.
-->
