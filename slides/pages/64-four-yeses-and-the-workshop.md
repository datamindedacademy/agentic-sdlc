---
layout: default
outline: 64
clicks: 3
tag: Which lane
---

# Four yeses, and <span class="dm-accent">the workshop can take it</span>

<!--
Here's the whole checklist.

[click] Four yeses: the task is clear, a machine can check done, the check is independent, and a mistake is small and can be undone. Then the workshop can take it.

[click] And a person still reviews before it ships, as at Stripe. Our dry run skipped that; production doesn't.

[click] Any other no, and you pair. Except when a mistake costs nothing, like throwaway code: then the ticket is fine.
-->

<div class="mt-4 max-w-3xl mx-auto">
<Checklist :show="4" tone="navy" :ticks="$clicks >= 1" :rule="$clicks >= 2" />
</div>
<div v-click="3" class="callout mt-4 max-w-3xl mx-auto">Any no: pair. Unless a mistake costs nothing: then the ticket.</div>
