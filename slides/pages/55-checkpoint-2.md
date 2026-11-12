---
layout: default
outline: 55
tag: 'Who checks the checker'
clicks: 4
---

# Checkpoint 2

<div v-if="$clicks < 4" style="margin-top: 2.5rem">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">REMEMBER</div>
  <p class="font-bold" style="font-size: 2rem; line-height: 1.3; margin-top: 0.6rem; color: var(--dm-navy); max-width: 80%">The author doesn't get the last word on “done”.</p>
  <div class="grid grid-cols-3 gap-4 mt-10">
    <div v-for="(c, i) in [{ icon: 'i-ph-arrow-counter-clockwise-bold', t: 'undo: the test fails' }, { icon: 'i-ph-barricade-bold', t: 'make it a gate' }, { icon: 'i-ph-table-bold', t: 'test the data' }]" :key="c.t" v-click="i + 1">
      <div class="chip68" :style="{ color: $clicks === i + 1 ? '#543edc' : '#8a88a3' }"><span :class="c.icon"></span>{{ c.t }}</div>
    </div>
  </div>
</div>

<div v-else>
  <div style="position: absolute; top: 1.2rem; right: 3.2rem; width: 36%"><Loops corner :lit="['inner']" /></div>
  <div style="margin-top: 4rem; max-width: 56%">
    <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">TASK</div>
    <div class="tk"><span class="n">1</span><code>make next</code></div>
    <div class="tk"><span class="n">2</span>fresh session</div>
    <div class="tk"><span class="n">3</span><span>read <code>specs/act_2.md</code> first</span></div>
    <div class="flex items-center gap-3" style="margin-top: 2.2rem; color: var(--dm-purple)">
    <span class="i-ph-timer-bold" style="display: inline-block; font-size: 3.4rem"></span>
    <span class="font-bold" style="font-size: 2rem">25 min</span>
    </div>
  </div>
  <div style="position: absolute; top: 13rem; right: 4rem; width: 34%">
    <div class="muted" style="font-size: 1.1rem; margin-bottom: 1.4rem">Where will the next operation go?</div>
    <div class="cap muted">File</div><div style="border-bottom: 2px solid var(--dm-muted); height: 2.2rem"></div>
    <div class="cap muted" style="margin-top: 2.4rem">Function</div><div style="border-bottom: 2px solid var(--dm-muted); height: 2.2rem"></div>
  </div>
</div>

<style>
.chip68 { display: flex; align-items: center; gap: 0.6rem; padding: 1rem; border-radius: 8px; background: var(--dm-surface); font-weight: 700; font-size: 1.2rem; transition: color 0.3s; }
.chip68 span { font-size: 1.3rem; }
.tk { display: flex; align-items: center; gap: 1rem; margin-top: 1.1rem; font-size: 1.6rem; font-weight: 700; color: var(--dm-navy); }
.tk .n { display: inline-flex; align-items: center; justify-content: center; width: 2.2rem; height: 2.2rem; border-radius: 999px; background: var(--dm-authentic); color: var(--dm-purple); font-size: 1.1rem; }
.tk code { font-size: 0.95em; }
</style>

<!--
Checkpoint 2, and one sentence to take into it: the author doesn't get the last word on "done". The check that decides "done" must sit outside the reach of the one being checked.

[click] Undo the change, and the test must fail.

[click] Make it a gate.

[click] Test the data itself.

[click] Now the task. If you haven't yet, run make next in terminal 2, start a fresh agent session, and read specs/act_2.md first. At Zending, your tool worked and every depot has the new column, and it's empty everywhere. [speaker: one line on what the empty column costs Zending, from specs/act_2.md] Same loop as before: explain, grill, implement with tests and code review, retro. Before your agent writes anything, write down where in your code the next operation will go: which file, which function. Afterwards, see whether you were right about your own code. And three habits from this part. Before you accept green, put the old code back once and watch a test go red. Don't take the agent's "done" until make check is green. And ask your agent for one test that compares the rows before and after. Twenty-five minutes, then make score.
-->
