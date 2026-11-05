---
layout: default
outline: 4
tag: Why
---

# Writing code shrinks, <span class="dm-accent">design and review grow</span>

<!--
Here's the whole lifecycle, the five phases you know. This is roughly where a team's time goes today: most of it in implementation.

[click] And this is where we think it goes once agents do the typing. Implementation shrinks from 40 to 15. Design doubles, to 40. Testing and review stay big, but change shape. Writing code is cheap now. Knowing what to write, and checking it, is not. These are our estimates from the assessment we run with clients, not a law of nature.
-->

<div class="mt-8">
<DmComparison :rows="['Today', 'Agent-native']" :cols="['Planning', 'Analysis & design', 'Implementation', 'Testing & deploy', 'Maintenance']">
<template #r0c0>10%</template><template #r0c1>20%</template><template #r0c2>40%</template><template #r0c3>20%</template><template #r0c4>10%</template>
<template #r1c0><span v-click>15%</span></template><template #r1c1><span v-after class="font-bold" style="color: var(--dm-purple)">40%</span></template><template #r1c2><span v-after class="font-bold" style="color: var(--dm-purple)">15%</span></template><template #r1c3><span v-after>20%</span></template><template #r1c4><span v-after>10%</span></template>
</DmComparison>
</div><div class="mt-6 text-center text-base" style="color: var(--dm-muted)">Share of a team's time per phase. Dataminded Agentic SDLC assessment, our estimate.</div>
