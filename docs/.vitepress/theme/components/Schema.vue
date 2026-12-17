<script setup lang="ts">
import { computed } from 'vue'
import { useData } from 'vitepress'
import { data } from '../../data/schema.data'

const { lang } = useData()
const t = computed(() => lang.value === 'pt-BR'
  ? { field: 'Campo', need: 'Precisa?', values: 'Valores aceitos', yes: 'sim', no: 'não', any: 'texto livre', where: 'Em',
      src: 'id de uma call, nome de uma nota, link https ou owner', people: 'ids de pessoas', org: 'ids de empresas', orgs: 'lista de org e role', project: 'ids de projetos',
      call: 'ids de calls', day: 'data, aaaa-mm-dd', id: 'letras minúsculas, números e hífens', facts: 'lista de fatos', research: 'ver research', decision: 'ids de decisões', list: 'lista de textos' }
  : { field: 'Field', need: 'Required?', values: 'Accepted values', yes: 'yes', no: 'no', any: 'free text', where: 'In',
      src: 'id of a call, name of a note, https link or owner', people: 'ids of people', org: 'ids of organizations', orgs: 'list of org and role', project: 'ids of projects',
      call: 'ids of calls', day: 'date, yyyy-mm-dd', id: 'lowercase letters, numbers and hyphens', facts: 'list of facts', research: 'see research', decision: 'ids of decisions', list: 'list of texts' })
const hints: Record<string, string> = {
  id: 'id', src: 'src', participants: 'people', mentioned: 'people', people: 'people', owner: 'people', to: 'people', by: 'people', projects: 'project', follows: 'call',
  date: 'day', updated: 'day', checked: 'day', due: 'day', until: 'day', facts: 'facts', terms: 'facts', research: 'research', replaces: 'decision',
  aliases: 'list', open_questions: 'list', how_to_talk: 'list', links: 'list', sources: 'list', not_found: 'list'
}
const hint = (table: string, field: string) => {
  if (field === 'organizations') return table === 'person' ? t.value.orgs : t.value.org
  if (table === 'project' && field === 'owner') return t.value.any
  return (t.value as Record<string, string>)[hints[field]] ?? t.value.any
}
const kind: Record<string, string> = { decision: 'ledger', commitment: 'ledger' }
</script>

<template>
  <section v-for="s in data" :key="s.name" class="schema">
    <h2 :id="s.name" tabindex="-1"><span class="mark" :data-kind="kind[s.name] ?? s.name">{{ s.name }}</span><a class="header-anchor" :href="`#${s.name}`" :aria-label="s.name"></a></h2>
    <p>{{ t.where }} <code>{{ s.where }}</code></p>
    <table>
      <thead><tr><th>{{ t.field }}</th><th>{{ t.need }}</th><th>{{ t.values }}</th></tr></thead>
      <tbody>
        <tr v-for="r in s.rows" :key="r.field">
          <td><code>{{ r.field }}</code></td>
          <td>{{ r.required ? t.yes : t.no }}</td>
          <td v-if="r.values.length"><template v-for="(v, i) in r.values" :key="v">{{ i ? ', ' : '' }}<code>{{ v }}</code></template></td>
          <td v-else>{{ hint(s.name, r.field) }}</td>
        </tr>
      </tbody>
    </table>
  </section>
</template>
