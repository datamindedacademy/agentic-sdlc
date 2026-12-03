<!-- The checkpoint routine as terminal 1 (styled like the setup slide, 49): one command per line, your part as a grey comment.
  review: adds a highlighted last line for triaging REVIEW.md (checkpoint 3). -->
<script setup lang="ts">
defineProps<{ review?: boolean }>()
const rows = [
  ['/new', 'fresh session'],
  ['@explain-the-code', 'answer all 3'],
  ['@grill-with-docs', 'decide, it gets recorded'],
  ['@implement', 'read the diff'],
  ['@retro', 'keep or drop each'],
]
</script>

<template>
  <div class="rt">
    <div class="rt-h">1 · agent</div>
    <div class="rt-b">
      <div v-for="[c, y] in rows" :key="c" class="rt-r"><span class="rt-p">&gt; </span><span class="rt-c">{{ c }}</span><span class="rt-y"># {{ y }}</span></div>
      <div v-if="review" class="rt-r rt-hl"><span class="rt-p">&gt; </span><span class="rt-c">@fresh-review</span><span class="rt-y"># probe, then triage REVIEW.md</span></div>
    </div>
  </div>
</template>

<style scoped>
.rt { border-radius: 8px; overflow: hidden; background: #080635; font-family: ui-monospace, Menlo, monospace; }
.rt-h { background: #1d1a4d; color: #fff; font-size: 0.8rem; padding: 0.35rem 0.9rem; }
.rt-b { padding: 0.6rem 0.9rem 0.7rem; font-size: 1rem; line-height: 1.75; color: #fff; }
.rt-r { display: flex; white-space: pre; padding: 0 0.4rem; margin: 0 -0.4rem; }
.rt-p { color: #8a88a3; }
.rt-c { width: 11.5rem; }
.rt-y { color: #b3a7f2; }
.rt-hl { background: #543edc; border-radius: 4px; }
.rt-hl .rt-y { color: #fff; }
</style>
