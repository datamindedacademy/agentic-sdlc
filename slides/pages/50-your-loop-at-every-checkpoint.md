---
layout: default
outline: 50
tag: 'Your loop'
clicks: 5
---

# Your loop at every checkpoint

<div style="position: absolute; top: 1.2rem; right: 0; width: 34%"><Loops corner :lit="['inner']" /></div>

<svg class="dg" viewBox="0 40 860 320" style="margin-top: 0.8rem">
  <!-- callback: the inner loop from Part 1, grey -->
  <path d="M260 130 H520 A65 65 0 0 1 520 260 H260 A65 65 0 0 1 260 130 Z" style="fill:#f7f7fa;stroke:#b4b2c6;stroke-width:3"/>
  <path d="M370 123 L383 130 L370 137 Z" style="fill:#b4b2c6"/>
  <path d="M60 195 H186" style="stroke:#b4b2c6;stroke-width:2.5"/>
  <path d="M184 188 L196 195 L184 202 Z" style="fill:#b4b2c6"/>
  <path d="M272 253 L259 260 L272 267 Z" style="fill:#b4b2c6"/>
  <rect x="260" y="175" width="100" height="40" rx="5" :style="{ fill: '#fff', stroke: $clicks === 2 ? '#543edc' : '#b4b2c6', strokeWidth: 2, transition: 'all 0.3s' }"/>
  <text x="310" y="201" text-anchor="middle" :style="{ fontSize: '17px', fontWeight: 700, fill: $clicks === 2 ? '#543edc' : '#8a88a3', transition: 'fill 0.3s' }">Design</text>
  <rect x="408" y="175" width="100" height="40" rx="5" :style="{ fill: '#fff', stroke: $clicks === 3 ? '#543edc' : '#b4b2c6', strokeWidth: 2, transition: 'all 0.3s' }"/>
  <text x="458" y="201" text-anchor="middle" :style="{ fontSize: '17px', fontWeight: 700, fill: $clicks === 3 ? '#543edc' : '#8a88a3', transition: 'fill 0.3s' }">Write</text>
  <text x="598" y="128" style="font-size:14px;font-weight:700;fill:#8a88a3">Inner loop · you · minutes</text>
  <!-- the instruction file, already on the desk -->
  <rect x="34" y="96" width="156" height="50" rx="4" style="fill:#fff;stroke:#b4b2c6;stroke-width:1.5"/>
  <path d="M170 96 L190 116" style="stroke:#d6d5e0;stroke-width:1.5"/>
  <text x="112" y="117" text-anchor="middle" style="font-size:15px;font-weight:700;fill:#8a88a3">instruction file</text>
  <text x="112" y="136" text-anchor="middle" style="font-size:14px;fill:#8a88a3">one screen, by hand</text>
  <!-- 1 Explain, on the entry arrow -->
  <g v-click="1"><g :class="$clicks === 1 ? 'cur50' : 'done50'">
    <path d="M60 195 H186" class="k50"/>
    <path d="M184 188 L196 195 L184 202 Z" class="f50"/>
    <rect x="72" y="180" width="96" height="30" rx="15" class="p50"/>
    <text x="120" y="201" text-anchor="middle" class="w50">Explain</text>
    <path d="M120 210 V250" class="c50"/>
    <text x="120" y="298" text-anchor="middle" :class="$clicks >= 5 ? 'you50' : 'ptr50'">{{ $clicks >= 5 ? 'you: answer all 3' : 'cognitive debt' }}</text>
    <rect x="52" y="250" width="136" height="28" rx="4" class="r50"/>
    <text x="120" y="270" text-anchor="middle" class="t50">your 3 answers</text>
  </g></g>
  <!-- 2 Grill, on the loop at Design -->
  <g v-click="2"><g :class="$clicks === 2 ? 'cur50' : 'done50'">
    <path d="M310 90 V115" class="c50"/>
    <rect x="222" y="62" width="176" height="28" rx="4" class="r50"/>
    <text x="310" y="82" text-anchor="middle" class="t50">decisions · glossary</text>
    <rect x="270" y="115" width="80" height="30" rx="15" class="p50"/>
    <text x="310" y="136" text-anchor="middle" class="w50">Grill</text>
    <text :x="$clicks >= 5 ? 272 : 310" y="164" :text-anchor="$clicks >= 5 ? 'start' : 'middle'" :class="$clicks >= 5 ? 'you50' : 'ptr50'">{{ $clicks >= 5 ? 'you: decide, it gets recorded' : 'the interview at Decide' }}</text>
  </g></g>
  <!-- 3 Implement, from Write round to the test -->
  <g v-click="3"><g :class="$clicks === 3 ? 'cur50' : 'done50'">
    <path d="M468 130 H520 A65 65 0 0 1 520 260 H446" class="k50 arc50"/>
    <path d="M641 195 H664" class="c50"/>
    <rect x="529" y="180" width="112" height="30" rx="15" class="p50"/>
    <text x="585" y="201" text-anchor="middle" class="w50">Implement</text>
    <rect x="664" y="181" width="190" height="28" rx="4" class="r50"/>
    <text x="759" y="201" text-anchor="middle" class="t50">green checks · findings</text>
    <text x="759" y="228" text-anchor="middle" :class="$clicks >= 5 ? 'you50' : 'ptr50'">{{ $clicks >= 5 ? 'you: read the diff' : 'the gate · a clean desk' }}</text>
  </g></g>
  <!-- the test pill on the loop (drawn after the overlay so it stays on top) -->
  <rect x="378" y="248" width="66" height="24" rx="12" :style="{ fill: '#fff', stroke: $clicks === 3 ? '#543edc' : '#b4b2c6', strokeWidth: 2, transition: 'all 0.3s' }"/>
  <path d="M390 258 L394 262 L401 254" style="fill:none;stroke:#8a88a3;stroke-width:2"/>
  <text x="406" y="265" style="font-size:15px;fill:#8a88a3">test</text>
  <!-- 4 Retro, on the way back -->
  <g v-click="4"><g :class="$clicks === 4 ? 'cur50' : 'done50'">
    <path d="M376 260 H260 A65 65 0 0 1 195 195" class="k50 arc50"/>
    <path d="M273 252 L259 260 L273 268 Z" class="f50"/>
    <path d="M318 275 V300" class="c50"/>
    <rect x="278" y="245" width="80" height="30" rx="15" class="p50"/>
    <text x="318" y="266" text-anchor="middle" class="w50">Retro</text>
    <rect x="240" y="300" width="156" height="28" rx="4" class="r50"/>
    <text x="318" y="320" text-anchor="middle" class="t50">a better desk</text>
    <text v-if="$clicks >= 5" x="318" y="348" text-anchor="middle" class="you50">you: keep or drop each</text>
  </g></g>
  <!-- 5 what each step asks of you -->
  <g v-click="5">
    <rect x="486" y="286" width="368" height="62" rx="8" style="fill:#080635"/>
    <text x="670" y="312" text-anchor="middle" style="font-size:17px;font-weight:700;fill:#fff">A decision in docs/adr</text>
    <text x="670" y="336" text-anchor="middle" style="font-size:17px;font-weight:700;fill:#fff">is one the next session won’t guess.</text>
  </g>
</svg>

<style>
h1 { max-width: 62%; }
.cur50 { --a: #543edc; --pf: #543edc; --pt: #fff; --rc: #543edc; }
.done50 { --a: #b4b2c6; --pf: #fff; --pt: #8a88a3; --rc: #080635; }
.cur50 *, .done50 * { transition: all 0.3s; }
.k50 { stroke: var(--a); stroke-width: 2.5; }
.arc50 { stroke-width: 5; fill: none; }
.done50 .arc50 { stroke-width: 3; }
.f50 { fill: var(--a); }
.c50 { stroke: var(--a); stroke-width: 1.5; stroke-dasharray: 3 3; }
.p50 { fill: var(--pf); stroke: var(--a); stroke-width: 2; }
.w50 { font-size: 16px; font-weight: 700; fill: var(--pt); }
.r50 { fill: #fff; stroke: var(--rc); stroke-width: 1.5; }
.t50 { font-size: 15px; font-weight: 700; fill: var(--rc); }
.done50 .t50 { fill: #8a88a3; font-weight: 600; }
.ptr50 { font-size: 13px; fill: #8a88a3; }
.you50 { font-size: 14px; font-weight: 700; fill: #543edc; }
</style>

<!--
Here's your loop: the inner loop from this morning, with four steps on it, and each step is one command in the README. The instruction file is already on the agent's desk: AGENTS.md, one screen, written by hand.

[click] Explain: the agent walks you through the new spec and your own code, then asks you three questions. It leaves three answers only you can give. If you can't answer them, that's the cognitive debt from this morning, caught before it grows: you can only steer what you understand.

[click] Grill: the interview at Decide from this morning has a name in this repo, grilling. Before any code, the agent asks you one question at a time, each with a recommended answer, until no decision is left open. You take the recommendation or overrule it. A yes you can't explain is the agent's decision. The answers go into files: a short decision record per decision in docs/adr, and the words you agreed on in a glossary. That's what moves your change up the field.

[click] Implement: the agent writes code and tests together and runs make check, which runs the linter, a tool that flags sloppy code, and your tests, until everything is green. That's the gate from this morning. Then reviewers with a clean desk, ones that didn't write the code, read it: one against good practice, one against the spec. It leaves green checks and a list of findings.

[click] Retro: before you close the session, the agent reads it back and suggests what to change in the instruction file, the checks or the review. It leaves a better desk for the next session. If a step leaves nothing you can check, you skipped it. That's the bet behind your way of working: a record at every step, so the next change has one place to go.

[click] Each step also asks one thing of you, and that's what makes it your way of working. Explain: answer all three yourself. Grill: decide each question; taking the recommendation is fine, as long as the decision ends up in docs/adr. Implement: read the diff before you accept it. Retro: keep or drop each suggestion. What makes it different from Wout's checkpoint is the record: every decision is written down, so the next session, and the next person, builds on it instead of guessing again. Each command is on the checkpoint slide. Let's start: checkpoint 1.

Sources: README section 5 (Your toolbox: the default flow); Matt Pocock's skills, https://github.com/mattpocock/skills (MIT); Anthropic, Claude Code best practices, https://code.claude.com/docs/en/best-practices.
-->
