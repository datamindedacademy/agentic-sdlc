---
layout: default
outline: 47a
tag: 'The exercise'
clicks: 1
---

# Three choices we made for you

<div class="g47a">
  <div v-for="c in [['HARNESS', 'OpenCode', 'Claude Code · Copilot CLI · pi'], ['MODEL', 'Claude Sonnet 5.5', 'Opus · Haiku · any model on OpenRouter'], ['SKILLS', 'Matt Pocock’s', 'superpowers · speckit · your own']]" :key="c[0]">
    <div class="cap47a">{{ c[0] }}</div>
    <div class="v47a">{{ c[1] }}</div>
    <div class="alt47a" :style="{ opacity: $clicks >= 1 ? 1 : 0 }">or {{ c[2] }}</div>
  </div>
</div>

<div class="lv47a" :style="{ opacity: $clicks >= 1 ? 1 : 0 }">
  <p class="font-bold" style="font-size: 1.8rem; line-height: 1.3; color: var(--dm-navy)">Each one moves the board.</p>
  <p style="font-size: 1.2rem; margin-top: 0.5rem; color: var(--dm-navy)">They're levers: change one, and you get a different row.</p>
</div>

<style>
.g47a { display: grid; grid-template-columns: repeat(3, 1fr); gap: 2.4rem; margin-top: 3rem; }
.cap47a { font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple); }
.v47a { margin-top: 0.5rem; font-size: 1.9rem; font-weight: 700; line-height: 1.2; color: var(--dm-navy); }
.alt47a { margin-top: 0.7rem; font-size: 1rem; color: #8a88a3; transition: opacity 0.3s; }
.lv47a { margin-top: 3.4rem; transition: opacity 0.4s; }
</style>

<!--
Three choices we made for you, so everyone's rows compare. The harness, the program that runs the agent: OpenCode. The model: Claude Sonnet 5.5, the same for everyone. And the skills: Matt Pocock's, the loop you'll see in a minute.

[click] None of these is the right answer. Each one moves the numbers on the board: a bigger model, a different harness, another set of skills, and you get a different row. So treat them as levers. Today we hold them still so you can compare your row with Wout's. Done early, or back at work, change one at a time and watch what it does: the README shows how to switch the harness, and `make superpowers` or `make speckit` installs another flow.
-->
