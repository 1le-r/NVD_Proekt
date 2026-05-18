<template>
  <router-link :to="`/event/${index}`" class="card">
    <!-- Image -->
    <div class="card-media">
      <img
        v-if="event.localImage"
        :src="event.localImage"
        :alt="event.title"
        loading="lazy"
        class="card-img"
        @error="imgError = true"
      />
      <div class="card-no-img" v-if="!event.localImage || imgError">🎟️</div>
      <div class="card-badge" :style="badgeStyle">
        {{ catEmoji(event.category) }} {{ event.category }}
      </div>
      <div class="card-price" v-if="event.price">{{ event.price }}</div>
    </div>

    <!-- Body -->
    <div class="card-body">
      <h3 class="card-title clamp2">{{ event.title }}</h3>
      <p class="card-desc clamp2" v-if="event.description">{{ event.description }}</p>

      <div class="card-chips">
        <span class="chip chip-city"  v-if="event.city">📍 {{ event.city }}</span>
        <span class="chip chip-date"  v-if="event.date">📅 {{ event.date }}</span>
        <span class="chip chip-venue" v-if="event.venue">🏛 {{ event.venue }}</span>
      </div>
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
const imgError = ref(false)

const badgeStyle = computed(() => {
  const c = color(props.event.category)
  return {
    background: c.bg,
    color: c.text,
    border: `1px solid ${c.border}`,
  }
})
</script>

<style scoped>
.card {
  display: flex; flex-direction: column;
  background: var(--s1);
  border: 1px solid var(--b1);
  border-radius: var(--r-lg);
  overflow: hidden;
  text-decoration: none;
  color: inherit;
  box-shadow: var(--shadow-card);
  transition: transform .22s ease, border-color .22s, box-shadow .22s;
  cursor: pointer;
}
.card:hover {
  transform: translateY(-5px);
  border-color: rgba(139,120,250,.38);
  box-shadow: var(--shadow-hover);
}

/* Media */
.card-media {
  position: relative;
  height: 200px; background: var(--s2); overflow: hidden; flex-shrink: 0;
}
.card-img {
  width: 100%; height: 100%; object-fit: cover;
  transition: transform .4s ease;
}
.card:hover .card-img { transform: scale(1.05); }
.card-no-img {
  width: 100%; height: 100%;
  display: flex; align-items: center; justify-content: center;
  font-size: 58px; color: var(--s4);
}

.card-badge {
  position: absolute; top: 12px; left: 12px;
  font-size: 11px; font-weight: 700;
  text-transform: uppercase; letter-spacing: .06em;
  padding: 4px 10px; border-radius: 20px;
  backdrop-filter: blur(8px);
}
.card-price {
  position: absolute; bottom: 12px; right: 12px;
  font-size: 13px; font-weight: 700;
  background: rgba(0,0,0,.65); color: var(--green);
  padding: 4px 10px; border-radius: 20px;
  backdrop-filter: blur(6px);
}

/* Body */
.card-body {
  padding: 18px; flex: 1;
  display: flex; flex-direction: column; gap: 10px;
}
.card-title {
  font-family: var(--font-display);
  font-size: 16px; font-weight: 700;
  line-height: 1.35; color: var(--text);
}
.card-desc { font-size: 13px; color: var(--text2); line-height: 1.55; }

.card-chips {
  display: flex; flex-wrap: wrap; gap: 6px;
  margin-top: auto; padding-top: 4px;
}
.chip {
  display: inline-flex; align-items: center; gap: 4px;
  font-size: 12px; padding: 3px 10px; border-radius: 20px; border: 1px solid;
}
.chip-city  { color: var(--blue);  border-color: rgba(96,165,250,.25);  background: rgba(96,165,250,.08); }
.chip-date  { color: var(--amber); border-color: rgba(251,191,36,.25);  background: rgba(251,191,36,.08); }
.chip-venue { color: var(--teal);  border-color: rgba(45,212,191,.22);  background: rgba(45,212,191,.07); }
</style>
