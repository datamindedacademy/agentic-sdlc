---
layout: default
outline: 55
tag: 'Checkpoints'
clicks: 4
---

# The explain test

<div class="flex items-start" style="gap: 1.5rem; margin-top: -0.5rem">
<svg class="dg" viewBox="0 0 800 400" style="width: 70%">
  <!-- callback: cognitive debt, in grey -->
  <rect x="40" y="30" width="140" height="82" rx="6" style="fill:#fff;stroke:#b4b2c6;stroke-width:2"/>
  <path d="M56 46 H140 M56 58 H164" style="stroke:#dcdbe8;stroke-width:5;stroke-linecap:round"/>
  <Glyph kind="slot" :x="110" :y="86" />
  <Glyph kind="agent" tone="grey" :x="180" :y="30" />
  <text x="110" y="142" text-anchor="middle" style="font-size:20px;fill:#8a88a3">cognitive debt</text>
  <!-- the agent, closed -->
  <Glyph kind="agent" tone="grey" :x="60" :y="200" :s="1.4" />
  <path d="M36 176 L84 224" style="stroke:#8a88a3;stroke-width:3"/>
  <text x="60" y="256" text-anchor="middle" style="font-size:20px;fill:#8a88a3">agent closed</text>
  <!-- you, your neighbour, the open laptop -->
  <Glyph kind="head" tone="violet" :x="170" :y="320" :s="2.8" />
  <Glyph kind="head" :x="420" :y="320" :s="2.8" />
  <text x="170" y="384" text-anchor="middle" style="font-size:20px;font-weight:700;fill:#543edc">you</text>
  <text x="420" y="384" text-anchor="middle" style="font-size:20px;fill:#080635">neighbour</text>
  <path d="M246 352 L236 300 L326 292 L336 344 Z" style="fill:#fff;stroke:#080635;stroke-width:3;stroke-linejoin:round"/>
  <path d="M250 312 L290 308 M252 322 L306 317 M254 332 L282 330" style="stroke:#b4b2c6;stroke-width:4;stroke-linecap:round"/>
  <rect x="236" y="348" width="114" height="6" rx="2" style="fill:#4a4868"/>
  <path d="M120 354 H470 M222 354 V398 M356 354 V398" style="stroke:#080635;stroke-width:3;fill:none"/>
  <!-- your neighbour's questions -->
  <g v-click="1">
    <g :style="{ stroke: $clicks === 1 ? '#543edc' : 'none', strokeWidth: 2, transition: 'all 0.3s' }">
      <rect x="340" y="24" width="450" height="56" rx="12" style="fill:#f2f2f4"/>
    </g>
    <text x="364" y="61" style="font-size:26px;font-weight:700;fill:#080635">How is it structured?</text>
  </g>
  <g v-click="2">
    <g :style="{ stroke: $clicks === 2 ? '#543edc' : 'none', strokeWidth: 2, transition: 'all 0.3s' }">
      <rect x="340" y="98" width="450" height="56" rx="12" style="fill:#f2f2f4"/>
    </g>
    <text x="364" y="135" style="font-size:26px;font-weight:700;fill:#080635">One edge case</text>
  </g>
  <g v-click="3">
    <g :style="{ stroke: $clicks === 3 ? '#543edc' : 'none', strokeWidth: 2, transition: 'all 0.3s' }">
      <rect x="340" y="172" width="450" height="56" rx="12" style="fill:#f2f2f4"/>
    </g>
    <path d="M402 226 L420 272 L440 226 Z" style="fill:#f2f2f4"/>
    <text x="364" y="209" style="font-size:26px;font-weight:700;fill:#080635">Where would checkpoint 4 land?</text>
  </g>
</svg>
<div style="flex: 1; display: flex; flex-direction: column; justify-content: flex-end; gap: 2.5rem; margin-top: 6rem">
  <div class="flex items-center gap-2" style="color: var(--dm-purple)">
    <span class="i-ph-timer-bold" style="display: inline-block; font-size: 2.6rem"></span>
    <span class="font-bold" style="font-size: 1.6rem">8 minutes</span>
  </div>
  <div v-click="4">
    <div class="flex items-center gap-2 px-3 py-2 rounded-lg" style="border: 2px solid #7b74b8; color: #7b74b8; font-weight: 700; font-size: 1.1rem; white-space: nowrap; width: fit-content"><span class="i-ph-ticket-bold" style="display: inline-block; font-size: 1.5rem"></span>then Wout’s code</div>
    <div class="font-bold" style="margin-top: 0.7rem; padding-left: 0.3rem; color: var(--dm-navy); font-size: 1.1rem">which comes faster?</div>
  </div>
</div>
</div>

<!--
Time's up. Run make score if you haven't yet. One reviewer is left: you. Can you still explain the code without the agent? This is the cognitive debt from this morning, measured on your own code. In the loop, the agent questioned you. Now your neighbour does. Pair up, turn your screen to your neighbour, and explain your own code with the agent closed. Your neighbour asks three questions.

[click] How is it structured?

[click] One edge case: what happens with it? An edge case is an odd input: an empty table, a column that already exists, a migration run twice.

[click] Where would checkpoint 4 land, if the requirements changed once more?

[click] Then you explain Wout's code the same way: it's in the oneshot folder for your track, checkpoint_3. Notice which answers come faster, and roughly how many seconds each one takes; I'll ask for your times in the debrief. If you can't explain your code without the agent, it isn't yours yet. Eight minutes.

TODO: 8 minutes (story); align the README's 15 in the README pass after the deck. The grey corner callback copies the after-state of the cognitive-debt slide (36); check its final drawing with section C.
-->
