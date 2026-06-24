<script setup>
import { RouterLink, useRoute } from 'vue-router'
import { computed } from 'vue'
import { useLanguageStore } from '@/stores/language'
import ThemeToggle from './ThemeToggle.vue'
import LanguageToggle from './LanguageToggle.vue'

const route = useRoute()
const langStore = useLanguageStore()

const lang = computed(() => langStore.current)

const navLinks = computed(() => [
  { name: langStore.t('nav.home'), to: `/${lang.value}`, key: 'home' },
  { name: langStore.t('nav.projects'), to: `/${lang.value}/projects`, key: 'projects' },
  { name: langStore.t('nav.articles'), to: `/${lang.value}/articles`, key: 'articles' },
])

const isActive = (key) => {
  if (key === 'home') return route.name === 'home'
  if (key === 'projects') return ['projects', 'project-detail'].includes(route.name)
  if (key === 'articles') return ['articles', 'article-detail'].includes(route.name)
  return false
}
</script>

<template>
  <header class="sticky top-0 z-50 backdrop-blur-md border-b border-ink-200 dark:border-ink-800"
    :class="'bg-ink-50/85 dark:bg-ink-950/85'">
    <div class="container-wide flex items-center justify-between h-16 gap-4">
      <RouterLink :to="`/${lang}`"
        class="font-serif text-lg font-semibold tracking-tight text-black dark:text-ink-100 transition-colors shrink-0">
        Gustavo de Souza
      </RouterLink>

      <nav class="flex items-center gap-1 md:gap-2">
        <RouterLink v-for="link in navLinks" :key="link.key" :to="link.to"
          class="px-3 py-1.5 text-sm font-medium transition-colors" :class="isActive(link.key)
            ? 'text-black dark:text-ink-100'
            : 'text-ink-600 dark:text-ink-400 hover:text-black dark:hover:text-ink-100'
            ">
          {{ link.name }}
        </RouterLink>

        <div class="flex items-center gap-2 ml-2 pl-2 border-l border-ink-200 dark:border-ink-800">
          <LanguageToggle />
          <ThemeToggle />
        </div>
      </nav>
    </div>
  </header>
</template>
