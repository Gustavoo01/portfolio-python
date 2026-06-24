<script setup>
import { ref, onMounted, watch, computed } from 'vue'
import { useRoute, RouterLink } from 'vue-router'
import { useApi } from '@/composables/useApi'
import { useLanguageStore } from '@/stores/language'
import StatusMessage from '@/components/StatusMessage.vue'

const route = useRoute()
const article = ref(null)
const loading = ref(true)
const error = ref(null)

const { getArticle } = useApi()
const langStore = useLanguageStore()

const backLink = computed(() => `/${langStore.current}/articles`)
const formattedDate = computed(() => langStore.formatDate(article.value?.published_at))

const loadArticle = async (slug) => {
  loading.value = true
  error.value = null
  try {
    article.value = await getArticle(slug)
  } catch (e) {
    error.value = e.response?.status === 404 ? langStore.t('states.notFound') : e.message
  } finally {
    loading.value = false
  }
}

onMounted(() => loadArticle(route.params.slug))

watch(() => route.params.slug, (slug) => {
  if (slug) loadArticle(slug)
})

watch(() => langStore.current, () => {
  if (route.params.slug) loadArticle(route.params.slug)
})
</script>

<template>
  <article class="container-narrow">
    <StatusMessage v-if="loading" type="loading" />
    <StatusMessage v-else-if="error" type="error" :message="error" />

    <template v-else-if="article">
      <RouterLink :to="backLink"
        class="inline-block text-sm text-ink-500 dark:text-ink-400 hover:text-accent mb-8 transition-colors">
        ← {{ langStore.t('articles.backToList') }}
      </RouterLink>

      <div v-if="article.is_fallback"
        class="mb-6 px-4 py-3 border border-accent/30 bg-accent/5 text-sm text-ink-700 dark:text-ink-300 rounded-sm">
        {{ langStore.t('articles.fallbackNotice') }}
      </div>

      <header class="mb-10 pb-8 border-b border-ink-200 dark:border-ink-800">
        <div class="flex items-baseline gap-3 text-xs font-mono text-ink-500 dark:text-ink-400 mb-3">
          <span v-if="formattedDate">{{ formattedDate }}</span>
          <span v-if="formattedDate && article.reading_time">·</span>
          <span v-if="article.reading_time">
            {{ article.reading_time }} {{ langStore.t('articles.readingTime') }}
          </span>
        </div>

        <h1 class="font-serif text-3xl md:text-4xl font-semibold leading-tight mb-4">
          {{ article.title }}
        </h1>

        <p v-if="article.excerpt" class="text-lg font-serif italic text-ink-600 dark:text-ink-400 leading-relaxed mb-6">
          {{ article.excerpt }}
        </p>

        <div v-if="article.tag_list?.length" class="flex flex-wrap gap-1.5">
          <span v-for="tag in article.tag_list" :key="tag" class="tag">
            {{ tag }}
          </span>
        </div>
      </header>

      <div class="prose-article" v-html="article.content_html"></div>
    </template>
  </article>
</template>
