---
layout: default
outline: 46
tag: Debrief
---

# What 0.82 and 0.23 <span class="dm-accent">look like in the repo</span>

<!--
Numbers mean little until you see the code.

[click] The one-shot: one file. A run function of a hundred lines with a branch for each of twelve operation types, and no tests.

[click] The structured run: more lines in total, but split by responsibility. A runner, a registry from operation type to handler, a module per checkpoint, and seven test files.

[click] Now imagine checkpoint 4, rollback. In the one-shot you touch run and every do-function. In the structured run you add a module and register it. That's what erosion means for your next sprint.
-->

<div class="g2 mt-2"><div v-click><div class="panel "><div class="panel-h"><span>oneshot/db/checkpoint_3/</span><span class="tag">ONE-SHOT · 1 FILE, 554 LINES</span></div>

```text
migration_tool.py
  validate()          79 lines
  run()              103 lines
    if t == "create_table": ...
    elif t == "add_column": ...
    elif ... 12 operation types
  do_add_fk(), do_drop(), rebuild() ...

tests/              (none)
```

</div></div><div v-click><div class="panel "><div class="panel-h"><span>exercise/db/  (structured run)</span><span class="tag">17 FILES, 939 LINES</span></div>

```text
migration_tool.py      entry point
migration/
  runner.py            one transaction per migration
  operations.py        registry: type → handler
  schema.py  model.py  parse and validate
  data_ops.py          checkpoint 2
  constraint_ops.py    checkpoint 3
  index_ops.py  rebuild.py  sqlgen.py ...
tests/                 7 files, 245 tests
DESIGN.md
```

</div></div></div><div v-click class="callout mt-5">Adding rollback at checkpoint 4: in the one-shot, another branch in <code>run()</code> and in every <code>do_*</code>. In the structured run, a new module and one line in the registry.</div>
