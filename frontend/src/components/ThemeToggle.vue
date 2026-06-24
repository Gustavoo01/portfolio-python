<script setup>
import { useThemeStore } from '@/stores/theme'
import { useLanguageStore } from '@/stores/language'
import { computed } from 'vue'

const themeStore = useThemeStore()
const langStore = useLanguageStore()

const isDark = computed(() => themeStore.current === 'dark')
</script>

<template>
  <button @click="themeStore.toggle()" type="button"
    class="p-2 rounded-md text-ink-600 dark:text-ink-400 hover:text-black dark:hover:text-ink-100 transition-colors"
    :aria-label="isDark ? langStore.t('theme.toLight') : langStore.t('theme.toDark')">
    <svg v-if="isDark" xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none"
      stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
      <circle cx="12" cy="12" r="4" />
      <path
        d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41" />
    </svg>

    <svg v-else xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none"
      stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
      <path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z" />
    </svg>
  </button>
</template>
