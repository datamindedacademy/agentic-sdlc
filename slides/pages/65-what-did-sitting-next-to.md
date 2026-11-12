---
layout: default
outline: 65
tag: 'Debrief'
clicks: 2
source: '<a href="https://www.anthropic.com/research/AI-assistance-coding-skills">Anthropic</a>, randomised trial, 52 engineers, Jan 2026'
---

# What did sitting next to it keep?

<div :class="{ 'dg-dim': $clicks >= 2 }" class="flex justify-center gap-12 mt-8">
  <div class="bdg" style="border-color: #543edc; color: #543edc"><span class="i-ph-users-bold ic"></span><div class="nm">your code</div><div class="slot">seconds</div></div>
  <div class="bdg" style="border-color: #7b74b8; color: #7b74b8"><span class="i-ph-ticket-bold ic"></span><div class="nm">Wout's code</div><div class="slot">seconds</div></div>
</div>

<div v-click="1"><div :class="{ 'dg-dim': $clicks >= 2 }" class="text-center mt-5" style="font-size: 1.15rem; color: #8a88a3">You know your own code best.</div></div>

<div v-click="2" class="mt-6" style="width: 72%; margin-left: auto; margin-right: auto">
  <svg class="dg" viewBox="0 0 640 112" style="width: 100%">
    <text x="190" y="36" text-anchor="end" style="font-size: 19px; font-weight: 700; fill: #8a88a3">handing it the code</text>
    <path d="M204 8 V104" style="stroke: #b4b2c6; stroke-width: 1.5" />
    <rect x="204" y="16" width="152" height="28" rx="3" style="fill: #b4b2c6" />
    <text x="368" y="39" style="font-size: 24px; font-weight: 700; fill: #8a88a3">under 40%</text>
    <text x="190" y="88" text-anchor="end" style="font-size: 19px; font-weight: 700; fill: #543edc">asking it why</text>
    <rect x="204" y="68" width="247" height="28" rx="3" style="fill: #543edc" />
    <text x="463" y="91" style="font-size: 24px; font-weight: 700; fill: #543edc">65%+</text>
  </svg>
  <div class="text-center mt-2" style="font-size: 1rem; color: var(--dm-navy)">quiz score on a new library</div>
</div>

<style>
.bdg { display: grid; grid-template-columns: auto auto; grid-template-rows: auto auto; column-gap: 1rem; row-gap: 0.4rem; align-items: center; border: 2px solid; border-radius: 10px; padding: 0.8rem 1.2rem; }
.bdg .ic { grid-row: span 2; font-size: 2.6rem; }
.bdg .nm { font-weight: 700; font-size: 1.2rem; }
.bdg .slot { border: 2px dashed #b4b2c6; border-radius: 6px; padding: 0.3rem 1.2rem; font-size: 0.95rem; color: #8a88a3; text-align: center; min-width: 8rem; }
</style>

<!--
How fast could you answer your neighbour's questions about your own code? And about Wout's? [pause, take three or four answers and write the times on the badges]

[click] Same honesty here: you always know your own code best, because you were there for every decision. So this doesn't prove your code is easier to take over than Wout's.

[click] What the explain test can't show, a study can: sitting next to the agent keeps the deciding and the understanding. Anthropic ran a randomised trial in January 2026 with 52 mostly junior engineers learning a new Python library. Afterwards, the group that used an AI assistant averaged 50% on a quiz about it; the group that coded by hand averaged 67%. Usage patterns that leaned on delegating the code averaged under 40%; patterns built on asking conceptual questions scored 65% or higher. A small study, on one library, with no significant speed gain, by a company that sells coding agents, with a result against its own interest. How you use the agent matters more than whether you use it. The papers and reports behind today are in the handout. So step back: where does the exercise sit on the map?
-->
