---
layout: default
outline: 38
tag: Who checks the checker
source: '<a href="https://www.getdbt.com/blog/ecolab-ai-agent-legacy-sql-migration">dbt Labs: Ecolab legacy SQL migration</a>; <a href="https://docs.datafold.com/data-migration-automation/datafold-migration-automation">Datafold data diff</a>'
---

# For data, <span class="dm-accent">check the data itself</span>

<!--
What can a machine check? For data, more than you think. [click] An example test: this input gives this output. You saw one: a failed migration leaves the data as it was. [click] A property: something that holds for any input. Apply a migration, roll it back, and the database is exactly what it was. A tool generates hundreds of inputs to try to break it. [click] A data diff: run the new code and the old system on the same production-shaped data and compare them row by row. When Ecolab moved legacy SQL to dbt with an agent, every model was diffed against production data, and unexplained differences went back to the agent. Each step up checks more of what you care about, and none of them needs a person to read the code.

Sources: dbt Labs blog on Ecolab, 2026-10-27 (vendor post, numbers vendor-curated); Datafold docs; arXiv 2510.09907 (agentic property-based testing); research notes C-testing-verification and E-methods-and-data.
-->

<div class="grid grid-cols-3 gap-5 mt-6" style="align-items: end; height: 300px">
<div v-click style="height: 45%"><div class="tb"><div class="i-ph-check-square-bold icon" /><h3>Example test</h3><p>this input, this output</p></div></div>
<div v-click style="height: 72%"><div class="tb"><div class="i-ph-arrows-counter-clockwise-bold icon" /><h3>Property</h3><p>migrate, roll back: nothing changed</p></div></div>
<div v-click style="height: 100%"><div class="tb v"><div class="i-ph-git-diff-bold icon" /><h3>Data diff</h3><p>new output equals the old system's, row by row</p></div></div>
</div>
