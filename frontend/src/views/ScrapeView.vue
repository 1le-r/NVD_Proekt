<template>
  <div class="scrape-page">
    <div class="scrape-wrap">

      <!-- Header -->
      <div class="scrape-header">
        <h1 class="scrape-title">🕷️ Scraper</h1>
        <p class="scrape-sub">Fetch all events from mktickets.mk — images, dates, venues, and prices downloaded to your machine.</p>
      </div>

      <!-- Status card -->
      <div class="status-card">
        <div class="status-row">
          <div class="status-left">
            <div class="status-dot-wrap">
              <div class="sdot" :class="dotClass"></div>
            </div>
            <div>
              <div class="status-label">{{ statusLabel }}</div>
              <div class="status-sub">{{ statusSub }}</div>
            </div>
          </div>
          <button
            class="run-btn"
            :disabled="store.scraping"
            @click="handleScrape"
          >
            <span v-if="store.scraping">⏳ Scraping…</span>
            <span v-else>⚡ Run scraper</span>
          </button>
        </div>

        <!-- Progress bar -->
        <div class="prog-track" v-if="store.scraping">
          <div class="prog-fill" :style="{ width: progPct + '%' }"></div>
        </div>

        <!-- Mini stats -->
        <div class="mini-stats" v-if="store.events.length">
          <div class="mstat"><span class="mval">{{ store.events.length }}</span><span class="mlbl">Events</span></div>
          <div class="mstat"><span class="mval">{{ store.imgCount }}</span><span class="mlbl">Images</span></div>
          <div class="mstat"><span class="mval">{{ store.cities.length }}</span><span class="mlbl">Cities</span></div>
          <div class="mstat"><span class="mval">{{ store.categories.length }}</span><span class="mlbl">Categories</span></div>
        </div>
      </div>

      <!-- Log -->
      <div class="log-card">
        <div class="log-header">
          <span class="log-title">Scrape log</span>
          <span class="log-count">{{ store.log.length }} lines</span>
          <span class="live-badge" v-if="store.scraping">● LIVE</span>
        </div>
        <div class="log-body" ref="logEl">
          <div class="log-empty" v-if="!store.log.length">
            No log output yet. Run the scraper to begin.
          </div>
          <div
            v-for="(line, i) in store.log"
            :key="i"
            class="log-line"
            :class="lineClass(line)"
          >{{ line }}</div>
        </div>
      </div>

      <!-- Instructions
      <div class="instructions">
        <h3 class="instr-title">How to set up</h3>
        <div class="steps">
          <div class="step">
            <div class="step-num">1</div>
            <div class="step-body">
              <div class="step-label">Install Python dependencies</div>
              <code class="code-block">pip install -r backend/requirements.txt</code>
            </div>
          </div>
          <div class="step">
            <div class="step-num">2</div>
            <div class="step-body">
              <div class="step-label">Start the Python API server</div>
              <code class="code-block">python backend/server.py</code>
            </div>
          </div>
          <div class="step">
            <div class="step-num">3</div>
            <div class="step-body">
              <div class="step-label">Start the Vue frontend</div>
              <code class="code-block">cd frontend && npm install && npm run dev</code>
            </div>
          </div>
          <div class="step">
            <div class="step-num">4</div>
            <div class="step-body">
              <div class="step-label">Run the scraper</div>
              <div class="step-desc">Click "Run scraper" above — events and images download automatically</div>
            </div>
          </div>
        </div>
      </div>

      -->

    </div>
  </div>
</template>

<script setup>
import { ref, computed, watch, onUnmounted, nextTick } from 'vue'
import { useEventsStore } from '@/stores/events'

const store  = useEventsStore()
const logEl  = ref(null)
const progPct = ref(0)

const dotClass = computed(() => ({
  idle:    !store.scraping && !store.events.length,
  active:  store.scraping,
  ready:   !store.scraping && store.events.length > 0,
}))

const statusLabel = computed(() => {
  if (store.scraping) return 'Scraping in progress…'
  if (store.events.length) return 'Ready — events loaded'
  return 'Idle'
})

const statusSub = computed(() => {
  if (store.scraping) return `${store.events.length} events found so far`
  if (store.events.length) return `${store.events.length} events · ${store.imgCount} images downloaded`
  return 'Click "Run scraper" to start fetching events'
})

async function handleScrape() {
  progPct.value = 5
  await store.startScrape()
}

// Poll while scraping
let timer = null
watch(() => store.scraping, (val) => {
  if (val) {
    progPct.value = 8
    timer = setInterval(async () => {
      await store.pollStatus()
      await store.pollLog()
      progPct.value = Math.min(92, 10 + store.events.length * 1.8)
      await nextTick()
      if (logEl.value) logEl.value.scrollTop = logEl.value.scrollHeight
    }, 1800)
  } else {
    clearInterval(timer)
    progPct.value = store.events.length ? 100 : 0
    setTimeout(() => { progPct.value = 0 }, 1000)
  }
})

onUnmounted(() => clearInterval(timer))

function lineClass(line) {
  if (line.includes('✓') || line.includes('Done') || line.includes('saved') || line.includes('cached')) return 'ok'
  if (line.includes('Error') || line.includes('fail') || line.includes('error')) return 'err'
  if (line.includes('img') || line.includes('Image') || line.includes('image')) return 'info'
  return ''
}
</script>

<style scoped>
.scrape-page { padding: 40px 28px; }
.scrape-wrap { max-width: 820px; margin: 0 auto; display: flex; flex-direction: column; gap: 24px; }

.scrape-header { }
.scrape-title {
  font-family: var(--font-display);
  font-size: 32px; font-weight: 800; margin-bottom: 8px;
}
.scrape-sub { color: var(--text2); font-size: 15px; line-height: 1.65; }

/* Status card */
.status-card {
  background: var(--s1); border: 1px solid var(--b2);
  border-radius: var(--r-lg); padding: 24px;
  display: flex; flex-direction: column; gap: 20px;
}
.status-row {
  display: flex; align-items: center; justify-content: space-between; gap: 20px;
}
.status-left { display: flex; align-items: center; gap: 16px; }
.status-dot-wrap {
  width: 44px; height: 44px; border-radius: 50%;
  background: var(--s2); border: 1px solid var(--b2);
  display: flex; align-items: center; justify-content: center; flex-shrink: 0;
}
.sdot { width: 14px; height: 14px; border-radius: 50%; background: var(--muted); transition: background .3s; }
.sdot.idle   { background: var(--muted); }
.sdot.active { background: var(--purple); animation: sdot-pulse 1.2s ease-in-out infinite; }
.sdot.ready  { background: var(--green); }
@keyframes sdot-pulse { 0%,100%{opacity:1;transform:scale(1)} 50%{opacity:.3;transform:scale(.8)} }

.status-label { font-size: 15px; font-weight: 600; }
.status-sub   { font-size: 13px; color: var(--text2); margin-top: 2px; }

.run-btn {
  padding: 12px 28px; border-radius: var(--r-sm);
  background: var(--purple); border: none;
  color: #fff; font-size: 15px; font-weight: 600;
  cursor: pointer; white-space: nowrap;
  box-shadow: 0 0 22px rgba(139,120,250,.35);
  transition: opacity .15s;
}
.run-btn:hover:not(:disabled) { opacity: .85; }
.run-btn:disabled { opacity: .45; cursor: not-allowed; }

.prog-track {
  height: 4px; background: var(--s3); border-radius: 2px; overflow: hidden;
}
.prog-fill {
  height: 100%;
  background: linear-gradient(90deg, var(--purpd), var(--purple), var(--pink));
  border-radius: 2px;
  transition: width .5s cubic-bezier(.4,0,.2,1);
}

.mini-stats { display: flex; gap: 0; border-top: 1px solid var(--b1); padding-top: 16px; }
.mstat {
  flex: 1; display: flex; flex-direction: column; gap: 3px;
  border-right: 1px solid var(--b1); padding: 0 16px;
}
.mstat:first-child { padding-left: 0; }
.mstat:last-child  { border-right: none; }
.mval { font-family: var(--font-display); font-size: 22px; font-weight: 800; color: var(--purple); }
.mlbl { font-size: 11px; text-transform: uppercase; letter-spacing: .08em; color: var(--muted); }

/* Log */
.log-card {
  background: #06060f; border: 1px solid var(--b2);
  border-radius: var(--r-lg); overflow: hidden;
}
.log-header {
  display: flex; align-items: center; gap: 10px;
  padding: 12px 18px; border-bottom: 1px solid var(--b1);
  font-size: 13px;
}
.log-title { font-weight: 600; flex: 1; }
.log-count { color: var(--muted); }
.live-badge { color: var(--red); font-size: 12px; font-weight: 700; animation: sdot-pulse 1.2s infinite; }

.log-body {
  height: 340px; overflow-y: auto;
  padding: 12px 18px;
  font-family: 'Courier New', Consolas, monospace;
  font-size: 12px; line-height: 1.75; color: var(--muted);
}
.log-empty { color: var(--s5); font-style: italic; }
.log-line { word-break: break-all; }
.log-line.ok   { color: var(--green); }
.log-line.err  { color: var(--red); }
.log-line.info { color: var(--blue); }

/* Instructions */
.instructions {
  background: var(--s1); border: 1px solid var(--b2);
  border-radius: var(--r-lg); padding: 24px;
}
.instr-title {
  font-family: var(--font-display);
  font-size: 16px; font-weight: 700; margin-bottom: 20px;
}
.steps { display: flex; flex-direction: column; gap: 16px; }
.step { display: flex; gap: 16px; align-items: flex-start; }
.step-num {
  width: 30px; height: 30px; border-radius: 50%; flex-shrink: 0;
  background: var(--purple); color: #fff;
  display: flex; align-items: center; justify-content: center;
  font-size: 13px; font-weight: 700;
}
.step-body { flex: 1; padding-top: 4px; }
.step-label { font-size: 14px; font-weight: 600; margin-bottom: 6px; }
.step-desc  { font-size: 13px; color: var(--text2); }
.code-block {
  display: block; padding: 10px 14px;
  background: var(--s2); border: 1px solid var(--b2);
  border-radius: var(--r-sm);
  font-size: 13px; color: var(--purple);
  font-family: 'Courier New', Consolas, monospace;
}
</style>
