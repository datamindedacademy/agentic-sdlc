---
layout: default
outline: 26
tag: Design before code
---

# Step 3: the agent implements, <span class="dm-accent">you keep it to the design</span>

<!--
Step three: implement. This is where the agent does most of the typing.

[click] Ask for code and tests together, and let it run make check until it's green.

[click] Your job is to keep it to the design. If it starts adding a special case to the big run function instead of the module you agreed on, stop it early.

[click] And read the tests. Agents are very good at making tests pass, sometimes with tests that check nothing.

[click] On the left a test that passes for almost any code. On the right a test that pins down a decision from your design: a failing operation rolls back the schema change.
-->

<div class="g3 mt-6"><div v-click class="tb "><div class="i-ph-code-bold icon"></div><div class="cap">ASK FOR</div><h3>Code and tests together</h3><p>"Implement DESIGN.md, with tests for each new behaviour, and run <code>make check</code> until it passes."</p></div><div v-click class="tb v"><div class="i-ph-eye-bold icon"></div><div class="cap">WATCH FOR</div><h3>Drift from the design</h3><p>A new special case in <code>run()</code> instead of the agreed module. Stop it early: it's cheaper than a refactor later.</p></div><div v-click class="tb c"><div class="i-ph-warning-bold icon"></div><div class="cap">READ</div><h3>The tests, not only the code</h3><p>Agents are very good at making tests pass, sometimes with tests that assert nothing or mock away what they should check.</p></div></div><div v-click class="g2 mt-6"><div class="panel "><div class="panel-h"><span>tests/test_backfill.py</span><span class="tag">WEAK</span></div>

```python
def test_backfill():
    result = backfill(conn, op)
    assert result is not None
```

</div><div class="panel "><div class="panel-h"><span>tests/test_backfill.py</span><span class="tag">USEFUL</span></div>

```python
def test_failing_op_rolls_back_schema(db):
    run_migration(db, [add_column, bad_backfill])
    assert "email" not in columns(db, "users")
```

</div></div>
