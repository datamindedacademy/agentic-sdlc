---
layout: default
outline: 49
tag: 'The agent''s desk'
clicks: 4
---

# Checkpoint 1

<div v-if="$clicks < 4" style="margin-top: 2.5rem">
  <div class="cap62">REMEMBER</div>
  <p class="font-bold" style="font-size: 2rem; line-height: 1.3; margin-top: 0.6rem; color: var(--dm-navy); max-width: 80%">Write the decisions down before the agent writes code.</p>
  <div class="grid grid-cols-3 gap-4 mt-10">
    <div v-for="(c, i) in [{ icon: 'i-ph-note-bold', t: 'short instruction file' }, { icon: 'i-ph-chat-circle-text-bold', t: 'decisions in files' }, { icon: 'i-ph-arrows-clockwise-bold', t: 'a loop you can check' }]" :key="c.t" v-click="i + 1">
      <div class="chip62" :style="{ color: $clicks === i + 1 ? '#543edc' : '#8a88a3' }"><span :class="c.icon"></span>{{ c.t }}</div>
    </div>
  </div>
</div>

<div v-else>
  <div style="position: absolute; top: 1.2rem; right: 3.2rem; width: 36%"><Loops corner :lit="['inner']" /></div>
  <div style="margin-top: 4rem; max-width: 56%">
    <div class="cap62">TASK</div>
    <div class="tk"><span class="n">1</span><code>make start</code></div>
    <div class="tk"><span class="n">2</span>fresh session</div>
    <div class="tk"><span class="n">3</span><span>read <code>specs/act_1.md</code> first</span></div>
    <div class="flex items-center gap-3" style="margin-top: 2.2rem; color: var(--dm-purple)">
    <span class="i-ph-timer-bold" style="display: inline-block; font-size: 3.4rem"></span>
    <span class="font-bold" style="font-size: 2rem">25 min</span>
    </div>
  </div>
</div>

<style>
.cap62 { font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple); }
.chip62 { display: flex; align-items: center; gap: 0.6rem; padding: 1rem; border-radius: 8px; background: var(--dm-surface); font-weight: 700; font-size: 1.2rem; transition: color 0.3s; }
.chip62 span { font-size: 1.3rem; }
.tk { display: flex; align-items: center; gap: 1rem; margin-top: 1.1rem; font-size: 1.6rem; font-weight: 700; color: var(--dm-navy); }
.tk .n { display: inline-flex; align-items: center; justify-content: center; width: 2.2rem; height: 2.2rem; border-radius: 999px; background: var(--dm-authentic); color: var(--dm-purple); font-size: 1.1rem; }
.tk code { font-size: 0.95em; }
</style>

<!--
Checkpoint 1, twenty-five minutes. One thing to remember: write the decisions down before the agent writes code.

[click] A short instruction file.

[click] The decisions you were grilled on, in files.

[click] A loop where every step leaves something you can check.

[click] Now the task. Run make start in terminal 2, start a fresh agent session, and read specs/act_1.md first: the story, and Lien's first request. Your focus this time is the first design: where would the next kind of change go? Same loop: explain, grill, implement with tests and code review, retro. Twenty-five minutes, then make score.
-->
