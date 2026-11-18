---
layout: default
outline: 20
tag: 'Where agents fit'
clicks: 5
source: '<a href="https://code.claude.com/docs/en/best-practices">Anthropic, best practices</a>'
---

# Meet your new colleague

<div style="position: relative; height: 21rem; margin-top: 0.5rem">
  <svg class="dg" viewBox="0 0 860 330" style="position: absolute; inset: 0">
    <defs>
      <marker id="arr-20" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
    </defs>
    <!-- the agent in its loop -->
    <path d="M459 38 A58 58 0 1 1 401 38" style="fill: none; stroke: #543edc; stroke-width: 2" marker-end="url(#arr-20)" />
    <Glyph kind="agent" :x="430" :y="88" :s="3.2" />
    <!-- connectors: the two top tags to the agent, the two bottom tags to the desk's edges -->
    <g style="stroke: #b4b2c6; stroke-width: 2">
      <path v-click="1" d="M246 70 L366 84" />
      <path v-click="2" d="M614 70 L494 84" />
      <path v-click="3" d="M246 258 L258 232" />
      <path v-click="4" d="M614 258 L602 232" />
    </g>
    <!-- the desk, drawn here for the first time: top, front edge, two legs, three dashed slots -->
    <g v-click="2">
      <g transform="translate(242.8 170) scale(0.78 0.7)" style="stroke: #b4b2c6; stroke-width: 2.9">
        <path d="M50 20 H430 L470 110 H10 Z" style="fill: #f7f7fa" />
        <rect x="10" y="110" width="460" height="12" rx="2" style="fill: #e4e3ec" />
        <rect x="34" y="122" width="12" height="46" style="fill: #e4e3ec" />
        <rect x="434" y="122" width="12" height="46" style="fill: #e4e3ec" />
        <rect v-for="x in [58, 182, 306]" :key="x" :x="x" y="38" width="116" height="64" rx="5" style="fill: none; stroke-width: 2.1; stroke-dasharray: 9 7" />
      </g>
      <!-- what's on it: a file it opened, what you typed, a note you left -->
      <g :style="{ fill: 'none', stroke: $clicks === 2 ? '#543edc' : '#8a88a3', strokeWidth: 2, transition: 'stroke 0.3s' }">
        <g transform="translate(333 219)"><rect x="-11" y="-14" width="22" height="28" rx="2" /><path d="M-6 -6 H6 M-6 0 H6 M-6 6 H2" /></g>
        <g transform="translate(430 219)"><path d="M-15 -14 H15 Q19 -14 19 -10 V4 Q19 8 15 8 H-5 L-13 14 V8 H-15 Q-19 8 -19 4 V-10 Q-19 -14 -15 -14 Z" /></g>
        <g transform="translate(527 219)" :style="{ opacity: $clicks >= 5 ? 0 : 1, transition: 'opacity 0.3s' }"><path d="M-12 -14 H12 V6 L6 14 H-12 Z M12 6 H6 V14" /></g>
      </g>
    </g>
    <!-- 5: the note grows into the instruction file, lying on the desk -->
    <g :style="{ opacity: $clicks >= 5 ? 1 : 0, transform: $clicks >= 5 ? 'scale(1)' : 'scale(0.15)', transformOrigin: '527px 219px', transition: 'opacity 0.4s, transform 0.5s' }">
      <g transform="rotate(-3 524 220)">
        <rect x="456" y="197" width="136" height="46" rx="4" style="fill: #f3f1fd; stroke: #543edc; stroke-width: 2" />
        <text x="524" y="216" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #543edc">the instruction file:</text>
        <text x="524" y="234" text-anchor="middle" style="font-size: 13px; fill: #543edc">short, written by you</text>
      </g>
    </g>
  </svg>
  <div v-for="(t, i) in [
      { icon: 'i-ph-lightning-bold', label: 'fast, well read', pos: 'left: 0; top: 2.2rem' },
      { icon: 'i-ph-desk-bold', label: 'knows only its desk', pos: 'right: 0; top: 2.2rem' },
      { icon: 'i-ph-check-circle-bold', label: 'stops when it looks done', pos: 'left: 0; top: 14rem' },
      { icon: 'i-ph-chat-circle-dots-bold', label: 'asks only if told to', pos: 'right: 0; top: 14rem' },
    ]" :key="i" :style="'position: absolute; width: 28.5%; ' + t.pos">
    <div v-click="i + 1"><div class="tag20" :style="{ borderLeftColor: $clicks === i + 1 ? '#543edc' : '#b4b2c6', color: $clicks === i + 1 ? 'var(--dm-navy)' : '#8a88a3' }">
      <div :class="t.icon" :style="{ fontSize: '1.7rem', flex: 'none', color: $clicks === i + 1 ? '#543edc' : '#8a88a3' }" />
      <div>{{ t.label }}</div>
    </div></div>
  </div>
</div>

<style>
.tag20 { display: flex; align-items: center; gap: 0.6rem; background: var(--dm-surface); border-left: 4px solid; border-radius: 4px; padding: 0.6rem 0.8rem; min-height: 4.4rem; box-sizing: border-box; font-size: 1.15rem; font-weight: 700; line-height: 1.3; transition: border-color 0.3s, color 0.3s; }
</style>

<!--
Meet the new colleague: a coding agent. It's a language model with tools, running your inner loop itself: it opens your files, writes code, runs the tests, looks at the result and tries again, more rounds than you can watch. From here on, think of it as a colleague who just joined the team.

[click] It's fast, faster than anyone you know, and it has read every manual.

[click] But all it knows is what's on its desk right now: the files it opened, what you typed, any notes you left. Every new session starts with an empty desk, so whatever it needs has to be put there.

[click] It stops the moment the work looks done. Anthropic's docs for their own agent say it plainly: "Claude stops when the work looks done." If it has nothing to run that tells it whether the work is done, "in practice that makes you the test suite, and every mistake sits there until you happen to notice it." Think back to Lien's ticket: once it said what done means, there was a stop that isn't a guess.

[click] And it only asks questions if you make it. Otherwise it guesses, quietly, and carries on. The same docs warn: while you watch, you catch a missing piece in a message or two; in a run you started before bed, nobody tells it, and in the morning you find it spent the whole night building on the wrong assumption.

[click] So one thing should be on its desk every time: a note from you, the instruction file. The agent reads it at the start of every session; in this afternoon's repo it's called AGENTS.md. Keep it short, and write it yourself: the agent can read the code for itself, but the decisions you made, and what's off limits, live in your head. Keep this colleague in mind for the rest of the day. So where on the map can it work?
-->
