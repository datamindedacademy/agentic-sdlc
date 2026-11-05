---
layout: default
outline: 24
tag: Design before code
---

# Step 1: understand the code <span class="dm-accent">before you steer it</span>

<!--
Step one of every checkpoint: understand.

[click] The explain-the-code skill makes the agent walk you through the new spec and the current code, and then quiz you. Here it spots that a failing backfill would leave a half-applied migration, and asks you three questions about it.

[click] If you can't answer them, you can't steer the agent.

[click] And there's a longer-term risk: research on teams that vibe-code found that people settle for the first draft and slowly lose the skill to judge it.
-->

<div class="g2 mt-2" style="grid-template-columns: 1.3fr 1fr"><div v-click class="flex flex-col gap-3" style="background:var(--dm-surface);padding:1rem;border-radius:8px"><div class="cap">EXPLAIN-THE-CODE · ILLUSTRATIVE</div><ChatMsg from="user">Use explain-the-code for checkpoint 2.</ChatMsg><ChatMsg from="bot" name="Agent">Checkpoint 2 adds three data operations. Today <code>run()</code> applies each operation in its own transaction, so a failing backfill would leave the schema change committed. Three questions before we design:</ChatMsg><ChatMsg from="bot" name="Agent">1. Where would a backfill hook in? 2. What happens to a half-applied migration? 3. Which test proves atomicity?</ChatMsg><ChatMsg from="user">The runner. It must roll back everything. A test with a failing second op…</ChatMsg></div><div class="flex flex-col gap-4"><div v-click class="tb "><div class="cap">WHY</div><h3>If you can't answer, you can't steer</h3><p>Tomorrow you'll work on code you didn't write. That's normal now. The quiz tells you whether you understood it.</p></div><div v-click class="tb c"><div class="cap">THE RISK IT GUARDS</div><h3>Settling for first drafts</h3><p>Research on teams that vibe-code: people accept the first draft and slowly lose the skill to judge it. Juniors risk becoming prompt writers.</p></div></div></div>
