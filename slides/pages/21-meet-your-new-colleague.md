---
layout: default
outline: 21
tag: 'Where agents fit'
clicks: 4
source: '<a href="https://code.claude.com/docs/en/best-practices">Anthropic, best practices</a> (retrieved Nov 2026)'
---

# Meet your new colleague

<div style="position: relative; height: 21rem; margin-top: 0.5rem">
  <svg class="dg" viewBox="0 0 860 330" style="position: absolute; inset: 0">
    <Glyph kind="agent" :x="430" :y="100" :s="4" />
    <g style="stroke: #b4b2c6; stroke-width: 2">
      <path v-click="1" d="M296 69 L370 88" />
      <path v-click="2" d="M564 69 L490 88" />
      <path v-click="3" d="M292 252 L312 190" />
      <path v-click="4" d="M568 252 L548 190" />
    </g>
    <!-- the desk: the table from "The agent's desk" at 0.55 scale, a file, what you typed and a note you left in its slots -->
    <g v-click="2">
      <g transform="translate(298 150) scale(0.55)" style="stroke: #b4b2c6; stroke-width: 3.6">
        <path d="M50 20 H430 L470 110 H10 Z" style="fill: #f7f7fa" />
        <rect x="10" y="110" width="460" height="12" rx="2" style="fill: #e4e3ec" />
        <rect x="34" y="122" width="12" height="46" style="fill: #e4e3ec" />
        <rect x="434" y="122" width="12" height="46" style="fill: #e4e3ec" />
        <rect v-for="x in [58, 182, 306]" :key="x" :x="x" y="38" width="116" height="64" rx="5" style="fill: none; stroke-width: 2.7; stroke-dasharray: 9 7" />
      </g>
      <g :style="{ fill: 'none', stroke: $clicks === 2 ? '#543edc' : '#8a88a3', strokeWidth: 2, transition: 'stroke 0.3s' }">
        <g transform="translate(-12 8.5)"><rect x="363" y="166" width="22" height="28" rx="2" /><path d="M368 174 H380 M368 180 H380 M368 186 H376" /></g>
        <g transform="translate(-1 6.5)"><path d="M416 168 H446 Q450 168 450 172 V186 Q450 190 446 190 H426 L418 196 V190 H416 Q412 190 412 186 V172 Q412 168 416 168 Z" /></g>
        <g transform="translate(10 8.5)"><path d="M476 166 H500 V186 L494 194 H476 Z M500 186 H494 V194" /></g>
      </g>
    </g>
  </svg>
  <div v-for="(t, i) in [
      { icon: 'i-ph-lightning-bold', label: 'fast, well read', pos: 'left: 0; top: 2.2rem' },
      { icon: 'i-ph-moon-bold', label: 'knows only its desk', pos: 'right: 0; top: 2.2rem' },
      { icon: 'i-ph-check-circle-bold', label: 'stops when it looks done', pos: 'left: 0; top: 14rem' },
      { icon: 'i-ph-chat-circle-dots-bold', label: 'asks only if told to', pos: 'right: 0; top: 14rem' },
    ]" :key="i" :style="'position: absolute; width: 33%; ' + t.pos">
    <div v-click="i + 1"><div class="tag21" :style="{ borderLeftColor: $clicks === i + 1 ? '#543edc' : '#b4b2c6', color: $clicks === i + 1 ? 'var(--dm-navy)' : '#8a88a3' }">
      <div :class="t.icon" :style="{ fontSize: '1.7rem', flex: 'none', color: $clicks === i + 1 ? '#543edc' : '#8a88a3' }" />
      <div>{{ t.label }}</div>
    </div></div>
  </div>
</div>

<style>
.tag21 { display: flex; align-items: center; gap: 0.6rem; background: var(--dm-surface); border-left: 4px solid; border-radius: 4px; padding: 0.6rem 0.8rem; min-height: 4.4rem; box-sizing: border-box; font-size: 1.15rem; font-weight: 700; line-height: 1.3; transition: border-color 0.3s, color 0.3s; }
</style>

<!--
So what is the thing on level two? A coding agent: a language model with tools, working in a loop on its own. Unlike a chat window, it opens your files, runs commands and edits code itself. From here on, think of it as a new colleague: the new line cook in their first week.

[click] It's fast, faster than anyone you know, and it has read every manual.

[click] But here the new cook is stranger than any real one: it forgets everything each night. All it knows is what's on its desk right now: the files it opened, what you typed, any notes you left. Think of the notes left for the morning shift: whatever it needs tomorrow has to be on them.

[click] It stops the moment the work looks done. Anthropic's docs for their own agent say it plainly: "Claude stops when the work looks done." If it has nothing to run that tells it whether the work is done, "in practice that makes you the test suite, and every mistake sits there until you happen to notice it." Think back to Lien's ticket: once it said what done means, there was a stop that isn't a guess.

[click] And it only asks questions if you make it. Otherwise it guesses, quietly, and carries on. The same docs warn: while you watch, you catch a missing piece in a message or two; in a run you started before bed, nobody tells it, and in the morning you find it spent the whole night building on the wrong assumption. Keep this colleague in mind for the rest of the day. So what happens when this colleague takes over your inner loop?
-->
