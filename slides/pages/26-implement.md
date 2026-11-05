---
layout: default
outline: 26
tag: Design before code
---

# Step 3: the agent implements, <span class="dm-accent">you keep it to the design</span>

<!--
Step three: implement. This is where the agent does most of the typing.

[click] Ask for code and tests together, and let it run make check until it's green.

[click] Your job is to keep it to the design. If it starts adding a special case to a big run function instead of the module you agreed on, stop it early.

[click] And read the tests.

[click] On the left, the kind of test that passes for almost any code. On the right, a real test from our structured run: a migration whose second operation fails must leave the data exactly as it was. That test pins the transaction decision from the design.
-->

<div class="g3 mt-4"><div v-click class="tb "><div class="cap">ASK FOR</div><h3>Code and tests together</h3><p>"Implement DESIGN.md, with tests for each new behaviour, and run <code>make check</code> until it passes."</p></div><div v-click class="tb v"><div class="cap">WATCH FOR</div><h3>Drift from the design</h3><p>A new special case in <code>run()</code> instead of the agreed module. Stop it early: cheaper than a refactor later.</p></div><div v-click class="tb c"><div class="cap">READ</div><h3>The tests, not only the code</h3><p>Agents are very good at making tests pass, sometimes with tests that assert nothing or mock away what they should check.</p></div></div><div v-click class="g2 mt-5"><div class="panel "><div class="panel-h"><span>a test that checks nothing</span><span class="tag">ANTI-PATTERN</span></div>

```python
def test_backfill():
    result = backfill(conn, op)
    assert result is not None
```

</div><div class="panel "><div class="panel-h"><span>tests/test_data_ops.py</span><span class="tag">REAL · STRUCTURED RUN</span></div>

```python
def test_failing_later_op_rolls_back_data(users):
    r = users.fail(mig(backfill("users", "status", "'x'"),
                       drop("users", "nope"), version=2))
    assert r.stdout == ""
    assert values(users, "status") == [None] * 3
```

</div></div>
