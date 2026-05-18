<template>
  <div class="filterbar">
    <!-- Search -->
    <div class="search-wrap">
      <span class="search-icon">🔍</span>
      <input
        class="search-input"
        type="text"
        placeholder="Search events, artists, cities…"
        :value="store.search"
        @input="store.search = $event.target.value"
      />
      <button v-if="store.search" class="search-clear" @click="store.search = ''">✕</button>
    </div>

    <!-- City -->
    <select class="filter-select" :value="store.cityFilter" @change="store.cityFilter = $event.target.value">
      <option value="">All cities</option>
      <option v-for="c in store.cities" :key="c" :value="c">{{ c }}</option>
    </select>

    <!-- Sort -->
    <select class="filter-select" :value="store.sortKey" @change="store.sortKey = $event.target.value">
      <option value="date">📅 Date ↑</option>
      <option value="date-desc">📅 Date ↓</option>
      <option value="price">💰 Price ↑</option>
      <option value="price-desc">💰 Price ↓</option>
      <option value="title">🔤 A – Z</option>
    </select>

    <!-- Clear -->
    <button v-if="hasFilters" class="clear-btn" @click="store.resetFilters">Clear</button>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useEventsStore } from '@/stores/events'

const store = useEventsStore()
const hasFilters = computed(() => store.search || store.cityFilter || store.catFilter)
</script>

<style scoped>
.filterbar {
  display: flex; align-items: center; gap: 10px; flex-wrap: wrap;
  padding: 14px 28px;
  background: var(--s1);
  border-bottom: 1px solid var(--b1);
}

.search-wrap {
  position: relative; flex: 1; min-width: 220px;
}
.search-icon {
  position: absolute; left: 12px; top: 50%; transform: translateY(-50%);
  font-size: 15px; pointer-events: none;
}
.search-input {
  width: 100%; height: 40px;
  background: var(--s2); border: 1px solid var(--b2);
  border-radius: var(--r-sm);
  color: var(--text); font-size: 14px;
  padding: 0 36px;
  outline: none;
  transition: border-color .15s, box-shadow .15s;
}
.search-input::placeholder { color: var(--muted); }
.search-input:focus {
  border-color: var(--purple);
  box-shadow: 0 0 0 3px rgba(139,120,250,.12);
}
.search-clear {
  position: absolute; right: 10px; top: 50%; transform: translateY(-50%);
  background: none; border: none; color: var(--muted);
  font-size: 13px; cursor: pointer; padding: 2px 4px;
  transition: color .15s;
}
.search-clear:hover { color: var(--text); }

.filter-select {
  height: 40px; padding: 0 12px;
  background: var(--s2); border: 1px solid var(--b2);
  border-radius: var(--r-sm);
  color: var(--text); font-size: 14px;
  cursor: pointer; outline: none; min-width: 140px;
  transition: border-color .15s;
}
.filter-select:focus { border-color: var(--purple); }

.clear-btn {
  height: 40px; padding: 0 16px;
  border-radius: var(--r-sm);
  background: transparent; border: 1px solid var(--b3);
  color: var(--text2); font-size: 14px;
  transition: background .15s, border-color .15s;
}
.clear-btn:hover { background: var(--b1); border-color: var(--b4); }
</style>
