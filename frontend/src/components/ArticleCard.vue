<script setup>
import { useLanguageStore } from '@/stores/language'
import { computed } from 'vue'

const langStore = useLanguageStore()

const props = defineProps({
  article: {
    type: Object,
    required: true,
  },
})

const detailLink = computed(() =>
  `/${langStore.current}/articles/${props.article.slug}`
)

const formattedDate = computed(() => langStore.formatDate(props.article.published_at))
const readingTimeLabel = computed(() => langStore.t('articles.readingTime'))
</script>

<template>
  <RouterLink :to="detailLink" class="block group py-6 border-b border-ink-200 dark:border-ink-800 last:border-b-0">
    <div class="flex items-baseline gap-3 text-xs font-mono text-ink-500 dark:text-ink-400 mb-2">
      <span v-if="formattedDate">{{ formattedDate }}</span>
      <span v-if="formattedDate && article.reading_time">·</span>
      <span v-if="article.reading_time">{{ article.reading_time }} {{ readingTimeLabel }}</span>
    </div>

    <h3 class="font-serif text-2xl font-semibold leading-tight mb-2 group-hover:text-accent transition-colors">
      {{ article.title }}
    </h3>

    <p v-if="article.excerpt" class="text-ink-700 dark:text-ink-300 leading-relaxed mb-3">
      {{ article.excerpt }}
    </p>

    <div v-if="article.tag_list?.length" class="flex flex-wrap gap-1.5">
      <span v-for="tag in article.tag_list" :key="tag" class="tag">
        {{ tag }}
      </span>
    </div>
  </RouterLink>
</template>
