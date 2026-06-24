import axios from 'axios'
import { useLanguageStore } from '@/stores/language'

const apiClient = axios.create({
  baseURL: import.meta.env.VITE_API_URL || '/api',
  timeout: 10000,
  headers: { 'Content-Type': 'application/json' },
})

apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    if (import.meta.env.DEV) {
      console.error('API Error:', error.response?.data || error.message)
    }
    return Promise.reject(error)
  }
)

export function useApi() {
  const lang = useLanguageStore()

  const withLang = (params = {}) => ({
    ...params,
    lang: lang.current,
  })

  const getProfile = async () => {
    const { data } = await apiClient.get('/profile', { params: withLang() })
    return data
  }

  const listProjects = async () => {
    const { data } = await apiClient.get('/projects', { params: withLang() })
    return data
  }

  const getProject = async (slug) => {
    const { data } = await apiClient.get(`/projects/${slug}`, { params: withLang() })
    return data
  }

  const listArticles = async () => {
    const { data } = await apiClient.get('/articles', { params: withLang() })
    return data
  }

  const getArticle = async (slug) => {
    const { data } = await apiClient.get(`/articles/${slug}`, { params: withLang() })
    return data
  }

  return {
    getProfile,
    listProjects,
    getProject,
    listArticles,
    getArticle,
  }
}
