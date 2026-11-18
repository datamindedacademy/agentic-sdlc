---
layout: default
outline: 37
tag: 'Spec-driven development'
whatif: true
clicks: 5
source: '<a href="https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html">Levels: Böckeler, martinfowler.com, 2025</a>'
---

# One word, five meanings

<svg class="dg" viewBox="0 0 860 280" style="margin-top: 3.4rem">
  <defs>
    <marker id="arr-31" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
    <linearGradient id="fade-31v" x1="0" y1="0" x2="0" y2="1"><stop offset="0.45" stop-color="#543edc"/><stop offset="1" stop-color="#543edc" stop-opacity="0"/></linearGradient>
    <linearGradient id="fade-31g" x1="0" y1="0" x2="0" y2="1"><stop offset="0.45" stop-color="#b4b2c6"/><stop offset="1" stop-color="#b4b2c6" stop-opacity="0"/></linearGradient>
  </defs>

  <!-- card 1: a prompt -->
  <g>
    <rect x="14" y="70" width="152" height="150" rx="8" :style="{ fill: '#fff', stroke: $clicks === 0 ? '#543edc' : '#b4b2c6', strokeWidth: 2, transition: 'stroke 0.3s' }"/>
    <path d="M24 98 A10 10 0 0 1 34 88 H146 A10 10 0 0 1 156 98 V168 A10 10 0 0 1 146 178 H58 L40 196 V178 H34 A10 10 0 0 1 24 168 Z" style="fill: #f7f7fb; stroke: #b4b2c6; stroke-width: 1.5"/>
    <text v-for="(l, j) in ['create a days_late', 'feature, make no', 'mistakes please']" :key="l" x="90" :y="116 + j * 22" text-anchor="middle" :style="{ fontSize: '14px', fill: $clicks === 0 ? '#080635' : '#8a88a3', transition: 'fill 0.3s' }">{{ l }}</text>
    <text x="90" y="250" text-anchor="middle" style="font-size: 16px; fill: #8a88a3">a prompt</text>
  </g>

  <!-- card 2: a plan you throw away -->
  <g v-click="1">
    <rect x="184" y="70" width="152" height="150" rx="8" :style="{ fill: '#fff', stroke: `url(#${$clicks === 1 ? 'fade-31v' : 'fade-31g'})`, strokeWidth: 2, strokeDasharray: '6 4' }"/>
    <text x="202" y="98" :style="{ fontFamily: 'ui-monospace, Menlo, monospace', fontSize: '13px', letterSpacing: '0.14em', fill: $clicks === 1 ? '#543edc' : '#8a88a3' }">PLAN</text>
    <text v-for="j in 3" :key="j" x="202" :y="103 + j * 26" :style="{ fontSize: '14px', fontWeight: 700, fill: $clicks === 1 ? '#080635' : '#8a88a3', transition: 'fill 0.3s' }">{{ j }}</text>
    <path d="M220 124 H312 M220 150 H300 M220 176 H306" style="stroke: #e3e2ec; stroke-width: 7; stroke-linecap: round"/>
    <text x="260" y="250" text-anchor="middle" style="font-size: 16px; fill: #8a88a3">a plan you throw away</text>
  </g>

  <!-- card 3: a ticket that lives -->
  <g v-click="2">
    <rect x="354" y="70" width="152" height="150" rx="8" :style="{ fill: '#fff', stroke: $clicks === 2 ? '#543edc' : '#b4b2c6', strokeWidth: 2, transition: 'stroke 0.3s' }"/>
    <text x="372" y="98" :style="{ fontFamily: 'ui-monospace, Menlo, monospace', fontSize: '13px', letterSpacing: '0.14em', fill: $clicks === 2 ? '#543edc' : '#8a88a3' }">TICKET</text>
    <path d="M354 108 H506" style="stroke: #b4b2c6; stroke-width: 1.5; stroke-dasharray: 4 4"/>
    <path d="M372 126 H480 M372 144 H466 M372 162 H474" style="stroke: #e3e2ec; stroke-width: 7; stroke-linecap: round"/>
    <text v-for="(l, j) in ['Leave out:', 'cancelled']" :key="l" x="372" :y="188 + j * 19" :style="{ fontSize: '15px', fontWeight: 700, fill: $clicks === 2 ? '#543edc' : '#8a88a3', transition: 'fill 0.3s' }">{{ l }}</text>
    <text x="430" y="250" text-anchor="middle" style="font-size: 16px; fill: #8a88a3">a ticket that lives</text>
  </g>

  <!-- card 4: examples that run -->
  <g v-click="3">
    <rect x="524" y="70" width="152" height="150" rx="8" :style="{ fill: '#fff', stroke: $clicks === 3 ? '#543edc' : '#b4b2c6', strokeWidth: 2, transition: 'stroke 0.3s' }"/>
    <text x="600" y="126" text-anchor="middle" :style="{ fontFamily: 'ui-monospace, Menlo, monospace', fontSize: '16px', fontWeight: 700, fill: $clicks === 3 ? '#080635' : '#8a88a3' }">Fri → Mon → 1</text>
    <g transform="translate(600 168)">
      <circle r="15" style="fill: #8fdb3d"/>
      <path d="M-7 0 L-2 5.5 L7 -5.5" style="fill: none; stroke: #fff; stroke-width: 3; stroke-linecap: round; stroke-linejoin: round"/>
    </g>
    <text x="600" y="250" text-anchor="middle" style="font-size: 16px; fill: #8a88a3">examples that run</text>
  </g>

  <!-- card 5: the only source -->
  <g v-click="4">
    <rect x="694" y="70" width="152" height="150" rx="8" :style="{ fill: '#fff', stroke: $clicks === 4 ? '#543edc' : '#b4b2c6', strokeWidth: 2, transition: 'stroke 0.3s' }"/>
    <rect x="740" y="82" width="60" height="28" rx="4" :style="{ fill: '#fff', stroke: $clicks === 4 ? '#543edc' : '#8a88a3', strokeWidth: 2 }"/>
    <text x="770" y="101" text-anchor="middle" :style="{ fontSize: '14px', fontWeight: 700, fill: $clicks === 4 ? '#543edc' : '#8a88a3' }">spec</text>
    <path d="M770 112 V134" style="stroke: #080635; stroke-width: 2" marker-end="url(#arr-31)"/>
    <g style="fill: #fff; stroke: #b4b2c6; stroke-width: 1.5">
      <rect x="752" y="138" width="46" height="34" rx="3"/>
      <rect x="746" y="144" width="46" height="34" rx="3"/>
      <rect x="740" y="150" width="46" height="34" rx="3"/>
    </g>
    <text x="763" y="172" text-anchor="middle" style="font-family: ui-monospace, Menlo, monospace; font-size: 13px; fill: #8a88a3">&lt;/&gt;</text>
    <text x="770" y="206" text-anchor="middle" style="font-size: 13px; fill: #8a88a3">code regenerated</text>
    <text x="770" y="250" text-anchor="middle" style="font-size: 16px; fill: #8a88a3">the only source</text>
  </g>

  <!-- 5: Böckeler's three levels -->
  <g v-click="5" style="stroke: #080635; stroke-width: 2; fill: none">
    <path d="M190 60 V50 H330 V60"/>
    <path d="M360 60 V50 H670 V60"/>
    <path d="M700 60 V50 H840 V60"/>
    <g text-anchor="middle" style="stroke: none; fill: #080635; font-size: 16px; font-weight: 700">
      <text x="260" y="38">spec-first</text>
      <text x="515" y="38">spec-anchored</text>
      <text x="770" y="38">spec-as-source</text>
    </g>
  </g>
</svg>

<!--
Ask five people what a spec is and you get five answers, all for the same change. At one end, the prompt: create a days_late feature, make no mistakes please. Birgitta Böckeler, who writes about agents on Martin Fowler's site, calls what happened to the term semantic diffusion: it drifted until, for some people, spec just means a detailed prompt.

[click] Next, a plan the agent writes before it codes, requirements, design, tasks, used for this one change and then thrown away. In her trials, published in October 2025, Kiro and GitHub's spec-kit worked mostly here.

[click] Then a ticket that lives: Lien's, kept after the change shipped and updated when we learned about cancelled parcels. That's the spec from a minute ago.

[click] Then examples that run: Friday to Monday gives 1, written so a machine checks it every time. That's the ticket's done-when line, made to run; we'll come back to it.

[click] And at the far end, the spec as the only source: people edit only the spec, and the code is generated from it, again and again. In 2025 one tool, Tessl, was exploring that; its site no longer talks about it.

[click] Böckeler gives the ways of working names. Spec-first: write the spec before the agent codes, and use it for that task. Spec-anchored: keep the spec after the change is done; examples that run are kept too, so we put them here. Spec-as-source: the spec is the only thing a person edits. A prompt gets no name: nothing on it is decided or kept. Doing any of these on purpose is what people call spec-driven development. So when someone says they do it, ask which one they mean. With that many meanings it's easy to oversell, so what isn't it?
-->
