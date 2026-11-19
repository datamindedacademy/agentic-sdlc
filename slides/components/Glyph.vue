<!-- One character in a drawing. Use it inside any <svg class="dg">; never redraw these shapes.
  kind: head (a person), agent (rounded square, two dot eyes), lock (navy padlock), slot (empty dashed spot for a marker).
  x, y: centre. s: scale (1 = about 24 wide). tone: violet | navy | grey; default agent violet, head and lock navy, slot grey. -->
<script setup lang="ts">
const p = withDefaults(defineProps<{ kind: 'head' | 'agent' | 'lock' | 'slot', x?: number, y?: number, s?: number, tone?: 'violet' | 'navy' | 'grey' }>(), { x: 0, y: 0, s: 1 })
const C = { violet: '#543edc', navy: '#080635', grey: '#b4b2c6' }
const c = () => C[p.tone ?? (p.kind === 'agent' ? 'violet' : p.kind === 'slot' ? 'grey' : 'navy')]
</script>

<template>
  <g :transform="`translate(${x} ${y}) scale(${s})`">
    <g v-if="kind === 'head'" :style="{ fill: c() }"><circle cx="0" cy="-8" r="6" /><path d="M-12 12 C-12 3 -6 -1 0 -1 C6 -1 12 3 12 12 Z" /></g>
    <g v-else-if="kind === 'agent'"><rect x="-12" y="-12" width="24" height="24" rx="6" :style="{ fill: c() }" /><circle cx="-4.5" cy="-1" r="2.6" style="fill:#fff" /><circle cx="4.5" cy="-1" r="2.6" style="fill:#fff" /></g>
    <g v-else-if="kind === 'lock'"><path d="M-6 -2 V-6 A6 6 0 0 1 6 -6 V-2" :style="{ fill: 'none', stroke: c(), strokeWidth: 3 }" /><rect x="-10" y="-2" width="20" height="14" rx="2.5" :style="{ fill: c() }" /></g>
    <rect v-else x="-13" y="-13" width="26" height="26" rx="6" :style="{ fill: 'none', stroke: c(), strokeWidth: 1.5, strokeDasharray: '4 3' }" />
  </g>
</template>
