import { defineStore } from 'pinia'
import { ref, computed } from 'vue'

export const useEventsStore = defineStore('events', () => {
  const events    = ref([])
  const scraping  = ref(false)
  const log       = ref([])
  const lastFetch = ref(null)

  // ── filters
  const search   = ref('')
  const cityFilter = ref('')
  const catFilter  = ref('')
  const sortKey    = ref('date')

  // ── derived
  const cities = computed(() =>
    [...new Set(events.value.map(e => e.city).filter(Boolean))].sort()
  )

  const categories = computed(() =>
    [...new Set(events.value.map(e => e.category).filter(Boolean))].sort()
  )

  const catCounts = computed(() => {
    const m = {}
    events.value.forEach(e => {
      if (e.category) m[e.category] = (m[e.category] || 0) + 1
    })
    return Object.entries(m).sort((a, b) => b[1] - a[1])
  })

  const imgCount = computed(() => events.value.filter(e => e.localImage).length)

  const filtered = computed(() => {
    const q = search.value.toLowerCase().trim()
    let list = events.value.filter(e => {
      if (q && !['title','city','category','description','venue','date']
        .some(f => (e[f] || '').toLowerCase().includes(q))) return false
      if (cityFilter.value && e.city !== cityFilter.value) return false
      if (catFilter.value  && e.category !== catFilter.value) return false
      return true
    })

    const priceNum = e => parseFloat((e.price || '').replace(/[^\d.]/g, '')) || 0
    list = [...list].sort((a, b) => {
      switch (sortKey.value) {
        case 'date':       return (a.date || '').localeCompare(b.date || '')
        case 'date-desc':  return (b.date || '').localeCompare(a.date || '')
        case 'price':      return priceNum(a) - priceNum(b)
        case 'price-desc': return priceNum(b) - priceNum(a)
        case 'title':      return (a.title || '').localeCompare(b.title || '')
      }
      return 0
    })
    return list
  })

  // ── actions
  async function loadCache() {
    try {
      const d = await (await fetch('/api/status')).json()
      if (d.events?.length) {
        events.value = d.events
        lastFetch.value = Date.now()
      }
      if (d.scraping) scraping.value = true
    } catch {}
  }

  async function startScrape() {
    if (scraping.value) return
    scraping.value = true
    events.value = []
    log.value = []
    await fetch('/api/scrape', { method: 'POST' }).catch(() => {})
  }

  async function pollStatus() {
    try {
      const d = await (await fetch('/api/status')).json()
      if (d.events?.length) events.value = d.events
      if (!d.scraping) scraping.value = false
    } catch {}
  }

  async function pollLog() {
    try {
      const d = await (await fetch('/api/log')).json()
      log.value = d.log || []
    } catch {}
  }

  function resetFilters() {
    search.value = ''
    cityFilter.value = ''
    catFilter.value = ''
  }

  return {
    events, scraping, log, lastFetch,
    search, cityFilter, catFilter, sortKey,
    cities, categories, catCounts, imgCount, filtered,
    loadCache, startScrape, pollStatus, pollLog, resetFilters,
  }
})
