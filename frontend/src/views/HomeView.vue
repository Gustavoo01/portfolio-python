<script setup>
import { ref, onMounted, computed, watch } from 'vue'
import { useApi } from '@/composables/useApi'
import { useLanguageStore } from '@/stores/language'
import ProjectCard from '@/components/ProjectCard.vue'
import StatusMessage from '@/components/StatusMessage.vue'

const profile = ref(null)
const projects = ref([])
const loading = ref(true)
const error = ref(null)

const { getProfile, listProjects } = useApi()
const langStore = useLanguageStore()

const featuredProjects = computed(() =>
  projects.value.filter((p) => p.is_featured).slice(0, 3)
)

const projectsLink = computed(() => `/${langStore.current}/projects`)

const loadData = async () => {
  loading.value = true
  error.value = null
  try {
    const [profileData, projectsData] = await Promise.all([
      getProfile(),
      listProjects(),
    ])
    profile.value = profileData
    projects.value = projectsData
  } catch (e) {
    error.value = e.message
  } finally {
    loading.value = false
  }
}

onMounted(loadData)
watch(() => langStore.current, loadData)
</script>

<template>
  <div class="container-narrow">
    <StatusMessage v-if="loading" type="loading" />
    <StatusMessage v-else-if="error" type="error" :message="error" />

    <template v-else-if="profile">
      <section class="mb-20">
        <p class="text-sm font-mono text-accent mb-4 tracking-wider uppercase">
          {{ profile.location }}
        </p>
        <h1 class="font-serif text-4xl md:text-5xl font-semibold leading-tight mb-6">
          {{ profile.name }}
        </h1>
        <p class="text-xl md:text-2xl font-serif italic text-ink-600 dark:text-ink-400 mb-8">
          {{ profile.title }}
        </p>
        <p class="text-lg leading-relaxed text-ink-700 dark:text-ink-300 mb-8 whitespace-pre-line">
          {{ profile.bio }}
        </p>

        <div class="flex flex-wrap gap-4 text-sm">
          <a v-if="profile.github_url" :href="profile.github_url" target="_blank" rel="noopener noreferrer"
            class="link-underline">
            {{ langStore.t('contact.github') }} →
          </a>
          <a v-if="profile.linkedin_url" :href="profile.linkedin_url" target="_blank" rel="noopener noreferrer"
            class="link-underline">
            {{ langStore.t('contact.linkedin') }} →
          </a>
          <a v-if="profile.email" :href="`mailto:${profile.email}`" class="link-underline">
            {{ langStore.t('contact.email') }} →
          </a>
        </div>
      </section>

      <section v-if="featuredProjects.length" class="mb-20">
        <div class="flex items-baseline justify-between mb-8">
          <h2 class="font-serif text-2xl font-semibold">
            {{ langStore.t('home.featuredProjects') }}
          </h2>
          <RouterLink :to="projectsLink" class="text-sm link-underline">
            {{ langStore.t('home.seeAll') }} →
          </RouterLink>
        </div>

        <div class="grid gap-4 md:grid-cols-2">
          <ProjectCard v-for="project in featuredProjects" :key="project.id" :project="project" :featured="true" />
        </div>
      </section>
    </template>
  </div>
</template>
