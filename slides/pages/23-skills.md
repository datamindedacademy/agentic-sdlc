---
layout: default
outline: 23
tag: Design before code
---

# Skills package know-how <span class="dm-accent">the agent loads when needed</span>

<!--
Skills are how you package know-how. A skill is a folder with a markdown file.

[click] The name and description are always in context: one line, so the agent knows the skill exists and when to use it.

[click] The body loads only when the skill is triggered, so it doesn't fill the context the rest of the time.

[click] And it's portable: OpenCode and Claude Code read the same folder. That's how a workflow that works for one person becomes the team's workflow. Your repo has three: explain-the-code, grilling and fresh-review.
-->

<div class="g2 mt-2" style="grid-template-columns: 1.2fr 1fr"><div><div class="panel "><div class="panel-h"><span>.claude/skills/grilling/SKILL.md</span><span class="tag">SKILL</span></div>

```markdown
---
name: grilling
description: Grill the user relentlessly about a plan,
  decision, or idea. Use when the user wants to
  stress-test their thinking.
---

Interview the user until you reach a shared
understanding. Map this as a design tree...
Ask the whole frontier in one round: number each
question and give your recommended answer.
```

</div></div><div class="flex flex-col gap-4"><div v-click class="tb "><div class="cap">ALWAYS IN CONTEXT</div><h3>Name and description</h3><p>One line per skill, so the agent knows when it applies.</p></div><div v-click class="tb v"><div class="cap">ONLY WHEN TRIGGERED</div><h3>The body</h3><p>Loads only for that task; the context stays small otherwise.</p></div><div v-click class="tb "><div class="cap">PORTABLE</div><h3>One folder, many harnesses</h3><p>Claude Code and OpenCode both read <code>.claude/skills/</code>.</p></div></div></div>
