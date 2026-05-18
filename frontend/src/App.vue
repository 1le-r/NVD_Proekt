<template>
  <div class="app-shell">
    <AppNav />
    <router-view v-slot="{ Component, route }">
      <transition name="page" mode="out-in">
        <component :is="Component" :key="route.path" />
      </transition>
    </router-view>
  </div>
</template>

<script setup>
import { onMounted } from 'vue'
import { useEventsStore } from '@/stores/events'
import AppNav from '@/components/AppNav.vue'

const store = useEventsStore()
onMounted(() => store.loadCache())
</script>

<style scoped>
.app-shell { display: flex; flex-direction: column; min-height: 100vh; }
</style>
