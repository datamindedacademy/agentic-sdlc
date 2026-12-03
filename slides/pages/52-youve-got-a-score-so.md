---
layout: default
outline: 52
tag: 'Checkpoints'
clicks: 4
practice: true
source: 'Our dry run, Nov 2026, one run each'
---

# You've got a score. So has Wout.

<div v-if="$clicks < 3">
<div v-if="$clicks < 2" class="board63">
  <div class="row63 head63"><span /><span>hidden tests</span><span>erosion</span><span>verbosity</span><span>churn</span><span>minutes</span><span>cost $</span></div>
  <div class="row63 gl63" :style="{ opacity: $clicks >= 1 ? 1 : 0 }">
    <span /><span class="g63">does it work?</span><span class="v63">what the next person inherits</span><span class="g63" style="grid-column: span 2">what it took</span>
  </div>
  <div class="row63 you63" :class="{ lit: $clicks === 1 }">
    <span class="who63" style="color: #543edc"><span class="i-ph-users-bold"></span>You</span><span class="val63" :style="{ opacity: $clicks >= 1 ? 1 : 0 }">39/39</span><span class="val63" :style="{ opacity: $clicks >= 1 ? 1 : 0 }">0.00</span><span class="val63" :style="{ opacity: $clicks >= 1 ? 1 : 0 }">0.24</span><span class="val63" :style="{ opacity: $clicks >= 1 ? 1 : 0 }">–</span><span class="val63" :style="{ opacity: $clicks >= 1 ? 1 : 0 }">23</span><span class="val63" :style="{ opacity: $clicks >= 1 ? 1 : 0 }">0.38</span>
  </div>
  <div class="row63">
    <span class="who63" style="color: #7b74b8"><span class="i-ph-ticket-bold"></span>Wout</span><span class="val63" :style="{ opacity: $clicks >= 1 ? 1 : 0 }">39/39</span><span class="val63" :style="{ opacity: $clicks >= 1 ? 1 : 0 }">0.91</span><span class="val63" :style="{ opacity: $clicks >= 1 ? 1 : 0 }">0.49</span><span class="val63" :style="{ opacity: $clicks >= 1 ? 1 : 0 }">–</span><span class="val63" :style="{ opacity: $clicks >= 1 ? 1 : 0 }">1</span><span class="val63" :style="{ opacity: $clicks >= 1 ? 1 : 0 }">–</span>
  </div>
  <div class="row63 tie63" :style="{ opacity: $clicks >= 1 ? 1 : 0 }"><span /><span>dry run, checkpoint 1: tied on tests, not on erosion</span></div>
</div>
<div v-else>
  <div class="q63">Which decisions are written down?</div>
  <div class="cap63">YOUR GRILLING · DOCS/ADR</div>
  <div class="ans63">
    <div v-for="(a, i) in ['one handler per operation', 'skip a version that ran', 'errors: exit code 1']" :key="i" class="mine63">
      <div class="pill63">{{ a }}</div><div class="lab63">000{{ i + 1 }}</div>
    </div>
  </div>
  <div class="foot63">Written down, the next session builds on it.<br>Not written down, the agent guesses again.</div>
</div>
</div>
<div v-else style="position: relative">
  <div class="sd63" :style="{ transform: $clicks >= 4 ? 'scale(0.75)' : 'none' }">
    How much you hand over depends on<br><span :class="{ ul63: $clicks === 3 }">how well it’s written down</span> and what <span :class="{ ul63: $clicks >= 4 }">checks itself</span>.
  </div>
  <div class="brk63" :style="{ opacity: $clicks >= 4 ? 1 : 0 }">
    <div class="bq63">Could your tests ever fail?</div>
  </div>
</div>

<style>
.board63 { margin-top: 2.4rem; border: 1px solid var(--dm-lavender); border-radius: 8px; padding: 0.4rem 1.4rem 0.6rem; background: #fff; transition: opacity 0.3s; }
.row63 { position: relative; display: grid; grid-template-columns: 8rem repeat(6, 1fr); gap: 1rem; align-items: center; padding: 1rem 0.6rem; border-bottom: 1px solid var(--dm-lavender); border-radius: 6px; transition: background 0.3s; }
.row63:last-child { border-bottom: none; }
.row63.lit { background: #f3f1fd; }
.head63 { padding: 0.6rem 0.6rem 0; border-bottom: none; }
.head63 span { font-family: ui-monospace, Menlo, monospace; font-size: 13px; letter-spacing: 0.12em; text-transform: uppercase; color: var(--dm-muted); }
.gl63 { padding: 0.2rem 0.6rem 0.6rem; transition: opacity 0.4s; }
.g63 { font-size: 14px; color: #8a88a3; }
.v63 { grid-column: span 3; font-size: 14px; font-weight: 700; color: #543edc; border-top: 2.5px solid #543edc; padding-top: 0.25rem; text-align: center; }
.who63 { display: flex; align-items: center; gap: 0.5rem; font-weight: 700; font-size: 1.3rem; }
.who63 span { font-size: 1.5rem; }
.val63 { font-size: 1.3rem; font-weight: 700; color: var(--dm-navy); font-variant-numeric: tabular-nums; transition: opacity 0.3s; }
.cell63 { height: 1.6rem; border: 1.5px dashed #d6d5e0; border-radius: 4px; }
.q63 { margin-top: 2.6rem; text-align: center; font-weight: 700; font-size: 1.8rem; line-height: 1.35; color: var(--dm-navy); }
.cap63 { margin-top: 2.2rem; text-align: center; font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: #8a88a3; }
.ans63 { display: flex; justify-content: center; gap: 0.9rem; margin-top: 0.8rem; }
.ans63 > div { display: flex; flex-direction: column; align-items: center; gap: 0.4rem; }
.pill63 { padding: 0.45rem 1.1rem; border-radius: 999px; font-weight: 700; font-size: 1.2rem; }
.agt63 .pill63 { border: 2px solid #b4b2c6; color: #8a88a3; }
.mine63 .pill63 { background: #543edc; border: 2px solid #543edc; color: #fff; }
.lab63 { font-size: 0.95rem; color: #8a88a3; }
.mine63 .lab63 { color: #543edc; font-weight: 700; }
.foot63 { margin-top: 1.6rem; text-align: center; font-size: 1.2rem; font-weight: 700; color: var(--dm-navy); }
.sd63 { margin: 4.2rem auto 0; text-align: center; font-size: 1.6rem; font-weight: 700; line-height: 1.45; color: #8a88a3; transform-origin: top center; transition: transform 0.5s; }
.sd63 span { transition: color 0.3s; }
.ul63 { color: #543edc; text-decoration: underline; text-decoration-thickness: 3px; text-underline-offset: 5px; }
.tie63 { padding: 0.5rem 0.6rem 0.2rem; border-bottom: none; transition: opacity 0.4s; }
.tie63 span { font-size: 14px; color: #8a88a3; white-space: nowrap; }
.brk63 { position: absolute; left: 0; right: 0; top: 8.6rem; display: flex; flex-direction: column; align-items: center; gap: 1rem; transition: opacity 0.4s; }
.bq63 { font-weight: 700; font-size: 2.4rem; line-height: 1.2; color: var(--dm-navy); }
</style>

<!--
Two or three of you, read your row out loud next to Wout's. [pause, take two rows]

[click] Read a row left to right. Hidden tests first: does it work, and does everything from before still work? Then erosion and churn: what the next person inherits. Churn starts meaning something from the next checkpoint: it's how much you rewrote to fit the new requirement. In our dry run both rows passed all 39 hidden tests at this point, so expect yours to be close. Erosion didn't tie: 0.00 against Wout's 0.91. Wout was done in a minute; the steered run took 23 and cost 38 cents.

[click] Now a different question: which decisions are written down? Open docs/adr. [pause, take two answers: how many ADRs, what's in one] Taking the agent's recommendation is fine. What matters is that the decision is recorded: where the next operation goes, what happens when a version already ran. At checkpoint 2 you start a fresh session, and that session knows nothing. The ADRs are what it reads. Wout's agent decided the same things, but nothing was written down, so his next run guesses again.

[click] That's the first half of the sentence of the day: how well it's written down. Whatever isn't written down, the next session guesses. The second half is what checks itself.

[click] So, what checks itself? Checks itself means a check that runs without you, not the agent's say-so. Your own tests, the ones make check runs, came back green. But could they ever fail? The agent wrote the code and the tests together, so a test can pass without testing anything: it checks the wrong thing, or it would pass even if the feature were gone. The only way to know is to see it go red: break the code on purpose and watch the test fail. That's checkpoint 2.

TODO: VERIFY dry-run numbers may be stale since Wout got a better prompt (the old deck said 39 of 39 hidden tests for both rows at checkpoint 1; the narrative only says "tied").
-->
