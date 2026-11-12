---
layout: default
outline: 41
tag: 'Easy to change'
clicks: 5
---

# Your tool, and what the board shows


<div style="transition: opacity 0.3s" :class="{ 'dg-dim': $clicks >= 3 }">
<svg class="dg mt-2" viewBox="0 0 860 150">
  <g :style="{ opacity: $clicks >= 1 ? 1 : 0, transition: 'opacity 0.3s' }">
    <g transform="translate(20 40)">
      <path d="M0 0 H44 L58 14 V80 H0 Z" style="fill:#fff;stroke:#b4b2c6;stroke-width:2"/>
      <path d="M10 26 H48 M10 40 H48 M10 54 H40" style="stroke:#d6d5e0;stroke-width:2"/>
      <path d="M-6 -4 L64 86 M64 -4 L-6 86" style="stroke:#8a88a3;stroke-width:3;stroke-linecap:round"/>
    </g>
    <rect x="100" y="44" width="470" height="72" rx="6" style="fill:#f7f7fb;stroke:#4a4868;stroke-width:1.5"/>
    <circle cx="116" cy="58" r="4" style="fill:#b4b2c6"/><circle cx="130" cy="58" r="4" style="fill:#b4b2c6"/><circle cx="144" cy="58" r="4" style="fill:#b4b2c6"/>
    <text x="118" y="96" style="font-family:ui-monospace,Menlo,monospace;font-size:15px;fill:#080635"><tspan style="fill:#543edc">$ </tspan>migration_tool.py migrate change.json depot.db</text>
  </g>
  <g :style="{ opacity: $clicks >= 2 ? 1 : 0, transition: 'opacity 0.3s' }">
    <g transform="translate(608 70)">
      <path d="M0 0 L28 -26 L56 0" style="fill:#fff;stroke:#543edc;stroke-width:2"/>
      <rect x="8" y="-14" width="40" height="30" style="fill:#fff;stroke:#543edc;stroke-width:1.5"/>
      <path d="M14 -6 H42 M14 2 H38" style="stroke:#543edc;stroke-width:1.5"/>
      <rect x="0" y="0" width="56" height="40" rx="3" style="fill:#f3f1fd;stroke:#543edc;stroke-width:2"/>
      <text x="28" y="66" text-anchor="middle" style="font-size:14px;font-weight:700;fill:#543edc">checkpoint 1</text>
    </g>
    <g transform="translate(684 62)">
      <rect x="0" y="0" width="68" height="48" rx="3" style="fill:#fff;stroke:#8a88a3;stroke-width:2"/>
      <path d="M0 0 L34 26 L68 0" style="fill:none;stroke:#8a88a3;stroke-width:2"/>
      <circle cx="34" cy="26" r="5" style="fill:#8a88a3"/>
      <text x="34" y="74" text-anchor="middle" style="font-size:14px;font-weight:700;fill:#8a88a3">2</text>
    </g>
    <g transform="translate(770 54)">
      <rect x="0" y="0" width="80" height="56" rx="3" style="fill:#fff;stroke:#8a88a3;stroke-width:2"/>
      <path d="M0 0 L40 30 L80 0" style="fill:none;stroke:#8a88a3;stroke-width:2"/>
      <circle cx="40" cy="30" r="5" style="fill:#8a88a3"/>
      <text x="40" y="82" text-anchor="middle" style="font-size:14px;font-weight:700;fill:#8a88a3">3</text>
    </g>
    <text x="850" y="28" text-anchor="end" style="font-size:14px;fill:#8a88a3">+2 if you're fast</text>
  </g>
</svg>
</div>

<div class="mt-6" style="display: grid; grid-template-columns: 8rem 1fr 1fr 1fr; column-gap: 1rem; row-gap: 0.55rem; align-items: center; transition: opacity 0.3s" :style="{ opacity: $clicks >= 3 ? 1 : 0 }">
  <div></div>
  <div class="cap flex items-center gap-2" style="font-size: 13px; border-bottom: 2px solid; padding-bottom: 0.3rem; transition: all 0.3s" :style="{ opacity: $clicks >= 3 ? 1 : 0, color: $clicks === 3 ? '#543edc' : '#8a88a3', borderBottomColor: $clicks === 3 ? '#543edc' : '#d6d5e0' }"><span class="i-ph-gauge-bold" style="font-size: 1.1rem"></span>hidden tests</div>
  <div class="cap flex items-center gap-2" style="font-size: 13px; border-bottom: 2px solid; padding-bottom: 0.3rem; transition: all 0.3s" :style="{ opacity: $clicks >= 4 ? 1 : 0, color: $clicks === 4 ? '#543edc' : '#8a88a3', borderBottomColor: $clicks === 4 ? '#543edc' : '#d6d5e0' }"><span class="i-ph-gauge-bold" style="font-size: 1.1rem"></span>erosion</div>
  <div class="cap flex items-center gap-2" style="font-size: 13px; border-bottom: 2px solid; padding-bottom: 0.3rem; transition: all 0.3s" :style="{ opacity: $clicks >= 5 ? 1 : 0, color: $clicks === 5 ? '#543edc' : '#8a88a3', borderBottomColor: $clicks === 5 ? '#543edc' : '#d6d5e0' }"><span class="i-ph-gauge-bold" style="font-size: 1.1rem"></span>churn</div>
  <div class="flex items-center gap-2 font-bold" style="color: #543edc; font-size: 1.1rem"><span class="i-ph-users-bold"></span>You</div>
  <div style="height: 1.6rem; border-radius: 4px; background: #f3f1fd"></div>
  <div style="height: 1.6rem; border-radius: 4px; background: #f3f1fd; transition: opacity 0.3s" :style="{ opacity: $clicks >= 4 ? 1 : 0 }"></div>
  <div style="height: 1.6rem; border-radius: 4px; background: #f3f1fd; transition: opacity 0.3s" :style="{ opacity: $clicks >= 5 ? 1 : 0 }"></div>
  <div class="flex items-center gap-2 font-bold" style="color: #7b74b8; font-size: 1.1rem"><span class="i-ph-ticket-bold"></span>Wout</div>
  <div style="height: 1.6rem; border-radius: 4px; background: #efeef6"></div>
  <div style="height: 1.6rem; border-radius: 4px; background: #efeef6; transition: opacity 0.3s" :style="{ opacity: $clicks >= 4 ? 1 : 0 }"></div>
  <div style="height: 1.6rem; border-radius: 4px; background: #efeef6; transition: opacity 0.3s" :style="{ opacity: $clicks >= 5 ? 1 : 0 }"></div>
</div>

<!--
Here's what you build.

[click] A CLI, a program you run from the command line: you give it one schema change and one depot database, it applies the change and remembers that it ran. That's what replaces Lien's wiki page.

[click] It grows over three checkpoints, and you only ever see the current one. Each checkpoint brings the next part of the Zending story and a new spec, the way requirements arrive at work: nobody tells you next month's request today. If you're fast, there's a fourth and a fifth.

[click] After each checkpoint you run one scoring command, and the board puts your row next to Wout's. Wout is a colleague who pastes the spec in and walks away. You'll meet him, and one more, in a minute. Think of a car dashboard: several gauges, and no single "good driver" light. The first gauge is hidden tests, for this checkpoint and every earlier one, so you see when a new feature breaks an old one.

[click] The second is erosion, which you just met.

[click] The third is churn: lines added and removed since the last checkpoint. It isn't lower-is-better. Read churn next to erosion. Lots of growth while erosion climbs means new cases piled into old functions. Growth with flat erosion means new pieces. Minutes and cost are on the board too, and we look at them in the debrief. So who else builds this tool?

TODO: The old deck named what checkpoints 2 and 3 add; the README now keeps that hidden until each act arrives, so the envelopes stay sealed. Confirm.
-->
