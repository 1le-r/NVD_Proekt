<template>
  <div class="event-page" v-if="event">
    <!-- Hero -->
    <div class="hero">
      <div class="hero-bg" :style="event.localImage ? `background-image:url(${event.localImage})` : ''"></div>
      <div class="hero-overlay"></div>
      <div class="hero-content">
        <router-link to="/" class="back-btn">← Back to events</router-link>
        <div class="hero-badge" :style="badgeStyle">
          {{ catEmoji(event.category) }} {{ event.category }}
        </div>
        <h1 class="hero-title">{{ event.title }}</h1>
        <div class="hero-chips">
          <span class="hchip" v-if="event.date">📅 {{ event.date }}</span>
          <span class="hchip" v-if="event.city">📍 {{ event.city }}</span>
          <span class="hchip" v-if="event.venue">🏛 {{ event.venue }}</span>
          <span class="hchip price" v-if="event.price">🎫 {{ event.price }}</span>
        </div>
      </div>
    </div>

    <!-- Body -->
    <div class="body-wrap">
      <div class="body-main">
        <!-- Image (full) -->
        <div class="full-img-wrap" v-if="event.localImage">
          <img :src="event.localImage" :alt="event.title" class="full-img" />
        </div>

        <!-- Description -->
        <div class="section" v-if="event.description">
          <h2 class="section-title">About</h2>
          <p class="desc-text">{{ event.description }}</p>
        </div>
      </div>

      <!-- Sidebar -->
      <aside class="sidebar">
        <div class="info-card">
          <h3 class="info-card-title">Event details</h3>
          <div class="info-row" v-if="event.date">
            <span class="info-label">📅 Date</span>
            <span class="info-value">{{ event.date }}</span>
          </div>
          <div class="info-row" v-if="event.city">
            <span class="info-label">📍 City</span>
            <span class="info-value">{{ event.city }}</span>
          </div>
          <div class="info-row" v-if="event.venue">
            <span class="info-label">🏛 Venue</span>
            <span class="info-value">{{ event.venue }}</span>
          </div>
          <div class="info-row" v-if="event.category">
            <span class="info-label">🏷 Category</span>
            <span class="info-value">{{ event.category }}</span>
          </div>
          <div class="info-row" v-if="event.price">
            <span class="info-label">🎫 Price</span>
            <span class="info-value price-val">{{ event.price }}</span>
          </div>

          <a :href="event.url" target="_blank" rel="noopener" class="buy-btn">
            Buy tickets on MKTickets →
          </a>
        </div>

        <!-- Related events (same category) -->
        <div class="related" v-if="related.length">
          <h3 class="related-title">More {{ event.category }}</h3>
          <div class="related-list">
            <router-link
              v-for="(ev, i) in related"
              :key="ev.url"
              :to="`/event/${store.events.indexOf(ev)}`"
              class="related-row"
            >
              <div class="related-thumb">
                <img v-if="ev.localImage" :src="ev.localImage" :alt="ev.title" />
                <span v-else>🎟️</span>
              </div>
              <div class="related-info">
                <div class="related-ttl">{{ ev.title }}</div>
                <div class="related-date" v-if="ev.date">{{ ev.date }}</div>
              </div>
            </router-link>
          </div>
        </div>
      </aside>
    </div>
  </div>

  <div class="not-found" v-else>
    <p>Event not found.</p>
    <router-link to="/">← Back</router-link>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import { useEventsStore } from '@/stores/events'
import { useCategory } from '@/composables/useCategory'

const route  = useRoute()
const store  = useEventsStore()
const { emoji: catEmoji, color } = useCategory()

const event = computed(() => store.events[Number(route.params.index)])

const badgeStyle = computed(() => {
  if (!event.value) return {}
  const c = color(event.value.category)
  return { background: c.bg, color: c.text, border: `1px solid ${c.border}` }
})

const related = computed(() => {
  if (!event.value) return []
  return store.events
    .filter(e => e.url !== event.value.url && e.category === event.value.category)
    .slice(0, 4)
})
</script>

<style scoped>
/* Hero */
.hero {
  position: relative; height: 420px; overflow: hidden;
  display: flex; align-items: flex-end;
}
.hero-bg {
  position: absolute; inset: 0;
  background: var(--s2) center/cover no-repeat;
  filter: blur(3px) brightness(.55);
  transform: scale(1.05);
}
.hero-overlay {
  position: absolute; inset: 0;
  background: linear-gradient(to top, rgba(8,8,16,.95) 0%, rgba(8,8,16,.4) 60%, transparent 100%);
}
.hero-content {
  position: relative; z-index: 1;
  padding: 36px 40px;
  display: flex; flex-direction: column; gap: 14px;
  max-width: 860px;
}
.back-btn {
  display: inline-flex; align-items: center;
  font-size: 13px; color: rgba(255,255,255,.65);
  transition: color .15s; text-decoration: none; width: fit-content;
}
.back-btn:hover { color: #fff; }
.hero-badge {
  display: inline-flex; width: fit-content;
  font-size: 12px; font-weight: 700; text-transform: uppercase; letter-spacing: .07em;
  padding: 5px 12px; border-radius: 20px;
}
.hero-title {
  font-family: var(--font-display);
  font-size: clamp(22px, 4vw, 36px);
  font-weight: 800; line-height: 1.2;
}
.hero-chips { display: flex; flex-wrap: wrap; gap: 8px; }
.hchip {
  display: inline-flex; align-items: center; gap: 5px;
  font-size: 13px; padding: 4px 12px; border-radius: 20px;
  background: rgba(255,255,255,.1); border: 1px solid rgba(255,255,255,.15);
  backdrop-filter: blur(6px);
}
.hchip.price { color: var(--green); border-color: rgba(52,211,153,.35); background: rgba(52,211,153,.1); font-weight: 700; }

/* Body layout */
.body-wrap {
  display: grid;
  grid-template-columns: 1fr 340px;
  gap: 32px;
  padding: 36px 40px;
  max-width: 1200px;
  margin: 0 auto;
  width: 100%;
}
@media (max-width: 820px) {
  .body-wrap { grid-template-columns: 1fr; }
}

.full-img-wrap {
  border-radius: var(--r-lg); overflow: hidden;
  margin-bottom: 28px;
  box-shadow: var(--shadow-card);
}
.full-img { width: 100%; max-height: 420px; object-fit: cover; }

.section { margin-bottom: 28px; }
.section-title {
  font-family: var(--font-display);
  font-size: 18px; font-weight: 700;
  margin-bottom: 12px; color: var(--text);
}
.desc-text { color: var(--text2); line-height: 1.75; font-size: 15px; }

/* Sidebar */
.info-card {
  background: var(--s1); border: 1px solid var(--b2);
  border-radius: var(--r-lg); padding: 22px;
  display: flex; flex-direction: column; gap: 0;
  margin-bottom: 24px;
}
.info-card-title {
  font-family: var(--font-display);
  font-size: 15px; font-weight: 700;
  margin-bottom: 16px; color: var(--text);
}
.info-row {
  display: flex; justify-content: space-between; align-items: baseline;
  padding: 10px 0; border-bottom: 1px solid var(--b1);
  gap: 12px;
}
.info-row:last-of-type { border-bottom: none; }
.info-label { font-size: 13px; color: var(--muted); white-space: nowrap; }
.info-value { font-size: 14px; font-weight: 500; text-align: right; }
.price-val  { color: var(--green); font-size: 16px; font-weight: 700; }

.buy-btn {
  display: flex; align-items: center; justify-content: center;
  margin-top: 20px; padding: 13px;
  border-radius: var(--r-sm);
  background: var(--purple); color: #fff;
  font-size: 14px; font-weight: 600;
  text-decoration: none;
  box-shadow: 0 0 22px rgba(139,120,250,.35);
  transition: opacity .15s;
}
.buy-btn:hover { opacity: .85; }

/* Related */
.related-title {
  font-family: var(--font-display);
  font-size: 15px; font-weight: 700;
  margin-bottom: 12px;
}
.related-list { display: flex; flex-direction: column; gap: 10px; }
.related-row {
  display: flex; gap: 12px; align-items: center;
  padding: 10px; border-radius: var(--r-md);
  background: var(--s1); border: 1px solid var(--b1);
  text-decoration: none; color: inherit;
  transition: border-color .15s, transform .15s;
}
.related-row:hover { border-color: rgba(139,120,250,.3); transform: translateX(3px); }
.related-thumb {
  width: 58px; height: 42px; border-radius: 6px;
  background: var(--s2); overflow: hidden; flex-shrink: 0;
  display: flex; align-items: center; justify-content: center;
  font-size: 18px;
}
.related-thumb img { width: 100%; height: 100%; object-fit: cover; }
.related-ttl  { font-size: 13px; font-weight: 600; line-height: 1.3; }
.related-date { font-size: 11px; color: var(--muted); margin-top: 3px; }

.not-found {
  padding: 60px; text-align: center; display: flex;
  flex-direction: column; gap: 14px; align-items: center;
}
</style>
