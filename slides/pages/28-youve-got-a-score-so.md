---
layout: default
outline: 28
tag: First reveal
clicks: 1
---

# You've got a score. So has Wout.

<!--
Two or three of you, read your row out loud next to Wout's. [pause] Here's what it looked like when we ran it, the ticket against the workshop. [click] Hidden tests: 39 of 39, both. A tie. Your score has a second column, erosion. Hold on to it: we come back to it after checkpoint 3.

Sources: COURSE.md, Reading your score; Hannes's page 18-scoring.md; our dry run (checkpoint 1, structured run and a fresh one-shot Sonnet run).
-->

<div class="panel big mt-6"><div class="panel-h"><span>make score</span><span class="tag">REAL OUTPUT · CHECKPOINT 1</span></div>
<table class="sc">
<thead><tr><th style="background: transparent !important; color: var(--dm-muted) !important"></th><th style="background: transparent !important; color: var(--dm-muted) !important" :class="$clicks === 1 ? 'hl' : ''">Hidden tests</th></tr></thead>
<tbody>
<tr style="background: transparent !important"><td><Lane lane="ticket" /></td><td :class="$clicks === 1 ? 'hl' : ''">39/39</td></tr>
<tr style="background: transparent !important"><td><Lane lane="workshop" /></td><td :class="$clicks === 1 ? 'hl' : ''">39/39</td></tr>
</tbody></table>
</div>

<style>
.sc { width: 100%; border-collapse: collapse; font-size: 1.1rem; }
.sc th { font-family: ui-monospace, Menlo, monospace; font-size: 11px; letter-spacing: 0.12em; text-transform: uppercase; text-align: left; padding: 0.6rem 1rem; border-bottom: 1px solid var(--dm-lavender); }
.sc td { padding: 0.9rem 1rem; border-bottom: 1px solid var(--dm-lavender); font-variant-numeric: tabular-nums; }
.sc th.hl { color: var(--dm-purple) !important; background: var(--dm-authentic) !important; }
.sc .hl { background: var(--dm-authentic); color: var(--dm-purple); font-weight: 700; }
.sc td.coral { color: #b8361f; background: #ffe1db; }
</style>
