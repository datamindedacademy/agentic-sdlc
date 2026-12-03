---
layout: default
outline: 53
tag: 'Checkpoints'
clicks: 3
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
  <div style="margin-top: 1.2rem; width: 56%">
    <div class="st53" style="color: #8a88a3"><span class="i-ph-terminal-window-bold"></span><code>make next</code> · terminal 2</div>
    <div class="st53" style="margin-top: 0.5rem"><span class="i-ph-file-text-bold"></span>read <code>specs/act_2.md</code> first</div>
    <div><span class="gl53"><span class="i-ph-book-open-bold"></span><b>transaction</b> all or nothing</span></div>
    <Routine style="margin-top: 0.7rem" />
    <div class="st53" style="margin-top: 0.6rem; color: #8a88a3"><span class="i-ph-flag-checkered-bold"></span>then <code>make score</code></div>
  </div>
  <div class="side53">
    <div class="flex items-center gap-3" style="color: var(--dm-purple)">
      <span class="i-ph-timer-bold" style="display: inline-block; font-size: 2.4rem"></span>
      <span class="font-bold" style="font-size: 1.5rem">21 minutes</span>
    </div>
    <div class="sn53"><div class="sn53-h">Your note</div>From checkpoint 1: were you right?</div>
    <div class="sn53"><div class="sn53-h">Revert once</div>Rollback test green? Break the rollback, watch it go red.</div>
  </div>
</div>

<style>
.cap53 { font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple); }
.chip53 { display: flex; align-items: center; gap: 0.6rem; padding: 0.7rem 1rem; border-radius: 8px; background: var(--dm-surface); border: 2px solid transparent; font-weight: 700; font-size: 1.15rem; color: #8a88a3; }
.chip53 span { font-size: 1.3rem; }
.chip53.today { border-color: #543edc; }
.ck53 { flex: 1; font-size: 15px; }
.st53 { display: flex; align-items: center; gap: 0.6rem; font-size: 1.25rem; font-weight: 700; color: var(--dm-navy); }
.st53 code { font-size: 0.95em; }
.gl53 { display: inline-flex; align-items: center; gap: 0.5rem; margin: 0.5rem 0.5rem 0 2rem; padding: 0.25rem 0.8rem; border: 1.5px solid #cacdf9; border-radius: 999px; font-size: 0.95rem; color: #8a88a3; }
.gl53 b { color: var(--dm-purple); }
.side53 { position: absolute; top: 9.6rem; right: 3.2rem; width: 33%; }
.sn53 { margin-top: 1rem; padding: 0.8rem 1rem 0.9rem; background: #fff3b0; box-shadow: 0 3px 8px rgba(8,6,53,0.15); transform: rotate(-1.5deg); font-size: 1.15rem; font-weight: 700; line-height: 1.35; color: var(--dm-navy); }
.sn53 + .sn53 { transform: rotate(1deg); }
.sn53-h { font-family: ui-monospace, Menlo, monospace; font-size: 0.75rem; letter-spacing: 0.14em; font-weight: 400; text-transform: uppercase; margin-bottom: 0.3rem; color: #8a6d00; }
</style>

<!--
I asked whether your tests could fail. You don't know until you've seen one go red. Checkpoint 2, and one sentence from this morning to take into it: a check only counts if it can fail.

[click] Three habits from the Check station, in grey because you've seen them: revert once, put the old code back and watch a test go red, as on the test card; let a hook or make check run the tests, so done isn't the agent's word; and compare the rows before and after. Today, do the first one yourself: before you accept green, revert once.

[click] That's the second question on the checklist: can a machine check done? Only if the check can fail. Reverting once shows you it can; the hook then runs it every time, without you.

[click] The task. Run make next in terminal two, which hands out the next checkpoint, and read specs/act_2.md first. At Zending, your tool worked and every depot has the new column, and it's empty everywhere. The driver app shows "no delivery window" on 41,000 parcels. And in Antwerp someone fixed it by hand, the copy stopped halfway, and for an hour the scanners refused to load the route. Lien never wants "halfway" again. A transaction means all of it or none of it: if one operation fails, the whole migration rolls back. Same routine in terminal one, starting with /new. First take out your note from checkpoint 1: where did you say the next operation would go? See whether you were right about your own code. And once your rollback test is green, revert once: break the rollback and watch the test go red. Twenty-one minutes of work, then make score.

TODO: VERIFY the act 2 story line against the current act_2.md once it is handed out to the trainer.
-->
