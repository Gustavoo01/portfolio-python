<script setup>
import { ref, onMounted, watch } from 'vue'
import { useApi } from '@/composables/useApi'
import { useLanguageStore } from '@/stores/language'

const profile = ref(null)
const { getProfile } = useApi()
const langStore = useLanguageStore()

const loadProfile = async () => {
  try {
    profile.value = await getProfile()
  } catch (e) {
  }
}

onMounted(loadProfile)

watch(() => langStore.current, loadProfile)

const currentYear = new Date().getFullYear()
</script>

<template>
  <footer class="border-t border-ink-200 dark:border-ink-800 mt-20">
    <div class="container-wide py-10">
      <div class="flex flex-col md:flex-row md:justify-between md:items-center gap-4">
        <p class="text-sm text-ink-500 dark:text-ink-400">
          © {{ currentYear }} {{ profile?.name || 'Gustavo de Souza' }}
        </p>

        <div class="flex items-center gap-5 text-sm">
          <a v-if="profile?.github_url" :href="profile.github_url" target="_blank" rel="noopener noreferrer"
            class="link-underline text-ink-600 dark:text-ink-400">
            {{ langStore.t('contact.github') }}
          </a>
          <a v-if="profile?.linkedin_url" :href="profile.linkedin_url" target="_blank" rel="noopener noreferrer"
            class="link-underline text-ink-600 dark:text-ink-400">
            {{ langStore.t('contact.linkedin') }}
          </a>
          <a v-if="profile?.email" :href="`mailto:${profile.email}`"
            class="link-underline text-ink-600 dark:text-ink-400">
            {{ langStore.t('contact.email') }}
          </a>
        </div>
      </div>
    </div>
  </footer>
</template>
