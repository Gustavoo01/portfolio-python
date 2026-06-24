<script setup>
import { RouterLink } from 'vue-router'
import { useLanguageStore } from '@/stores/language'
import { computed } from 'vue'

const langStore = useLanguageStore()
const homeLink = computed(() => `/${langStore.current}`)
</script>

<template>
  <div class="container-narrow text-center py-20">
    <p class="font-mono text-sm text-accent mb-6 tracking-wider">404</p>
    <h1 class="font-serif text-3xl md:text-4xl font-semibold mb-4">
      {{ langStore.t('states.notFound') }}
    </h1>
    <p class="text-ink-600 dark:text-ink-400 mb-8">
      {{ langStore.t('states.notFoundDescription') }}
    </p>
    <RouterLink :to="homeLink" class="link-underline text-sm">
      ← {{ langStore.t('states.backHome') }}
    </RouterLink>
  </div>
</template>
