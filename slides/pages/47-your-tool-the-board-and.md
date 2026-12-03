---
layout: default
outline: 47
tag: 'The exercise'
clicks: 4
---

# Your tool, the board, and the tests you can't see

<div style="transition: opacity 0.3s" :class="{ 'dg-dim': $clicks >= 2 }">
<svg class="dg" viewBox="0 20 860 150">
  <g :style="{ opacity: $clicks >= 1 ? 1 : 0, transition: 'opacity 0.3s' }">
    <g transform="translate(30 60)">
      <rect x="0" y="0" width="56" height="40" rx="3" style="fill:#f3f1fd;stroke:#543edc;stroke-width:2"/>
      <path d="M0 0 L28 -26 L56 0" style="fill:#fff;stroke:#543edc;stroke-width:2"/>
      <text x="28" y="64" text-anchor="middle" style="font-size:15px;font-weight:700;fill:#543edc">checkpoint 1</text>
    </g>
    <g transform="translate(200 60)">
      <rect x="0" y="0" width="56" height="40" rx="3" style="fill:#fff;stroke:#8a88a3;stroke-width:2"/>
      <path d="M0 0 L28 22 L56 0" style="fill:none;stroke:#8a88a3;stroke-width:2"/>
      <text x="28" y="64" text-anchor="middle" style="font-size:15px;font-weight:700;fill:#8a88a3">checkpoint 2</text>
    </g>
    <g transform="translate(370 60)">
      <rect x="0" y="0" width="56" height="40" rx="3" style="fill:#fff;stroke:#8a88a3;stroke-width:2"/>
      <path d="M0 0 L28 22 L56 0" style="fill:none;stroke:#8a88a3;stroke-width:2"/>
      <text x="28" y="64" text-anchor="middle" style="font-size:15px;font-weight:700;fill:#8a88a3">checkpoint 3</text>
    </g>
    <g transform="translate(540 60)">
      <rect x="0" y="0" width="56" height="40" rx="3" style="fill:#fff;stroke:#b4b2c6;stroke-width:2;stroke-dasharray:5 4"/>
      <path d="M0 0 L28 22 L56 0" style="fill:none;stroke:#b4b2c6;stroke-width:2;stroke-dasharray:5 4"/>
      <text x="28" y="64" text-anchor="middle" style="font-size:15px;font-weight:700;fill:#b4b2c6">checkpoint 4</text>
    </g>
    <g transform="translate(710 60)">
      <rect x="0" y="0" width="56" height="40" rx="3" style="fill:#fff;stroke:#b4b2c6;stroke-width:2;stroke-dasharray:5 4"/>
      <path d="M0 0 L28 22 L56 0" style="fill:none;stroke:#b4b2c6;stroke-width:2;stroke-dasharray:5 4"/>
      <text x="28" y="64" text-anchor="middle" style="font-size:15px;font-weight:700;fill:#b4b2c6">checkpoint 5</text>
    </g>
    <text x="58" y="162" text-anchor="middle" style="font-size:13px;fill:#8a88a3">the only one you see</text>
    <text x="653" y="162" text-anchor="middle" style="font-size:13px;fill:#b4b2c6">if you're fast</text>
  </g>
</svg>
</div>

<div class="mt-5" style="position: relative; transition: opacity 0.3s" :style="{ opacity: $clicks >= 2 ? 1 : 0 }">
<div class="bd47">
  <div></div>
  <div class="hd47" :style="{ color: $clicks >= 2 && $clicks <= 3 ? '#543edc' : '#8a88a3', borderBottomColor: $clicks >= 2 && $clicks <= 3 ? '#543edc' : '#d6d5e0' }">hidden tests</div>
  <div class="hd47" :style="{ opacity: $clicks >= 4 ? 1 : 0, color: '#543edc', borderBottomColor: '#543edc' }">earlier cps</div>
  <div class="hd47" :style="{ opacity: $clicks >= 4 ? 1 : 0, color: '#543edc', borderBottomColor: '#543edc' }">erosion</div>
  <div class="hd47" :style="{ opacity: $clicks >= 4 ? 1 : 0, color: '#543edc', borderBottomColor: '#543edc' }">verbosity</div>
  <div class="hd47" :style="{ opacity: $clicks >= 4 ? 1 : 0, color: '#543edc', borderBottomColor: '#543edc' }">churn</div>
  <div class="hd47" :style="{ opacity: $clicks >= 4 ? 1 : 0, color: '#543edc', borderBottomColor: '#543edc' }">minutes</div>
  <div class="hd47" :style="{ opacity: $clicks >= 4 ? 1 : 0, color: '#543edc', borderBottomColor: '#543edc' }">cost $</div>
  <div class="nm47" style="color: #543edc"><span class="i-ph-users-bold"></span>You</div>
  <div class="cl47" style="background: #f3f1fd"></div>
  <div class="cl47" style="background: #f3f1fd" :style="{ opacity: $clicks >= 4 ? 1 : 0 }"></div>
  <div class="cl47" style="background: #f3f1fd" :style="{ opacity: $clicks >= 4 ? 1 : 0 }"></div>
  <div class="cl47" style="background: #f3f1fd" :style="{ opacity: $clicks >= 4 ? 1 : 0 }"></div>
  <div class="cl47" style="background: #f3f1fd" :style="{ opacity: $clicks >= 4 ? 1 : 0 }"></div>
  <div class="cl47" style="background: #f3f1fd" :style="{ opacity: $clicks >= 4 ? 1 : 0 }"></div>
  <div class="cl47" style="background: #f3f1fd" :style="{ opacity: $clicks >= 4 ? 1 : 0 }"></div>
  <div class="nm47" style="color: #7b74b8"><span class="i-ph-ticket-bold"></span>Wout</div>
  <div class="cl47" style="background: #efeef6"></div>
  <div class="cl47" style="background: #efeef6" :style="{ opacity: $clicks >= 4 ? 1 : 0 }"></div>
  <div class="cl47" style="background: #efeef6" :style="{ opacity: $clicks >= 4 ? 1 : 0 }"></div>
  <div class="cl47" style="background: #efeef6" :style="{ opacity: $clicks >= 4 ? 1 : 0 }"></div>
  <div class="cl47" style="background: #efeef6" :style="{ opacity: $clicks >= 4 ? 1 : 0 }"></div>
  <div class="cl47" style="background: #efeef6" :style="{ opacity: $clicks >= 4 ? 1 : 0 }"></div>
  <div class="cl47" style="background: #efeef6" :style="{ opacity: $clicks >= 4 ? 1 : 0 }"></div>
</div>
<div v-click="3" class="card47"><div class="in47" :class="{ 'dg-dim': $clicks >= 4 }" :style="{ borderColor: $clicks >= 4 ? '#b4b2c6' : '#080635' }">
  <div class="flex items-center gap-3">
    <svg viewBox="-14 -14 28 28" style="width: 2rem; height: 2rem; flex: none"><Glyph kind="lock" /></svg>
    <div style="line-height: 1.35; font-weight: 700; color: var(--dm-navy)">written by someone else<br>run where no agent can touch them</div>
  </div>
  <div style="margin-top: 0.4rem; font-size: 0.85rem; color: var(--dm-muted)">like the hook from this morning</div>
</div></div>
</div>

<style>
.bd47 { display: grid; grid-template-columns: 6rem repeat(7, 1fr); column-gap: 0.8rem; row-gap: 0.55rem; align-items: center; }
.hd47 { font-family: ui-monospace, Menlo, monospace; font-size: 0.75rem; letter-spacing: 0.04em; font-weight: 700; white-space: nowrap; border-bottom: 2px solid; padding-bottom: 0.3rem; transition: all 0.3s; }
.nm47 { display: flex; align-items: center; gap: 0.5rem; font-weight: 700; font-size: 1.1rem; }
.cl47 { height: 1.6rem; border-radius: 4px; transition: opacity 0.3s; }
.card47 { position: absolute; left: 7rem; top: 7.4rem; }
.in47 { padding: 0.7rem 1rem; border: 2px solid; border-radius: 8px; background: #fff; transition: all 0.3s; }
</style>

<!--
Here's what you build: a command-line tool. You give it one schema change and one depot database, it applies the change and remembers that it ran. That's what replaces Lien's wiki page.

[click] It grows over five checkpoints, we do three together, and you only ever see the current one. Each checkpoint brings the next part of the Zending story and a new spec, the way requirements arrive at work: nobody tells you next month's request today. Four and five are for when you're fast.

[click] After each checkpoint you run one scoring command, and the board puts your row next to Wout's. Wout is a colleague who pastes the spec in and walks away; you'll meet him in a minute. The board has several columns and no single "good" light. The first is hidden tests, for this checkpoint and every earlier one, so you see when a new feature breaks an old one. They run the tool from the outside, and neither you nor your agent ever sees them.

[click] Why hidden? Remember from this morning: a test the author wrote shares the author's blind spot, and the author doesn't get the last word on done. These tests take that all the way: written by someone else, and run where no agent can touch them. Like the hook from this morning, one step further: the agent can't even see them. Dave Farley describes the same idea in a 2026 talk: "We run the tests ourselves in a deployment pipeline. Otherwise the AI is going to cheat." And he suggests keeping some tests back from the AI. So nobody, you or your agent, can write code just to pass them.

[click] And the rest of the board. Earlier cps: the tests from earlier checkpoints that still pass, so you see when a new feature breaks an old one. Erosion, which you just met. Verbosity: lines that are copies or filler. Churn: lines added and removed since the last checkpoint. Minutes and cost: what it took. No single column tells you who did best; read them together. So who else builds this tool?

Source: Farley, AI Native DevCon 2026 talk transcript, section 13, https://tessl.io/registry/ainativedev/aidevcon-2026-ldn/files/talk-farley-vibe-coding-best-we-can-do/transcript.md. Quote only the two sentences; the held-back tests are paraphrased ("he suggests"), never "in his own practice".

VERIFY: "written by someone else": the hidden tests are the benchmark's own (README sections 3 and 4). VERIFY: the README keeps later acts hidden until each arrives, so the envelopes stay sealed.
-->
