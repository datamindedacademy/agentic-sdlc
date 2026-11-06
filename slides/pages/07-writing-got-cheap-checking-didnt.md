---
layout: default
outline: 7
tag: The big picture
---

# Writing got cheap. <span class="dm-accent">Checking didn't.</span>

<!--
Here's the idea for the whole day, in three lines. [click] Agents made writing code cheap. A minute, a few cents. [click] What's left is the expensive part: deciding what to build, and checking what was built. A and B passed the same tests; only someone who looked could tell them apart. [click] And the more the agent does alone, the more of that checking has to happen automatically, before anyone trusts the result. Every block today comes back to this.
-->

<div class="flex flex-col gap-9 mt-10 px-6" style="font-size: 1.7rem; line-height: 1.3">
<div v-click><div :class="$clicks > 1 ? 'dg-dim' : ''">Agents made <span v-mark.underline.purple="1">writing code</span> cheap.</div></div>
<div v-click><div :class="$clicks > 2 ? 'dg-dim' : ''">What's left: deciding what to build, and checking what was built.</div></div>
<div v-click><div>The more the agent does alone, the more of the checking has to be <b style="color: var(--dm-purple)">automatic</b>.</div></div>
</div>
