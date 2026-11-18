---
layout: default
outline: 54
tag: 'Checkpoints'
clicks: 4
---

# Checkpoint 3

<div v-if="$clicks < 3" style="margin-top: 2rem">
  <div class="cap54">REMEMBER</div>
  <p class="font-bold" style="font-size: 2rem; line-height: 1.3; margin-top: 0.6rem; color: var(--dm-navy)">A reviewer who didn't write it finds what your tests miss.</p>
  <div class="flex items-start" style="gap: 2.4rem; margin-top: 2.2rem">
    <div v-click="1" style="width: 15rem">
      <div :class="{ 'dg-dim': $clicks >= 2 }" style="transition: opacity 0.3s"><div class="chip54"><span class="i-ph-user-focus-bold"></span><div>a clean desk<br>a list you triage</div></div></div>
    </div>
    <div v-click="2" class="ck54"><Checklist :show="4" :active="[3]" /></div>
  </div>
</div>

<div v-else>
  <div style="position: absolute; top: 1.2rem; right: 3.2rem; width: 36%"><Loops corner :lit="['inner']" /></div>
  <div style="margin-top: 3.2rem; max-width: 62%">
    <div class="cap54">TASK</div>
    <div class="tk"><span class="n">1</span><code>make next</code></div>
    <div class="tk"><span class="n">2</span>fresh session</div>
    <div class="tk"><span class="n">3</span><span>read <code>specs/act_3.md</code> first</span></div>
    <div class="tk hl54"><span class="n" style="background: #fff">4</span><span>triage <code>REVIEW.md</code>, line by line</span></div>
  </div>
  <div class="side54">
    <div class="flex items-center gap-3" style="color: var(--dm-purple)">
      <span class="i-ph-timer-bold" style="display: inline-block; font-size: 3rem"></span>
      <span class="font-bold" style="font-size: 1.8rem">21 minutes</span>
    </div>
    <div v-click="4" class="tf54">Test first? New examples, locked, then prompt.</div>
  </div>
</div>

<style>
.cap54 { font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple); }
.chip54 { display: flex; align-items: center; gap: 0.7rem; padding: 0.7rem 1rem; border-radius: 8px; background: var(--dm-surface); font-weight: 700; font-size: 1.15rem; line-height: 1.3; color: #8a88a3; }
.chip54 > span { font-size: 1.6rem; flex: none; }
.ck54 { flex: 1; font-size: 15px; }
.tk { display: flex; align-items: center; gap: 1rem; margin-top: 0.9rem; font-size: 1.6rem; font-weight: 700; color: var(--dm-navy); }
.tk .n { display: inline-flex; align-items: center; justify-content: center; width: 2.2rem; height: 2.2rem; border-radius: 999px; background: var(--dm-authentic); color: var(--dm-purple); font-size: 1.1rem; flex: none; }
.tk code { font-size: 0.95em; }
.hl54 { background: var(--dm-authentic); border-left: 4px solid var(--dm-purple); border-radius: 6px; padding: 0.3rem 0.6rem; margin-left: calc(-0.6rem - 4px); width: fit-content; }
.side54 { position: absolute; top: 10rem; right: 3.2rem; width: 33%; }
.tf54 { display: inline-block; margin-top: 1.4rem; padding: 0.5rem 1.1rem; border: 2px dashed #543edc; border-radius: 1.2rem; color: #543edc; font-weight: 700; font-size: 1.1rem; line-height: 1.35; }
</style>

<!--
Your tests can fail now. But who wrote them? The same agent that wrote the code, so they share its blind spots. Checkpoint 3, and one sentence: a reviewer who didn't write the code finds what your tests miss.

[click] That's the reviewer with a clean desk from this morning, and its review is a list of claims you triage: fix or reject each line, with a reason.

[click] And the third question on the checklist: is the check independent of whoever wrote the code? The author doesn't get the last word on done.

[click] The task: make next, a fresh session, and read specs/act_3.md first. At Zending it's month-end, and finance finds 212 invoiced parcels that point at routes that don't exist. Every test passed. So who finds this? Same loop, and the review at the end of implement runs as always: it probes your tool on a real database as well as reading the code, and writes REVIEW.md. This time, read what the reviewer finds, and decide per line: fix it, or reject it with a reason. Then make score.

[click] Test first? Add this checkpoint's examples, lock them, then prompt. Twenty-one minutes of work.

TODO: VERIFY repo support for the examples folder and the lock hook. VERIFY the act 3 story line (212 invoiced parcels pointing at routes that don't exist) against the current act_3.md; it comes from the old deck.
-->
