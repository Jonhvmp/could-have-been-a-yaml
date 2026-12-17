import { copyFileSync, mkdirSync, writeFileSync, readFileSync } from 'node:fs'
import { dirname, join } from 'node:path'
import { defineConfig, type DefaultTheme, type HeadConfig } from 'vitepress'
import { dark, light } from './shiki'

const base = '/could-have-been-a-yaml/'
const site = `https://jonhvmp.github.io${base}`
const repo = 'https://github.com/Jonhvmp/could-have-been-a-yaml'

type Outline = [section: string, title: string, items: [path: string, text: string][]][]

const en: Outline = [
  ['guide', 'Guide', [
    ['what-it-is', 'What it is'], ['get-started', 'Get started'], ['first-call', 'Your first call'], ['before', 'Before a call'],
    ['during', 'During a call'], ['after', 'After a call'], ['research', 'Research people'], ['explain', 'Explain it to someone']]],
  ['base', 'Base', [
    ['', 'How it is organized'], ['meetings', 'Calls'], ['people', 'People and companies'], ['projects', 'Projects'],
    ['ledger', 'Decisions and commitments'], ['facts', 'Facts and sources'], ['privacy', 'Privacy']]],
  ['tool', 'Tool', [['commands', 'Commands'], ['transcripts', 'Transcripts'], ['schema', 'Field reference'], ['check', 'What check says']]],
  ['agents', 'Agents', [['', 'Working with agents'], ['playbooks', 'Playbooks'], ['customize', 'Make it yours']]],
  ['help', 'Help', [['faq', 'Questions'], ['troubleshooting', 'Something is wrong'], ['contributing', 'Contribute']]]
]
const pt: Outline = [
  ['guide', 'Guia', [
    ['what-it-is', 'O que é'], ['get-started', 'Comece'], ['first-call', 'Sua primeira call'], ['before', 'Antes da call'],
    ['during', 'Durante a call'], ['after', 'Depois da call'], ['research', 'Pesquise as pessoas'], ['explain', 'Explique para alguém']]],
  ['base', 'Base', [
    ['', 'Como é organizada'], ['meetings', 'Calls'], ['people', 'Pessoas e empresas'], ['projects', 'Projetos'],
    ['ledger', 'Decisões e pendências'], ['facts', 'Fatos e fontes'], ['privacy', 'Privacidade']]],
  ['tool', 'Ferramenta', [['commands', 'Comandos'], ['transcripts', 'Transcrições'], ['schema', 'Lista de campos'], ['check', 'O que o check diz']]],
  ['agents', 'Agentes', [['', 'Como usar com agentes'], ['playbooks', 'Roteiros'], ['customize', 'Deixe do seu jeito']]],
  ['help', 'Ajuda', [['faq', 'Perguntas'], ['troubleshooting', 'Algo deu errado'], ['contributing', 'Contribua']]]
]

const sidebar = (outline: Outline, prefix: string): DefaultTheme.SidebarItem[] =>
  outline.map(([section, text, items]) => ({
    text,
    items: items.map(([path, label]) => ({ text: label, link: `${prefix}${section}/${path}` }))
  }))
const nav = (outline: Outline, prefix: string): DefaultTheme.NavItem[] =>
  outline.map(([section, text, items]) => ({ text, link: `${prefix}${section}/${items[0][0]}`, activeMatch: `^${prefix}${section}/` }))

export default defineConfig({
  base,
  title: 'could-have-been-a-yaml',
  cleanUrls: true,
  lastUpdated: true,
  srcExclude: ['README.md'],
  sitemap: { hostname: site },
  head: [
    ['link', { rel: 'icon', type: 'image/svg+xml', href: `${base}mark.svg` }],
    ['link', { rel: 'preload', as: 'font', type: 'font/woff2', crossorigin: '', href: `${base}fonts/recursive.woff2` }],
    ['meta', { name: 'theme-color', content: '#ffe84a' }],
    ['meta', { property: 'og:type', content: 'website' }],
    ['meta', { name: 'twitter:card', content: 'summary_large_image' }]
  ],
  transformHead({ pageData, title, description }) {
    const path = pageData.relativePath.replace(/(^|\/)index\.md$/, '$1').replace(/\.md$/, '')
    const isPt = path.startsWith('pt/') || path === 'pt'
    const bare = isPt ? path.replace(/^pt\/?/, '') : path
    const tags: HeadConfig[] = [
      ['link', { rel: 'canonical', href: site + path }],
      ['link', { rel: 'alternate', hreflang: 'en', href: site + bare }],
      ['link', { rel: 'alternate', hreflang: 'pt-BR', href: `${site}pt/${bare}` }],
      ['link', { rel: 'alternate', hreflang: 'x-default', href: site + bare }],
      ['meta', { property: 'og:title', content: title }],
      ['meta', { property: 'og:description', content: description }],
      ['meta', { property: 'og:url', content: site + path }],
      ['meta', { property: 'og:image', content: `${site}og${isPt ? '-pt' : ''}.png` }]
    ]
    return pageData.isNotFound ? [] : tags
  },
  markdown: {
    theme: { light, dark },
    config(md) {
      // Sections are keys: `## Start` reads `Start:`. The outline and the anchors do not see the colon.
      md.core.ruler.before('anchor', 'colon', ({ tokens, Token }) => {
        tokens.forEach((t, i) => {
          const inline = tokens[i + 1]
          if (t.type !== 'heading_open' || t.tag !== 'h2' || /[?!.:…]$/.test(inline.content)) return
          const colon = new Token('html_inline', '', 0)
          colon.content = '<span class="colon ignore-header" aria-hidden="true">:</span>'
          inline.children!.push(colon)
        })
      })
      // ```yaml [people/ines.yaml]  →  the name of the file above the block
      const fence = md.renderer.rules.fence!
      md.renderer.rules.fence = (tokens, i, ...rest) => {
        const name = tokens[i].info.match(/\[([^\]]+)\]/)?.[1]
        const html = fence(tokens, i, ...rest)
        return name ? `<div class="file"><div class="file-name" v-pre>${md.utils.escapeHtml(name)}</div>${html}</div>` : html
      }
    }
  },
  // Agents read too: every page is also plain Markdown, listed in llms.txt.
  buildEnd({ outDir, srcDir, pages }) {
    const lines: string[] = []
    for (const page of pages.sort()) {
      const out = join(outDir, page)
      mkdirSync(dirname(out), { recursive: true })
      copyFileSync(join(srcDir, page), out)
      const text = readFileSync(join(srcDir, page), 'utf8')
      const get = (k: string) => text.match(new RegExp(`^${k}: (.*)$`, 'm'))?.[1]
      if (!page.startsWith('pt/') && page !== 'index.md') lines.push(`- [${get('title')}](${site}${page}): ${get('description')}`)
    }
    writeFileSync(join(outDir, 'llms.txt'),
      `# could-have-been-a-yaml\n\n> A folder structure that lets an AI agent remember every call: people, companies, decisions and commitments, in plain Markdown and YAML.\n\nSource: ${repo}. The same pages in Brazilian Portuguese are under ${site}pt/.\n\n## Pages\n\n${lines.join('\n')}\n`)
  },
  themeConfig: {
    logo: '/mark.svg',
    externalLinkIcon: true,
    socialLinks: [{ icon: 'github', link: repo, ariaLabel: 'GitHub' }],
    search: {
      provider: 'local',
      options: {
        locales: {
          pt: {
            translations: {
              button: { buttonText: 'Buscar', buttonAriaLabel: 'Buscar' },
              modal: {
                displayDetails: 'Mostrar detalhes', resetButtonTitle: 'Limpar busca', backButtonTitle: 'Fechar busca', noResultsText: 'Nada encontrado para',
                footer: { selectText: 'abrir', selectKeyAriaLabel: 'enter', navigateText: 'navegar', navigateUpKeyAriaLabel: 'seta para cima',
                  navigateDownKeyAriaLabel: 'seta para baixo', closeText: 'fechar', closeKeyAriaLabel: 'esc' }
              }
            }
          }
        }
      }
    }
  },
  locales: {
    root: {
      label: 'English',
      lang: 'en',
      description: 'A folder that remembers your calls, so your AI agent can answer from them.',
      themeConfig: {
        nav: nav(en, '/'),
        sidebar: sidebar(en, '/'),
        editLink: { pattern: `${repo}/edit/main/docs/:path`, text: 'Fix this page' }
      }
    },
    pt: {
      label: 'Português',
      lang: 'pt-BR',
      description: 'Uma pasta que lembra das suas calls, para o seu agente de IA responder a partir delas.',
      themeConfig: {
        nav: nav(pt, '/pt/'),
        sidebar: sidebar(pt, '/pt/'),
        editLink: { pattern: `${repo}/edit/main/docs/:path`, text: 'Corrigir esta página' },
        outline: { label: 'Nesta página' },
        docFooter: { prev: 'Anterior', next: 'Próxima' },
        lastUpdated: { text: 'Atualizada em' },
        darkModeSwitchLabel: 'Tema',
        lightModeSwitchTitle: 'Mudar para o tema claro',
        darkModeSwitchTitle: 'Mudar para o tema escuro',
        sidebarMenuLabel: 'Páginas',
        returnToTopLabel: 'Voltar ao topo',
        langMenuLabel: 'Mudar idioma',
        skipToContentLabel: 'Pular para o conteúdo'
      }
    }
  }
})
