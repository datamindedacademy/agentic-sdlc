---
layout: default
outline: 46
tag: 'The agent''s desk'
source: '<a href="https://arxiv.org/abs/2602.11988">Gloaguen et al., arXiv 2602.11988</a> (2026)'
clicks: 3
---

# An instruction file: short, and written by you

<div class="st59">
  <svg viewBox="0 0 880 372" class="bg59">
    <!-- callback: the desk from the goal slide, grey, spot one in violet -->
    <path d="M60 250 H820 L866 318 H14 Z" style="fill:#f7f7fa;stroke:#b4b2c6;stroke-width:2" />
    <rect x="14" y="318" width="852" height="10" rx="2" style="fill:#e4e3ec;stroke:#b4b2c6;stroke-width:2" />
    <rect x="38" y="328" width="12" height="34" style="fill:#e4e3ec;stroke:#b4b2c6;stroke-width:2" />
    <rect x="830" y="328" width="12" height="34" style="fill:#e4e3ec;stroke:#b4b2c6;stroke-width:2" />
    <rect x="120" y="260" width="172" height="48" rx="5" style="fill:#f3f1fd;stroke:#543edc;stroke-width:2" />
    <g :style="{ opacity: $clicks >= 1 ? 0 : 1, transition: 'opacity 0.3s' }">
      <path d="M134 270 H148 L154 276 V298 H134 Z" style="fill:#fff;stroke:#543edc;stroke-width:2;stroke-linejoin:round" />
      <text x="164" y="281" style="font-size:15px;font-weight:700;fill:#543edc">instruction file</text>
      <text x="164" y="299" style="font-size:13px;fill:#8a88a3">read every session</text>
    </g>
    <rect x="306" y="260" width="156" height="48" rx="5" style="fill:none;stroke:#b4b2c6;stroke-width:1.5;stroke-dasharray:5 4" />
    <text x="384" y="289" text-anchor="middle" style="font-size:15px;font-weight:700;fill:#b4b2c6">decisions</text>
    <rect x="476" y="260" width="174" height="48" rx="5" style="fill:none;stroke:#b4b2c6;stroke-width:1.5;stroke-dasharray:5 4" />
    <text x="563" y="289" text-anchor="middle" style="font-size:15px;font-weight:700;fill:#b4b2c6">a loop you can check</text>
    <!-- a tour of the repo: a long paper strip, longer than the card, over the front edge, curling at the bottom -->
    <g :style="{ opacity: $clicks >= 2 ? 1 : 0, transition: 'opacity 0.4s' }">
      <path d="M664 22 Q664 18 668 18 H732 Q736 18 736 22 V340 H664 Z" style="fill:#fafafc;stroke:#b4b2c6;stroke-width:2;stroke-linejoin:round" />
      <path v-for="i in 25" :key="i" :d="`M676 ${20 + i * 12} H${i % 4 === 0 ? 704 : 724}`" style="stroke:#d6d5e0;stroke-width:3;stroke-linecap:round" />
      <path d="M664 340 C664 360 736 360 736 340" style="fill:#f0eff5;stroke:#b4b2c6;stroke-width:2" />
      <path d="M672 346 C678 354 690 355 700 352" style="fill:none;stroke:#b4b2c6;stroke-width:1.5" />
      <path d="M652 8 L748 366 M748 8 L652 366" style="stroke:#8a88a3;stroke-width:4;stroke-linecap:round" />
    </g>
  </svg>
  <div class="head59" :style="{ opacity: $clicks >= 3 ? 1 : 0 }">
    <svg viewBox="0 0 70 70" style="width: 4rem"><Glyph kind="head" :x="35" :y="36" :s="2.4" /></svg>
    <div class="hl59">only you know<br>the decisions</div>
  </div>
  <div class="big59" :style="{ opacity: $clicks >= 1 ? 1 : 0, transform: $clicks >= 1 ? 'none' : 'translate(0, 62px) scale(0.3)' }">
    <div class="bar59"><span>AGENTS.md</span><span class="cap59">ONE SCREEN</span></div>
<pre class="pre59">- The code you work on lives in exercise/&lt;track&gt;/.
- Our own tests live in exercise/&lt;track&gt;/tests/
  and run with uvx pytest tests -q.
- Don't touch course/, oneshot/, .course/,
  BOARD.md or board.jsonl.
<span class="v59">- When a new requirement doesn't fit, refactor
  instead of adding a special case.</span></pre>
  </div>
  <div class="side59" :style="{ opacity: $clicks >= 2 ? 1 : 0 }">
    <div class="gen59" :style="{ opacity: $clicks >= 3 ? 1 : 0 }">generated</div>
    <div class="sl59">a tour of<br>the repo</div>
    <div class="cost59">costs more,<br>works no better</div>
  </div>
</div>

<style>
.st59 { position: relative; height: 372px; margin-top: 0.4rem; }
.bg59 { position: absolute; inset: 0; width: 100%; height: 100%; overflow: visible; }
.head59 { position: absolute; left: 0; top: 112px; width: 112px; display: flex; flex-direction: column; align-items: center; text-align: center; transition: opacity 0.4s; }
.hl59 { font-size: 15px; font-weight: 700; color: var(--dm-purple); line-height: 1.3; margin-top: 0.3rem; white-space: nowrap; }
.big59 { position: absolute; left: 120px; width: 520px; bottom: 129px; background: #fff; border: 2px solid var(--dm-navy); border-radius: 6px; overflow: hidden; transform-origin: left bottom; transition: transform 0.5s, opacity 0.3s; }
.bar59 { display: flex; justify-content: space-between; align-items: center; background: var(--dm-navy); color: #fff; padding: 0.35rem 1rem; font-weight: 700; font-family: ui-monospace, Menlo, monospace; font-size: 15px; }
.cap59 { font-size: 13px; letter-spacing: 0.14em; opacity: 0.75; }
.pre59 { margin: 0 !important; padding: 0.6rem 1.1rem 0.8rem !important; background: #fff !important; font-family: ui-monospace, Menlo, monospace; font-size: 15px !important; line-height: 1.5 !important; color: var(--dm-navy); white-space: pre; }
.v59 { color: var(--dm-purple); font-weight: 700; }
.side59 { position: absolute; left: 754px; top: 24px; transition: opacity 0.4s; }
.gen59 { font-size: 15px; font-weight: 700; color: #8a88a3; margin-bottom: 0.3rem; transition: opacity 0.4s; }
.sl59 { font-size: 15px; font-weight: 700; color: #8a88a3; line-height: 1.3; }
.cost59 { font-size: 16px; font-weight: 700; color: var(--dm-navy); line-height: 1.3; margin-top: 0.5rem; white-space: nowrap; }
</style>

<!--
An instruction file is the note you leave for the morning shift: the agent reads it at the start of every session. In this repo it's called AGENTS.md, a plain file at the root.

[click] This is ours, one screen long: where the code lives, how to run the checks, what's off limits, and one design rule. When a new requirement doesn't fit, refactor instead of adding a special case.

[click] Why short? Researchers at ETH Zurich and LogicStar.ai tested files like this with four agents on real repositories in 2026. On average the files made each task more than 20% more expensive, generated and hand-written alike, and agents didn't succeed more often. The instructions in them were followed; tours of the repository didn't help, because an agent can read the repository for itself. So the file holds rules and decisions, and leaves the tour out. OpenAI's own guide says it plainly: "A short, accurate AGENTS.md is more useful than a long file full of vague rules." That's the trade-off from the start of this part: more on the desk, a bigger bill, and no better result.

[click] And why by hand? An agent can only write down what it sees in the code. The decisions you made, and what's off limits, live in your head. In the same study, hand-written files did a bit better than generated ones. So how do those decisions get out of your head?
-->
