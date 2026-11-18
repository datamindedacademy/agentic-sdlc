<!-- The change map, the anchor of the day. One geometry; props switch what shows and what is lit. Props, states and the coordinates for slot drawings are in patterns.md ("The change map"). -->
<script setup lang="ts">
import { computed, useId } from 'vue'
type Kind = 'agent' | 'head' | 'lock' | 'slot'
type Mk = Kind | { k: Kind, lit?: boolean, label?: string }
const p = withDefaults(defineProps<{
  show?: number, inner?: number, outer?: number, records?: boolean, lit?: string[], on?: string[],
  markers?: Partial<Record<'decide' | 'design' | 'write' | 'check' | 'ship', Mk | Mk[]>>,
  icons?: boolean, ring?: boolean, agent?: number, zoom?: boolean, frame?: boolean, field?: boolean, corner?: boolean, blank?: boolean, quiet?: boolean
}>(), { show: 5, inner: 2, outer: 3, lit: () => [], on: () => [], markers: () => ({}) })

const V = '#543edc', N = '#080635', G = '#b4b2c6', GT = '#8a88a3'
const has = (a: string[], k: string, grp?: string) => a.includes(k) || a.includes('all') || (!!grp && a.includes(grp))
// v = violet (look here), n = its own colour, g = grey
const st = (k: string, grp?: string) => has(p.lit, k, grp) ? 'v' : has(p.on, k, grp) ? 'n' : 'g'
const col = (s: string) => s === 'v' ? V : s === 'n' ? N : G
const ink = (s: string) => s === 'g' ? GT : col(s)
// a lit station is filled violet, or with ring a violet outline
const solid = (s: string) => s === 'v' && !p.ring

const S = [
  { k: 'decide', l: 'Decide', x: 80, w: 84 },
  { k: 'design', l: 'Design', x: 250, w: 84 },
  { k: 'write', l: 'Write', x: 370, w: 84 },
  { k: 'check', l: 'Check', x: 615, w: 150 },
  { k: 'ship', l: 'Ship and run', x: 796, w: 112 },
]
const AX: Record<string, number> = Object.fromEntries(S.map(s => [s.k, s.x]))
const ss = (k: string) => st(k, 'steps')
const TICKS = [{ l: 'test', x: 550 }, { l: 'review', x: 594 }, { l: 'CI', x: 654 }]
const RECORDS = [{ l: 'ticket', x: 80 }, { l: 'commits', x: 330 }, { l: 'pull request', x: 572 }, { l: 'green run', x: 684 }, { l: 'alert log', x: 796 }]
const RT = 'M225 105 H435 A45 45 0 0 1 435 195 H225 A45 45 0 0 1 225 105 Z'
const tri = (x: number) => `M${x - 9} 144 L${x} 150 L${x - 9} 156 Z`

const blank = computed(() => p.blank || p.corner)
const ic = computed(() => col(st('inner')) === G ? G : V)
const mks = computed(() => Object.entries(p.markers).flatMap(([at, v]) => {
  const list = (Array.isArray(v) ? v : [v]).map(m => typeof m === 'string' ? { k: m } : m)
  return list.map((m, i) => ({ ...m, key: at + i, x: AX[at] + (i - (list.length - 1) / 2) * 34 }))
}))
const mTone = (m: { lit?: boolean }) => m.lit || st('markers') === 'v' ? 'violet' : st('markers') === 'n' ? undefined : 'grey'
const vb = computed(() => `0 ${p.corner ? 40 : 0} 884 ${(p.corner ? 290 : 340) + (p.field ? 110 : 0)}`)
const gid = `lp-f-${useId()}`
const fade = (on: boolean) => ({ opacity: on ? 1 : 0, transition: 'opacity 0.3s' })
</script>

<template>
  <svg class="dg" :viewBox="vb">
    <defs>
      <linearGradient :id="gid" x1="0" y1="1" x2="1" y2="0">
        <stop offset="0" :stop-color="st('field') === 'g' ? '#fff' : '#f3f1fd'" />
        <stop offset="1" :stop-color="st('field') === 'g' ? '#c9c8d8' : V" :stop-opacity="st('field') === 'g' ? 1 : 0.6" />
      </linearGradient>
    </defs>
    <rect v-if="field" x="38" y="352" width="814" height="90" rx="6" :fill="`url(#${gid})`" />

    <!-- outer loop: three segments, built with outer = 1..3 -->
    <g :style="{ fill: col(st('outer')), stroke: col(st('outer')), transition: 'all 0.3s' }">
      <g :style="fade(outer >= 1)"><path d="M122 150 H174" class="lp-dash" /><path :d="tri(181)" style="stroke:none" /></g>
      <g :style="fade(outer >= 2)"><path d="M480 150 H532" class="lp-dash" /><path :d="tri(539)" style="stroke:none" /></g>
      <g :style="fade(outer >= 3)">
        <path d="M690 150 H732" class="lp-dash" /><path :d="tri(739)" style="stroke:none" />
        <path d="M852 150 H858 Q876 150 876 168 V298 Q876 316 858 316 H26 Q8 316 8 298 V168 Q8 150 26 150 H30" class="lp-dash" /><path :d="tri(39)" style="stroke:none" />
      </g>
    </g>

    <!-- inner loop -->
    <g :style="fade(inner >= 1)">
      <path :d="RT" :style="{ fill: ic === G ? '#f7f7fa' : '#f3f1fd', stroke: ic, strokeWidth: 2.5 }" />
      <path d="M398 99 L408 105 L398 111 Z" :style="{ fill: ic }" />
      <path d="M262 189 L252 195 L262 201 Z" :style="{ fill: ic }" />
    </g>

    <!-- baseline and stations -->
    <path d="M38 240 H852" :style="{ stroke: col(ss('base')), strokeWidth: 2 }" />
    <text v-if="!blank" x="38" y="232" :style="{ fontSize: '14px', fill: ink(ss('base')), ...fade(!quiet) }">version control</text>
    <g v-for="(s, i) in S" :key="s.k" :style="fade(i < show)">
      <rect :x="s.x - s.w / 2" :y="s.k === 'check' ? 124 : 130" :width="s.w" :height="s.k === 'check' ? 52 : 40" rx="5" :style="{ fill: solid(ss(s.k)) ? V : '#fff', stroke: col(ss(s.k)), strokeWidth: ss(s.k) === 'v' && ring ? 3 : 2, transition: 'all 0.3s' }" />
      <text v-if="!blank" :x="s.x" :y="s.k === 'check' ? 146 : 156" text-anchor="middle" :style="{ fontSize: '16px', fontWeight: 700, fill: solid(ss(s.k)) ? '#fff' : ink(ss(s.k)) }">{{ s.l }}</text>
    </g>

    <!-- the three ticks of Check; test slides into the inner loop when inner = 2 -->
    <g v-if="!blank" :style="fade(show >= 4)">
      <g v-for="(t, i) in TICKS" :key="t.l" :style="{ transform: i === 0 && inner >= 2 ? 'translate(312px, 200px)' : `translate(${t.x - (i > 0 && inner >= 2 ? 22 : 0)}px, 170px)`, transition: 'transform 0.6s' }">
        <rect v-if="i === 0" x="-7" y="-15" width="50" height="21" rx="10" :style="{ fill: '#fff', stroke: ic, strokeWidth: 1.5, opacity: inner >= 2 ? 1 : 0 }" />
        <g :style="{ stroke: 'none', fill: i === 0 && inner >= 2 ? ic : solid(ss('check')) ? '#fff' : ink(ss('check')) }">
          <path d="M0 -5 L3 -2 L8 -9" :style="{ fill: 'none', stroke: i === 0 && inner >= 2 ? ic : solid(ss('check')) ? '#fff' : ink(ss('check')), strokeWidth: 2 }" />
          <text x="12" y="0" :style="{ fontSize: '14px', fill: 'inherit' }">{{ t.l }}</text>
        </g>
      </g>
    </g>

    <!-- records under each stop -->
    <g v-for="r in RECORDS" :key="r.l" :style="{ opacity: records ? 1 : 0, transform: records ? 'none' : 'translateY(-10px)', transition: 'all 0.4s' }">
      <rect :x="r.x - (r.l.length * 7.8 + 16) / 2" y="262" :width="r.l.length * 7.8 + 16" height="24" rx="4" :style="{ fill: '#fff', stroke: col(st('records')), strokeWidth: 1.5 }" />
      <text :x="r.x" y="279" text-anchor="middle" :style="{ fontSize: '14px', fontWeight: 700, fill: ink(st('records')) }">{{ r.l }}</text>
    </g>

    <!-- tiny pictograms over the stations (the five-steps build) -->
    <g v-if="icons" :style="{ fill: 'none', strokeWidth: 2 }">
      <g v-for="(s, i) in S" :key="'ic' + s.k" :transform="`translate(${s.x} 72)`" :style="{ stroke: col(ss(s.k)), ...fade(i < show) }">
        <g v-if="s.k === 'decide'"><rect x="-18" y="-17" width="36" height="34" rx="2" /><path d="M-12 -11 H0" style="stroke-width: 3" /><path d="M-18 -5 H18" style="stroke-dasharray: 3 2" /><path d="M-11 2 H11 M-11 7.5 H11 M-11 13 H5" style="stroke-width: 1.5" /></g>
        <g v-else-if="s.k === 'design'"><rect x="16" y="-6" width="32" height="28" :style="{ stroke: 'none', fill: col(ss(s.k)), opacity: 0.22 }" /><rect x="-48" y="-26" width="96" height="48" rx="4" /><path d="M-48 -6 V-22 A4 4 0 0 1 -44 -26 H44 A4 4 0 0 1 48 -22 V-6 Z" :style="{ fill: col(ss(s.k)) }" /><text x="0" y="-11" text-anchor="middle" :style="{ stroke: 'none', fontSize: '14px', fontWeight: 700, fill: '#fff' }">shared table</text><path d="M-16 -6 V22 M16 -6 V22 M-48 8 H48" style="stroke-width: 1.5" /></g>
        <g v-else-if="s.k === 'write'"><rect x="-22" y="-12" width="44" height="24" rx="3" /><text x="0" y="5" text-anchor="middle" :style="{ stroke: 'none', fontSize: '14px', fontWeight: 700, fontFamily: 'ui-monospace, Menlo, monospace', fill: col(ss(s.k)) }">SQL</text></g>
        <g v-else-if="s.k === 'check'"><circle r="12" /><path d="M-5 0 L-1 4 L6 -4" /></g>
        <g v-else><path d="M-9 6 H9 L7 3 V-3 A7 7 0 0 0 -7 -3 V3 Z" /><path d="M-2 10 H2" /></g>
      </g>
    </g>

    <!-- markers over the stations -->
    <g v-for="m in mks" :key="m.key">
      <text v-if="m.label && !blank" :x="m.x" y="42" text-anchor="middle" :style="{ fontSize: '14px', fontWeight: 700, fill: mTone(m) === 'grey' ? GT : mTone(m) === 'violet' ? V : N }">{{ m.label }}</text>
      <Glyph :kind="m.k" :x="m.x" :y="70" :s="1.15" :tone="mTone(m)" />
    </g>

    <!-- the agent sits in the loop (pass markers: { write: 'agent' }); the person steps out -->
    <g v-if="agent >= 1">
      <Glyph kind="head" :x="150" :y="203" tone="grey" />
    </g>

    <g v-if="frame"><rect x="164" y="90" width="332" height="122" rx="12" :style="{ fill: 'none', stroke: V, strokeWidth: 2, strokeDasharray: '7 5' }" /></g>
    <g v-if="zoom" style="fill:none">
      <path d="M226 90 H434 A60 60 0 0 1 434 210 H226 A60 60 0 0 1 226 90 Z" :style="{ stroke: V, strokeWidth: 5 }" />
      <path d="M478 194 L514 230" :style="{ stroke: N, strokeWidth: 9, strokeLinecap: 'round' }" />
    </g>

    <!-- captions -->
    <g v-if="!blank && inner >= 1" :style="{ fontSize: '15px', fontWeight: 700, fill: ink(st('inner')) === GT ? GT : V }">
      <text v-if="!agent" x="330" y="226" text-anchor="middle" style="fill:inherit">Inner loop · you · minutes</text>
      <g v-else>
        <text x="288" y="226" text-anchor="end" style="fill:inherit">Inner loop ·</text>
        <text x="294" y="226" style="fill:inherit">you</text><path d="M292 221 H324" :style="{ stroke: V, strokeWidth: 2 }" />
        <Glyph kind="agent" :x="337" :y="221" :s="0.6" />
        <text x="350" y="226" style="fill:inherit">·</text>
        <text x="360" y="226" style="fill:inherit">minutes</text>
        <g v-if="agent >= 2"><path d="M358 221 H420" :style="{ stroke: V, strokeWidth: 2 }" /><text x="426" y="226" :style="{ fill: V }">seconds</text></g>
      </g>
    </g>
    <g v-if="!blank" :style="fade(outer >= 3)">
      <rect x="322" y="304" width="240" height="24" :style="{ fill: '#fff' }" />
      <text x="442" y="321" text-anchor="middle" :style="{ fontSize: '15px', fontWeight: 700, fill: ink(st('outer')) }">Outer loop · the team · days</text>
    </g>
    <slot />
  </svg>
</template>

<style scoped>
.lp-dash { fill: none; stroke-width: 2; stroke-dasharray: 7 5; }
</style>
