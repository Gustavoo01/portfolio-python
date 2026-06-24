import { createRouter, createWebHistory } from 'vue-router'
import { useLanguageStore } from '@/stores/language'
import { getMessage } from '@/i18n/messages'

const SUPPORTED_LANGS = ['pt', 'en']
const DEFAULT_LANG = 'pt'

const routes = [
  {
    path: '/',
    redirect: () => {
      const stored = localStorage.getItem('portfolio-language')
      const lang = SUPPORTED_LANGS.includes(stored) ? stored : DEFAULT_LANG
      return { path: `/${lang}` }
    },
  },
  {
    path: '/:lang(pt|en)',
    children: [
      {
        path: '',
        name: 'home',
        component: () => import('@/views/HomeView.vue'),
      },
      {
        path: 'projects',
        name: 'projects',
        component: () => import('@/views/ProjectsView.vue'),
      },
      {
        path: 'projects/:slug',
        name: 'project-detail',
        component: () => import('@/views/ProjectDetailView.vue'),
      },
      {
        path: 'articles',
        name: 'articles',
        component: () => import('@/views/ArticlesView.vue'),
      },
      {
        path: 'articles/:slug',
        name: 'article-detail',
        component: () => import('@/views/ArticleDetailView.vue'),
      },
    ],
  },
  {
    path: '/:pathMatch(.*)*',
    name: 'not-found',
    component: () => import('@/views/NotFoundView.vue'),
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
  scrollBehavior(to, from, savedPosition) {
    if (savedPosition) return savedPosition
    return { top: 0 }
  },
})

router.beforeEach((to, from, next) => {
  const langStore = useLanguageStore()
  const routeLang = to.params.lang

  if (routeLang && SUPPORTED_LANGS.includes(routeLang)) {
    langStore.setLang(routeLang)
  }

  next()
})

router.afterEach((to) => {
  const langStore = useLanguageStore()
  const lang = langStore.current
  const t = (key) => getMessage(lang, key)

  let pageTitle = 'Gustavo de Souza'
  const routeName = to.name

  if (routeName === 'projects') {
    pageTitle = `${t('projects.title')} · Gustavo de Souza`
  } else if (routeName === 'articles') {
    pageTitle = `${t('articles.title')} · Gustavo de Souza`
  } else if (routeName === 'project-detail') {
    pageTitle = `${t('projects.title')} · Gustavo de Souza`
  } else if (routeName === 'article-detail') {
    pageTitle = `${t('articles.title')} · Gustavo de Souza`
  } else if (routeName === 'not-found') {
    pageTitle = `${t('states.notFound')} · Gustavo de Souza`
  }

  document.title = pageTitle
})

export default router
