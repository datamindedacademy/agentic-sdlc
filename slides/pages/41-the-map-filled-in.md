---
layout: default
outline: 41
tag: 'Close Part 1'
clicks: 5
---

# The map, filled in

<div class="flex items-center justify-center" :style="{ gap: $clicks >= 4 ? '2rem' : '0', margin: '0.4rem auto 0', transition: 'all 0.4s' }">
  <div :class="$clicks >= 5 ? 'dg-dim' : ''" :style="{ width: $clicks >= 4 ? '64%' : '78%', transition: 'width 0.4s' }"><Loops :lit="[[], ['steps'], ['inner', 'outer'], ['markers'], [], []][$clicks]" :markers="{ decide: ['agent', 'head'], design: ['agent', 'head'], write: 'agent', check: ['agent', 'head'], ship: ['agent', 'lock'] }">
    <g v-if="$clicks >= 3">
      <Glyph kind="agent" :x="318" :y="276" :tone="$clicks === 3 ? 'violet' : 'grey'" /><text x="340" y="284" :style="{ fill: $clicks === 3 ? '#543edc' : '#8a88a3', fontSize: '22px', fontWeight: 700 }">helps</text>
      <Glyph kind="head" :x="446" :y="276" :tone="$clicks === 3 ? 'violet' : 'grey'" /><text x="468" y="284" :style="{ fill: $clicks === 3 ? '#543edc' : '#8a88a3', fontSize: '22px', fontWeight: 700 }">decides</text>
      <Glyph kind="lock" :x="590" :y="276" :tone="$clicks === 3 ? 'violet' : 'grey'" /><text x="612" y="284" :style="{ fill: $clicks === 3 ? '#543edc' : '#8a88a3', fontSize: '22px', fontWeight: 700 }">holds</text>
    </g>
  </Loops></div>
  <div :style="{ width: $clicks >= 4 ? '30%' : '0%', opacity: $clicks >= 4 ? 1 : 0, transition: 'all 0.4s' }"><Field thumb :grey="$clicks >= 5" :lit="$clicks === 4 ? ['x', 'y'] : []" /></div>
</div>

<div v-click="5" class="text-center font-bold" style="margin: 0.8rem auto 0; font-size: 1.2rem; line-height: 1.4; color: var(--dm-purple)">An agent can run more of the loop.<br>How much you hand over depends on <span class="ul">how well it's written down</span> and what <span class="ul">checks itself</span>.</div>

<style>
.ul { text-decoration: underline; text-decoration-thickness: 3px; text-underline-offset: 5px; }
</style>

<!--
We started with one parcel and three answers. Here's everything we built from it.

[click] Five steps every change takes: decide, design, write, check, ship and run, all on top of version control.

[click] Two loops: yours at your desk, in minutes, and the team's, in days.

[click] On each station, where an agent helps, where a person decides, and where a lock has to hold.

[click] And beside it, the field. The change map says where in a change an agent can work; the field says how far, for this change: as far as what's written down and what checks itself will carry it.

[click] So here's the answer to the question on the cover, in one sentence. An agent can run more of the loop. How much you hand over depends on how well it's written down and what checks itself. How well it's written down is the spec; what checks itself means checks that run without you. So where does your own change sit?
-->
