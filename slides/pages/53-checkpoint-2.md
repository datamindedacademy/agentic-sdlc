---
layout: default
outline: 53
tag: 'Checkpoints'
clicks: 4
---

# Checkpoint 2

<div v-if="$clicks < 3" style="margin-top: 2rem">
  <div class="cap53">REMEMBER</div>
  <p class="font-bold" style="font-size: 2rem; line-height: 1.3; margin-top: 0.6rem; color: var(--dm-navy)">A check only counts if it can fail.</p>
  <div class="flex items-start" style="gap: 2.4rem; margin-top: 2.2rem">
    <div v-click="1" style="width: 15rem"><div class="flex flex-col" style="gap: 0.8rem; transition: opacity 0.3s" :class="{ 'dg-dim': $clicks >= 2 }">
      <div v-for="(c, i) in [{ icon: 'i-ph-arrow-counter-clockwise-bold', t: 'revert once' }, { icon: 'i-ph-barricade-bold', t: 'tests in a hook' }, { icon: 'i-ph-table-bold', t: 'compare the rows' }]" :key="c.t" class="chip53" :class="{ today: i === 0 }"><span :class="c.icon"></span>{{ c.t }}</div>
    </div></div>
    <div v-click="2" class="ck53"><Checklist :show="4" :active="[2]" /></div>
  </div>
</div>

<div v-else>
  <div style="position: absolute; top: 1.2rem; right: 3.2rem; width: 36%"><Loops corner :lit="['inner']" /></div>
  <div style="margin-top: 3.2rem; max-width: 60%">
    <div class="cap53">TASK</div>
    <div class="tk"><span class="n">1</span><code>make next</code></div>
    <div class="tk"><span class="n">2</span>fresh session</div>
    <div class="tk"><span class="n">3</span><span>read <code>specs/act_2.md</code> first</span></div>
  </div>
  <div class="side53">
    <div class="flex items-center gap-3" style="color: var(--dm-purple)">
      <span class="i-ph-timer-bold" style="display: inline-block; font-size: 3rem"></span>
      <span class="font-bold" style="font-size: 1.8rem">21 minutes</span>
    </div>
    <div v-click="4" class="tf53">Test first? Update the examples, watch them go red, then prompt.</div>
  </div>
</div>

<style>
.cap53 { font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple); }
.chip53 { display: flex; align-items: center; gap: 0.6rem; padding: 0.7rem 1rem; border-radius: 8px; background: var(--dm-surface); border: 2px solid transparent; font-weight: 700; font-size: 1.15rem; color: #8a88a3; }
.chip53 span { font-size: 1.3rem; }
.chip53.today { border-color: #543edc; }
.ck53 { flex: 1; font-size: 15px; }
.tk { display: flex; align-items: center; gap: 1rem; margin-top: 1rem; font-size: 1.6rem; font-weight: 700; color: var(--dm-navy); }
.tk .n { display: inline-flex; align-items: center; justify-content: center; width: 2.2rem; height: 2.2rem; border-radius: 999px; background: var(--dm-authentic); color: var(--dm-purple); font-size: 1.1rem; }
.tk code { font-size: 0.95em; }
.side53 { position: absolute; top: 10rem; right: 3.2rem; width: 33%; }
.tf53 { display: inline-block; margin-top: 1.4rem; padding: 0.5rem 1.1rem; border: 2px dashed #543edc; border-radius: 1.2rem; color: #543edc; font-weight: 700; font-size: 1.1rem; line-height: 1.35; }
</style>

<!--
I asked whether your tests could fail. You don't know until you've seen one go red. Checkpoint 2, and one sentence from this morning to take into it: a check only counts if it can fail.

[click] Three habits from the Check station, in grey because you've seen them: revert once, put the old code back and watch a test go red, as on the test card; let a hook or make check run the tests, so done isn't the agent's word; and compare the rows before and after. Today, do the first one yourself: before you accept green, revert once.

[click] That's the second question on the checklist: can a machine check done? Only if the check can fail. Reverting once shows you it can; the hook then runs it every time, without you.

[click] The task. Run make next in terminal two, which hands out the next checkpoint, start a fresh agent session, and read specs/act_2.md first. At Zending, your tool worked and every depot has the new column, and it's empty everywhere. [speaker: one line on what the empty column costs Zending, from specs/act_2.md] Same loop. Before your agent writes anything, write down where in your code the next operation will go: which file, which function. Afterwards, see whether you were right about your own code.

[click] Taking the test-first option? That's the stronger version: update your examples first and watch the right ones go red before the agent writes anything. Twenty-one minutes of work, then make score.

TODO: VERIFY repo support for the examples folder and the lock hook. VERIFY the act 2 story line against the current act_2.md once it is handed out to the trainer.
-->
