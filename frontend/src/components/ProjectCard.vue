<script setup>
import { useLanguageStore } from '@/stores/language'
import { computed } from 'vue'

const langStore = useLanguageStore()

const props = defineProps({
  project: {
    type: Object,
    required: true,
  },
  featured: {
    type: Boolean,
    default: false,
  },
})

const detailLink = computed(() =>
  `/${langStore.current}/projects/${props.project.slug}`
)
</script>

<template>
  <RouterLink :to="detailLink" class="block card card-hover group">
    <div class="flex items-start justify-between gap-4 mb-3">
      <h3 class="font-serif text-xl font-semibold leading-tight group-hover:text-accent transition-colors">
        {{ project.title }}
      </h3>
      <span v-if="project.is_featured && featured" class="text-xs font-mono text-accent shrink-0 mt-1.5">
        ★
      </span>
    </div>

    <p class="text-ink-700 dark:text-ink-300 leading-relaxed mb-4 text-sm">
      {{ project.description }}
    </p>

    <div class="flex flex-wrap gap-1.5">
      <span v-for="tech in project.stack_list?.slice(0, 5)" :key="tech" class="tag">
        {{ tech }}
      </span>
      <span v-if="project.stack_list?.length > 5" class="tag opacity-60">
        +{{ project.stack_list.length - 5 }}
      </span>
    </div>
  </RouterLink>
</template>
