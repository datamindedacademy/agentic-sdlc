---
layout: default
outline: 22
tag: 'Where agents fit'
whatif: true
clicks: 4
---

# Your inner loop, much faster

<div style="position: relative; height: 21rem; margin-top: 1rem">
  <!-- 2: Lien's request from the first part, handed to the loop -->
  <div :style="{ position: 'absolute', left: '0', top: '3.2rem', width: '400px', opacity: $clicks === 2 ? 1 : 0, transition: 'opacity 0.4s' }">
    <svg class="dg" viewBox="0 0 400 110">
      <rect x="2" y="2" width="230" height="74" rx="8" style="fill: #fff; stroke: #b4b2c6; stroke-width: 2" />
      <text x="117" y="33" text-anchor="middle" style="font-size: 17px; font-weight: 700; font-family: ui-monospace, Menlo, monospace; fill: #8a88a3">days_late</text>
      <text x="117" y="56" text-anchor="middle" style="font-size: 15px; fill: #8a88a3">Lien's request</text>
      <path d="M240 39 H372" style="stroke: #b4b2c6; stroke-width: 2.5" />
      <path d="M372 31 L384 39 L372 47 Z" style="fill: #b4b2c6" />
    </svg>
  </div>
  <!-- 3: that round for real, from our own run on a toy days_late (cut-down lines, no reworded output) -->
  <div :class="$clicks >= 4 ? 'dg-dim' : ''" :style="{ position: 'absolute', left: '0', top: '0.4rem', width: '390px', opacity: $clicks >= 3 ? 1 : 0, transition: 'opacity 0.4s' }">
    <div style="background: #080635; border-radius: 6px; padding: 0.55rem 0.8rem; font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; line-height: 1.55; color: #fff">
      <div>$ uvx pytest -q</div>
      <div style="color: #fc6b51">2 failed in 0.01s</div>
      <div>● Edit days_late.py</div>
      <div style="color: #fc6b51">-   d = delivered; while d &lt; promised</div>
      <div style="color: #8fdb3d">+   d = promised; while d &lt; delivered</div>
      <div>$ uvx pytest -q</div>
      <div style="color: #8fdb3d">2 passed in 0.00s</div>
    </div>
    <div style="font-size: 0.6rem; color: var(--dm-muted); margin-top: 0.2rem">Our run of a coding agent on a toy days_late, Nov 2026</div>
  </div>
  <!-- 4: the same stretch of time, two rounds for you, many for the agent -->
  <div :style="{ position: 'absolute', left: '0', top: '13.6rem', width: '340px', opacity: $clicks >= 4 ? 1 : 0, transition: 'opacity 0.3s' }">
    <svg class="dg" viewBox="0 0 400 104">
      <text x="0" y="12" style="font-size: 12px; fill: #8a88a3">same time · illustrative</text>
      <text x="0" y="40" style="font-size: 15px; font-weight: 700; fill: #8a88a3">you</text>
      <rect x="64" y="28" width="160" height="16" rx="4" style="fill: #dedde8" />
      <rect x="232" y="28" width="160" height="16" rx="4" style="fill: #dedde8" />
      <text x="0" y="70" style="font-size: 15px; font-weight: 700; fill: #543edc">agent</text>
      <rect v-for="i in 20" :key="i" :x="64 + (i - 1) * 16.5" y="58" width="12" height="16" rx="3" :style="{ fill: '#543edc', opacity: $clicks >= 4 ? 1 : 0, transition: `opacity 0.15s ${0.2 + i * 0.06}s` }" />
      <text x="64" y="100" style="font-size: 16px; font-weight: 700; fill: #543edc">More rounds than you can watch</text>
    </svg>
  </div>
  <!-- the inner loop of the change map, cropped from Loops (x 136-524, y 52-237): yours at first, then the agent sits over Write -->
  <div style="position: absolute; right: 0; top: calc(3.5rem - 45px); width: 540px; height: 258px; overflow: hidden">
    <div style="width: 1230px; margin-left: -189px; margin-top: -72px">
      <Loops :outer="0" :lit="$clicks >= 1 ? ['inner'] : []" :agent="$clicks >= 1 ? 1 : 0" :on="$clicks >= 1 ? ['markers'] : []" :markers="$clicks >= 1 ? { write: 'agent' } : {}">
        <rect x="20" y="217" width="150" height="22" style="fill: #fff" />
      </Loops>
    </div>
  </div>
  <div v-click="1" style="position: absolute; right: 0; top: 16.6rem; width: 540px; text-align: center; font-size: 1rem; font-weight: 700; color: var(--dm-purple)">try · look · adjust</div>
</div>

<!--
Remember Tuesday's minus four hundred: you change a line, run the tests, never-below-zero fails, you fix it and run them again. That's your inner loop: tasting at the stove, a few minutes a round.

[click] Now the new cook takes the stove: a language model with tools, running that same loop. Try, look at the result, adjust, try again, until it thinks it's done. GitHub said in its February 2025 announcement of agent mode that it "is capable of iterating on its own code, recognizing errors, and fixing them automatically." You step back from the stove.

[click] Give it Lien's days_late: it writes the line, runs never-below-zero, sees a negative number, swaps the two dates and runs the tests again.

[click] Here's that round for real, from our own run of a coding agent on a toy version of days_late. Two tests fail, it edits one line to swap the two dates, and both pass. From the edit to green took about half a second. The whole run still took four minutes: twice it sat waiting for you to say yes to a command.

[click] So in the time you finish one round, it has done many: more rounds than you can watch. Each round is quick; a whole task can still take an hour. Whether it tested the right thing is still yours. So far that's one station, Write. Where else on the map can it work?
-->
