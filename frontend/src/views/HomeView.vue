<template>
  <div class="home">
    <!-- Sticky toolbar -->
    <div class="sticky-top">
      <StatsBar />
      <FilterBar />
      <CategoryBar v-if="store.events.length" />

      <!-- Sub-bar: result count + view toggle -->
      <div class="subbar" v-if="store.events.length">
        <span class="result-count">
          {{ store.filtered.length }}
          result{{ store.filtered.length !== 1 ? 's' : '' }}
          <span v-if="store.search || store.cityFilter || store.catFilter" class="filtered-label"> · filtered</span>
        </span>
        <div class="view-toggle">
          <button class="vbtn" :class="{ on: view === 'grid' }" @click="view = 'grid'" title="Grid view">⊞</button>
          <button class="vbtn" :class="{ on: view === 'list' }" @click="view = 'list'" title="List view">☰</button>
          <button class="vbtn" @click="exportCSV" title="Export CSV">↓</button>
        </div>
      </div>
    </div>

    <main class="main">
      <!-- Splash: no events -->
      <div class="splash" v-if="!store.events.length && !store.scraping">
        <div class="splash-icon">🎟️</div>
        <h2>No events loaded</h2>
        <p>Go to the Scraper page and run a scrape to fetch all events from mktickets.mk</p>
        <router-link to="/scrape" class="splash-btn">⚡ Go to scraper →</router-link>
      </div>

      <!-- Splash: scraping -->
      <div class="splash" v-else-if="store.scraping && !store.events.length">
        <div class="splash-icon spin">⚙️</div>
        <h2>Scraping events…</h2>
        <p>Fetching event pages and downloading images. This takes a few minutes.</p>
        <router-link to="/scrape" class="splash-btn-ghost">View live log →</router-link>
      </div>

      <!-- Grid -->
      <transition-group
        v-else-if="view === 'grid'"
        tag="div"
        class="grid"
        name="card-fade"
      >
        <EventCard
          v-for="(ev, i) in store.filtered"
          :key="ev.url"
          :event="ev"
          :index="store.events.indexOf(ev)"
        />
      </transition-group>

      <!-- List -->
      <div v-else-if="view === 'list'" class="list">
        <EventRow
          v-for="(ev, i) in store.filtered"
          :key="ev.url"
          :event="ev"
          :index="store.events.indexOf(ev)"
        />
      </div>

      <!-- No results -->
      <div class="no-results" v-if="store.events.length && !store.filtered.length">
        <div style="font-size:48px">🔍</div>
        <h3>No events match</h3>
        <p>Try changing the search or filters.</p>
        <button class="splash-btn-ghost" @click="store.resetFilters">Clear filters</button>
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useEventsStore } from '@/stores/events'
import StatsBar    from '@/components/StatsBar.vue'
import FilterBar   from '@/components/FilterBar.vue'
import CategoryBar from '@/components/CategoryBar.vue'
import EventCard   from '@/components/EventCard.vue'
import EventRow    from '@/components/EventRow.vue'

const store = useEventsStore()
const view  = ref('grid')

function exportCSV() {
  const h = ['Title','Date','Venue','City','Category','Price','Description','Image URL','URL']
  const rows = store.events.map(e =>
    [e.title,e.date,e.venue,e.city,e.category,e.price,e.description,e.imageUrl,e.url]
      .map(v => `"${(v||'').replace(/"/g,'""')}"`)
  )
  const csv = [h.join(','), ...rows.map(r=>r.join(','))].join('\n')
  const a = document.createElement('a')
  a.href = 'data:text/csv;charset=utf-8,' + encodeURIComponent(csv)
  a.download = 'mktickets-events.csv'
  a.click()
}
</script>

<style scoped>
.home { display: flex; flex-direction: column; flex: 1; }

.sticky-top {
  position: sticky; top: 62px; z-index: 100;
  background: var(--bg);
}

.subbar {
  display: flex; align-items: center;
  padding: 10px 28px;
  border-bottom: 1px solid var(--b1);
  background: var(--s1);
  gap: 12px;
}
.result-count { flex: 1; font-size: 13px; color: var(--muted); }
.filtered-label { color: var(--purple); }

.view-toggle { display: flex; gap: 4px; }
.vbtn {
  width: 34px; height: 34px; border-radius: var(--r-sm);
  border: 1px solid var(--b2); background: transparent;
  color: var(--text2); font-size: 15px; cursor: pointer;
  transition: all .15s; display: flex; align-items: center; justify-content: center;
  font-family: inherit;
}
.vbtn:hover { color: var(--purple); border-color: var(--purple); }
.vbtn.on { background: var(--purple); border-color: var(--purple); color: #fff; }

/* Grid */
.main { padding: 24px 28px; flex: 1; }

.grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(295px, 1fr));
  gap: 20px;
}

.card-fade-enter-active { transition: opacity .25s ease, transform .25s ease; }
.card-fade-enter-from   { opacity: 0; transform: translateY(12px); }

/* List */
.list { display: flex; flex-direction: column; gap: 10px; }

/* Splash */
.splash {
  display: flex; flex-direction: column; align-items: center;
  gap: 18px; padding: 90px 20px; text-align: center;
}
.splash-icon { font-size: 80px; line-height: 1; }
.splash h2 { font-family: var(--font-display); font-size: 28px; font-weight: 800; }
.splash p  { color: var(--text2); max-width: 420px; line-height: 1.7; }

.spin { animation: spin 2s linear infinite; display: inline-block; }
@keyframes spin { to { transform: rotate(360deg); } }

.splash-btn {
  display: inline-flex; align-items: center;
  padding: 11px 28px; border-radius: var(--r-sm);
  background: var(--purple); color: #fff;
  font-size: 15px; font-weight: 600;
  text-decoration: none; margin-top: 6px;
  box-shadow: 0 0 22px rgba(139,120,250,.35);
  transition: opacity .15s;
}
.splash-btn:hover { opacity: .85; }
.splash-btn-ghost {
  display: inline-flex; align-items: center;
  padding: 10px 24px; border-radius: var(--r-sm);
  border: 1px solid var(--b3); color: var(--text2);
  font-size: 14px; background: none; cursor: pointer;
  text-decoration: none; font-family: inherit;
  transition: border-color .15s, color .15s;
}
.splash-btn-ghost:hover { border-color: var(--purple); color: var(--purple); }

.no-results {
  display: flex; flex-direction: column; align-items: center;
  gap: 14px; padding: 70px 20px; text-align: center;
}
.no-results h3 { font-size: 20px; font-weight: 600; }
.no-results p  { color: var(--muted); }
</style>
