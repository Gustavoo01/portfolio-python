<script setup>
import { ref, onMounted, watch, computed } from 'vue'
import { useRoute, RouterLink } from 'vue-router'
import { useApi } from '@/composables/useApi'
import { useLanguageStore } from '@/stores/language'
import StatusMessage from '@/components/StatusMessage.vue'

const route = useRoute()
const project = ref(null)
const loading = ref(true)
const error = ref(null)

const { getProject } = useApi()
const langStore = useLanguageStore()

const backLink = computed(() => `/${langStore.current}/projects`)

const loadProject = async (slug) => {
  loading.value = true
  error.value = null
  try {
    project.value = await getProject(slug)
  } catch (e) {
    error.value = e.response?.status === 404 ? langStore.t('states.notFound') : e.message
  } finally {
    loading.value = false
  }
}

onMounted(() => loadProject(route.params.slug))

watch(() => route.params.slug, (slug) => {
  if (slug) loadProject(slug)
})

watch(() => langStore.current, () => {
  if (route.params.slug) loadProject(route.params.slug)
})
</script>

<template>
  <article class="container-narrow">
    <StatusMessage v-if="loading" type="loading" />
    <StatusMessage v-else-if="error" type="error" :message="error" />

    <template v-else-if="project">
      <RouterLink :to="backLink"
        class="inline-block text-sm text-ink-500 dark:text-ink-400 hover:text-accent mb-8 transition-colors">
        ← {{ langStore.t('projects.backToList') }}
      </RouterLink>

      <header class="mb-10">
        <h1 class="font-serif text-3xl md:text-4xl font-semibold leading-tight mb-4">
          {{ project.title }}
        </h1>
        <p class="text-lg text-ink-600 dark:text-ink-400 leading-relaxed">
          {{ project.description }}
        </p>
      </header>

      <div class="flex flex-wrap gap-1.5 mb-8">
        <span v-for="tech in project.stack_list" :key="tech" class="tag">
          {{ tech }}
        </span>
      </div>

      <div class="flex gap-4 mb-12 text-sm">
        <a v-if="project.github_url" :href="project.github_url" target="_blank" rel="noopener noreferrer"
          class="link-underline">
          {{ langStore.t('projects.viewOnGithub') }} →
        </a>
        <a v-if="project.demo_url" :href="project.demo_url" target="_blank" rel="noopener noreferrer"
          class="link-underline">
          {{ langStore.t('projects.liveDemo') }} →
        </a>
      </div>

      <div v-if="project.image_list?.length" class="space-y-4 mb-12">
        <img v-for="(image, i) in project.image_list" :key="i" :src="image" :alt="`${project.title} - ${i + 1}`"
          class="w-full border border-ink-200 dark:border-ink-800 rounded-sm" />
      </div>

      <div v-if="project.long_description" class="prose-article whitespace-pre-line">
        {{ project.long_description }}
      </div>
    </template>
  </article>
</template>
