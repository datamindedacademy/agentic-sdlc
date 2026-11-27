---
layout: default
outline: 51
tag: 'Checkpoints'
clicks: 2
---

# Checkpoint 1

<div v-if="$clicks < 2" style="margin-top: 2rem">
  <div class="cap51">REMEMBER</div>
  <p class="font-bold" style="font-size: 2rem; line-height: 1.3; margin-top: 0.6rem; color: var(--dm-navy)">Write the decisions down before the agent writes code.</p>
  <div v-click="1" class="ck51"><Checklist :show="4" :active="[1]" /></div>
</div>

<div v-else>
  <div style="position: absolute; top: 1.2rem; right: 3.2rem; width: 36%"><Loops corner :lit="['inner']" /></div>
  <div style="margin-top: 1.4rem; width: 56%">
    <div class="st51"><span class="i-ph-file-text-bold"></span>read <code>specs/act_1.md</code> first</div>
    <Routine style="margin-top: 0.8rem" />
    <div class="st51" style="margin-top: 0.7rem; color: #8a88a3"><span class="i-ph-flag-checkered-bold"></span>then <code>make score</code></div>
  </div>
  <div class="side51">
    <div class="flex items-center gap-3" style="color: var(--dm-purple)">
      <span class="i-ph-timer-bold" style="display: inline-block; font-size: 2.4rem"></span>
      <span class="font-bold" style="font-size: 1.5rem">21 minutes</span>
    </div>
    <div class="sn51"><div class="sn51-h">Focus</div>Where does the next operation go?<div class="sn51-s">Write it down: file · function</div></div>
    <div class="sh51">Short on time? Skip <code>@retro</code>, never the grilling.</div>
  </div>
</div>

<style>
.cap51 { font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple); }
.ck51 { width: 60%; margin-top: 2.2rem; font-size: 15px; }
.st51 { display: flex; align-items: center; gap: 0.6rem; font-size: 1.25rem; font-weight: 700; color: var(--dm-navy); }
.st51 code { font-size: 0.95em; }
.side51 { position: absolute; top: 9.6rem; right: 3.2rem; width: 33%; }
.sn51 { margin-top: 1rem; padding: 0.8rem 1rem 0.9rem; background: #fff3b0; box-shadow: 0 3px 8px rgba(8,6,53,0.15); transform: rotate(-1.5deg); font-size: 1.15rem; font-weight: 700; line-height: 1.35; color: var(--dm-navy); }
.sn51-h { font-family: ui-monospace, Menlo, monospace; font-size: 0.75rem; letter-spacing: 0.14em; font-weight: 400; text-transform: uppercase; margin-bottom: 0.3rem; color: #8a6d00; }
.sn51-s { margin-top: 0.4rem; font-size: 0.95rem; font-weight: 400; }
.sh51 { margin-top: 1.1rem; font-size: 0.95rem; color: #8a88a3; }
</style>

<!--
Checkpoint 1. One thing to remember: write the decisions down before the agent writes code.

[click] That's the first question on the hand-over checklist from this morning: is the task clear enough to write down? Whatever you leave unwritten, the agent guesses.

[click] Now the task. Read specs/act_1.md first: the story, and Lien's first request. Then the routine in terminal one: /new for a fresh session, then explain, grill, implement, retro, one command each, and next to each command, your part. Your focus this time is the first design: where does the next operation type go? Write it down, file and function, before the agent writes code; you'll check your note at checkpoint 2. Short on time? Skip the retro, never the grilling. Twenty-one minutes of work, then run make score, the scoring command from the README, in terminal two.
-->
