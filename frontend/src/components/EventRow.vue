<template>
  <router-link :to="`/event/${index}`" class="row">
    <div class="row-media">
      <img v-if="event.localImage && !imgErr" :src="event.localImage" :alt="event.title" @error="imgErr=true" />
      <span v-else class="row-no-img">🎟️</span>
    </div>
    <div class="row-info">
      <div class="row-cat" :style="catStyle">{{ catEmoji(event.category) }} {{ event.category }}</div>
      <div class="row-title truncate">{{ event.title }}</div>
      <div class="row-meta">
        <span v-if="event.city">📍 {{ event.city }}</span>
        <span v-if="event.date">📅 {{ event.date }}</span>
        <span v-if="event.venue">🏛 {{ event.venue }}</span>
      </div>
    </div>
    <div class="row-right">
      <span class="row-price" v-if="event.price">{{ event.price }}</span>
      <span class="row-arrow">→</span>
    </div>
  </router-link>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useCategory } from '@/composables/useCategory'

const props = defineProps({
  event: { type: Object, required: true },
  index: { type: Number, required: true },
})

const { emoji: catEmoji, color } = useCategory()
const imgErr = ref(false)
const catStyle = computed(() => {
  const c = color(props.event.category)
  return { color: c.text }
})
</script>

<style scoped>
.row {
  display: flex; align-items: center; gap: 16px;
  padding: 13px 18px;
  background: var(--s1);
  border: 1px solid var(--b1);
  border-radius: var(--r-md);
  text-decoration: none; color: inherit;
  transition: border-color .15s, transform .15s, box-shadow .15s;
}
.row:hover {
  border-color: rgba(139,120,250,.35);
  transform: translateX(4px);
  box-shadow: 0 4px 20px rgba(0,0,0,.35);
}
.row-media {
  width: 82px; height: 58px; border-radius: 8px;
  background: var(--s2); overflow: hidden; flex-shrink: 0;
  display: flex; align-items: center; justify-content: center;
}
.row-media img { width: 100%; height: 100%; object-fit: cover; }
.row-no-img { font-size: 26px; color: var(--s4); }

.row-info { flex: 1; min-width: 0; }
.row-cat  { font-size: 11px; font-weight: 700; text-transform: uppercase; letter-spacing: .06em; margin-bottom: 3px; }
.row-title { font-size: 14px; font-weight: 600; }
.row-meta  { font-size: 12px; color: var(--muted); display: flex; gap: 12px; flex-wrap: wrap; margin-top: 4px; }

.row-right { display: flex; flex-direction: column; align-items: flex-end; gap: 6px; flex-shrink: 0; }
.row-price { font-size: 14px; font-weight: 700; color: var(--green); white-space: nowrap; }
.row-arrow { font-size: 16px; color: var(--purple); }
</style>
