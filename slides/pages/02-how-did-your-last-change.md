---
layout: default
outline: 2
tag: 'Opening'
clicks: 5
---

# How did your last change reach people?

<div class="flex items-center gap-2" style="color: var(--dm-purple); font-weight: 700; font-size: 1.05rem; margin-top: -0.4rem">
  <div class="i-ph-hand-bold text-2xl" /> Hands up while it's true
</div>

<div style="width: 92%; margin: 1.2rem auto 0">
<Stairs variant="habits" heads :show="$clicks + 1" :active="$clicks + 1" />
</div>

<!--
Hands up, everyone. Keep your hand up as long as the step is true for that last change of yours, and put it down when it stops being true. Step one: I checked the output myself, you ran it and looked at the result.

[click] It's in version control: a tool that keeps every saved version, with who changed it and why; we'll build each of these properly in a moment.

[click] A test checks it: a check you wrote once, which runs again without you looking.

[click] Someone else reviewed it: another person read the change before it went live.

[click] A machine runs the checks and deploys it, so nobody has to remember.

[click] Something alerts me when it breaks: you hear it from a machine before you hear it from a user. Look around the room. [write the rough count for each step on the whiteboard] Every step where you dropped your hand is something we build in the next hour, one at a time. Nobody here is behind: [speaker: in my experience many teams stop somewhere on these stairs] [speaker: one sentence on where you, or a team you worked in, stood on these stairs a few years ago] So this is where we start.
-->
