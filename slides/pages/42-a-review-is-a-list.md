---
layout: default
outline: 42
tag: Review
---

# A review is a list of claims, <span class="dm-accent">and you decide</span>

<!--
A real review from our dry run, checkpoint 1, and what happened to each finding. That's triage: for each finding, fix now, fix later, or reject with a reason. [click] Fix now: a crash on a bad column type, an oversized version number. Fixed, with a test. [click] Later: a refactor with no behaviour to serve yet, deferred with a note in DESIGN.md. [click] Rejected: the reviewer suggested using sqlite_sequence to detect AUTOINCREMENT, and that table has no row until the first insert. The reviewer was wrong, and the fix said why. Reviewers overreach too. You decide.

TODO: Keep finding 16 off the slide; it gives away the reveal on slide 53.

Sources: Our dry run, structured-sonnet/logs/cp1-REVIEW.md and cp1-REVIEW-after-fix.md.
-->

<div class="g2 mt-2" style="grid-template-columns: 1.5fr 1fr">
<div class="panel"><div class="panel-h"><span>REVIEW.md · checkpoint 1</span><span class="tag">EXCERPT · OUR DRY RUN</span></div>
<div style="padding:0.6rem 0.9rem;font-family:ui-monospace,Menlo,monospace;font-size:0.82rem;line-height:1.5;background:#faf9ff">
  <div :style="{opacity: $clicks === 0 || $clicks === 1 ? 1 : 0.25, transition: 'opacity 0.3s'}">
    <div><b>1.</b> Unhashable `type` crashes with a traceback.</div>
    <div style="padding-left:1.2rem">Fix: check `isinstance(ctype, str)` first.</div>
    <div class="mt-2"><b>2.</b> Oversized `version` crashes with a traceback.</div>
    <div style="padding-left:1.2rem">Fix: reject versions above 2**63-1.</div>
  </div>
  <div class="mt-3" :style="{opacity: $clicks === 0 || $clicks === 2 ? 1 : 0.25, transition: 'opacity 0.3s'}">
    <div><b>12.</b> `operations.py` mixes validation, existence checks and the rebuild.</div>
    <div style="padding-left:1.2rem">Plan a separate `TableDef` before checkpoint 2.</div>
  </div>
  <div class="mt-3" :style="{opacity: $clicks === 0 || $clicks === 3 ? 1 : 0.25, transition: 'opacity 0.3s'}">
    <div><b>3.</b> `drop_column` can generate invalid SQL, because AUTOINCREMENT is detected by substring.</div>
    <div style="padding-left:1.2rem">Fix: only treat it as autoincrement when the table has an `sqlite_sequence` row.</div>
  </div>
</div>
</div>
<div>
  <div class="cap muted mb-2">TRIAGE</div>
  <div class="flex flex-col gap-3">
    <div v-click><div class="tb"><div class="cap">FIX NOW · 1, 2</div><p class="mt-1">Crash on a bad type, oversized version. Fixed, with a test.</p></div></div>
    <div v-click><div class="tb ghost"><div class="cap muted">LATER · 12</div><p class="mt-1">No behaviour to serve yet. Deferred, noted in DESIGN.md.</p></div></div>
    <div v-click><div class="tb c"><div class="cap" style="color: var(--dm-coral)">REJECT, WITH A REASON · 3</div><p class="mt-1">The reviewer was wrong: that table has no row until the first insert.</p></div></div>
  </div>
</div>
</div>
