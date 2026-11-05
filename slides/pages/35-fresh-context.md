---
layout: default
outline: 35
tag: Review and gates
---

# A fresh context sees <span class="dm-accent">what the author can't</span>

<!--
You can't proofread your own text, because you read what you meant to write. Agents have the same problem, and a long context makes it worse.

[click] The author's context is full of the conversation, its intentions and its failed attempts.

[click] So the review runs in a fresh context: a subagent that never saw the conversation and can't edit, only read and report.

[click] It writes REVIEW.md, and you triage the findings. Keep an eye on what it finds that your tests didn't.
-->

<div>
<svg class="dg" viewBox="0 0 860 300" style="margin-top: 0.6rem">
<defs><marker id="a25" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker><marker id="p25" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker></defs>
<g v-click><g class="dg-group"><rect x="10" y="20" width="280" height="270" rx="6"/></g>
<text x="26" y="48" text-anchor="start" class="dg-cap" style="font-size:12px">AUTHOR'S CONTEXT</text>
<rect x="26" y="70" width="248" height="34" rx="4" fill="#cacdf9" stroke="#543edc" stroke-width="1"/><text x="40" y="92" style="font-size:14px">The conversation so far</text><rect x="26" y="114" width="248" height="34" rx="4" fill="#cacdf9" stroke="#543edc" stroke-width="1"/><text x="40" y="136" style="font-size:14px">What it meant to do</text><rect x="26" y="158" width="248" height="34" rx="4" fill="#cacdf9" stroke="#543edc" stroke-width="1"/><text x="40" y="180" style="font-size:14px">Attempts that failed</text><rect x="26" y="202" width="248" height="34" rx="4" fill="#fff" stroke="#543edc" stroke-width="1"/><text x="40" y="224" style="font-size:14px">Its own code</text>
<text x="150" y="276" text-anchor="middle" class="dg-note" style="font-size:13px">Reads what it meant, not what it wrote</text></g>
<g v-click><g class="dg-group"><rect x="320" y="20" width="280" height="270" rx="6"/></g>
<text x="336" y="48" text-anchor="start" class="dg-cap" style="font-size:12px">REVIEWER'S CONTEXT · FRESH</text>
<rect x="336" y="70" width="248" height="34" rx="4" fill="#fff" stroke="#543edc" stroke-width="1"/><text x="350" y="92" style="font-size:14px">The spec</text><rect x="336" y="114" width="248" height="34" rx="4" fill="#fff" stroke="#543edc" stroke-width="1"/><text x="350" y="136" style="font-size:14px">The code</text>
<rect x="336" y="160" width="248" height="78" rx="4" fill="none" stroke="#4a4868" stroke-dasharray="4 3"/>
<text x="460" y="204" text-anchor="middle" class="dg-note" style="font-size:13px">no history · no edit rights</text></g>
<g v-click><path d="M600 150 L668 150" class="dg-line" marker-end="url(#a25)"/><g class="dg-solid"><rect x="670" y="105" width="180" height="90" rx="4"/><text x="760.0" y="148.33333333333334" text-anchor="middle" style="font-size:16px;font-weight:700">REVIEW.md</text><text x="760.0" y="172.0" text-anchor="middle" class="dg-note" style="font-size:12px">you triage the findings</text></g></g>
</svg>
</div>
<p class="small mt-2">The reviewer is a subagent with read-only rights (<code>.opencode/agents/reviewer.md</code>, <code>.claude/agents/reviewer.md</code>). It reads the spec, DESIGN.md and the diff, and writes REVIEW.md.</p>
