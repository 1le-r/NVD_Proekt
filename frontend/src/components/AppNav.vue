<template>
  <nav class="nav">
    <router-link to="/" class="nav-logo">
      <span class="logo-mark">🎟️</span>
      <span class="logo-text">123<span class="logo-accent">Tickets</span></span>
    </router-link>

    <div class="nav-links">
      <router-link to="/"       class="nav-link">Events</router-link>
      <router-link to="/scrape" class="nav-link">
        <span class="scrape-dot" :class="{ active: store.scraping }"></span>
        Scraper
      </router-link>
    </div>

    <div class="nav-end">
      <span class="event-count" v-if="store.events.length">
        {{ store.events.length }} events
      </span>
      <router-link to="/scrape" class="nav-btn" :class="{ pulsing: store.scraping }">
        {{ store.scraping ? '⏳ Scraping…' : '⚡ Scrape' }}
      </router-link>
    </div>
  </nav>
</template>

<script setup>
import { useEventsStore } from '@/stores/events'
const store = useEventsStore()
</script>

<style scoped>
.nav {
  position: sticky; top: 0; z-index: 200;
  height: 62px;
  display: flex; align-items: center; gap: 24px;
  padding: 0 28px;
  background: rgba(8,8,16,.85);
  backdrop-filter: blur(20px) saturate(1.4);
  border-bottom: 1px solid var(--b1);
}

.nav-logo {
  display: flex; align-items: center; gap: 10px;
  text-decoration: none;
}
.logo-mark {
  width: 34px; height: 34px; border-radius: 9px;
  background: linear-gradient(135deg, var(--purpd), var(--purple));
  display: flex; align-items: center; justify-content: center;
  font-size: 17px;
  box-shadow: 0 4px 14px rgba(139,120,250,.4);
  flex-shrink: 0;
}
.logo-text {
  font-family: var(--font-display);
  font-size: 18px; font-weight: 800;
  letter-spacing: -.4px;
}
.logo-accent { color: var(--purple); }

.nav-links {
  display: flex; gap: 4px; flex: 1;
}
.nav-link {
  display: flex; align-items: center; gap: 6px;
  padding: 6px 14px; border-radius: var(--r-sm);
  font-size: 14px; font-weight: 500;
  color: var(--text2);
  transition: color .15s, background .15s;
  text-decoration: none;
}
.nav-link:hover { color: var(--text); background: var(--b1); }
.nav-link.router-link-active { color: var(--text); background: var(--b2); }

.scrape-dot {
  width: 7px; height: 7px; border-radius: 50%;
  background: var(--muted);
  transition: background .3s;
}
.scrape-dot.active {
  background: var(--purple);
  animation: blink 1.2s ease-in-out infinite;
}
@keyframes blink { 0%,100%{opacity:1} 50%{opacity:.3} }

.nav-end {
  display: flex; align-items: center; gap: 12px;
}
.event-count {
  font-size: 13px; color: var(--muted);
}
.nav-btn {
  display: inline-flex; align-items: center;
  padding: 7px 16px; border-radius: var(--r-sm);
  background: var(--purple);
  color: #fff; font-size: 13px; font-weight: 600;
  text-decoration: none;
  box-shadow: 0 0 18px rgba(139,120,250,.3);
  transition: opacity .15s, box-shadow .15s;
}
.nav-btn:hover { opacity: .88; box-shadow: 0 0 26px rgba(139,120,250,.45); }
.nav-btn.pulsing { animation: pulse-btn 1.4s ease-in-out infinite; }
@keyframes pulse-btn { 0%,100%{opacity:1} 50%{opacity:.6} }
</style>
