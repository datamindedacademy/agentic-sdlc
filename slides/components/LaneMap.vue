<!-- The map. axes: 0-2 axes drawn. lanes: lanes shown. muted: lanes and arrow in grey (context). arrow: ticket-to-workshop arrow. Lane points carry the lane icon. dots: [{ label, x, y, bad }] with x, y in 0..1; keep dots clear of the lane labels (lanes sit at x 0.14/0.86, y 0.18/0.84). -->
<script setup lang="ts">
const p = withDefaults(defineProps<{ axes?: number, lanes?: string[], muted?: boolean, arrow?: boolean, dots?: { label: string, x: number, y: number, bad?: boolean }[] }>(), { axes: 2, lanes: () => [], dots: () => [] })
const X0 = 150, X1 = 830, Y0 = 350, Y1 = 30
const px = (x: number) => X0 + x * (X1 - X0)
const py = (y: number) => Y0 - y * (Y0 - Y1)
const LANES: Record<string, { label: string, note: string, x: number, y: number, color: string, icon: string }> = {
  pairing: { label: 'Pairing', note: 'a person checks each step', x: 0.14, y: 0.84, color: '#543edc', icon: 'i-ph-users-bold' },
  ticket: { label: 'The ticket', note: 'little is checked', x: 0.86, y: 0.18, color: '#7b74b8', icon: 'i-ph-ticket-bold' },
  workshop: { label: 'The workshop', note: 'machines check each step', x: 0.86, y: 0.84, color: '#080635', icon: 'i-ph-factory-bold' },
}
const c = (k: string) => p.muted ? '#b4b2c6' : LANES[k].color
</script>

<template>
  <svg class="dg" viewBox="0 0 860 410">
    <defs>
      <marker id="arr-map" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635" /></marker>
      <marker id="arr-map-v" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc" /></marker>
      <marker id="arr-map-g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#b4b2c6" /></marker>
    </defs>
    <rect :x="X0" :y="Y1" :width="X1 - X0" :height="Y0 - Y1" fill="#f7f7fb" />
    <g v-if="axes >= 1">
      <path :d="`M${X0} ${Y0} H${X1 + 10}`" class="dg-line" marker-end="url(#arr-map)" />
      <text :x="(X0 + X1) / 2" :y="Y0 + 48" text-anchor="middle" style="font-size:17px;font-weight:700">How much does the agent do alone?</text>
      <text :x="X0" :y="Y0 + 22" style="font-size:15px;fill:#4a4868">Every step with me</text>
      <text :x="X1" :y="Y0 + 22" text-anchor="end" style="font-size:15px;fill:#4a4868">Ticket in, finished change out</text>
    </g>
    <g v-if="axes >= 2">
      <path :d="`M${X0} ${Y0} V${Y1 - 10}`" class="dg-line" marker-end="url(#arr-map)" />
      <text :transform="`translate(${X0 - 70} ${(Y0 + Y1) / 2}) rotate(-90)`" text-anchor="middle" style="font-size:17px;font-weight:700">How much is checked</text>
      <text :transform="`translate(${X0 - 50} ${(Y0 + Y1) / 2}) rotate(-90)`" text-anchor="middle" style="font-size:17px;font-weight:700">before it ships?</text>
      <text :transform="`translate(${X0 - 14} ${Y0}) rotate(-90)`" style="font-size:15px;fill:#4a4868">Someone notices later</text>
      <text :transform="`translate(${X0 - 14} ${Y1}) rotate(-90)`" text-anchor="end" style="font-size:15px;fill:#4a4868">Every step checked</text>
    </g>
    <g v-if="arrow">
      <path :d="`M${px(0.86)} ${py(0.18) - 62} V${py(0.84) + 64}`" :stroke="muted ? '#b4b2c6' : '#543edc'" stroke-width="2" stroke-dasharray="6 4" fill="none" :marker-end="muted ? 'url(#arr-map-g)' : 'url(#arr-map-v)'" />
      <text :x="px(0.86) - 12" :y="(py(0.18) - 62 + py(0.84) + 64) / 2 + 5" text-anchor="end" :style="`font-size:15px;font-weight:700;fill:${muted ? '#b4b2c6' : '#543edc'}`">add automatic checks</text>
    </g>
    <g v-for="k in lanes" :key="k">
      <circle :cx="px(LANES[k].x)" :cy="py(LANES[k].y)" r="16" :fill="c(k)" />
      <foreignObject :x="px(LANES[k].x) - 10" :y="py(LANES[k].y) - 10" width="20" height="20"><div :class="LANES[k].icon" style="width:20px;height:20px;color:#fff" /></foreignObject>
      <text :x="px(LANES[k].x)" :y="py(LANES[k].y) + (k === 'ticket' ? -44 : 34)" text-anchor="middle" :style="`font-size:17px;font-weight:700;fill:${c(k)}`">{{ LANES[k].label }}</text>
      <text :x="px(LANES[k].x)" :y="py(LANES[k].y) + (k === 'ticket' ? -26 : 52)" text-anchor="middle" :style="`font-size:13px;fill:${muted ? '#b4b2c6' : '#4a4868'}`">{{ LANES[k].note }}</text>
    </g>
    <g v-for="d in dots" :key="d.label">
      <circle :cx="px(d.x)" :cy="py(d.y)" r="10" :fill="d.bad ? '#fc6b51' : '#543edc'" stroke="#fff" stroke-width="2" />
      <text :x="px(d.x) + 16" :y="py(d.y) + 5" :style="`font-size:15px;font-weight:700;fill:${d.bad ? '#c4432c' : '#543edc'}`">{{ d.label }}</text>
    </g>
  </svg>
</template>
