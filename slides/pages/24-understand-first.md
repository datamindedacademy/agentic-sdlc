---
layout: default
outline: 24
tag: Design before code
---

# Step 1: understand the code <span class="dm-accent">before you steer it</span>

<!--
Step one of every checkpoint: understand.

[click] This is real output of the explain-the-code skill on the checkpoint 1 code, when checkpoint 2 arrived. It spots that the new operations take SQL expressions, and that the existing validation trick, parsing against an empty scratch database, can't work for expressions that reference real columns. Then it asks three questions, one of which points at a contradiction in the spec.

[click] If you can't answer those, you can't steer the agent.

[click] And the longer-term risk: people settle for the first draft and slowly lose the skill to judge it.
-->

<div class="g2 mt-2" style="grid-template-columns: 1.4fr 1fr"><div v-click class="flex flex-col gap-2" style="background:var(--dm-surface);padding:0.8rem 1rem;border-radius:8px"><div class="cap">EXPLAIN-THE-CODE · REAL OUTPUT, CHECKPOINT 2 (EXCERPT)</div><ChatMsg from="user">Use explain-the-code for checkpoint 2 of exercise/db.</ChatMsg><ChatMsg from="bot" name="Agent"><b>Where it will hurt.</b> Raw SQL expressions: the only existing check is <code>_check_default</code>, which parses against a scratch in-memory database. <code>first_name || ' ' || last_name</code> fails on an empty scratch DB, so validation has to run against the live table, and <code>schema</code> is meant to do no DB access.</ChatMsg><ChatMsg from="bot" name="Agent">Questions: 1. In <code>transform_data</code>, if the column doesn't exist, fail or create it? 2. Where would you put the validation for a <code>where</code> clause, and why doesn't <code>_check_default</code> work? 3. A NULL source with <code>default_value</code> into a NOT NULL target: what ends up there?</ChatMsg></div><div class="flex flex-col gap-4"><div v-click class="tb "><div class="cap">WHY</div><h3>If you can't answer, you can't steer</h3><p>It found a design problem in the existing code and a contradiction in the spec before anyone wrote a line.</p></div><div v-click class="tb c"><div class="cap">THE RISK IT GUARDS</div><h3>Settling for first drafts</h3><p>Research on teams that vibe-code: people accept the first draft and slowly lose the skill to judge it.</p></div></div></div>
