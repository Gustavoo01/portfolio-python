export const messages = {
  pt: {
    nav: {
      home: 'Início',
      projects: 'Projetos',
      articles: 'Artigos',
    },
    home: {
      featuredProjects: 'Projetos em destaque',
      seeAll: 'Ver todos',
    },
    projects: {
      title: 'Projetos',
      subtitle: 'Trabalhos pessoais e contribuições selecionadas.',
      empty: 'Nenhum projeto publicado ainda.',
      backToList: 'Todos os projetos',
      viewOnGithub: 'Ver no GitHub',
      liveDemo: 'Demo ao vivo',
    },
    articles: {
      title: 'Artigos',
      subtitle: 'Notas técnicas, reflexões e tutoriais.',
      empty: 'Nenhum artigo publicado ainda.',
      backToList: 'Todos os artigos',
      readingTime: 'min de leitura',
      fallbackNotice: 'Este artigo ainda não foi traduzido. Mostrando versão em inglês.',
    },
    contact: {
      github: 'GitHub',
      linkedin: 'LinkedIn',
      email: 'Email',
    },
    states: {
      loading: 'Carregando...',
      error: 'Algo deu errado.',
      empty: 'Nada por aqui ainda.',
      notFound: 'Página não encontrada',
      notFoundDescription: 'O caminho que você procurou não existe ou foi movido.',
      backHome: 'Voltar ao início',
    },
    theme: {
      toLight: 'Mudar para tema claro',
      toDark: 'Mudar para tema escuro',
    },
    language: {
      toggle: 'Idioma',
      pt: 'Português',
      en: 'English',
    },
    dateFormat: 'pt-BR',
  },
  en: {
    nav: {
      home: 'Home',
      projects: 'Projects',
      articles: 'Articles',
    },
    home: {
      featuredProjects: 'Featured projects',
      seeAll: 'View all',
    },
    projects: {
      title: 'Projects',
      subtitle: 'Personal work and selected contributions.',
      empty: 'No projects published yet.',
      backToList: 'All projects',
      viewOnGithub: 'View on GitHub',
      liveDemo: 'Live demo',
    },
    articles: {
      title: 'Articles',
      subtitle: 'Technical notes, reflections, and tutorials.',
      empty: 'No articles published yet.',
      backToList: 'All articles',
      readingTime: 'min read',
      fallbackNotice: 'This article has not been translated yet. Showing Portuguese version.',
    },
    contact: {
      github: 'GitHub',
      linkedin: 'LinkedIn',
      email: 'Email',
    },
    states: {
      loading: 'Loading...',
      error: 'Something went wrong.',
      empty: 'Nothing here yet.',
      notFound: 'Page not found',
      notFoundDescription: "The path you're looking for doesn't exist or has been moved.",
      backHome: 'Back to home',
    },
    theme: {
      toLight: 'Switch to light theme',
      toDark: 'Switch to dark theme',
    },
    language: {
      toggle: 'Language',
      pt: 'Português',
      en: 'English',
    },
    dateFormat: 'en-US',
  },
}

export function getMessage(lang, key) {
  const dict = messages[lang] || messages.pt
  const parts = key.split('.')
  let value = dict
  for (const part of parts) {
    value = value?.[part]
    if (value === undefined) return key
  }
  return value
}
