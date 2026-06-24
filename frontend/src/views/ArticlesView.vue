<script setup>
import { ref, onMounted, watch } from 'vue'
import { useApi } from '@/composables/useApi'
import { useLanguageStore } from '@/stores/language'
import ArticleCard from '@/components/ArticleCard.vue'
import StatusMessage from '@/components/StatusMessage.vue'

const articles = ref([])
const loading = ref(true)
const error = ref(null)

const { listArticles } = useApi()
const langStore = useLanguageStore()

const loadArticles = async () => {
  loading.value = true
  error.value = null
  try {
    articles.value = await listArticles()
  } catch (e) {
    error.value = e.message
  } finally {
    loading.value = false
  }
}

onMounted(loadArticles)
watch(() => langStore.current, loadArticles)
</script>

<template>
  <div class="container-narrow">
    <header class="mb-12">
      <h1 class="font-serif text-3xl md:text-4xl font-semibold mb-3">
        {{ langStore.t('articles.title') }}
      </h1>
      <p class="text-ink-600 dark:text-ink-400">
        {{ langStore.t('articles.subtitle') }}
      </p>
    </header>

    <StatusMessage v-if="loading" type="loading" />
    <StatusMessage v-else-if="error" type="error" :message="error" />
    <StatusMessage v-else-if="!articles.length" type="empty" :message="langStore.t('articles.empty')" />

    <div v-else>
      <ArticleCard v-for="article in articles" :key="article.id" :article="article" />
    </div>
  </div>
</template>
