<script setup lang="ts">
import { computed, ref } from 'vue'
import { useData } from 'vitepress'
import { data } from '../../data/demo.data'
import { kindOf } from '../kinds'

const { lang } = useData()
const files = computed(() => data[lang.value === 'pt-BR' ? 'pt' : 'en'].files)
const label = computed(() => lang.value === 'pt-BR'
  ? { tree: 'Arquivos da base de exemplo', file: 'Conteúdo do arquivo' } : { tree: 'Files of the example base', file: 'File contents' })
const order = ['meetings', 'people', 'organizations', 'projects', 'ledger']
const groups = computed(() => order.map((folder) => ({
  folder,
  kind: kindOf(folder),
  items: Object.keys(files.value).filter((f) => f.startsWith(folder + '/')).map((path) => ({ path, name: path.split('/').slice(folder === 'meetings' ? 2 : 1).join('/') }))
})))
const current = ref('people/ines-duarte.yaml')
// Keys stand out, the source of each fact gets the mark: it is what makes a line worth trusting.
const lines = computed(() => files.value[current.value].trimEnd().split('\n').map((l) => {
  const m = l.match(/^(\s*(?:- )?)([\w-]+:)(.*)$/)
  return { head: m?.[1] ?? '', key: m?.[2] ?? '', rest: (m ? m[3] : l).split(/(src: (?:\[[^\]]*\]|[\w-]+))/) }
}))
</script>

<template>
  <div class="tree no-yaml">
    <div class="tree-list" role="group" :aria-label="label.tree">
      <div v-for="g in groups" :key="g.folder" class="tree-folder">
        <p><span class="mark" :data-kind="g.kind">{{ g.folder }}/</span></p>
        <button v-for="f in g.items" :key="f.path" type="button" :aria-pressed="f.path === current" :data-kind="g.kind" @click="current = f.path">{{ f.name }}</button>
      </div>
    </div>
    <div class="tree-file" :data-kind="kindOf(current)">
      <p class="tree-path">{{ current }}</p>
      <pre tabindex="0" role="region" :aria-label="label.file"><template v-for="(l, i) in lines" :key="current + i">{{ l.head }}<b v-if="l.key">{{ l.key }}</b><template v-for="(r, j) in l.rest" :key="j"><span v-if="j % 2" class="mark">{{ r }}</span><template v-else>{{ r }}</template></template>{{ '\n' }}</template></pre>
    </div>
  </div>
</template>
