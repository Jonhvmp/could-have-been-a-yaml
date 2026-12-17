import { readFileSync } from 'node:fs'
import { fileURLToPath } from 'node:url'
import { parse } from 'yaml'

export interface Row { field: string; required: boolean; values: string[] }
export interface Table { name: string; where: string; rows: Row[] }
declare const data: Table[]
export { data }

const path = fileURLToPath(new URL('../../../schema/records.yaml', import.meta.url))

export default {
  watch: ['../../../schema/records.yaml'],
  load(): Table[] {
    const s = parse(readFileSync(path, 'utf8'))
    const table = (name: string, where: string, spec: any): Table => ({
      name,
      where,
      rows: [...spec.required.map((f: string) => [f, true]), ...(spec.optional ?? []).map((f: string) => [f, false])].map(
        ([field, required]) => ({ field, required, values: Array.isArray(spec[field]) ? spec[field] : [] })
      )
    })
    return [
      table('meeting', 'meetings/{yyyy}/{id}/meeting.md', s.records.meeting),
      table('person', 'people/{id}.yaml', s.records.person),
      table('organization', 'organizations/{id}.yaml', s.records.organization),
      table('project', 'projects/{id}.yaml', s.records.project),
      table('fact', 'facts, terms', s.fact),
      table('research', 'research', s.records.research),
      table('decision', 'ledger/decisions.yaml', s.ledger.decisions),
      table('commitment', 'ledger/commitments.yaml', s.ledger.commitments)
    ]
  }
}
