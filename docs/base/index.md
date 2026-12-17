---
title: How the base is organized
description: Five kinds of record, one folder each, linked by name.
---

# How the base is organized

Five kinds of record. Each has one folder and one job.

<Tree />

| Folder | Holds | Answers |
|---|---|---|
| [`meetings/`](/base/meetings) | one folder per call: summary and transcript | what happened |
| [`people/`](/base/people) | one file per person | who they are |
| [`organizations/`](/base/people#organizations) | one file per company or community | what it is |
| [`projects/`](/base/projects) | one file per product, deal, engagement or partnership | where it stands |
| [`ledger/`](/base/ledger) | decisions and commitments from all calls | what holds, what is owed |

And around them:

| Path | Holds |
|---|---|
| `AGENTS.md` | where every agent starts |
| `PROTOCOL.md` | the rules for writing |
| `index.yaml` | a generated map of everything. Never edit it |
| `notes/` | texts that join several calls |
| `playbooks/` | how to help in a call |
| `schema/records.yaml` | fields and values the tool accepts |
| `templates/` | the empty files `new` copies |
| `inbox/` | raw material waiting to be filed |
| `archive/` | records you retired |

## How records point to each other

By `id`. A call lists who was there, a person lists their company, a project lists its people, a promise names its owner. The tool follows those names and puts the page together.

```yaml
participants: [ines-duarte, sam-rivera]   # files in people/
organizations: [quillmere-foods]          # file in organizations/
projects: [quillmere-invoices]            # file in projects/
```

A name that points to nothing is an error, and `check` tells you.

## Names

- **Calls:** date and topic, `2026-03-10-quillmere-foods-plan`.
- **Everything else:** lowercase words with hyphens, `ines-duarte`.
- **An id never changes.** If the company changes its name, the new one goes to `aliases`.

## Why Markdown and YAML

Markdown for what you read from top to bottom, such as the summary of a call. YAML for what you look up, such as a person's role. Both open in any editor and show clear differences in Git.

## Why English names

Folders, files and keys are in English, so any agent and any teammate finds them. **What people said stays in the language they said it.** There is a base in Portuguese in `examples/demo-pt`, with the same structure.
