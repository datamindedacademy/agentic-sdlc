---
layout: default
outline: 23
tag: 'Where agents fit'
clicks: 5
source: 'Anthropic, 2026 · founder''s and hosting provider''s accounts, 2026'
---

# An agent at every station

<div style="margin-top: 0.4rem">
<Loops style="overflow: visible" :lit="$clicks === 0 ? ['inner'] : []" :on="$clicks >= 4 ? ['outer'] : []" :markers="{
    write: { k: 'agent', lit: $clicks === 0 },
    ...($clicks >= 1 ? { decide: [{ k: 'agent', lit: $clicks === 1 }, { k: 'head', lit: $clicks === 1 }] } : {}),
    ...($clicks >= 2 ? { design: [{ k: 'agent', lit: $clicks === 2 }, { k: 'head', lit: $clicks === 2 }] } : {}),
    ...($clicks >= 3 ? { check: [{ k: 'agent', lit: $clicks === 3 }, { k: 'head', lit: $clicks === 3 }] } : {}),
  }">
  <!-- Write, where you just saw it: its label sits beside its marker -->
  <text x="392" y="75" :style="{ fontSize: '14px', fontWeight: 700, fill: $clicks === 0 ? '#543edc' : '#8a88a3', transition: 'fill 0.3s' }">writes, runs tests</text>
  <!-- one label per marker, a small glyph in front so each label points at its own marker -->
  <g v-for="s in [
      { c: 1, x: 44, rows: [['agent', 'asks'], ['head', 'decides']] },
      { c: 2, x: 214, rows: [['agent', 'proposes options'], ['head', 'picks']] },
      { c: 3, x: 526, rows: [['agent', 'writes tests, reviews'], ['head', 'approves']] },
      { c: 5, x: 738, rows: [['agent', 'runs commands'], ['lock', 'a key for one door']] },
    ]" :key="s.c">
    <g v-if="$clicks >= s.c">
      <g v-for="(r, j) in s.rows" :key="j" :transform="`translate(${s.x} ${18 + j * 22})`">
        <Glyph :kind="r[0]" :x="7" :y="-5" :s="0.55" :tone="r[0] === 'lock' ? 'navy' : $clicks === s.c ? 'violet' : 'grey'" />
        <text x="18" y="0" :style="{ fontSize: '14px', fontWeight: 700, fill: $clicks === s.c ? '#543edc' : '#8a88a3', transition: 'fill 0.3s' }">{{ r[1] }}</text>
      </g>
    </g>
  </g>
  <!-- Check: the tests it writes live in your inner loop, so the test pill lights with Check -->
  <g v-if="$clicks === 3" transform="translate(312 200)">
    <rect x="-7" y="-15" width="50" height="21" rx="10" style="fill: #fff; stroke: #543edc; stroke-width: 2" />
    <path d="M0 -5 L3 -2 L8 -9" style="fill: none; stroke: #543edc; stroke-width: 2" />
    <text x="12" y="0" style="font-size: 14px; font-weight: 700; fill: #543edc">test</text>
  </g>
  <!-- the team's loop: the agent takes a ticket and comes back with a pull request -->
  <g v-if="$clicks >= 4" :style="{ fontSize: '14px', fontWeight: 700 }">
    <g :style="{ stroke: $clicks === 4 ? '#543edc' : '#b4b2c6', strokeWidth: 1.5, fill: '#fff', transition: 'stroke 0.3s' }">
      <rect x="40" y="304" width="62" height="24" rx="4" />
      <rect x="168" y="304" width="110" height="24" rx="4" />
    </g>
    <g :style="{ fill: $clicks === 4 ? '#543edc' : '#8a88a3', transition: 'fill 0.3s' }">
      <text x="71" y="321" text-anchor="middle" style="fill: inherit">ticket</text>
      <text x="223" y="321" text-anchor="middle" style="fill: inherit">pull request</text>
      <text x="135" y="290" text-anchor="middle" style="fill: inherit">fixes red CI</text>
    </g>
    <Glyph kind="agent" :x="135" :y="316" :tone="$clicks === 4 ? 'violet' : 'grey'" />
  </g>
  <!-- Ship and run: the agent can run commands, and a lock limits what it may touch -->
  <g v-if="$clicks >= 5">
    <Glyph kind="agent" :x="779" :y="70" :s="1.15" />
    <Glyph kind="lock" :x="813" :y="70" :s="1.15" />
  </g>
</Loops>
</div>

<!--
At every station, and at most of them you still decide. We start where you just saw it: at Write, in your inner loop, where it writes the code and runs the tests.

[click] At Decide it can interview you. Anthropic's docs for their coding agent suggest a prompt like: interview me until you could write it down. Calendar days or working days? What about a cancelled parcel? The agent asks; Lien and you decide.

[click] At Design it can propose options: in each report, or one shared table, each with its cost. If nobody writes the choice down, it makes the choice for you, quietly: a 2026 position paper on coding agents says they pick framework, database and authentication in one step and leave no written record of why. So it proposes, and you pick. [speaker: an example from your own work of an agent at Decide or Design]

[click] At Check it writes the tests you run in your inner loop, and it can be an extra reviewer on a pull request. Anthropic reports that with their review tool the share of their pull requests getting substantive review comments went from 16% to 54%, and that approving is "still a human call".

[click] It works in the team's loop too. Assign it a ticket and it comes back with a pull request; when CI goes red, it reads the log and pushes a fix.

[click] And at Ship and run it can run commands, which is where a mistake costs the most. In April 2026 a coding agent at a small company, PocketOS, working in a test copy, deleted a disk in one request, and that disk held the production database and its backups. The task said test copy, but a "don't touch" note on the walk-in fridge doesn't lock it: the key the agent held opened every door. What stops this is a permission: what a tool is allowed to do, enforced by the system, whatever the prompt says. A key for one door. Fast, at every station. But how good is what it writes?
-->
