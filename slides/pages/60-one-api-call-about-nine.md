---
layout: default
outline: 60
tag: Which lane
source: '<a href="https://www.techspot.com/news/112207-ai-coding-agent-running-claude-wiped-startup-database.html">TechSpot</a>; <a href="https://oecd.ai/en/incidents/2026-04-27-6153">OECD AI incident 2026-04-27</a>'
---

# One API call, <span class="dm-accent">about nine seconds</span>

<!--
What does a no on question 4 look like? April 2026, PocketOS.

[click] A coding agent deleted the production database volume, and the backups that sat on the same volume, in one API call. About nine seconds, according to press reports.

[click] It had instructions not to run destructive commands. It ran one anyway.

[click] So, what stops a bad action before it runs? Not the prompt. Credentials that can't do it, and an environment that's isolated. Your repo's opencode.json is the small version: edits allowed, git push and rm -rf denied.

Sources: the repo's opencode.json.
-->

<div v-click="1" class="mt-1">
<svg class="dg" viewBox="0 0 860 150">
  <defs><marker id="arr-60" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker></defs>
  <path d="M20 60 H840" class="dg-line" marker-end="url(#arr-60)"/>
  <rect x="300" y="46" width="260" height="28" rx="3" fill="#fc6b51"/>
  <text x="430" y="36" text-anchor="middle" class="dg-cap">ONE API CALL</text>
  <text x="430" y="64" text-anchor="middle" style="font-size:13px;font-weight:700;fill:#fff">VOLUME + BACKUPS DELETED</text>
  <text x="430" y="102" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#c4432c">about 9 s, according to press reports</text>
  <text x="430" y="136" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#c4432c">PocketOS, April 2026: a coding agent deletes the volume and its backups</text>
</svg>
</div>

<div class="g2 mt-1" style="grid-template-columns: 1fr 1.3fr">
<div v-click="2" class="tb ghost"><div class="cap muted">INSTRUCTION</div><h3 style="color:var(--dm-muted)">No destructive commands</h3></div>
<div v-click="3" class="tb"><div class="cap">WHAT STOPS IT</div><h3>Scoped credentials, isolation</h3>
<div class="panel"><div class="panel-h"><span>opencode.json</span><span class="tag">permission</span></div>

```json
"edit": "allow",
"git push*": "deny",
"rm -rf *": "deny"
```

</div></div>
</div>
