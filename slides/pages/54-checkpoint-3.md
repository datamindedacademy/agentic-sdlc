---
layout: default
outline: 54
tag: 'Checkpoints'
clicks: 3
---

# Checkpoint 3

<div v-if="$clicks < 3" style="margin-top: 2rem">
  <div class="cap54">REMEMBER</div>
  <p class="font-bold" style="font-size: 2rem; line-height: 1.3; margin-top: 0.6rem; color: var(--dm-navy)">A reviewer who didn't write it finds what your tests miss.</p>
  <div class="flex items-start" style="gap: 2.4rem; margin-top: 2.2rem">
    <div v-click="1" style="width: 15rem">
      <div :class="{ 'dg-dim': $clicks >= 2 }" style="transition: opacity 0.3s"><div class="chip54"><span class="i-ph-user-focus-bold"></span><div>@fresh-review<br>a list you triage</div></div></div>
    </div>
    <div v-click="2" class="ck54"><Checklist :show="4" :active="[3]" /></div>
  </div>
</div>

<div v-else>
  <div style="position: absolute; top: 1.2rem; right: 3.2rem; width: 36%"><Loops corner :lit="['inner']" /></div>
  <div style="margin-top: 1.2rem; width: 56%">
    <div class="st54" style="color: #8a88a3"><span class="i-ph-terminal-window-bold"></span><code>make next</code> · terminal 2</div>
    <div class="st54" style="margin-top: 0.5rem"><span class="i-ph-file-text-bold"></span>read <code>specs/act_3.md</code> first</div>
    <div style="white-space: nowrap; padding-left: 2rem"><span class="gl54"><span class="i-ph-package-bold"></span><span class="i-ph-arrow-right-bold"></span><span class="i-ph-path-bold"></span><b>foreign key</b></span><span class="gl54"><span class="i-ph-copy-bold"></span><b>table rebuild</b> copy, keep the rest</span></div>
    <Routine review style="margin-top: 0.7rem" />
    <div class="st54" style="margin-top: 0.6rem; color: #8a88a3"><span class="i-ph-flag-checkered-bold"></span>then <code>make score</code></div>
  </div>
  <div class="side54">
    <div class="flex items-center gap-3" style="color: var(--dm-purple)">
      <span class="i-ph-timer-bold" style="display: inline-block; font-size: 2.4rem"></span>
      <span class="font-bold" style="font-size: 1.5rem">21 minutes</span>
    </div>
    <div class="sn54"><div class="sn54-h">Triage</div>Each line in <code>REVIEW.md</code>: fix it, or reject it with a reason.</div>
  </div>
</div>

<style>
.cap54 { font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple); }
.chip54 { display: flex; align-items: center; gap: 0.7rem; padding: 0.7rem 1rem; border-radius: 8px; background: var(--dm-surface); font-weight: 700; font-size: 1.15rem; line-height: 1.3; color: #8a88a3; }
.chip54 > span { font-size: 1.6rem; flex: none; }
.ck54 { flex: 1; font-size: 15px; }
.st54 { display: flex; align-items: center; gap: 0.6rem; font-size: 1.25rem; font-weight: 700; color: var(--dm-navy); }
.st54 code { font-size: 0.95em; }
.gl54 { display: inline-flex; align-items: center; gap: 0.45rem; margin: 0.5rem 0.4rem 0 0; padding: 0.2rem 0.7rem; border: 1.5px solid #cacdf9; border-radius: 999px; font-size: 0.85rem; white-space: nowrap; color: #8a88a3; }
.gl54 b { color: var(--dm-purple); }
.side54 { position: absolute; top: 9.6rem; right: 3.2rem; width: 33%; }
.sn54 { margin-top: 1rem; padding: 0.8rem 1rem 0.9rem; background: #fff3b0; box-shadow: 0 3px 8px rgba(8,6,54,0.15); transform: rotate(-1.5deg); font-size: 1.15rem; font-weight: 700; line-height: 1.35; color: var(--dm-navy); }
.sn54 + .sn54 { transform: rotate(1deg); }
.sn54-h { font-family: ui-monospace, Menlo, monospace; font-size: 0.75rem; letter-spacing: 0.14em; font-weight: 400; text-transform: uppercase; margin-bottom: 0.3rem; color: #8a6d00; }
</style>

<!--
Your tests can fail now. But who wrote them? The same agent that wrote the code, so they share its blind spots. Checkpoint 3, and one sentence: a reviewer who didn't write the code finds what your tests miss.

[click] That's the reviewer with a clean desk from this morning, and its review is a list of claims you triage: fix or reject each line, with a reason.

[click] And the third question on the checklist: is the check independent of whoever wrote the code? The author doesn't get the last word on done.

[click] The task: make next, and read specs/act_3.md first. At Zending it's month-end, and finance finds 212 invoiced parcels that point at routes that don't exist. Every test passed. So who finds this? Same loop, with one step added at the end: run @fresh-review and ask it to probe. The review inside implement only reads the code; this one runs your tool on a real database, a parent and a child row, a migration, then checks the foreign keys, and writes REVIEW.md. This time, read what the reviewer finds, and decide per line: fix it, or reject it with a reason. A foreign key is a column that points at a row in another table: each parcel points at its route. A table rebuild is how SQLite changes a table it can't alter: copy into a new table, keep what you don't change. Twenty-one minutes of work, then make score.

TODO: VERIFY the act 3 story line (212 invoiced parcels pointing at routes that don't exist) against the current act_3.md; it comes from the old deck.
-->
