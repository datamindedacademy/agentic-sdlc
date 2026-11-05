---
layout: default
outline: 25
tag: Review and gates
---

# A fresh context sees <span class="dm-accent">what the author can't</span>

<!--
You can't proofread your own text well, because you read what you meant to write. Agents have the same problem, and a long context makes it worse.

[click] The agent that wrote the code knows what it meant.

[click] So the review runs in a fresh context: a subagent that never saw the conversation, and that can't edit, only read and report.

[click] It writes a REVIEW.md, and you decide which findings are real. Keep an eye on what it finds that your tests didn't.
-->

<DmSteps dir="horizontal" class="mt-28"><div v-click><DmStep n="1" label="Author">Knows what it meant to do, so it reads what it meant</DmStep></div><div v-click><DmStep n="2" label="Fresh reviewer">No history, no edit rights, only the code and the spec</DmStep></div><div v-click><DmStep n="3" label="REVIEW.md">Findings you triage: fix the real ones</DmStep></div></DmSteps>
