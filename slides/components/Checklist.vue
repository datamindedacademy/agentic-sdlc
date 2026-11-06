<!-- The hand-over checklist. show: rows filled in (0-4). active: rows in violet. tone: colour of other filled rows. -->
<script setup lang="ts">
const p = withDefaults(defineProps<{ show?: number, active?: number[], tone?: 'grey' | 'navy', ticks?: boolean, rule?: boolean }>(), { show: 0, active: () => [], tone: 'grey' })
const Q = [
  'Is the task clear enough to write down?',
  'Can a machine check done?',
  'Is the check independent of whoever wrote the code?',
  'How bad if it goes wrong, and can we undo it?',
]
const color = (i: number) => p.active.includes(i + 1) ? '#543edc' : p.tone === 'navy' ? '#080635' : '#8a88a3'
</script>

<template>
  <div class="ck">
    <div class="ck-h">Hand-over checklist</div>
    <div v-for="(q, i) in Q" :key="i" class="ck-row" :class="{ empty: i >= show }" :style="{ color: color(i) }">
      <span class="ck-n">Q{{ i + 1 }}</span>
      <span v-if="i < show" class="ck-q" :class="{ on: p.active.includes(i + 1) }">{{ q }}</span>
      <span v-else class="ck-slot" />
      <span v-if="ticks && i < show" class="i-ph-check-bold ck-tick" />
    </div>
    <div v-if="rule" class="ck-rule">Four yeses: the workshop can take it. A person still reviews before it ships.</div>
  </div>
</template>

<style scoped>
.ck { background: #fff; border: 1px solid var(--dm-lavender); border-radius: 8px; padding: 0.8rem 1.1rem 0.9rem; }
.ck-h { font-family: ui-monospace, Menlo, monospace; font-size: 11px; letter-spacing: 0.14em; text-transform: uppercase; color: var(--dm-muted); margin-bottom: 0.3rem; }
.ck-row { display: grid; grid-template-columns: 2.2rem 1fr 1.4rem; align-items: center; gap: 0.6rem; padding: 0.5rem 0; border-bottom: 1px solid var(--dm-lavender); min-height: 2.6rem; transition: color 0.3s; }
.ck-n { font-family: ui-monospace, Menlo, monospace; font-size: 0.85rem; font-weight: 700; }
.ck-q { font-size: 1.05rem; line-height: 1.3; }
.ck-q.on { font-weight: 700; }
.ck-slot { height: 0.9rem; border-radius: 4px; background: var(--dm-surface); }
.ck-tick { color: var(--dm-green); font-size: 1.2rem; }
.ck-rule { margin-top: 0.7rem; padding-top: 0.6rem; border-top: 2px solid var(--dm-purple); color: var(--dm-purple); font-weight: 700; font-size: 1.02rem; line-height: 1.35; }
</style>
