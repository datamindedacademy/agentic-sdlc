<!-- The hand-over checklist. show: rows filled in (0-4), the rest are empty grey slots. active: rows in violet. tone: colour of the other filled rows (grey | navy). rule: the line under the questions; reserve keeps its space before it shows. bare: the small version beside the field, each pill with a short form of its question under it. tag: a small violet tag after one row's question, e.g. { row: 2, text: 'invest here first' }. The risk pill is dashed: the one the field holds constant. Sizes are in em: set font-size on a wrapper to shrink it. -->
<script setup lang="ts">
const p = withDefaults(defineProps<{ show?: number, active?: number[], tone?: 'grey' | 'navy', rule?: boolean, reserve?: boolean, bare?: boolean, tag?: { row: number, text: string } }>(), { show: 0, active: () => [], tone: 'grey' })
const Q = [
  { q: 'Is the task clear enough to write down?', s: 'can you write it down?', pill: 'written down' },
  { q: 'Can a machine check done?', s: 'can a machine check done?', pill: 'checks' },
  { q: 'Is the check independent of whoever wrote the code?', s: 'is the check independent?', pill: 'checks' },
  { q: 'Is a mistake small and easy to undo?', s: 'small and easy to undo?', pill: 'risk' },
]
const color = (i: number) => p.active.includes(i + 1) ? '#543edc' : p.tone === 'navy' && i < p.show ? '#080635' : '#8a88a3'
</script>

<template>
  <div class="ck" :class="{ bare }">
    <div class="ck-h">Hand-over checklist</div>
    <div v-for="(r, i) in Q" :key="i" class="ck-row" :style="{ color: color(i) }">
      <span class="ck-n">Q{{ i + 1 }}</span>
      <template v-if="!bare">
        <span v-if="i < show" class="ck-q" :class="{ on: active.includes(i + 1) }">{{ r.q }}<span v-if="tag && tag.row === i + 1" class="ck-tag">{{ tag.text }}</span></span>
        <span v-else class="ck-slot" />
      </template>
      <span class="ck-pill" :class="{ risk: r.pill === 'risk' }" :style="{ opacity: i < show ? 1 : 0 }">{{ r.pill }}</span>
      <span v-if="bare" class="ck-s" :style="{ opacity: i < show ? 1 : 0 }">{{ r.s }}</span>
    </div>
    <div v-if="rule || reserve" class="ck-rule" :style="{ opacity: rule ? 1 : 0 }">More yeses: you can hand over more. A person still decides what ships.</div>
  </div>
</template>

<style scoped>
.ck { background: #fff; border: 1px solid var(--dm-lavender); border-radius: 8px; padding: 0.8em 1.1em 0.9em; }
.ck-h { font-family: ui-monospace, Menlo, monospace; font-size: 0.78em; letter-spacing: 0.14em; text-transform: uppercase; color: var(--dm-muted); margin-bottom: 0.3em; }
.ck-row { display: grid; grid-template-columns: 2.2em 1fr 8em; align-items: center; gap: 0.6em; padding: 0.5em 0; border-bottom: 1px solid var(--dm-lavender); min-height: 2.7em; transition: color 0.3s; }
.bare { padding: 0.8em 0.7em 0.9em; }
.bare .ck-row { grid-template-columns: 2.2em 1fr; gap: 0.15em 0.4em; padding: 0.45em 0; }
.ck-s { grid-column: 1 / -1; font-size: 0.85em; line-height: 1.25; transition: opacity 0.3s; }
.ck-n { font-family: ui-monospace, Menlo, monospace; font-size: 0.85em; font-weight: 700; }
.ck-q { font-size: 1.05em; line-height: 1.3; }
.ck-q.on { font-weight: 700; }
.ck-tag { margin-left: 0.7em; font-size: 0.75em; font-weight: 700; color: #fff; background: #543edc; border-radius: 999px; padding: 0.15em 0.65em; white-space: nowrap; vertical-align: 0.1em; }
.ck-slot { height: 0.9em; border-radius: 4px; background: var(--dm-surface); }
.ck-pill { justify-self: end; white-space: nowrap; font-family: ui-monospace, Menlo, monospace; font-size: 0.8em; letter-spacing: 0.04em; border: 1.5px solid currentColor; border-radius: 999px; padding: 0.1em 0.6em; transition: opacity 0.3s; }
.ck-pill.risk { border-style: dashed; }
.ck-rule { margin-top: 0.7em; padding-top: 0.6em; border-top: 2px solid var(--dm-purple); color: var(--dm-purple); font-weight: 700; font-size: 1.02em; line-height: 1.35; transition: opacity 0.3s; }
</style>
