---
layout: default
outline: 24
tag: The colleague's desk
clicks: 4
---

# Your loop: every step leaves <span class="dm-accent">something you can check</span>

<!--
This is your loop today, pairing. [click] Understand: the agent explains the code, and you can answer three questions about it. [click] Design: grilling, and a DESIGN.md. [click] Implement: code and tests together, until make check is green. [click] Review: a second agent that hasn't seen your conversation, what we call a fresh context, writes its findings in a REVIEW.md, and you fix the real ones. If a step leaves nothing you can check, you skipped it. Bram's pipeline runs these same four steps with nobody watching: tests and lint after implement, and the reviewer's findings go back to the agent for a fix step.

Sources: README.md; Hannes's page 28-every-step-leaves.md.
-->

<div class="mt-2"><Lane lane="pairing" who /></div>

<div class="mt-8" style="display:flex; align-items:stretch">
<div v-click="1" style="display:flex; flex:1"><div class="tb v" style="flex:1; padding: 1.4rem 1.2rem 1.6rem"><div class="i-ph-magnifying-glass-bold icon" style="font-size:2.6rem" /><div class="cap mt-3">1 Understand</div><h3 style="font-size:1.45rem">3 questions answered</h3></div></div>
<div v-click="2" style="display:flex; flex:1"><div style="width:2.6rem; display:flex; align-items:center; justify-content:center"><span class="i-ph-arrow-right-bold" style="font-size:1.8rem; color: var(--dm-purple)" /></div><div class="tb v" style="flex:1; padding: 1.4rem 1.2rem 1.6rem"><div class="i-ph-chat-circle-text-bold icon" style="font-size:2.6rem" /><div class="cap mt-3">2 Design</div><h3 style="font-size:1.45rem">DESIGN.md</h3></div></div>
<div v-click="3" style="display:flex; flex:1"><div style="width:2.6rem; display:flex; align-items:center; justify-content:center"><span class="i-ph-arrow-right-bold" style="font-size:1.8rem; color: var(--dm-purple)" /></div><div class="tb v" style="flex:1; padding: 1.4rem 1.2rem 1.6rem"><div class="i-ph-code-bold icon" style="font-size:2.6rem" /><div class="cap mt-3">3 Implement</div><h3 style="font-size:1.45rem">make check is green</h3></div></div>
<div v-click="4" style="display:flex; flex:1"><div style="width:2.6rem; display:flex; align-items:center; justify-content:center"><span class="i-ph-arrow-right-bold" style="font-size:1.8rem; color: var(--dm-purple)" /></div><div class="tb v" style="flex:1; padding: 1.4rem 1.2rem 1.6rem"><div class="i-ph-eye-bold icon" style="font-size:2.6rem" /><div class="cap mt-3">4 Review</div><h3 style="font-size:1.45rem">REVIEW.md</h3></div></div>
</div>
