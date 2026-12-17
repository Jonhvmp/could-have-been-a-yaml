<script setup lang="ts">
import { computed, nextTick, ref, watch } from 'vue'
import { useData, useRoute, withBase } from 'vitepress'
import { toYaml } from '../to-yaml'

const { page, lang, frontmatter } = useData()
const route = useRoute()
const t = computed(() => lang.value === 'pt-BR'
  ? { read: 'Ler como YAML', back: 'Voltar ao texto', copy: 'Copiar para o agente', copied: 'Copiado', failed: 'Não deu para copiar' }
  : { read: 'Read as YAML', back: 'Back to text', copy: 'Copy for your agent', copied: 'Copied', failed: 'Could not copy' })
const yaml = ref('')
const settled = ref(false)
const note = ref('')
watch(() => route.path, () => { yaml.value = ''; settled.value = false })
watch(yaml, (on) => document.documentElement.classList.toggle('reading-yaml', !!on))

const build = () => {
  const doc = document.querySelector('.vp-doc > div')
  return doc ? toYaml(doc, frontmatter.value.description) : ''
}
async function toggle() {
  settled.value = false
  yaml.value = yaml.value ? '' : build()
  if (!yaml.value) return
  await nextTick()
  requestAnimationFrame(() => requestAnimationFrame(() => (settled.value = true)))
}
async function copy() {
  try {
    let text = yaml.value
    if (!text) {
      const r = await fetch(withBase('/' + page.value.relativePath))
      text = r.ok && !r.headers.get('content-type')?.includes('javascript') ? await r.text() : build()
    }
    await navigator.clipboard.writeText(text)
    note.value = t.value.copied
  } catch {
    note.value = t.value.failed
  }
  setTimeout(() => (note.value = ''), 1800)
}
</script>

<template>
  <div class="page-tools">
    <button type="button" :aria-pressed="!!yaml" @click="toggle">{{ yaml ? t.back : t.read }}</button>
    <button type="button" @click="copy"><span aria-live="polite">{{ note || t.copy }}</span></button>
  </div>
  <pre v-if="yaml" class="as-yaml" :class="{ settled }" tabindex="0"><template v-for="(l, i) in yaml.split('\n')" :key="i"><span :class="{ key: /^\S.*:$/.test(l) }">{{ l }}</span>{{ '\n' }}</template></pre>
</template>
