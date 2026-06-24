<script setup>
import { ref, onMounted, watch } from 'vue'
import { useApi } from '@/composables/useApi'
import { useLanguageStore } from '@/stores/language'
import ProjectCard from '@/components/ProjectCard.vue'
import StatusMessage from '@/components/StatusMessage.vue'

const projects = ref([])
const loading = ref(true)
const error = ref(null)

const { listProjects } = useApi()
const langStore = useLanguageStore()

const loadProjects = async () => {
  loading.value = true
  error.value = null
  try {
    projects.value = await listProjects()
  } catch (e) {
    error.value = e.message
  } finally {
    loading.value = false
  }
}

onMounted(loadProjects)
watch(() => langStore.current, loadProjects)
</script>

<template>
  <div class="container-narrow">
    <header class="mb-12">
      <h1 class="font-serif text-3xl md:text-4xl font-semibold mb-3">
        {{ langStore.t('projects.title') }}
      </h1>
      <p class="text-ink-600 dark:text-ink-400">
        {{ langStore.t('projects.subtitle') }}
      </p>
    </header>

    <StatusMessage v-if="loading" type="loading" />
    <StatusMessage v-else-if="error" type="error" :message="error" />
    <StatusMessage v-else-if="!projects.length" type="empty" :message="langStore.t('projects.empty')" />

    <div v-else class="grid gap-4 md:grid-cols-2">
      <ProjectCard v-for="project in projects" :key="project.id" :project="project" :featured="true" />
    </div>
  </div>
</template>
