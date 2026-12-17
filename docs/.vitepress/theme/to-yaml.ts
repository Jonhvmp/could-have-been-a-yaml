// Turns the page you are reading into valid YAML. Yes, really.
const plain = /^[A-Za-zÀ-ÿ][^:#{}[\],&*?|<>=!%@`"'\\\n]*[^\s:#{}[\],&*?|<>=!%@`"'\\]$/
const word = /^(true|false|null|yes|no|on|off|y|n)$/i
const scalar = (s: string) => (plain.test(s) && !word.test(s) ? s : JSON.stringify(s))
const clean = (el: Element) => {
  const copy = el.cloneNode(true) as Element
  copy.querySelectorAll('.header-anchor, .colon, button, .visually-hidden').forEach((n) => n.remove())
  return (copy.textContent ?? '').replace(/[\s\u200b]+/g, ' ').trim()
}
const pad = (n: number) => '  '.repeat(n)
const block = (text: string, depth: number) =>
  '|\n' + text.replace(/\s+$/, '').split('\n').map((l) => (l ? pad(depth) + l : '')).join('\n')

function list(el: Element, depth: number): string[] {
  return [...el.children].flatMap((li) => {
    const inner = [...li.children].filter((c) => /^(UL|OL)$/.test(c.tagName))
    const own = li.cloneNode(true) as Element
    own.querySelectorAll('ul, ol, div[class*=language-]').forEach((n) => n.remove())
    const codes = [...li.querySelectorAll('div[class*=language-] pre code')]
    const text = scalar(clean(own))
    if (!inner.length && !codes.length) return [`${pad(depth)}- ${text}`]
    return [`${pad(depth)}- ${text}:`, ...inner.flatMap((c) => list(c, depth + 2)), ...codes.map((c) => `${pad(depth + 2)}- ${block(c.textContent ?? '', depth + 3)}`)]
  })
}
function table(el: Element, depth: number): string[] {
  const heads = [...el.querySelectorAll('thead th')].map(clean)
  return [...el.querySelectorAll('tbody tr')].flatMap((tr) =>
    [...tr.children].map((td, i) => `${pad(depth)}${i ? '  ' : '- '}${scalar(heads[i] || `column ${i + 1}`)}: ${scalar(clean(td))}`))
}

export function toYaml(doc: Element, description?: string): string {
  const out: string[] = []
  const seen = new Map<string, number>()
  let depth = 1
  let open = false
  const push = (...lines: string[]) => {
    if (!open) { out.push('', `${pad(depth - 1)}text:`); open = true }
    out.push(...lines)
  }
  const visit = (el: Element) => {
    const tag = el.tagName
    if (tag === 'H1') {
      out.push(`title: ${scalar(clean(el))}`)
      if (description) out.push(`description: ${scalar(description)}`)
    } else if (/^H[2-4]$/.test(tag)) {
      let key = clean(el)
      const n = (seen.get(key) ?? 0) + 1
      seen.set(key, n)
      if (n > 1) key += ` (${n})`
      if (out.length && out[out.length - 1].endsWith(':') && open) out.push(`${pad(depth)}[]`)
      out.push('', `${scalar(key)}:`)
      depth = 1
      open = true
    } else if (tag === 'UL' || tag === 'OL') push(...list(el, depth))
    else if (tag === 'TABLE') push(...table(el, depth))
    else if (tag === 'P') { const s = clean(el); if (s) push(`${pad(depth)}- ${scalar(s)}`) }
    else if (tag === 'PRE') push(`${pad(depth)}- ${block(el.textContent ?? '', depth + 1)}`)
    else if (!el.matches('.no-yaml')) [...el.children].forEach(visit)
  }
  ;[...doc.children].forEach(visit)
  // A heading followed at once by another heading holds nothing: say so instead of leaving null.
  return out.map((l, i) => (/^\S.*:$/.test(l) && (i + 1 >= out.length || !out[i + 1]) ? `${l} []` : l)).join('\n').trim() + '\n'
}
