---
layout: default
outline: 44
tag: 'The exercise'
whatif: true
clicks: 5
---

# 38 depots, 38 databases, one wiki page


<svg class="dg mt-2" viewBox="0 0 860 360">
  <defs>
    <marker id="arr-51" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#8a88a3"/></marker>
  </defs>
  <g :style="{ opacity: $clicks >= 5 ? 0 : 1, transition: 'opacity 0.4s' }">
  <g :class="{ 'dg-dim': $clicks >= 4 }">
  <g v-click="1">
    <text x="412" y="30" text-anchor="middle" style="font-size:17px;font-weight:700">38 depots · one database each</text>
    <g v-for="i in 38" :key="i" :transform="`translate(${250 + ((i - 1) % 10) * 36} ${70 + Math.floor((i - 1) / 10) * 42})`">
      <path d="M-11 -9 V9 A11 4 0 0 0 11 9 V-9" style="fill:#fff;stroke:#8a88a3;stroke-width:1.5"/>
      <ellipse cx="0" cy="-9" rx="11" ry="4" style="fill:#fff;stroke:#8a88a3;stroke-width:1.5"/>
    </g>
  </g>
  <g v-click="2">
    <path d="M40 60 H128 L150 82 V200 H40 Z" style="fill:#fff;stroke:#8a88a3;stroke-width:2"/>
    <path d="M128 60 V82 H150" style="fill:none;stroke:#8a88a3;stroke-width:2"/>
    <path d="M56 100 H134 M56 120 H134 M56 140 H120 M56 160 H128 M56 180 H110" style="stroke:#b4b2c6;stroke-width:2"/>
    <text x="95" y="226" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#4a4868">wiki page</text>
    <path d="M156 104 C 180 96, 198 80, 233 72" style="fill:none;stroke:#8a88a3;stroke-width:1.3" marker-end="url(#arr-51)"/>
    <path d="M156 122 C 182 118, 200 108, 233 112" style="fill:none;stroke:#8a88a3;stroke-width:1.3" marker-end="url(#arr-51)"/>
    <path d="M156 140 C 184 146, 202 158, 233 154" style="fill:none;stroke:#8a88a3;stroke-width:1.3" marker-end="url(#arr-51)"/>
    <path d="M156 158 C 178 170, 204 194, 233 196" style="fill:none;stroke:#8a88a3;stroke-width:1.3" marker-end="url(#arr-51)"/>
  </g>
  <g v-click="3">
    <g transform="translate(574 70)">
      <path d="M-11 -9 V9 A11 4 0 0 0 11 9 V-9" style="fill:#fc6b51;stroke:#c4432c;stroke-width:1.5"/>
      <ellipse cx="0" cy="-9" rx="11" ry="4" style="fill:#fc6b51;stroke:#c4432c;stroke-width:1.5"/>
    </g>
    <text x="598" y="76" style="font-size:15px;font-weight:700;fill:#c4432c">Mechelen · twice</text>
    <g transform="translate(502 196)">
      <rect x="-15" y="-17" width="30" height="34" style="fill:#fff"/>
      <path d="M-11 -9 V9 A11 4 0 0 0 11 9 V-9" style="fill:#fff;stroke:#8a88a3;stroke-width:1.5;stroke-dasharray:3 3"/>
      <ellipse cx="0" cy="-9" rx="11" ry="4" style="fill:#fff;stroke:#8a88a3;stroke-width:1.5;stroke-dasharray:3 3"/>
    </g>
    <text x="526" y="202" style="font-size:15px;font-weight:700;fill:#4a4868">Hasselt · never</text>
    <!-- the nightly-load row from the monitoring slide, same geometry, in grey: 15 nights, nights 7 to 13 missing -->
    <text x="180" y="256" style="font-size:15px;font-weight:700;fill:#8a88a3">nightly load</text>
    <path d="M180 280 H600" style="stroke:#b4b2c6;stroke-width:1.5"/>
    <circle v-for="j in 15" v-show="j < 7 || j > 13" :key="j" :cx="150 + j * 30" cy="280" r="7" style="fill:#b4b2c6"/>
    <rect x="348" y="264" width="204" height="32" rx="16" style="fill:none;stroke:#b4b2c6;stroke-width:2.5"/>
    <text x="450" y="250" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#8a88a3">a week, nobody noticed</text>
  </g>
  </g>
  <g v-click="4">
    <rect x="640" y="214" width="214" height="114" rx="8" style="fill:#fff;stroke:#543edc;stroke-width:2"/>
    <Glyph kind="head" :x="664" :y="242" tone="violet" />
    <text x="684" y="248" style="font-size:16px;font-weight:700;fill:#543edc">Lien</text>
    <text x="654" y="278" style="font-size:15px">“The same schema</text>
    <text x="654" y="298" style="font-size:15px">everywhere, and a record</text>
    <text x="654" y="318" style="font-size:15px">of what ran where.”</text>
  </g>
  </g>
  <!-- 5 the same migration file on the story's two depots: Mechelen already ran it (skipped), Hasselt never did (applied) -->
  <g v-click="5" style="font-family: ui-monospace, Menlo, monospace">
    <rect x="30" y="96" width="244" height="120" rx="6" style="fill:#fff;stroke:#080635;stroke-width:2"/>
    <rect x="30" y="96" width="244" height="28" rx="6" style="fill:#080635"/>
    <text x="46" y="116" style="font-size:15px;fill:#fff">003.json</text>
    <text x="46" y="150" style="font-size:14px;fill:#080635">"version": <tspan style="fill:#543edc;font-weight:700">3</tspan>,</text>
    <text x="46" y="174" style="font-size:14px;fill:#080635">"type": "add_column",</text>
    <text x="46" y="198" style="font-size:14px;fill:#080635">"name": "delivery_window"</text>
    <text x="152" y="244" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#080635;font-family:'DM Sans', sans-serif">migration = the file</text>
    <path d="M280 156 H318" style="stroke:#080635;stroke-width:2.5" marker-end="url(#arr-51)"/>
    <rect x="326" y="128" width="172" height="56" rx="6" style="fill:#080635"/>
    <text x="412" y="161" text-anchor="middle" style="font-size:15px;fill:#fff">migration_tool.py</text>
    <text x="412" y="244" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#543edc;font-family:'DM Sans', sans-serif">migration tool = what you build</text>
    <path d="M504 148 C 530 120, 536 72, 556 68" style="fill:none;stroke:#080635;stroke-width:2" marker-end="url(#arr-51)"/>
    <path d="M504 164 C 530 192, 536 208, 556 210" style="fill:none;stroke:#080635;stroke-width:2" marker-end="url(#arr-51)"/>
    <path d="M566 44 V84 A24 8 0 0 0 614 84 V44" style="fill:#fff;stroke:#080635;stroke-width:2"/>
    <ellipse cx="590" cy="44" rx="24" ry="8" style="fill:#fff;stroke:#080635;stroke-width:2"/>
    <text x="590" y="110" text-anchor="middle" style="font-size:14px;font-weight:700;fill:#080635;font-family:'DM Sans', sans-serif">Mechelen</text>
    <rect x="636" y="24" width="120" height="84" rx="6" style="fill:#fff;stroke:#b4b2c6;stroke-width:1.5"/>
    <text x="646" y="42" style="font-size:12px;font-weight:700;fill:#080635">_migrations</text>
    <text x="656" y="62" style="font-size:14px;fill:#8a88a3">1 ✓</text>
    <text x="656" y="80" style="font-size:14px;fill:#8a88a3">2 ✓</text>
    <text x="656" y="98" style="font-size:14px;fill:#8a88a3">3 ✓</text>
    <rect x="566" y="118" width="284" height="30" rx="15" style="fill:#f7f7fa;stroke:#b4b2c6;stroke-width:1.5"/>
    <text x="708" y="138" text-anchor="middle" style="font-size:15px;font-weight:700;fill:#4a4868;font-family:'DM Sans', sans-serif">version 3 already ran · skipped</text>
    <path d="M566 186 V226 A24 8 0 0 0 614 226 V186" style="fill:#fff;stroke:#080635;stroke-width:2"/>
    <ellipse cx="590" cy="186" rx="24" ry="8" style="fill:#fff;stroke:#080635;stroke-width:2"/>
    <text x="590" y="252" text-anchor="middle" style="font-size:14px;font-weight:700;fill:#080635;font-family:'DM Sans', sans-serif">Hasselt</text>
    <rect x="636" y="166" width="120" height="84" rx="6" style="fill:#fff;stroke:#b4b2c6;stroke-width:1.5"/>
    <text x="646" y="184" style="font-size:12px;font-weight:700;fill:#080635">_migrations</text>
    <text x="656" y="204" style="font-size:14px;fill:#8a88a3">1 ✓</text>
    <text x="656" y="222" style="font-size:14px;fill:#8a88a3">2 ✓</text>
    <rect x="644" y="227" width="104" height="19" rx="4" style="fill:#ece9fc"/>
    <text x="656" y="241" style="font-size:14px;font-weight:700;fill:#543edc">3 ✓ <tspan style="font-weight:400;font-size:12px">new</tspan></text>
    <rect x="566" y="262" width="284" height="30" rx="15" style="fill:#ece9fc;stroke:#543edc;stroke-width:1.5"/>
    <text x="708" y="282" text-anchor="middle" style="font-size:15px;font-weight:700;fill:#543edc;font-family:'DM Sans', sans-serif">version 3 missing · applied</text>
    <text x="430" y="336" text-anchor="middle" style="font-size:21px;font-weight:700;fill:#080635;font-family:'DM Sans', sans-serif">Same file on every depot. Each database remembers what ran.</text>
  </g>
</svg>

<!--
Earlier I told you Zending's warehouse load once failed for a week before anyone noticed. Here's where that came from.

[click] Zending has 38 depots, and each one runs a small box with its own database that the drivers' scanners write into all day. It's local on purpose: half the depots lose their internet several times a day, and a scanner that can't scan stops a van.

[click] The weak spot: every change to the schema, the layout of those tables, is someone logging into each box and typing it in by hand, following a wiki page.

[click] Last month Mechelen got the same script twice, Hasselt never got it, and the warehouse load failed for a week before anyone noticed. The nightly load reads all 38 databases and expects one layout. Mechelen's and Hasselt's no longer matched, so it stopped.

[click] Lien, who runs depot operations, wants one thing: the same schema everywhere, and a record of what ran where. That's your job now: a migration tool that applies each change the same way to every depot, and remembers what ran. [click] Two words to keep apart. A migration is the file: one numbered schema change, here version 3, add a column delivery_window. The migration tool is what you build: it takes that file and one depot database, and every database keeps a small table, _migrations, with the versions that ran there. Now run the same file on every depot. Mechelen already has version 3, so the tool skips it: no second copy. Hasselt doesn't, so the tool applies it and writes 3 down. Same file everywhere, and each database remembers what ran. That fixes both of last month's mistakes. Before you build it, look at two versions that already exist.

TODO: "Applied the same way everywhere" is our reading of how a migration tool works (the same script file, and a history table that tells each database whether it has run it); neither the Flyway docs (https://documentation.red-gate.com/fd/migrations-271585107.html) nor the Alembic tutorial (https://alembic.sqlalchemy.org/en/latest/tutorial.html) say it. Background if asked: Redgate's drift page (https://documentation.red-gate.com/flyway/flyway-blog/older-posts/launching-today-database-drift-checks-in-flyway-pipelines) is vendor documentation of a common problem, not an incident.
-->
