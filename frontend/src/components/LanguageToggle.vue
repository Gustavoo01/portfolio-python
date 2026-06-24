<script setup>
import { useLanguageStore } from '@/stores/language'
import { useRouter, useRoute } from 'vue-router'
import { computed } from 'vue'

const langStore = useLanguageStore()
const router = useRouter()
const route = useRoute()

const isPt = computed(() => langStore.current === 'pt')

const switchLanguage = (newLang) => {
  if (newLang === langStore.current) return

  langStore.setLang(newLang)

  const currentPath = route.fullPath
  const pathWithoutLang = currentPath.replace(/^\/(pt|en)/, '')
  const newPath = `/${newLang}${pathWithoutLang}`

  router.push(newPath)
}
</script>

<template>
  <div class="flex items-center text-xs font-mono border border-ink-300 dark:border-ink-700 rounded-sm overflow-hidden"
    role="group" :aria-label="langStore.t('language.toggle')">
    <button @click="switchLanguage('pt')" type="button" class="px-2.5 py-1.5 transition-colors uppercase tracking-wider"
      :class="isPt
        ? 'bg-ink-900 text-black dark:bg-ink-100 dark:text-black'
        : 'text-ink-500 dark:text-ink-400 hover:text-black dark:hover:text-ink-100'
        " :aria-pressed="isPt">
      PT
    </button>
    <button @click="switchLanguage('en')" type="button"
      class="px-2.5 py-1.5 transition-colors uppercase tracking-wider border-l border-ink-300 dark:border-ink-700"
      :class="!isPt
        ? 'bg-ink-900 text-black dark:bg-ink-100 dark:text-black'
        : 'text-ink-500 dark:text-ink-400 hover:text-black dark:hover:text-ink-100'
        " :aria-pressed="!isPt">
      EN
    </button>
  </div>
</template>
