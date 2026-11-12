---
layout: default
outline: 59
tag: 'Who reviews'
clicks: 4
---

# Checkpoint 3

<div v-if="$clicks < 4" style="margin-top: 2.5rem">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">REMEMBER</div>
  <p class="font-bold" style="font-size: 2.2rem; line-height: 1.3; margin-top: 0.6rem; color: var(--dm-navy); max-width: 80%">A reviewer who didn’t write it finds what your tests miss.</p>
  <div class="grid grid-cols-3 gap-4 mt-10">
    <div v-for="(c, i) in [{ icon: 'i-ph-user-focus-bold', t: 'fresh reviewer' }, { icon: 'i-ph-list-checks-bold', t: 'each line a claim' }, { icon: 'i-ph-gavel-bold', t: 'you decide' }]" :key="c.t" v-click="i + 1">
      <div class="chip72" :style="{ color: $clicks === i + 1 ? '#543edc' : '#8a88a3' }"><span :class="c.icon"></span>{{ c.t }}</div>
    </div>
  </div>
</div>

<div v-else>
  <div style="position: absolute; top: 1.2rem; right: 3.2rem; width: 36%"><Loops corner :lit="['inner']">
    <defs><marker id="arr-72" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#8a88a3"/></marker></defs>
    <text x="615" y="160" text-anchor="middle" style="font-size:30px;fill:#8a88a3">review</text>
    <path d="M640 120 C 640 62, 600 52, 556 74" style="fill:none;stroke:#8a88a3;stroke-width:3;stroke-dasharray:8 6" marker-end="url(#arr-72)"/>
    <rect x="404" y="62" width="146" height="44" rx="22" style="fill:#fff;stroke:#543edc;stroke-width:3"/>
    <text x="477" y="94" text-anchor="middle" style="font-size:30px;font-weight:700;fill:#543edc">review</text>
  </Loops></div>
  <div style="margin-top: 4rem; max-width: 60%">
    <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">TASK</div>
    <div class="tk"><span class="n">1</span><code>make next</code></div>
    <div class="tk"><span class="n">2</span>fresh session</div>
    <div class="tk"><span class="n">3</span><span>read <code>specs/act_3.md</code> first</span></div>
    <div class="tk" style="background: var(--dm-authentic); border-left: 4px solid var(--dm-purple); border-radius: 6px; padding: 0.3rem 0.6rem; margin-left: calc(-0.6rem - 4px)"><span class="n" style="background: #fff">4</span><span><code>/fresh-review</code>, before <code>make score</code></span></div>
    <div class="flex items-center gap-3" style="margin-top: 1.8rem; color: var(--dm-purple)">
    <span class="i-ph-timer-bold" style="display: inline-block; font-size: 3.4rem"></span>
    <span class="font-bold" style="font-size: 2rem">25 min</span>
    </div>
  </div>
</div>

<style>
.chip72 { display: flex; align-items: center; gap: 0.6rem; padding: 1rem; border-radius: 8px; background: var(--dm-surface); font-weight: 700; font-size: 1.2rem; transition: color 0.3s; }
.chip72 span { font-size: 1.3rem; }
.tk { display: flex; align-items: center; gap: 1rem; margin-top: 1.1rem; font-size: 1.6rem; font-weight: 700; color: var(--dm-navy); }
.tk .n { display: inline-flex; align-items: center; justify-content: center; width: 2.2rem; height: 2.2rem; border-radius: 999px; background: var(--dm-authentic); color: var(--dm-purple); font-size: 1.1rem; }
.tk code { font-size: 0.95em; }
</style>

<!--
Checkpoint 3, and one sentence: a reviewer who didn't write the code finds what your tests miss.

[click] A fresh reviewer.

[click] Every line is a claim, even inside a good finding.

[click] And you decide: fix or reject each one, with a reason.

[click] The task: make next, a fresh session, and read specs/act_3.md first. At Zending it's month-end, and finance finds 212 invoiced parcels that point at routes that don't exist. Every test passed. So who finds this? Same loop, and don't skip the review this time: it's where the interesting findings show up. After implement, run fresh-review: it probes your tool on a real database as well as reading the code, and writes REVIEW.md. Read it, fix or reject, then make score. Twenty-five minutes.

TODO: VERIFY the act 3 story line (212 invoiced parcels pointing at routes that don't exist) against the current act_3.md; it comes from the old deck. Timing: 25 minutes, untimed with beginners.
-->
