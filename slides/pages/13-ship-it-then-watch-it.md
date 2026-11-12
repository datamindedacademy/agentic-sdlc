---
layout: default
outline: 13
tag: 'What a change needs'
whatif: true
clicks: 3
source: '<a href="https://about.gitlab.com/blog/postmortem-of-database-outage-of-january-31/">GitLab, postmortem of database outage of January 31</a>, 2017'
---

# Ship it, then watch it

<svg class="dg" viewBox="0 0 860 300" style="margin-top: 0.8rem">
  <defs>
    <marker id="arr-12" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <!-- main line, deploy, report -->
  <path d="M40 70 H220" style="stroke: #b4b2c6; stroke-width: 4; stroke-linecap: round"/>
  <text x="40" y="52" style="font-size: 16px; font-weight: 700; fill: #8a88a3">main line</text>
  <path d="M232 70 H512" style="stroke: #080635; stroke-width: 2.5" marker-end="url(#arr-12)"/>
  <text x="372" y="56" text-anchor="middle" style="font-size: 16px; font-weight: 700">deploy · same way every time</text>
  <rect x="522" y="24" width="220" height="92" rx="6" style="fill: #fff; stroke: #080635; stroke-width: 2"/>
  <text x="632" y="50" text-anchor="middle" style="font-size: 15px; font-weight: 700">Lien’s Monday report</text>
  <rect x="540" y="70" width="70" height="10" rx="2" style="fill: #e3e2ec"/>
  <rect x="622" y="70" width="100" height="10" rx="2" style="fill: #e3e2ec"/>
  <rect x="540" y="92" width="70" height="10" rx="2" style="fill: #e3e2ec"/>
  <rect x="622" y="92" width="100" height="10" rx="2" style="fill: #e3e2ec"/>
  <!-- the nightly load, one dot per night -->
  <g v-click="1">
    <text x="140" y="174" style="font-size: 16px; font-weight: 700">nightly load</text>
    <path d="M140 200 H632 V124" style="fill: none; stroke: #b4b2c6; stroke-width: 1.5" marker-end="url(#arr-12)"/>
    <circle v-for="i in 15" :key="i" :cx="110 + i * 30" cy="200" r="7" :style="{ fill: '#080635', opacity: $clicks >= 2 && i >= 7 && i <= 13 ? 0 : 1, transition: 'opacity 0.4s' }"/>
  </g>
  <!-- a week missing -->
  <g v-click="2">
    <rect x="308" y="184" width="204" height="32" rx="16" style="fill: none; stroke: #fc6b51; stroke-width: 2.5"/>
    <text x="410" y="170" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #fc6b51">a week, nobody noticed</text>
  </g>
  <!-- the alarm -->
  <g v-click="3">
    <path d="M320 208 V236" style="stroke: #543edc; stroke-width: 2"/>
    <g transform="translate(320 256)" style="fill: none; stroke: #543edc; stroke-width: 2.5">
      <path d="M-11 8 H11 L8 4 V-3 A8 8 0 0 0 -8 -3 V4 Z" style="fill: #543edc"/>
      <path d="M-3 12 H3"/>
      <path d="M14 -8 A12 12 0 0 1 14 8 M19 -12 A18 18 0 0 1 19 12"/>
    </g>
    <text x="350" y="263" style="font-size: 17px; font-weight: 700; fill: #543edc">alert: no rows by 07:00</text>
  </g>
</svg>

<!--
Merging isn't the end. The change has to go live, and that step is a deploy. When a machine does it the same way every time, nobody copies a half-finished file to production by hand. In the kitchen, it's the plate going out to the table, carried the same way every time.

[click] Then it runs, every night, with nobody watching: the nightly load fills the warehouse, the shared table computes days_late, and Monday's report reads it. At Zending, that nightly load once failed for a whole week,

[click] and nobody noticed until Lien asked why her report hadn't moved since last Monday. Zending is invented, but this happens for real: in 2017 GitLab's nightly database backup job failed silently, and the team only found out while trying to restore a backup.

[click] Monitoring watches the thing while it runs, and an alert is the message it sends when something is off: no new rows by seven in the morning, so the team gets a ping, before Lien does. It's a smoke alarm: you don't stand in the kitchen all night, the alarm stands there for you. The cost: deciding what "off" means, and someone who answers the alarm. So the change runs, every night. Two weeks later, running it teaches us something.
-->
