---
layout: default
outline: 61
tag: Which lane
---

# Act 5: <span class="dm-accent">three teams, one schema</span>

<!--
Act 5. Three teams now write migrations into the same folder.

[click] In Kortrijk two of them ran in the wrong order and the depot was stuck for 20 minutes.

[click] Bram's answer is a pipeline: migrations arrive as PRs, the tool's validate command checks the folder in CI before anything reaches a depot, and a person reviews each PR. That's the workshop, going company-wide.

Sources: story act 5.
-->

<div v-click="1" class="channel mt-2"><div class="channel-h"># data-team</div>
<div class="msg"><div class="av" style="background:#543edc">LV</div><div><div class="who">Lien</div><div class="txt">Kortrijk this morning: the returns migration ran before the routing migration that creates the table it needs. The box refused, the depot was stuck for twenty minutes.</div></div></div>
</div>
<div v-click="2" class="mt-6" style="display:grid;grid-template-columns:1fr 1.4rem 1fr 1.4rem 1fr 1.4rem 1fr;align-items:stretch;gap:0.4rem">
<div class="tb auto"><div class="cap">PR</div><p>Migration arrives as a pull request</p></div>
<div class="i-ph-arrow-right-bold self-center" style="color:var(--dm-muted)" />
<div class="tb auto"><div class="cap">CI</div><p>validate checks the folder</p></div>
<div class="i-ph-arrow-right-bold self-center" style="color:var(--dm-muted)" />
<div class="tb auto"><div class="cap">REVIEW</div><p>A person reviews the PR</p></div>
<div class="i-ph-arrow-right-bold self-center" style="color:var(--dm-muted)" />
<div class="tb auto"><div class="cap">DEPOTS</div><p>Migrations reach the depots</p></div>
</div>
