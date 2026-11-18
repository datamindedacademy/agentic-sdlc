---
layout: default
outline: 35
tag: 'Spec-driven development'
clicks: 2
---

# Spec-driven development

<div style="position: absolute; top: 1.2rem; right: 3.2rem; width: 36%"><Loops corner :markers="{ decide: ['agent', 'head'], design: ['agent', 'head'], write: 'agent', check: ['agent', 'head'], ship: ['agent', 'lock'] }" /></div>
<div v-click style="margin-top: 5rem; max-width: 55%">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">GOAL</div>
  <p class="font-bold" style="font-size: 2rem; line-height: 1.3; margin-top: 0.6rem; color: var(--dm-navy)">Write down what the change needs, sized to it, and make what matters run.</p>
</div>
<div v-click style="margin-top: 2rem; max-width: 55%">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">TRADE-OFF</div>
  <p style="font-size: 1.25rem; margin-top: 0.4rem; color: var(--dm-navy)">More writing buries the agent and the reviewer.<br>Only what runs checks the agent.</p>
</div>

<!--
Question one: can you write it down? The way of working built around that is spec-driven development. You'll hear it in every conversation about coding agents, there are tools built around it, like Kiro and GitHub's spec-kit, and the word means something different to almost everyone who says it. So this short part says what we mean by it, and where it puts a change on the field.

[click] The goal: write down what the change needs, sized to the change, and make the part that matters run.

[click] The trade-off: writing more costs time, and a long spec buries both the agent and whoever reviews its work. And only the part that runs also checks the agent; the rest it can read, and then ignore. So what is a spec?
-->
