---
layout: default
outline: 25
tag: Design before code
---

# Step 2: let the agent <span class="dm-accent">ask its questions</span> before it builds

<!--
Step two: design. Left alone, the agent guesses where the spec is vague, and it guesses quietly. Grilling flips that. Before any code it asks its questions in rounds, each with a recommended answer.

[click] What happens on a NOT NULL backfill with existing rows?

[click] One transaction per migration or per operation?

[click] Where do data operations live? You can say yes fast where you agree, and push back where you don't.

[click] The answers land in DESIGN.md. That file is what the next checkpoint builds on, and what the reviewer checks against.
-->

<p class="lead">Left alone, an agent guesses where the spec is vague, and it guesses quietly. The grilling skill turns those guesses into questions, each with a recommended answer you can accept or change.</p>
<div class="g2 mt-2" style="grid-template-columns: 1.5fr 1fr"><div class="rows"><div v-click><span class="n">Q1</span><div><b>Backfill on a NOT NULL column with existing rows?</b><p>→ Recommended: require a default in the migration, fail with a clear error otherwise.</p></div></div><div v-click><span class="n">Q2</span><div><b>One transaction per migration, or per operation?</b><p>→ Recommended: per migration. A failing op rolls back the schema changes too.</p></div></div><div v-click><span class="n">Q3</span><div><b>Where do data operations live?</b><p>→ Recommended: one module per operation family, one registry the runner reads.</p></div></div></div><div v-click><div class="panel "><div class="panel-h"><span>exercise/db/DESIGN.md</span><span class="tag">WHAT IT LEAVES</span></div>

```markdown
## Decisions, checkpoint 2
- One transaction per migration
  (Q2); rollback on any error.
- Backfill needs a default for
  NOT NULL columns (Q1).
- data_ops.py per family,
  registered in operations.py (Q3).
```

</div></div></div>
