<template>
  <div class="statsbar" v-if="store.events.length">
    <div class="stat">
      <div class="val">{{ store.events.length }}</div>
      <div class="lbl">Total events</div>
    </div>
    <div class="stat">
      <div class="val">{{ store.filtered.length }}</div>
      <div class="lbl">Showing</div>
    </div>
    <div class="stat">
      <div class="val">{{ store.cities.length }}</div>
      <div class="lbl">Cities</div>
    </div>
    <div class="stat">
      <div class="val">{{ store.imgCount }}</div>
      <div class="lbl">Images</div>
    </div>
    <div class="stat">
      <div class="val">{{ maxPrice }}</div>
      <div class="lbl">Max price (ден)</div>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useEventsStore } from '@/stores/events'

const store = useEventsStore()

const maxPrice = computed(() => {
  const prices = store.events
    .map(e => parseFloat((e.price || '').replace(/[^\d.]/g, '')))
    .filter(n => !isNaN(n) && n > 0)
  return prices.length ? Math.max(...prices).toLocaleString() : '—'
})
</script>

<style scoped>
.statsbar {
  display: flex;
  background: var(--s1);
  border-bottom: 1px solid var(--b1);
}
.stat {
  flex: 1; padding: 14px 24px;
  border-right: 1px solid var(--b1);
  display: flex; flex-direction: column; gap: 3px;
}
.stat:last-child { border-right: none; }
.val {
  font-family: var(--font-display);
  font-size: 26px; font-weight: 800;
  line-height: 1; color: var(--purple);
  font-variant-numeric: tabular-nums;
}
.lbl {
  font-size: 11px; text-transform: uppercase;
  letter-spacing: .08em; color: var(--muted);
}
</style>
