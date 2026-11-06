---
layout: default
outline: 41
tag: Review
---

# A fresh context sees <span class="dm-accent">what the author can't</span>

<!--
You can't proofread your own text: you read what you meant to write. Agents have the same problem. [click] The author's context is full of the conversation, its plans and its failed attempts. [click] So the review runs in a fresh context: a second agent that hasn't seen how the first one reasoned. It gets only the spec and the code, and it can read and run things, not edit. Yes, it's the same model, so it won't fix every blind spot. What it doesn't share is the author's reasoning: it hasn't talked itself into this code. [click] It writes REVIEW.md. That's a check that didn't write the code.

Sources: fresh-review skill; Hannes's page 35-fresh-context.md.
-->

<svg class="dg" viewBox="0 0 860 300" style="margin-top: 0.6rem">
  <defs>
    <marker id="arr-41" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g v-click>
    <g class="dg-group"><rect x="10" y="20" width="280" height="270" rx="6"/></g>
    <text x="26" y="48" class="dg-cap">AUTHOR'S CONTEXT</text>
    <rect x="26" y="70" width="248" height="34" rx="4" fill="#cacdf9" stroke="#543edc"/><text x="40" y="92" style="font-size:14px">The conversation so far</text>
    <rect x="26" y="114" width="248" height="34" rx="4" fill="#cacdf9" stroke="#543edc"/><text x="40" y="136" style="font-size:14px">Its plans</text>
    <rect x="26" y="158" width="248" height="34" rx="4" fill="#cacdf9" stroke="#543edc"/><text x="40" y="180" style="font-size:14px">Attempts that failed</text>
    <text x="150" y="230" text-anchor="middle" class="dg-note">Reads what it meant, not what it wrote</text>
  </g>
  <g v-click>
    <g class="dg-group"><rect x="320" y="20" width="280" height="270" rx="6"/></g>
    <text x="336" y="48" class="dg-cap">REVIEWER'S CONTEXT · FRESH</text>
    <rect x="336" y="70" width="248" height="34" rx="4" fill="#fff" stroke="#543edc"/><text x="350" y="92" style="font-size:14px">The spec</text>
    <rect x="336" y="114" width="248" height="34" rx="4" fill="#fff" stroke="#543edc"/><text x="350" y="136" style="font-size:14px">The code</text>
    <rect x="336" y="160" width="248" height="78" rx="4" fill="none" stroke="#4a4868" stroke-dasharray="4 3"/>
    <text x="460" y="195" text-anchor="middle" class="dg-note">no history</text>
    <text x="460" y="215" text-anchor="middle" class="dg-note">reads and runs, can't edit</text>
  </g>
  <g v-click>
    <path d="M600 150 L668 150" class="dg-line" marker-end="url(#arr-41)"/>
    <g class="dg-solid"><rect x="670" y="105" width="180" height="90" rx="4"/><text x="760" y="156" text-anchor="middle" style="font-size:16px;font-weight:700">REVIEW.md</text></g>
  </g>
</svg>
