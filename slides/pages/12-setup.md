---
layout: default
outline: 12
tag: Hands-on
---

# Open the Codespace and <span class="dm-accent">start the one-shot</span>

<!--
Fifteen minutes. Open the Codespace, log in to your model, and run these two commands. The first one hands you checkpoint 1 in exercise/db. The second starts the one-shot baseline in the background. Then take a look around: AGENTS.md, the skills folder, and what make score prints.
-->

<div class="mt-16 dm-code-lg">

```bash
make start HARNESS=opencode MODEL=<your model>
make oneshot ONESHOT_HARNESS=opencode ONESHOT_MODEL=<provider/model>
# or: make oneshot ONESHOT_HARNESS=claude ONESHOT_MODEL=sonnet
```

</div>

<style>
.dm-code-lg :deep(pre), .dm-code-lg pre { font-size: 1.15rem !important; line-height: 1.7 !important; padding: 1.2rem !important; }
</style><div class="mt-6 text-center text-base" style="color: var(--dm-muted)">15 minutes. Tour: AGENTS.md, .claude/skills/, make score, BOARD.md</div>
