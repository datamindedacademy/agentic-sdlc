---
layout: default
outline: 60
tag: 'Who reviews'
clicks: 4
---

# The explain test

<div class="flex items-start" style="gap: 1.5rem; margin-top: -0.5rem">
<svg class="dg" viewBox="0 0 800 400" style="width: 66%">
  <!-- the agent, closed -->
  <Glyph kind="agent" tone="grey" :x="70" :y="236" :s="1.4" />
  <path d="M46 212 L94 260" style="stroke:#8a88a3;stroke-width:3"/>
  <text x="70" y="286" text-anchor="middle" style="font-size:15px;fill:#8a88a3">agent closed</text>
  <!-- you, your neighbour, the open laptop -->
  <Glyph kind="head" tone="violet" :x="170" :y="320" :s="2.8" />
  <Glyph kind="head" :x="420" :y="320" :s="2.8" />
  <text x="170" y="380" text-anchor="middle" style="font-size:15px;font-weight:700;fill:#543edc">you</text>
  <text x="420" y="380" text-anchor="middle" style="font-size:15px;fill:#080635">neighbour</text>
  <path d="M246 352 L236 300 L326 292 L336 344 Z" style="fill:#fff;stroke:#080635;stroke-width:3;stroke-linejoin:round"/>
  <path d="M250 312 L290 308 M252 322 L306 317 M254 332 L282 330" style="stroke:#b4b2c6;stroke-width:4;stroke-linecap:round"/>
  <rect x="236" y="348" width="114" height="6" rx="2" style="fill:#4a4868"/>
  <path d="M120 354 H470 M210 354 V398 M376 354 V398" style="stroke:#080635;stroke-width:3;fill:none"/>
  <!-- your neighbour's questions -->
  <g v-click="1">
    <g :style="{ stroke: $clicks === 1 ? '#543edc' : 'none', strokeWidth: 2, transition: 'all 0.3s' }">
      <rect x="360" y="24" width="400" height="56" rx="12" style="fill:#f2f2f4"/>
    </g>
    <text x="380" y="59" style="font-size:15px;font-family:ui-monospace,Menlo,monospace;fill:#543edc">1</text>
    <text x="404" y="60" style="font-size:21px;font-weight:700;fill:#080635">How is it structured?</text>
  </g>
  <g v-click="2">
    <g :style="{ stroke: $clicks === 2 ? '#543edc' : 'none', strokeWidth: 2, transition: 'all 0.3s' }">
      <rect x="360" y="98" width="400" height="56" rx="12" style="fill:#f2f2f4"/>
    </g>
    <text x="380" y="133" style="font-size:15px;font-family:ui-monospace,Menlo,monospace;fill:#543edc">2</text>
    <text x="404" y="134" style="font-size:21px;font-weight:700;fill:#080635">One edge case</text>
  </g>
  <g v-click="3">
    <g :style="{ stroke: $clicks === 3 ? '#543edc' : 'none', strokeWidth: 2, transition: 'all 0.3s' }">
      <rect x="360" y="172" width="400" height="56" rx="12" style="fill:#f2f2f4"/>
    </g>
    <path d="M402 226 L420 272 L440 226 Z" style="fill:#f2f2f4"/>
    <text x="380" y="207" style="font-size:15px;font-family:ui-monospace,Menlo,monospace;fill:#543edc">3</text>
    <text x="404" y="208" style="font-size:21px;font-weight:700;fill:#080635">Where would checkpoint 4 land?</text>
  </g>
</svg>
<div style="flex: 1; display: flex; flex-direction: column; gap: 2.5rem; margin-top: 1rem">
  <div class="flex items-center gap-2" style="color: var(--dm-purple)">
    <span class="i-ph-timer-bold" style="display: inline-block; font-size: 2.6rem"></span>
    <span class="font-bold" style="font-size: 1.6rem">10 min</span>
  </div>
  <div v-click="4">
    <div class="flex items-center gap-2 px-3 py-2 rounded-lg" style="border: 2px solid #7b74b8; color: #7b74b8; font-weight: 700; font-size: 1.1rem; white-space: nowrap; width: fit-content"><span class="i-ph-ticket-bold" style="display: inline-block; font-size: 1.5rem"></span>then Wout’s code</div>
    <div class="font-bold" style="margin-top: 0.7rem; padding-left: 0.3rem; color: var(--dm-navy); font-size: 1.1rem">which comes faster?</div>
  </div>
</div>
</div>

<!--
Time's up. Run make score if you haven't yet. One reviewer is left: you. You decided what to do with every finding. Can you still explain the code without the agent? Last hands-on block: the explain test. In the loop, the agent questioned you. Now your neighbour does, with the agent closed. Pair up, swap screens, and explain your own code to your neighbour, with no agent to ask. Your neighbour asks three questions.

[click] How is it structured?

[click] One edge case: what happens with it? An edge case is an odd input: an empty table, a column that already exists, a migration run twice.

[click] Where would checkpoint 4 land, if the requirements changed once more?

[click] Then do the same for Wout's code, in the oneshot folder for your track, checkpoint_3. Notice which answers come faster, and roughly how long each one takes. It's the test of taking over the last shift's station: can you work at it without calling them? If you can't explain your code without the agent, it isn't yours yet. Keep your answer to which came faster for the debrief. Ten minutes.

TODO: Decided: 10 minutes (8 if Part 2 must be 2 h 45); align the README's 15 in the README pass after the deck. The story's debrief mentions three badges; this slide follows the README and uses two (yours and Wout's), so the study slide does too.
-->
