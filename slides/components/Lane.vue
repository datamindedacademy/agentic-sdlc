<!-- One lane label with its fixed icon and colour. Use everywhere a lane is named. -->
<script setup lang="ts">
defineProps<{ lane: 'ticket' | 'workshop' | 'pairing', who?: boolean }>()
const L = {
  ticket: { label: 'The ticket', name: 'Wout', icon: 'i-ph-ticket-bold', color: '#7b74b8' },
  workshop: { label: 'The workshop', name: 'Bram', icon: 'i-ph-factory-bold', color: '#080635' },
  pairing: { label: 'Pairing', name: 'You', icon: 'i-ph-users-bold', color: '#543edc' },
}
</script>

<template>
  <span class="inline-flex items-center gap-1.5 font-bold" :style="{ color: L[lane].color }">
    <span :class="L[lane].icon" />{{ L[lane].label }}<span v-if="who" class="font-normal opacity-80">· {{ L[lane].name }}</span>
  </span>
</template>
