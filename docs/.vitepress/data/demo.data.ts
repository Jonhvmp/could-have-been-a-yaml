// Everything the home page and the file browser show comes from here: the real example bases and the real tool.
import { execFileSync } from 'node:child_process'
import { readdirSync, readFileSync, statSync } from 'node:fs'
import { join, resolve, relative } from 'node:path'
import { fileURLToPath } from 'node:url'

const repo = resolve(fileURLToPath(import.meta.url), '../../../..')
const bases = { en: 'examples/demo', pt: 'examples/demo-pt' }
const call = 'meetings/2026/2026-03-03-quillmere-foods-discovery/transcript.md'

export interface Demo {
  transcript: { at: string; who: string; text: string }[]
  files: Record<string, string>
  ask: { command: string; output: string }[]
}
declare const data: Record<'en' | 'pt', Demo>
export { data }

const walk = (dir: string): string[] =>
  readdirSync(dir).flatMap((n) => (statSync(join(dir, n)).isDirectory() ? walk(join(dir, n)) : [join(dir, n)]))

export default {
  watch: ['../../../examples/**/*', '../../../tools/calls.py'],
  load() {
    return Object.fromEntries(
      Object.entries(bases).map(([lang, dir]) => {
        const root = join(repo, dir)
        const files = Object.fromEntries(
          walk(root)
            .map((f) => [relative(root, f).replaceAll('\\', '/'), readFileSync(f, 'utf8')])
            .filter(([f]) => !['README.md', 'config.yaml', 'index.yaml'].includes(f))
        )
        const transcript = [...files[call].matchAll(/^\[(\d+:\d+)\] ([^:]+): (.*)$/gm)].map(([, at, who, text]) => ({ at, who, text }))
        const ask = [['brief', 'ines'], ['open'], ['gaps']].map((args) => ({
          command: `calls.py ${args.join(' ')}`,
          output: execFileSync('python3', ['tools/calls.py', '--root', dir, ...args], { cwd: repo, encoding: 'utf8' }).trim()
        }))
        return [lang, { transcript, files, ask }]
      })
    )
  }
}
