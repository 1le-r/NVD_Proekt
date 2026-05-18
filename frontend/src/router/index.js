import { createRouter, createWebHistory } from 'vue-router'
import HomeView   from '@/views/HomeView.vue'
import EventView  from '@/views/EventView.vue'
import ScrapeView from '@/views/ScrapeView.vue'

export default createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/',        name: 'home',   component: HomeView   },
    { path: '/event/:index', name: 'event', component: EventView },
    { path: '/scrape',  name: 'scrape', component: ScrapeView },
  ],
  scrollBehavior: () => ({ top: 0 }),
})
