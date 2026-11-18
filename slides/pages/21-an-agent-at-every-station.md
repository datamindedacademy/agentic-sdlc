---
layout: default
outline: 21
tag: 'Where agents fit'
clicks: 5
source: '<a href="https://code.claude.com/docs/en/best-practices">Anthropic, best practices</a> · <a href="https://arxiv.org/html/2604.04990v1">Konrad et al., 2026</a> · founder''s and hosting provider''s accounts, 2026'
---

# An agent at every station

<div style="margin-top: 1.5rem">
<Loops :lit="$clicks === 0 ? ['inner'] : []" :on="$clicks >= 4 ? ['outer'] : []" :markers="{
    write: { k: 'agent', lit: $clicks === 0 },
    ...($clicks >= 1 ? { decide: [{ k: 'agent', lit: $clicks === 1 }, { k: 'head', lit: $clicks === 1 }] } : {}),
    ...($clicks >= 2 ? { design: [{ k: 'agent', lit: $clicks === 2 }, { k: 'head', lit: $clicks === 2 }] } : {}),
    ...($clicks >= 3 ? { check: [{ k: 'agent', lit: $clicks === 3 }, { k: 'head', lit: $clicks === 3 }] } : {}),
  }">
  <!-- one label per station, centred over its markers, the same place at every station: line 1 the agent, line 2 the person or the lock -->
  <g v-for="s in [
      { c: 0, x: 370, rows: ['writes code', 'runs tests'] },
      { c: 1, x: 80, rows: ['asks', 'decides'] },
      { c: 2, x: 250, rows: ['proposes', 'picks'] },
      { c: 3, x: 615, rows: ['writes tests, reviews', 'approves'] },
      { c: 5, x: 796, rows: ['runs commands', 'permission'] },
    ]" :key="s.c">
    <g v-if="$clicks >= s.c">
      <text v-for="(r, j) in s.rows" :key="j" :x="s.x" :y="20 + j * 20" text-anchor="middle" :style="{ fontSize: '14px', fontWeight: 700, fill: $clicks === s.c ? '#543edc' : '#8a88a3', transition: 'fill 0.3s' }">{{ r }}</text>
    </g>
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
At every station, and at most of them you still decide. We start where you just met it: at Write, in your inner loop, where it writes the code and runs the tests.

[click] At Decide it can interview you. Anthropic's docs for their coding agent suggest a prompt like: interview me until you could write it down. Calendar days or working days? What about a cancelled parcel? The agent asks; Lien and you decide. Hold on to that interview: this afternoon it gets a name.

[click] At Design it can propose options: in each report, or one shared table, each with its cost. If nobody writes the choice down, it makes the choice for you, quietly: a 2026 position paper on coding agents says they pick framework, database and authentication in one step and leave no written record of why. So it proposes, and you pick. [speaker: an example from your own work of an agent at Decide or Design]

[click] At Check it writes tests and reviews pull requests, and a person approves. The next few slides are about this station.

[click] It works in the team's loop too. Assign it a ticket and it comes back with a pull request; when CI goes red, it reads the log and pushes a fix.

[click] And at Ship and run it can run commands, which is where a mistake costs the most. In April 2026 a coding agent at a small company, PocketOS, was working on a test environment. It used an access key it found and, in one request, deleted a storage volume, and that volume held the production database and its backups. The task was about the test environment, but the key could delete anything. The hosting provider got the database back; the founder says data is still missing. What stops this is a permission: what a tool is allowed to do, enforced by the system, whatever the prompt says. Fast, at every station. Now the station where the most has changed: Check, starting with the tests.
-->
