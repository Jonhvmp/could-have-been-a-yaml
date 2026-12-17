// Two quiet themes. Keys are ink, text is calm, comments step back. Color is kept for the marks.
const theme = (name: string, type: 'light' | 'dark', c: Record<string, string>) => ({
  name,
  type,
  colors: { 'editor.background': c.bg, 'editor.foreground': c.text },
  tokenColors: [
    { scope: ['entity.name.tag', 'support.type.property-name', 'keyword', 'storage', 'markup.heading', 'entity.name.section', 'entity.name.function', 'support.function'], settings: { foreground: c.key, fontStyle: 'bold' } },
    { scope: ['comment', 'punctuation.definition.comment'], settings: { foreground: c.quiet } },
    { scope: ['string', 'markup.inline.raw'], settings: { foreground: c.string } },
    { scope: ['constant', 'variable.other.constant'], settings: { foreground: c.value } },
    { scope: ['punctuation'], settings: { foreground: c.quiet } },
    { scope: ['markup.bold'], settings: { fontStyle: 'bold' } }
  ]
})
export const light = theme('ink', 'light', { bg: '#f3f5fb', text: '#2c3050', key: '#17192b', string: '#3a3f66', value: '#2f43c4', quiet: '#656b8c' }) as any
export const dark = theme('ink-dark', 'dark', { bg: '#1d2140', text: '#cfd5f2', key: '#ffffff', string: '#dfe4fa', value: '#9fc4ff', quiet: '#949cc8' }) as any
