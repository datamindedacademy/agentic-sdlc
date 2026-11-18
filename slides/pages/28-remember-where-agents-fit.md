---
layout: default
outline: 28
tag: 'Where agents fit'
clicks: 5
---

# Remember: where agents fit

<div v-if="$clicks < 5">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">REMEMBER</div>
  <p class="font-bold" :style="{ fontSize: '1.6rem', lineHeight: 1.3, marginTop: '0.6rem', color: $clicks >= 1 ? '#8a88a3' : 'var(--dm-navy)', textDecoration: $clicks >= 1 ? 'line-through' : 'none', textDecorationThickness: '2px', transition: 'color 0.3s' }">Writing got cheap, checking didn't.</p>
  <div v-click="1"><p class="font-bold" style="font-size: 2rem; line-height: 1.3; margin-top: 0.8rem; transition: color 0.3s" :style="{ color: $clicks >= 2 ? 'var(--dm-navy)' : 'var(--dm-purple)' }">Code and tests got cheap. Deciding what's right, and trusting the checks, didn't.</p></div>
  <div class="grid grid-cols-3 gap-4 mt-8">
    <div v-for="(c, i) in ['you decide', 'unwritten, untested', 'author doesn’t judge']" :key="c" v-click="i + 2">
      <div class="h-full px-4 py-4 rounded-lg font-bold" :style="{ background: 'var(--dm-surface)', fontSize: '1.15rem', color: $clicks === i + 2 ? '#543edc' : '#8a88a3', transition: 'color 0.3s' }">{{ c }}</div>
    </div>
  </div>
</div>
<div v-else style="margin-top: 1.5rem">
  <Loops :lit="['inner']" :markers="{ decide: ['agent', 'head'], design: ['agent', 'head'], write: 'agent', check: ['agent', 'head'], ship: ['agent', 'lock'] }">
    <text x="330" y="270" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #543edc">you'll practise here</text>
  </Loops>
</div>

<!--
You'll often hear a sentence like this one: writing got cheap, checking didn't.

[click] It's wrong, and you've just seen why. Code and tests got cheap: the agent writes both, fast, and runs them itself. Deciding what's right, and trusting the checks, didn't. The agent's green test still counted calendar days.

[click] It helps at every station, and you decide.

[click] A test nobody specified won't exist, so the ticket and its examples are yours.

[click] And the author doesn't get the last word on done: a hook runs the tests, the data gets checked, and a reviewer with a clean desk reads the code.

[click] On the map: an agent at every station, a person deciding at Decide, Design and Check, and a lock at Ship and run. Your inner loop is where you'll practise, this afternoon. So an agent can help at every station. But how much of the loop do you hand over?
-->
