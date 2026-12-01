---
layout: default
outline: 47
tag: 'The exercise'
clicks: 5
---

# Your tool, the board, and the tests you can't see

<div style="transition: opacity 0.3s" :class="{ 'dg-dim': $clicks >= 3 }">
<svg class="dg" viewBox="0 20 860 120">
  <g :style="{ opacity: $clicks >= 1 ? 1 : 0, transition: 'opacity 0.3s' }">
    <g transform="translate(20 40)">
      <path d="M0 0 H44 L58 14 V80 H0 Z" style="fill:#fff;stroke:#b4b2c6;stroke-width:2"/>
      <path d="M10 26 H48 M10 40 H48 M10 54 H40" style="stroke:#d6d5e0;stroke-width:2"/>
      <path d="M-6 -4 L64 86 M64 -4 L-6 86" style="stroke:#8a88a3;stroke-width:3;stroke-linecap:round"/>
    </g>
    <rect x="100" y="44" width="470" height="72" rx="6" style="fill:#f7f7fb;stroke:#8a88a3;stroke-width:1.5"/>
    <circle cx="116" cy="58" r="4" style="fill:#b4b2c6"/><circle cx="130" cy="58" r="4" style="fill:#b4b2c6"/><circle cx="144" cy="58" r="4" style="fill:#b4b2c6"/>
    <text x="118" y="96" style="font-family:ui-monospace,Menlo,monospace;font-size:15px;fill:#080635"><tspan style="fill:#543edc">$ </tspan>migration_tool.py migrate change.json depot.db</text>
  </g>
  <g :style="{ opacity: $clicks >= 2 ? 1 : 0, transition: 'opacity 0.3s' }">
    <g transform="translate(608 70)">
      <path d="M0 0 L28 -26 L56 0" style="fill:#fff;stroke:#543edc;stroke-width:2"/>
      <rect x="8" y="-14" width="40" height="30" style="fill:#fff;stroke:#543edc;stroke-width:1.5"/>
      <path d="M14 -6 H42 M14 2 H38" style="stroke:#543edc;stroke-width:1.5"/>
      <rect x="0" y="0" width="56" height="40" rx="3" style="fill:#f3f1fd;stroke:#543edc;stroke-width:2"/>
      <text x="28" y="62" text-anchor="middle" style="font-size:14px;font-weight:700;fill:#543edc">checkpoint 1</text>
    </g>
    <g transform="translate(700 70)">
      <rect x="0" y="0" width="56" height="40" rx="3" style="fill:#fff;stroke:#8a88a3;stroke-width:2"/>
      <path d="M0 0 L28 22 L56 0" style="fill:none;stroke:#8a88a3;stroke-width:2"/>
      <circle cx="28" cy="22" r="5" style="fill:#8a88a3"/>
      <text x="28" y="62" text-anchor="middle" style="font-size:14px;font-weight:700;fill:#8a88a3">2</text>
    </g>
    <g transform="translate(780 70)">
      <rect x="0" y="0" width="56" height="40" rx="3" style="fill:#fff;stroke:#8a88a3;stroke-width:2"/>
      <path d="M0 0 L28 22 L56 0" style="fill:none;stroke:#8a88a3;stroke-width:2"/>
      <circle cx="28" cy="22" r="5" style="fill:#8a88a3"/>
      <text x="28" y="62" text-anchor="middle" style="font-size:14px;font-weight:700;fill:#8a88a3">3</text>
    </g>
    <text x="850" y="36" text-anchor="end" style="font-size:14px;fill:#8a88a3">+2 if you're fast</text>
  </g>
</svg>
</div>

<div class="mt-5" style="position: relative; transition: opacity 0.3s" :style="{ opacity: $clicks >= 3 ? 1 : 0 }">
<div class="bd47">
  <div></div>
  <div class="hd47" :style="{ color: $clicks >= 3 && $clicks <= 4 ? '#543edc' : '#8a88a3', borderBottomColor: $clicks >= 3 && $clicks <= 4 ? '#543edc' : '#d6d5e0' }">hidden tests</div>
  <div class="hd47" :style="{ opacity: $clicks >= 5 ? 1 : 0, color: '#543edc', borderBottomColor: '#543edc' }">erosion</div>
  <div class="hd47" :style="{ opacity: $clicks >= 5 ? 1 : 0, color: '#543edc', borderBottomColor: '#543edc' }">churn</div>
  <div class="nm47" style="color: #543edc"><span class="i-ph-users-bold"></span>You</div>
  <div class="cl47" style="background: #f3f1fd"></div>
  <div class="cl47" style="background: #f3f1fd" :style="{ opacity: $clicks >= 5 ? 1 : 0 }"></div>
  <div class="cl47" style="background: #f3f1fd" :style="{ opacity: $clicks >= 5 ? 1 : 0 }"></div>
  <div class="nm47" style="color: #7b74b8"><span class="i-ph-ticket-bold"></span>Wout</div>
  <div class="cl47" style="background: #efeef6"></div>
  <div class="cl47" style="background: #efeef6" :style="{ opacity: $clicks >= 5 ? 1 : 0 }"></div>
  <div class="cl47" style="background: #efeef6" :style="{ opacity: $clicks >= 5 ? 1 : 0 }"></div>
</div>
<div v-click="4" class="card47"><div class="in47" :class="{ 'dg-dim': $clicks >= 5 }" :style="{ borderColor: $clicks >= 5 ? '#b4b2c6' : '#080635' }">
  <div class="flex items-center gap-3">
    <svg viewBox="-14 -14 28 28" style="width: 2rem; height: 2rem; flex: none"><Glyph kind="lock" /></svg>
    <div style="line-height: 1.35; font-weight: 700; color: var(--dm-navy)">written by someone else<br>run where no agent can touch them</div>
  </div>
  <div style="margin-top: 0.4rem; font-size: 0.85rem; color: var(--dm-muted)">like the hook from this morning</div>
</div></div>
</div>

<style>
.bd47 { display: grid; grid-template-columns: 6rem 9rem 9rem 9rem; column-gap: 1rem; row-gap: 0.55rem; align-items: center; }
.hd47 { font-family: ui-monospace, Menlo, monospace; font-size: 0.85rem; letter-spacing: 0.08em; font-weight: 700; border-bottom: 2px solid; padding-bottom: 0.3rem; transition: all 0.3s; }
.nm47 { display: flex; align-items: center; gap: 0.5rem; font-weight: 700; font-size: 1.1rem; }
.cl47 { height: 1.6rem; border-radius: 4px; transition: opacity 0.3s; }
.card47 { position: absolute; left: 7rem; top: 7.4rem; }
.in47 { padding: 0.7rem 1rem; border: 2px solid; border-radius: 8px; background: #fff; transition: all 0.3s; }
</style>

<!--
Here's what you build.

[click] A CLI, a program you run from the command line: you give it one schema change and one depot database, it applies the change and remembers that it ran. That's what replaces Lien's wiki page.

[click] It grows over three checkpoints, and you only ever see the current one. Each checkpoint brings the next part of the Zending story and a new spec, the way requirements arrive at work: nobody tells you next month's request today. If you're fast, there's a fourth and a fifth.

[click] After each checkpoint you run one scoring command, and the board puts your row next to Wout's. Wout is a colleague who pastes the spec in and walks away; you'll meet him, and one more, in a minute. The board has several columns and no single "good" light. The first is hidden tests, for this checkpoint and every earlier one, so you see when a new feature breaks an old one. They run the tool from the outside, and neither you nor your agent ever sees them.

[click] Why hidden? Remember from this morning: a test the author wrote shares the author's blind spot, and the author doesn't get the last word on done. These tests take that all the way: written by someone else, and run where no agent can touch them. Like the hook from this morning, one step further: the agent can't even see them. Dave Farley describes the same idea in a 2026 talk: "We run the tests ourselves in a deployment pipeline. Otherwise the AI is going to cheat." And he suggests keeping some tests back from the AI. So nobody, you or your agent, can write code just to pass them.

[click] Next to them: erosion, which you just met, and churn, the lines added and removed since the last checkpoint. Minutes and cost are on the board too, and we look at them in the debrief. So who else builds this tool?

Source: Farley, AI Native DevCon 2026 talk transcript, section 13, https://tessl.io/registry/ainativedev/aidevcon-2026-ldn/files/talk-farley-vibe-coding-best-we-can-do/transcript.md. Quote only the two sentences; the held-back tests are paraphrased ("he suggests"), never "in his own practice".

VERIFY: "written by someone else": the hidden tests are the benchmark's own (README sections 3 and 4). VERIFY: the README keeps later acts hidden until each arrives, so the envelopes stay sealed.
-->
