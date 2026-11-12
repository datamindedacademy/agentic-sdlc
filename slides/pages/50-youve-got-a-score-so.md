---
layout: default
outline: 50
tag: 'The agent''s desk'
clicks: 4
---

# You've got a score. So has Wout.

<div v-if="$clicks < 3">
<div class="board63" :class="{ 'dg-dim': $clicks >= 2 }">
  <div class="row63 head63"><span /><span>hidden tests</span><span>erosion</span><span>churn</span></div>
  <div class="row63 gl63" :style="{ opacity: $clicks >= 1 ? 1 : 0 }">
    <span /><span class="g63">does it work?</span><span class="v63">what the next person inherits</span>
  </div>
  <div class="row63 you63" :class="{ lit: $clicks === 1 }">
    <span class="who63" style="color: #543edc"><span class="i-ph-users-bold"></span>You</span><span class="cell63" /><span class="cell63" /><span class="cell63" />
  </div>
  <div class="row63">
    <span class="who63" style="color: #7b74b8"><span class="i-ph-ticket-bold"></span>Wout</span><span class="cell63" /><span class="cell63" /><span class="cell63" />
  </div>
</div>
<div v-click="2" class="q63">Which decisions did you make?<br>Which did the agent make?</div>
</div>
<div v-else style="position: relative">
  <div class="ck63" :class="{ 'dg-dim': $clicks >= 4 }" :style="{ transform: $clicks >= 4 ? 'scale(0.7)' : 'none' }">
    <Checklist :show="4" :active="[1]" />
  </div>
  <div class="brk63" :style="{ opacity: $clicks >= 4 ? 1 : 0 }">
    <div class="bq63">Who wrote your tests?</div>
  </div>
</div>

<style>
.board63 { margin-top: 2.4rem; border: 1px solid var(--dm-lavender); border-radius: 8px; padding: 0.4rem 1.4rem 0.6rem; background: #fff; transition: opacity 0.3s; }
.row63 { position: relative; display: grid; grid-template-columns: 9rem 1fr 1fr 1fr; gap: 1.4rem; align-items: center; padding: 1rem 0.6rem; border-bottom: 1px solid var(--dm-lavender); border-radius: 6px; transition: background 0.3s; }
.row63:last-child { border-bottom: none; }
.row63.lit { background: #f3f1fd; }
.head63 { padding: 0.6rem 0.6rem 0; border-bottom: none; }
.head63 span { font-family: ui-monospace, Menlo, monospace; font-size: 13px; letter-spacing: 0.12em; text-transform: uppercase; color: var(--dm-muted); }
.gl63 { padding: 0.2rem 0.6rem 0.6rem; transition: opacity 0.4s; }
.g63 { font-size: 14px; color: #8a88a3; }
.v63 { grid-column: span 2; font-size: 14px; font-weight: 700; color: #543edc; border-top: 2.5px solid #543edc; padding-top: 0.25rem; text-align: center; }
.who63 { display: flex; align-items: center; gap: 0.5rem; font-weight: 700; font-size: 1.3rem; }
.who63 span { font-size: 1.5rem; }
.cell63 { height: 1.6rem; border: 1.5px dashed #d6d5e0; border-radius: 4px; }
.q63 { margin-top: 2rem; text-align: center; font-weight: 700; font-size: 1.8rem; line-height: 1.35; color: var(--dm-navy); }
.ck63 { width: 62%; margin: 1.4rem auto 0; font-size: 1.05rem; transform-origin: top center; transition: opacity 0.3s, transform 0.5s; }
.brk63 { position: absolute; left: 0; right: 0; top: 13.6rem; display: flex; flex-direction: column; align-items: center; gap: 1rem; transition: opacity 0.4s; }
.bq63 { font-weight: 700; font-size: 2.4rem; line-height: 1.2; color: var(--dm-navy); }
.chip63 { display: flex; align-items: center; gap: 0.6rem; font-weight: 700; font-size: 1.4rem; color: #fff; background: #543edc; border-radius: 999px; padding: 0.4rem 1.4rem; }
.chip63 span { font-size: 1.6rem; }
</style>

<!--
Two or three of you, read your row out loud next to Wout's. [pause, take two rows]

[click] Read a row left to right. Hidden tests first: does it work, and does everything from before still work? Then erosion and churn: what the next person inherits. In our dry run both rows tied on hidden tests at this point, so expect yours to be close.

[click] Now a different question. Which decisions in this checkpoint did you make, and which did the agent make for you without asking? [pause, take two answers] The ones it made for you are the ones nobody wrote down. That's Wout's whole checkpoint: every decision was the agent's guess, and his hidden tests can still be green.

[click] That's the first question on the hand-over checklist from the first part: is the task clear enough to write down? If it isn't, the agent guesses, and with one prompt and nobody watching, nobody notices the guess. That's the first half of the sentence of the day: what you decided on purpose. The next part is the second half: what checks itself.

[click] Your own tests, the ones make check runs, came back green. But who wrote those? Hold that question for the next part.
-->
