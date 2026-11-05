---
layout: default
outline: 19
tag: Hands-on
---

# Setup: open the Codespace and <span class="dm-accent">start the one-shot</span>

<!--
Fifteen minutes. Open the Codespace, log in to your model, and run these two commands. The first hands you checkpoint 1 in exercise/db. The second starts the one-shot baseline in the background. Then take a short tour: AGENTS.md, the skills, the spec, and the empty board.
-->

<div class="g2 mt-4" style="grid-template-columns: 1.2fr 1fr"><div><div class="panel big"><div class="panel-h"><span>terminal</span><span class="tag">15 MINUTES</span></div>

```bash
# 1. hand out checkpoint 1 in exercise/db/
make start HARNESS=opencode MODEL=<your model>

# 2. one-shot baseline, runs in the background
make oneshot ONESHOT_HARNESS=opencode \
             ONESHOT_MODEL=<provider/model>
# or: make oneshot ONESHOT_HARNESS=claude ONESHOT_MODEL=sonnet
```

</div></div><div class="rows"><div><span class="n">01</span><div><b>AGENTS.md</b><p>Twenty lines of standing instructions. Read them: your agent does.</p></div></div><div><span class="n">02</span><div><b>.claude/skills/</b><p>explain-the-code, grilling, fresh-review. OpenCode reads them too.</p></div></div><div><span class="n">03</span><div><b>exercise/db/specs/</b><p>Checkpoint 1. The next one appears after <code>make score</code>.</p></div></div><div><span class="n">04</span><div><b>BOARD.md</b><p>Empty for now. Fills up as the room scores.</p></div></div></div></div>
