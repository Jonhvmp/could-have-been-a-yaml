// The only meaning color has here: which kind of record a thing is.
export type Kind = 'meeting' | 'person' | 'organization' | 'project' | 'ledger'
const folders: Record<string, Kind> = { meetings: 'meeting', people: 'person', organizations: 'organization', projects: 'project', ledger: 'ledger' }
export const kindOf = (path: string): Kind => folders[path.split('/')[0]] ?? 'meeting'
