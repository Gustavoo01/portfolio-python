import { defineStore } from 'pinia'
import { ref, computed, watch } from 'vue'
import { messages, getMessage } from '@/i18n/messages'

export const useLanguageStore = defineStore('language', () => {
  const STORAGE_KEY = 'portfolio-language'
  const SUPPORTED = ['pt', 'en']

  const getInitialLang = () => {
    const stored = localStorage.getItem(STORAGE_KEY)
    if (SUPPORTED.includes(stored)) return stored

    const browserLang = navigator.language?.toLowerCase() || ''
    if (browserLang.startsWith('en')) return 'en'
    return 'pt'
  }

  const current = ref(getInitialLang())

  watch(current, (newLang) => {
    localStorage.setItem(STORAGE_KEY, newLang)
    document.documentElement.lang = newLang === 'en' ? 'en' : 'pt-BR'
  })

  document.documentElement.lang = current.value === 'en' ? 'en' : 'pt-BR'

  const setLang = (lang) => {
    if (SUPPORTED.includes(lang) && lang !== current.value) {
      current.value = lang
    }
  }

  const toggle = () => {
    current.value = current.value === 'pt' ? 'en' : 'pt'
  }

  const t = (key) => getMessage(current.value, key)

  const formatDate = (isoDate) => {
    if (!isoDate) return ''
    const date = new Date(isoDate)
    const locale = current.value === 'en' ? 'en-US' : 'pt-BR'
    return new Intl.DateTimeFormat(locale, {
      day: '2-digit',
      month: 'long',
      year: 'numeric',
    }).format(date)
  }

  return {
    current,
    supported: SUPPORTED,
    setLang,
    toggle,
    t,
    formatDate,
  }
})
