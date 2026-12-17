---
title: People and companies
description: One file each. Short facts, each with its source, and the questions still open.
---

# People and companies

## People

<<< ../../examples/demo/people/ines-duarte.yaml

| Field | What to write |
|---|---|
| `aliases` | nicknames, and how transcribers misspell the name |
| `relation` | what they are to you: `lead`, `client`, `mentor`, `partner` and others |
| `organizations` | where they work and their role |
| `headline` | one line: who they are to you |
| `facts` | what you know, each with [its source](/base/facts) |
| `how_to_talk` | what works with this person, from experience |
| `open_questions` | what you still want to know |
| `research` | what was [looked up](/guide/research), and what was not found |

### Aliases do a lot of work

Transcribers write names by ear. Ines becomes Agnes. Put the wrong spelling in `aliases` and the tool finds her anyway:

```console
$ python3 tools/calls.py --root examples/demo brief Agnes
# Ines Duarte (person ines-duarte, lead)
...
```

Before creating someone, the agent must search. The same person in two files is the most common mess.

### Types of fact

`role`, `background`, `goal`, `pain`, `need`, `preference`, `objection`, `decision_power`, `way_of_working`, `ai_use`, `relationship`, `company`, `number`, `event`, `quote`.

`decision_power` and `objection` are the two worth filling first.

## Organizations

The same idea, for a company or a community.

<<< ../../examples/demo/organizations/quillmere-foods.yaml

What belongs to the company goes here and not in each person. If three people work there, the number of employees is written once.

## Keep them short

A record is a page you read before a call. When it passes 120 lines, the detail goes back to the call and only the fact stays.
