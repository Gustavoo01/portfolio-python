import { defineStore } from 'pinia'
import { ref, watch } from 'vue'

export const useThemeStore = defineStore('theme', () => {
  const STORAGE_KEY = 'portfolio-theme'

  const getInitialTheme = () => {
    const stored = localStorage.getItem(STORAGE_KEY)
    if (stored === 'light' || stored === 'dark') return stored

    if (window.matchMedia('(prefers-color-scheme: dark)').matches) {
      return 'dark'
    }
    return 'light'
  }

  const current = ref(getInitialTheme())

  const applyTheme = (theme) => {
    if (theme === 'dark') {
      document.body.classList.add('dark')
      document.documentElement.classList.add('dark')
    } else {
      document.body.classList.remove('dark')
      document.documentElement.classList.remove('dark')
    }
  }

  applyTheme(current.value)

  watch(current, (newTheme) => {
    applyTheme(newTheme)
    localStorage.setItem(STORAGE_KEY, newTheme)
  })

  const toggle = () => {
    current.value = current.value === 'light' ? 'dark' : 'light'
  }

  const setTheme = (theme) => {
    if (theme === 'light' || theme === 'dark') {
      current.value = theme
    }
  }

  return { current, toggle, setTheme }
})
