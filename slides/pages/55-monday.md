---
layout: default
outline: 55
tag: Beyond the inner loop
---

# What to do <span class="dm-accent">on Monday</span>

<!--
Four things you can do on Monday, in your own repos.

[click] Write an AGENTS.md by hand for one repo. Ten lines.

[click] Copy the grilling skill and ask for questions before code.

[click] Make CI the gate, for agents as much as for people.

[click] And add a fresh review on every non-trivial change. None of it needs a platform or a budget.
-->

<div class="rows mt-4"><div v-click><span class="n">01</span><div><b>Write an AGENTS.md by hand, for one repo</b><p>Ten lines: where things live, how to run the checks, what's off-limits, one design rule. Review it like code.</p></div></div><div v-click><span class="n">02</span><div><b>Ask for questions before code</b><p>Copy the grilling skill into <code>.claude/skills/</code>. Let the agent list what it doesn't know before it builds.</p></div></div><div v-click><span class="n">03</span><div><b>Make CI the gate, for agents too</b><p>Lint and tests on every push, and let the agent run the same checks before it hands over.</p></div></div><div v-click><span class="n">04</span><div><b>Add a fresh review</b><p>A read-only reviewer subagent, or a new session, on every non-trivial change. Triage what it finds.</p></div></div></div>
