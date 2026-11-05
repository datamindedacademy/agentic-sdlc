---
layout: default
outline: 4
tag: Why
---

# Tests tell you it works today. <span class="dm-accent">Erosion tells you what tomorrow costs.</span>

<!--
Besides tests, the benchmark measures two things about the code itself.

[click] Erosion: how much of the complexity sits in functions that are already too complex. On the right of this card is real code from our one-shot run: one run function of 103 lines, with a branch for every operation type. Every new requirement lands there.

[click] Verbosity: lines that add nothing. Wrappers that only call something else, five lines where one would do. Both are computed statically, no AI judging AI. You'll see both numbers for your own code after every checkpoint.
-->

<div class="g2 mt-4"><div v-click><div class="tb auto"><div class="cap">EROSION</div><h3>Complexity piling up in a few functions</h3><p>The share of the code's complexity that sits in functions which are already too complex. The kitchen drawer where everything ends up.</p></div><div class="panel mt-3"><div class="panel-h"><span>migration_tool.py</span><span class="tag">ONE-SHOT · REAL</span></div>

```python
def run(argv):         # 103 lines
    for op in m["operations"]:
        if t == "create_table": ...
        elif t == "add_column": ...
        elif ...      # 12 types in total
```

</div></div><div v-click><div class="tb auto"><div class="cap">VERBOSITY</div><h3>Lines that add nothing</h3><p>Copy-pasted blocks, wrappers that only call another function, typical AI filler. More to read, nothing more to run.</p></div><div class="panel mt-3"><div class="panel-h"><span>example</span><span class="tag">SLOP PATTERNS</span></div>

```python
def get_table_name(op):
    return op["table"]   # trivial wrapper

if col.get("nullable") is not None:
    nullable = col["nullable"]
else: nullable = True  # = .get(.., True)
```

</div></div></div><p class="small mt-4">Both are static measures from SlopCodeBench's <code>scb-check</code>, no LLM judge. Lower is better. <code>make score</code> shows both for your code.</p>
