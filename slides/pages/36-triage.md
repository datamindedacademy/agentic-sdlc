---
layout: default
outline: 36
tag: Review and gates
---

# A review is a list of claims: <span class="dm-accent">you decide which are real</span>

<!--
Here's a real excerpt from our dry run's review at checkpoint 3. A high finding: rebuilding a table silently drops its triggers, and the reviewer proved it with a probe. And some low ones: the design file got long, some duplication.

[click] Real and important: fix it now, with a test.

[click] Real but not urgent: note it.

[click] Wrong or out of scope: reviewers overreach too. Write one line on why and move on. The review gives you claims; you're the one who decides.
-->

<div class="g2 mt-2" style="grid-template-columns: 1.35fr 1fr"><div><div class="panel "><div class="panel-h"><span>REVIEW.md</span><span class="tag">EXCERPT · DRY RUN</span></div>

```markdown
## High
### Table rebuilds silently drop triggers
`rebuild()` does DROP TABLE, which removes the
table's triggers. Probe: a trigger on `users`, then
add_check_constraint. Afterwards no trigger, and
the migration reports success.

## Low
- DESIGN.md is not short (~300 lines).
- Duplicated introspection in two helpers.
```

</div></div><div class="flex flex-col gap-3"><div v-click class="tb v"><div class="cap">REAL</div><h3>Fix it now</h3><p>Data silently lost. Fix it, with a test.</p></div><div v-click class="tb "><div class="cap">REAL, LATER</div><h3>Note it in DESIGN.md</h3><p>Duplication, a long design file.</p></div><div v-click class="tb ghost"><div class="cap">WRONG OR OUT OF SCOPE</div><h3>Say why, and move on</h3><p>Reviewers overreach. One line on why.</p></div></div></div>
