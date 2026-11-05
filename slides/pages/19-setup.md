---
layout: default
outline: 19
tag: Hands-on
---

# Setup: open the Codespace and <span class="dm-accent">start the one-shot</span>

<!--
Fifteen minutes. Open the Codespace. For model access, either fill in the OpenRouter key when the Codespace asks for secrets, or log in with your own subscription: slash connect in OpenCode, slash login in Claude Code. make doctor checks that a model answers. Then run these two commands. The first hands you checkpoint 1 in exercise/db. The second starts the one-shot baseline in the background. Then take a short tour: AGENTS.md, the skills, the spec, and the empty board.
-->

<div class="g2 mt-4" style="grid-template-columns: 1.2fr 1fr"><div><div class="panel big"><div class="panel-h"><span>terminal</span><span class="tag">15 MINUTES</span></div>

```bash
# 0. model access: OPENROUTER_API_KEY, or log in
#    (opencode: /connect · claude: /login)
make doctor

# 1. hand out checkpoint 1 in exercise/db/
make start HARNESS=opencode MODEL=<provider/model>

# 2. Wout's one-shot, in the background
make oneshot
```

</div></div><div class="rows"><div><span class="n">01</span><div><b>AGENTS.md</b><p>Twenty lines of standing instructions. Read them: your agent does.</p></div></div><div><span class="n">02</span><div><b>.claude/skills/</b><p>explain-the-code, grilling, fresh-review. OpenCode reads them too.</p></div></div><div><span class="n">03</span><div><b>exercise/db/specs/</b><p>Checkpoint 1. The next one appears after <code>make score</code>.</p></div></div><div><span class="n">04</span><div><b>BOARD.md</b><p>Empty for now. Fills up as the room scores.</p></div></div></div></div>
