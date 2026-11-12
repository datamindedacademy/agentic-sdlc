---
layout: default
outline: 24
tag: 'Where agents fit'
clicks: 2
source: '<a href="https://arxiv.org/abs/2603.24755">SlopCodeBench, arXiv 2603.24755</a> (2026)'
---

# Write: passes today, hard to change tomorrow

<div class="grid gap-8 mt-6" style="grid-template-columns: 2.7fr 1fr; align-items: center">
<svg class="dg" viewBox="0 0 640 300">
  <defs><marker id="arr-23" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker></defs>
  <!-- a benchmark: one task, one fix, done -->
  <g :class="$clicks >= 1 ? 'dg-dim' : ''">
    <text x="10" y="20" style="font-size:14px;fill:#8a88a3">a benchmark:</text>
    <text x="10" y="38" style="font-size:14px;fill:#8a88a3">one task, one score</text>
    <rect x="10" y="56" width="120" height="46" rx="4" style="fill:#fff;stroke:#080635;stroke-width:1.5"/>
    <text x="70" y="85" text-anchor="middle" style="font-size:16px;font-weight:700">task</text>
    <path d="M70 104 V136" class="dg-line" style="stroke-width:1.5" marker-end="url(#arr-23)"/>
    <rect x="10" y="140" width="120" height="46" rx="4" style="fill:#fff;stroke:#080635;stroke-width:1.5"/>
    <text x="70" y="169" text-anchor="middle" style="font-size:16px;font-weight:700">fix</text>
    <circle cx="70" cy="228" r="18" style="fill:#8fdb3d"/>
    <path d="M61 228 L67.5 234.5 L80 221" style="fill:none;stroke:#080635;stroke-width:3"/>
  </g>
  <!-- one tool, five checkpoints: the code grows (click 1), then the tangled share shows (click 2) -->
  <g v-click="1">
    <path d="M170 250 H630" style="stroke:#b4b2c6;stroke-width:1.5"/>
    <g style="fill:#e6e4f2">
      <rect x="180" y="214" width="76" height="36" rx="3"/>
      <rect x="270" y="184" width="76" height="66" rx="3"/>
      <rect x="360" y="148" width="76" height="102" rx="3"/>
      <rect x="450" y="110" width="76" height="140" rx="3"/>
      <rect x="540" y="66" width="76" height="184" rx="3"/>
    </g>
    <text x="218" y="274" text-anchor="middle" style="font-size:14px">checkpoint 1</text>
    <text x="308" y="274" text-anchor="middle" style="font-size:14px">2</text>
    <text x="398" y="274" text-anchor="middle" style="font-size:14px">3</text>
    <text x="488" y="274" text-anchor="middle" style="font-size:14px">4</text>
    <text x="578" y="274" text-anchor="middle" style="font-size:14px">5</text>
    <text x="180" y="32" style="font-size:15px;fill:#8a88a3">new spec at each checkpoint</text>
    <text x="630" y="32" text-anchor="end" style="font-size:15px;font-style:italic;fill:#8a88a3">illustrative</text>
    <text x="164" y="160" text-anchor="middle" transform="rotate(-90 164 160)" style="font-size:14px;fill:#8a88a3">code size</text>
  </g>
  <g v-click="2">
    <g style="fill:#543edc">
      <rect x="180" y="214" width="76" height="6" rx="2"/>
      <rect x="270" y="184" width="76" height="20" rx="2"/>
      <rect x="360" y="148" width="76" height="42" rx="2"/>
      <rect x="450" y="110" width="76" height="70" rx="2"/>
      <rect x="540" y="66" width="76" height="110" rx="2"/>
    </g>
    <rect x="180" y="44" width="14" height="14" rx="2" style="fill:#543edc"/>
    <text x="202" y="56" style="font-size:15px;fill:#543edc;font-weight:700">tangled code</text>
  </g>
</svg>
<div v-click="2"><Stat value="77%" label="of runs: code more tangled over time" /></div>
</div>

<!--
Write. This is the station in every demo, and the agent is strong here. So why does code still go wrong? Part of the answer is how we test agents. A benchmark is a fixed set of tasks with an automatic scorer. Most give the agent one task: it writes one fix, the tests decide, done.

[click] Real code lives longer. A 2026 benchmark called SlopCodeBench builds one tool over several checkpoints, and at each checkpoint the spec changes. A spec is the written description of what to build, and here it changes the way requirements change at work. The agent has to extend its own code each time, and the code grows.

[click] In 77% of the runs, the agent's code got more tangled as the checkpoints went on. Tangled here means the complexity piles up in a few places, like one function that ends up doing three jobs, so each next change gets harder. Passes today, harder to change tomorrow. It's like taking over the last shift's station: every dish got cooked, and nothing is where you'd look for it. For Lien, the agent writes days_late in a minute; whether the next person can still change it is the open question. Keeping code easy to change while the spec keeps moving is what you'll practise in the exercise. Now the station where the most has changed: Check.
-->
