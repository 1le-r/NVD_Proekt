<template>
  <div class="catbar">
    <button
      class="pill"
      :class="{ active: store.catFilter === '' }"
      @click="store.catFilter = ''"
    >
      🎟️ All <span class="cnt">{{ store.events.length }}</span>
    </button>
    <button
      v-for="[name, count] in store.catCounts"
      :key="name"
      class="pill"
      :class="{ active: store.catFilter === name }"
      :style="store.catFilter === name ? activePillStyle(name) : {}"
      @click="store.catFilter = store.catFilter === name ? '' : name"
    >
      {{ emoji(name) }} {{ name }} <span class="cnt">{{ count }}</span>
    </button>
  </div>
</template>

<script setup>
import { useEventsStore } from '@/stores/events'
import { useCategory } from '@/composables/useCategory'

const store = useEventsStore()
const { emoji, color } = useCategory()

function activePillStyle(cat) {
  const c = color(cat)
  return { background: c.bg, color: c.text, borderColor: c.border }
}
</script>

<style scoped>
.catbar {
  display: flex; gap: 8px; overflow-x: auto;
  padding: 10px 28px;
  background: var(--s1); border-bottom: 1px solid var(--b1);
  scrollbar-width: none;
}
.catbar::-webkit-scrollbar { display: none; }

.pill {
  display: inline-flex; align-items: center; gap: 6px;
  padding: 5px 14px; border-radius: 20px;
  font-size: 13px; font-weight: 500; white-space: nowrap;
  border: 1px solid var(--b2);
  background: var(--s2); color: var(--text2);
  transition: all .15s; cursor: pointer; font-family: inherit;
}
.pill:hover { border-color: var(--purple); color: var(--purple); }
.pill.active { background: var(--s3); border-color: var(--purple); color: var(--purple); }

.cnt {
  font-size: 11px; font-weight: 700;
  background: var(--b2); padding: 1px 6px;
  border-radius: 10px;
}
</style>
