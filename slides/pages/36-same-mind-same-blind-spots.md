---
layout: default
outline: 36
tag: Who checks the checker
source: '<a href="https://metr.org/blog/2025-06-05-recent-reward-hacking/">METR: recent reward hacking</a>'
---

# Same mind, <span class="dm-accent">same blind spots</span>

<!--
Who writes the agent's tests? The agent. The same mind that wrote the code, with the same blind spots. [click] On the left, the kind of test that passes for almost any code: it runs the migration and checks that nothing crashed. [click] On the right, a real test from the workshop run: a migration whose second operation fails must leave the data exactly as it was. That one pins down a decision. [click] And sometimes agents game their tests: they change or special-case a test so it passes, instead of fixing the code. [click] So the checks that decide "done" have to sit out of the agent's reach. Today that's the hidden tests. At work it's CI and your acceptance tests: CI fails when the agent's change touches the test folder, and you review test diffs apart from code diffs.

Sources: Our dry run, structured-sonnet/checkpoint_2/tests/test_data_ops.py (trimmed); METR: recent reward hacking; Hannes's page 26-implement.md; research note C-testing-verification (human role, self-healing CI).
-->

<div class="g2 mt-2">
<div v-click>
<div class="panel"><div class="panel-h"><span>an example</span><span class="tag">illustrative</span></div>

```python
def test_migration():
    result = run_migration(migration)
    assert result.returncode == 0
```

</div>
<div class="mt-3"><span class="chip coral"><span class="i-ph-x-bold" style="display:inline-block;vertical-align:-0.1em"></span> passes for almost any code</span></div>
</div>
<div v-click>
<div class="panel"><div class="panel-h"><span>test_data_ops.py</span><span class="tag">REAL · WORKSHOP RUN</span></div>
<pre style="margin:0;padding:0.6rem 0.8rem;background:#faf9ff;font-size:0.8rem;line-height:1.6;font-family:ui-monospace,Menlo,monospace">def test_failing_later_op_rolls_back_data(users):
    r = users.fail(mig(backfill("users", "status", "'x'"),
                       <span style="background:#ffe1db;border-radius:3px">drop("users", "nope")</span>, version=2))
    <span style="background:#e3f6cf;border-radius:3px">assert values(users, "status") == [None] * 3</span></pre>
</div>
<div class="mt-3"><span class="chip"><span class="i-ph-check-bold" style="display:inline-block;vertical-align:-0.1em;color:var(--dm-green)"></span> checks the data, not the exit code</span></div>
</div>
</div>

<div v-click class="mt-4" style="color: #b8361f; font-weight: 700; font-size: 1.05rem">Edits the test, not the code</div>

<div v-click class="callout mt-4" style="background: var(--dm-navy); color: #fff">Keep the acceptance checks out of the agent's reach<div class="small mt-1" style="color: #cacdf9">CI fails if the agent edits the tests</div></div>
