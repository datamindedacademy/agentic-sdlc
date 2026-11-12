<!-- The field: how far you can hand over depends on two dials. Props and card tones in patterns.md ("The field"). -->
<script setup lang="ts">
import { computed, useId } from 'vue'
type Card = { label: string, x: number, y: number, tone?: 'violet' | 'navy' | 'grey' | 'wout', icon?: string, note?: string, chip?: string }
const p = withDefaults(defineProps<{ axes?: number, shade?: boolean, grey?: boolean, stair?: boolean, ends?: boolean, thumb?: boolean, lit?: string[], cardW?: string, cards?: Card[] }>(), { axes: 2, shade: true, cards: () => [], lit: () => [] })
// plot area in viewBox units: full 860 x 400, thumb 300 x 240 with its own type sizes
const G = computed(() => p.thumb
  ? { W: 300, H: 240, X0: 34, X1: 288, Y0: 200, Y1: 6, fs: 14, hs: 12, off: 30, ox: 12 }
  : { W: 860, H: 400, X0: 130, X1: 840, Y0: 340, Y1: 10, fs: 19, hs: 17, off: 40, ox: 18 })
const C = { violet: '#543edc', navy: '#080635', grey: '#8a88a3', wout: '#7b74b8' }
const ink = (axis: string) => p.lit.includes(axis) ? C.violet : p.grey ? C.grey : C.navy
const STEPS = ['by hand', 'versioned', 'test', 'review', 'CI', 'alerts']
const gid = `fd-${useId()}`
const fade = (on: boolean) => ({ opacity: on ? 1 : 0, transition: 'opacity 0.4s' })
</script>

<template>
  <div class="fd" :class="{ thumb }">
    <svg class="dg" :viewBox="`0 0 ${G.W} ${G.H}`" style="overflow: visible">
      <defs>
        <linearGradient :id="gid" x1="0" y1="1" x2="1" y2="0">
          <stop offset="0" stop-color="#fff" stop-opacity="0" />
          <stop offset="1" :stop-color="grey ? '#b4b2c6' : '#080635'" :stop-opacity="grey ? 0.6 : 0.32" />
        </linearGradient>
      </defs>
      <rect :x="G.X0" :y="G.Y1" :width="G.X1 - G.X0" :height="G.Y0 - G.Y1" style="fill:#f7f7fb" />
      <rect :x="G.X0" :y="G.Y1" :width="G.X1 - G.X0" :height="G.Y0 - G.Y1" :fill="`url(#${gid})`" :style="fade(shade)" />
      <g v-if="!thumb" :style="fade(stair)">
        <rect v-for="i in 6" :key="i" :x="G.X0 + 30 + (i - 1) * 112" :y="G.Y0 - 8 * i" width="104" :height="8 * i" rx="2" style="fill:#dcdbe8" />
        <text v-for="(l, i) in STEPS" :key="l" :x="G.X0 + 82 + i * 112" :y="G.Y0 + 19" text-anchor="middle" style="font-size:16px;fill:#8a88a3">{{ l }}</text>
      </g>
      <g v-if="!thumb" :style="fade(ends)">
        <text v-for="(l, i) in ['written', 'down', 'nobody', 'decided']" :key="l" :x="G.X0 - 10" :y="[G.Y1 + 12, G.Y1 + 30, G.Y0 - 20, G.Y0 - 2][i]" text-anchor="end" style="font-size:16px;fill:#8a88a3">{{ l }}</text>
      </g>
      <text :x="G.X1 - G.hs * 0.8" :y="G.Y1 + G.hs * 1.6" text-anchor="end" :style="{ fontSize: `${G.hs}px`, fontWeight: 700, fill: grey ? C.grey : C.navy, ...fade(shade) }">hand over more</text>
      <g :style="{ stroke: ink('x'), fill: ink('x'), ...fade(axes >= 1) }">
        <path :d="`M${G.X0} ${G.Y0} H${G.X1 + 4}`" style="stroke-width:2;fill:none" /><path :d="`M${G.X1} ${G.Y0 - 6} L${G.X1 + 10} ${G.Y0} L${G.X1} ${G.Y0 + 6} Z`" style="stroke:none" />
        <text :x="(G.X0 + G.X1) / 2" :y="G.Y0 + (thumb ? 24 : 40)" text-anchor="middle" :style="{ stroke: 'none', fontSize: `${G.fs}px`, fontWeight: 700, fill: ink('x') }">checks that run without you</text>
      </g>
      <g :style="{ stroke: ink('y'), fill: ink('y'), ...fade(axes >= 2) }">
        <path :d="`M${G.X0} ${G.Y0} V${G.Y1 - 4}`" style="stroke-width:2;fill:none" /><path :d="`M${G.X0 - 6} ${G.Y1} L${G.X0} ${G.Y1 - 10} L${G.X0 + 6} ${G.Y1} Z`" style="stroke:none" />
        <text :transform="`translate(${G.X0 - G.ox} ${(G.Y0 + G.Y1) / 2}) rotate(-90)`" text-anchor="middle" :style="{ stroke: 'none', fontSize: `${G.fs}px`, fontWeight: 700, fill: ink('y') }">decisions made on purpose</text>
      </g>
      <slot />
    </svg>
    <div v-for="c in cards" :key="c.label" class="fd-card" :class="{ dashed: c.tone === 'wout' }"
      :style="{ left: `${(G.X0 + c.x * (G.X1 - G.X0)) / G.W * 100}%`, top: `${(G.Y0 - c.y * (G.Y0 - G.Y1)) / G.H * 100}%`, width: cardW, color: C[c.tone ?? 'violet'], borderColor: c.tone === 'grey' ? '#b4b2c6' : C[c.tone ?? 'violet'] }">
      <div class="fd-l"><span v-if="c.icon" :class="c.icon" />{{ c.label }}</div>
      <div v-if="c.note" class="fd-n">{{ c.note }}</div>
      <div v-if="c.chip" class="fd-chip">{{ c.chip }}</div>
    </div>
  </div>
</template>

<style scoped>
.fd { position: relative; }
.fd-card { position: absolute; transform: translate(-50%, -50%); background: #fff; border: 2px solid; border-radius: 8px; padding: 0.35rem 0.75rem; text-align: center; max-width: 15rem; width: max-content; transition: all 0.4s; }
.fd-card.dashed { border-style: dashed; }
.fd-l { font-weight: 700; font-size: 1.05rem; line-height: 1.25; display: inline-flex; align-items: center; justify-content: center; gap: 0.35rem; }
.fd-n { font-size: 0.85rem; line-height: 1.25; margin-top: 0.1rem; }
.fd-chip { display: inline-block; margin-top: 0.3rem; font-size: 0.78rem; background: #ececf0; color: var(--dm-muted); border-radius: 999px; padding: 0.1rem 0.55rem; }
.thumb .fd-card { padding: 0.15rem 0.45rem; border-radius: 6px; }
.thumb .fd-l { font-size: 0.75rem; }
</style>
