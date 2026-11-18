<!-- The two staircases. variant habits: the opening stair (six habits). agents: the agent staircase (four steps). both: the foundations stair small and navy beside the agent staircase (the floor slide). Props and states in patterns.md ("The stairs"). -->
<script setup lang="ts">
import { computed, useId } from 'vue'
const p = withDefaults(defineProps<{
  variant: 'habits' | 'agents' | 'both', show?: number, active?: number, tone?: 'grey' | 'navy', heads?: boolean,
  climb?: number[], leap?: boolean, grey?: boolean, dates?: boolean, glyphs?: boolean, factory?: boolean, ask?: boolean, who?: number, floor?: boolean, cut?: number
}>(), { active: 0, tone: 'grey', who: 0, cut: 4 })
const V = '#543edc', N = '#080635', SOFT = '#ebeaf3', MUTED = '#4a4868'
// light slabs: violet (active), navy (the system) and soft grey, each with its outline and ink
const SLAB = { v: { fill: '#e9e5fb', stroke: V, ink: V }, n: { fill: '#e8e8f0', stroke: N, ink: N }, s: { fill: SOFT, stroke: 'none', ink: MUTED } }
const n = computed(() => p.show ?? (p.variant === 'habits' ? 6 : 4))
const fade = (on: boolean, o = 1) => ({ opacity: on ? o : 0, transition: 'opacity 0.3s' })
const aid = `st-${useId()}`

// habits: six steps across the full width
const HB = 340
const HABITS = [
  ['I checked the', 'output myself'], ['It\'s in version', 'control'], ['A test', 'checks it'],
  ['Someone else', 'reviewed it'], ['A machine runs', 'the checks and', 'deploys it'], ['Something', 'alerts me when', 'it breaks'],
].map((l, i) => ({ l, x: i * 146, h: 64 + i * 44, top: HB - 64 - i * 44, mid: i * 146 + 65 }))
const hSlab = (i: number) => SLAB[p.active === i + 1 ? 'v' : p.tone === 'navy' ? 'n' : 's']
const off = computed(() => p.heads ? 34 : 12)
const climbPath = computed(() => {
  if (!p.climb) return ''
  const [a, b] = p.climb.map(s => s - 1)
  let d = `M${HABITS[a].x + 16} ${HABITS[a].top - off.value}`
  for (let i = a; i < b; i++) d += ` H${HABITS[i].x + 138} V${HABITS[i + 1].top - off.value}`
  return d + ` H${HABITS[b].x + 44}`
})

// agents: four steps; in "both" they are narrower and shifted right of the foundations stair
const AB = 330
const AGENTS = [
  { l: 'Suggests', c: 'you do the work', d: ['2021 autocomplete', '2022 chat, copy and paste'], who: 'you, every line' },
  { l: 'Does a task', c: 'you watch each step', d: ['2024 first agents', '2025 in your editor and terminal'], who: 'you, every change' },
  { l: 'Works alone', c: ['automatic checks,', 'then a person'], d: ['2025 background agents', 'return a pull request'], who: 'automatic checks, then a person' },
  { l: 'Factory', c: 'ticket in, finished change out', d: [], who: 'automatic checks only' },
]
const steps = computed(() => {
  const both = p.variant === 'both', W = both ? 120 : 200, X = both ? 320 : 0
  // in both, the steps sit level with foundation bars 3 to 6: works alone stands on CI
  return AGENTS.map((s, i) => { const h = both ? 112 + i * 36 : 70 + i * 60; return { ...s, x: X + i * (W + 20), w: W, h, top: AB - h, mid: X + i * (W + 20) + W / 2 } })
})
const aSlab = (i: number) => SLAB[p.active === i + 1 ? 'v' : p.grey || i === 3 ? 's' : 'n']
const FOUND = ['by hand', 'versioned', 'test', 'review', 'CI', 'alerts'].map((l, i) => ({ l, x: i * 47, h: 40 + i * 36 }))
const FLOOR = AB - 184
</script>

<template>
  <div>
    <svg v-if="variant === 'habits'" class="dg" viewBox="0 0 860 345">
      <defs>
        <marker :id="aid + 'v'" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" style="fill:#543edc" /></marker>
        <marker :id="aid + 'g'" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" style="fill:#b4b2c6" /></marker>
      </defs>
      <text v-if="tone === 'navy'" x="0" y="150" :style="{ fontFamily: 'ui-monospace, Menlo, monospace', fontSize: '14px', letterSpacing: '0.14em', fill: N }">FOUNDATIONS</text>
      <g v-for="(s, i) in HABITS" :key="i" :style="fade(i < n)">
        <rect :x="s.x" :y="s.top" width="130" :height="s.h" rx="8" :style="{ fill: hSlab(i).fill, stroke: hSlab(i).stroke, strokeWidth: 2, transition: 'fill 0.3s' }" />
        <text v-for="(line, j) in s.l" :key="j" :x="s.mid" :y="s.top + 24 + j * 18" text-anchor="middle" :style="{ fontSize: '14px', fontWeight: 700, fill: hSlab(i).ink }">{{ line }}</text>
        <Glyph v-if="heads" kind="head" :x="s.mid" :y="s.top - 14" :tone="active === i + 1 || tone === 'navy' ? 'navy' : 'grey'" />
      </g>
      <path v-if="climb" :d="climbPath" :marker-end="`url(#${aid}v)`" :style="{ fill: 'none', stroke: V, strokeWidth: 3 }" />
      <g v-if="leap" :style="{ fill: 'none', stroke: '#b4b2c6', strokeWidth: 2 }">
        <path :d="`M65 ${276 - off} Q130 0 765 ${56 - off}`" :marker-end="`url(#${aid}g)`" />
        <path d="M262 66 L282 86 M282 66 L262 86" style="stroke-width:3" />
      </g>
      <slot />
    </svg>

    <svg v-else class="dg" :viewBox="variant === 'both' ? '0 72 860 296' : '0 0 860 335'">
      <g v-if="variant === 'both'">
        <text x="0" :y="AB - 240" :style="{ fontFamily: 'ui-monospace, Menlo, monospace', fontSize: '14px', letterSpacing: '0.14em', fill: N }">FOUNDATIONS</text>
        <rect v-for="(f, i) in FOUND" :key="i" :x="f.x" :y="AB - f.h" width="38" :height="f.h" rx="5" :style="{ fill: SLAB.n.fill, stroke: N, strokeWidth: 2 }" />
        <text v-for="(f, i) in FOUND" :key="f.l" :x="i ? f.x + 19 : 0" :y="AB + (i % 2 ? 34 : 18)" :text-anchor="i ? 'middle' : 'start'" :style="{ fontSize: '13px', fill: '#8a88a3' }">{{ f.l }}</text>
      </g>
      <g v-for="(s, i) in steps" :key="s.l" :style="fade(i < n, floor && i === 3 ? 0.35 : 1)">
        <rect :x="s.x" :y="s.top" :width="s.w" :height="s.h" rx="8" :style="{ fill: aSlab(i).fill, stroke: aSlab(i).stroke, strokeWidth: 2, transition: 'fill 0.3s' }" />
        <g v-if="i < 3 || factory">
          <text :x="s.mid" :y="s.top + (variant === 'both' ? 22 : 32)" text-anchor="middle" :style="{ fontSize: variant === 'both' ? '17px' : '20px', fontWeight: 700, fill: aSlab(i).ink }">{{ s.l }}</text>
          <template v-if="variant === 'agents'"><text v-for="(line, j) in Array.isArray(s.c) ? s.c : [s.c]" :key="j" :x="s.mid" :y="s.top + 54 + j * 18" text-anchor="middle" :style="{ fontSize: '14px', fill: aSlab(i).ink, opacity: 0.85 }">{{ line }}</text></template>
        </g>
        <text v-if="ask && !factory && i === 3" :x="s.mid" :y="s.top + 50" text-anchor="middle" style="font-size: 34px; font-weight: 700; fill: #8a88a3">?</text>
        <g v-if="dates && i < 3">
          <text v-for="(line, j) in s.d" :key="j" :x="s.mid" :y="s.top - 57 + j * 17" text-anchor="middle" :style="{ fontSize: '14px', fontWeight: 700, fill: active === i + 1 ? V : '#8a88a3', transition: 'fill 0.3s' }">{{ line }}</text>
        </g>
        <g v-if="glyphs && i < 3">
          <Glyph v-if="i === 0" kind="head" :x="s.mid" :y="s.top - 14" :tone="active === 1 ? undefined : 'grey'" />
          <g v-if="i === 1"><Glyph kind="agent" :x="s.mid - 16" :y="s.top - 14" :tone="active === 2 ? undefined : 'grey'" /><Glyph kind="head" :x="s.mid + 18" :y="s.top - 14" :tone="active === 2 ? undefined : 'grey'" /></g>
          <g v-if="i === 2">
            <Glyph kind="agent" :x="s.x + 40" :y="s.top - 14" :tone="active === 3 ? undefined : 'grey'" />
            <rect :x="s.x + 112" :y="s.top - 28" width="34" height="26" rx="3" :style="{ fill: '#fff', stroke: active === 3 ? V : '#b4b2c6', strokeWidth: 1.5 }" />
            <path :d="`M${s.x + 118} ${s.top - 20} H${s.x + 140} M${s.x + 118} ${s.top - 14} H${s.x + 134} M${s.x + 118} ${s.top - 8} H${s.x + 137}`" :style="{ stroke: active === 3 ? V : '#b4b2c6', strokeWidth: 1.5 }" />
            <Glyph kind="head" :x="s.x + 176" :y="s.top - 14" :tone="active === 3 ? undefined : 'grey'" />
          </g>
        </g>
      </g>
      <g v-if="floor">
        <path :d="`M0 ${FLOOR} H860`" :style="{ stroke: V, strokeWidth: 2.5, strokeDasharray: '2 6', strokeLinecap: 'round' }" />
      </g>
      <slot />
    </svg>

    <div v-if="variant === 'both'" class="st-row" :style="fade(who >= 1)">
      <div class="st-h">Who checks <span class="st-tag">our own framing</span></div>
      <div class="st-cells">
        <div v-for="(s, i) in AGENTS" :key="s.l" class="st-cell" :style="fade(i < who, i >= cut ? 0.35 : 1)">{{ s.who }}</div>
      </div>
    </div>
  </div>
</template>

<style scoped>
/* The row lines up with the agent steps in "both": they start at 320 of 860, 120 wide, 20 apart. */
.st-row { margin: 0.4rem 0 0 37.21%; }
.st-h { font-family: ui-monospace, Menlo, monospace; font-size: 12px; letter-spacing: 0.14em; text-transform: uppercase; color: var(--dm-muted); margin-bottom: 0.2rem; }
.st-tag { margin-left: 0.6rem; letter-spacing: 0.04em; text-transform: none; background: #ececf0; border-radius: 999px; padding: 0.05rem 0.5rem; }
.st-cells { display: grid; grid-template-columns: repeat(4, 1fr); column-gap: 3.7%; }
.st-cell { background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 6px; padding: 0.3rem 0.4rem; font-size: 0.8rem; line-height: 1.25; text-align: center; color: var(--dm-navy); font-weight: 700; min-height: 2.6rem; display: flex; align-items: center; justify-content: center; }
</style>
