---
layout: default
outline: 20
tag: 'Where agents fit'
clicks: 4
---

# From autocomplete to a pull request

<div style="width: 66%; margin: 7rem 0 0 auto">
<Stairs variant="agents" grey :show="$clicks" :active="$clicks <= 3 ? $clicks : 0" dates glyphs :factory="$clicks >= 4" />
</div>

<div v-for="(c, i) in [['19-suggests.png', 'it suggests', 'Source: GitHub Blog, Mar 2023'], ['19-does-a-task.png', 'it does a task', 'Source: Anthropic, Claude Code README'], ['19-works-alone.png', 'it works alone', 'Source: GitHub Blog, May 2025']]" :key="c[0]" v-show="$clicks === i + 1" style="position: absolute; top: 6.2rem; left: 3.2rem; width: 20rem">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.7rem; letter-spacing: 0.14em; color: var(--dm-purple); text-transform: uppercase">{{ c[1] }}</div>
  <img :src="'/screenshots/' + c[0]" style="width: 100%; margin-top: 0.3rem; border: 1px solid #b4b2c6; border-radius: 6px">
  <div style="font-size: 0.6rem; color: var(--dm-muted)">{{ c[2] }}</div>
</div>

<!--
Think of driver assistance in a car. First cruise control: it holds the speed, and you steer. Then lane keeping: it steers too, and you watch. Then a car that drives itself on some roads. Coding tools climbed the same levels.

[click] Level one: it suggests. In 2021 GitHub Copilot finished your line of code and you pressed tab. At the end of 2022 ChatGPT arrived, and we copied code out of a chat window and pasted it in. Either way, you do the work and you check every line. That's cruise control.

[click] Level two: it does a task. In 2024 the first coding agents appeared: tools that take a whole task, open files, run things and try again. You'll meet one properly in a minute. In February 2025 they moved into your editor and your terminal. You watch each step. That's lane keeping.

[click] Level three: it works alone. In May 2025, within two days of each other, GitHub and Google shipped background coding agents: you hand over a task, walk away, and come back to a pull request, the same proposal a colleague reviews that you saw earlier. Automatic checks decide whether it's worth a look. That's the car on some roads.

[click] And there's a top level, with a name: a software factory, a setup where a ticket goes in and a finished change comes out, with no person writing the code. It exists, it's small: a handful of teams of fewer than five people work this way, we found no published defect or cost data for it, and at least one team that tried it shut theirs down after four months. Look at what changed at each level: the tool took a bigger piece of the work, and the checking moved further from your eyes. So what exactly is the thing on level two?
-->
