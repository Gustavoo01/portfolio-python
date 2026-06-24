<script setup>
import { useLanguageStore } from '@/stores/language'

const langStore = useLanguageStore()

const props = defineProps({
  type: {
    type: String,
    default: 'loading',
    validator: (v) => ['loading', 'error', 'empty'].includes(v),
  },
  message: {
    type: String,
    default: '',
  },
})
</script>

<template>
  <div class="text-center py-16">
    <div v-if="type === 'loading'" class="text-ink-500 dark:text-ink-400 text-sm">
      {{ langStore.t('states.loading') }}
    </div>
    <div v-else-if="type === 'error'" class="text-red-600 dark:text-red-400 text-sm">
      {{ message || langStore.t('states.error') }}
    </div>
    <div v-else class="text-ink-500 dark:text-ink-400 text-sm">
      {{ message || langStore.t('states.empty') }}
    </div>
  </div>
</template>
