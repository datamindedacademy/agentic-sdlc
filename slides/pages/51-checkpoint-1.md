---
layout: default
outline: 51
tag: 'Checkpoints'
clicks: 3
---

# Checkpoint 1

<div v-if="$clicks < 2" style="margin-top: 2rem">
  <div class="cap51">REMEMBER</div>
  <p class="font-bold" style="font-size: 2rem; line-height: 1.3; margin-top: 0.6rem; color: var(--dm-navy)">Write the decisions down before the agent writes code.</p>
  <div v-click="1" class="ck51"><Checklist :show="4" :active="[1]" /></div>
</div>

<div v-else>
  <div style="position: absolute; top: 1.2rem; right: 3.2rem; width: 36%"><Loops corner :lit="['inner']" /></div>
  <div style="margin-top: 3.2rem; max-width: 60%">
    <div class="cap51">TASK</div>
    <div class="tk"><span class="n">1</span>fresh session</div>
    <div class="tk"><span class="n">2</span><span>read <code>specs/act_1.md</code> first</span></div>
  </div>
  <div class="side51">
    <div class="flex items-center gap-3" style="color: var(--dm-purple)">
      <span class="i-ph-timer-bold" style="display: inline-block; font-size: 3rem"></span>
      <span class="font-bold" style="font-size: 1.8rem">21 minutes</span>
    </div>
    <div v-click="3" class="tf51">Test first? Write the examples, lock them, then prompt.</div>
  </div>
</div>

<style>
.cap51 { font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple); }
.ck51 { width: 60%; margin-top: 2.2rem; font-size: 15px; }
.tk { display: flex; align-items: center; gap: 1rem; margin-top: 1.1rem; font-size: 1.6rem; font-weight: 700; color: var(--dm-navy); }
.tk .n { display: inline-flex; align-items: center; justify-content: center; width: 2.2rem; height: 2.2rem; border-radius: 999px; background: var(--dm-authentic); color: var(--dm-purple); font-size: 1.1rem; }
.tk code { font-size: 0.95em; }
.side51 { position: absolute; top: 10rem; right: 3.2rem; width: 33%; }
.tf51 { display: inline-block; margin-top: 1.4rem; padding: 0.5rem 1.1rem; border: 2px dashed #543edc; border-radius: 1.2rem; color: #543edc; font-weight: 700; font-size: 1.1rem; line-height: 1.35; }
</style>

<!--
Checkpoint 1. One thing to remember: write the decisions down before the agent writes code.

[click] That's the first question on the hand-over checklist from this morning: is the task clear enough to write down? Whatever you leave unwritten, the agent guesses.

[click] Now the task. Start a fresh agent session in terminal one, and read specs/act_1.md first: the story, and Lien's first request. Your focus this time is the first design: where would the next kind of change go? Same loop: explain, grill, implement, retro.

[click] Taking the test-first option? Write the examples, lock them, then prompt. Twenty-one minutes of work, then run make score, the scoring command from the README, in terminal two.

TODO: VERIFY repo support for the examples folder and the lock hook.
-->
