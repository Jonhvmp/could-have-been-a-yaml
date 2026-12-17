---
title: Make it yours
description: Change fields, rules, templates and language without breaking anything.
---

# Make it yours

It is a folder of text. Change what you need.

## What you can change

| To change | Edit |
|---|---|
| accepted fields and values | `schema/records.yaml` |
| what a new file looks like | `templates/` |
| how the agent files and researches | `PROTOCOL.md` |
| where the agent starts | `AGENTS.md` |
| how it helps in calls | `playbooks/` |
| the Claude Code shortcuts | `.claude/skills/` |

Change the schema **and** the template together. A field in the template that the schema does not know makes `check` complain.

## Another language

Write in your language from the first call. Only folder names, file names and keys are in English. The headings of a summary can be in your language too.

There is a filled base in Portuguese:

```console
$ python3 tools/calls.py --root examples/demo-pt open --owner theo-park
LATE c-2026-03-10-1 [open] theo-park: Mandar o plano semana a semana. (due 2026-03-13) [2026-03-10-quillmere-foods-plan]
```

## What you can delete

In your copy, these are only for learning and for this site:

- `docs/`, the site you are reading;
- `examples/`, the fictional bases;
- `tests/` and `.github/`, if you will not change the tool.

## With a team

Put the folder in a private repository that everyone can open.

- Everyone reads everything. If that is a problem, make separate bases.
- File one call per change. It is easier to review.
- Run `check` before merging. The workflow in `.github/` already does it.
- Two people filed at the same time? `index.yaml` will conflict. Keep either side and run `index` again.

## Get updates

A copy made with **Use this template** does not follow this repository. When something new interests you, copy the file: most changes are in `tools/calls.py`, which is one file. Run `check` afterwards.

## More than one base

Work and volunteering do not need to live together. Make two folders and choose with `--root`.
