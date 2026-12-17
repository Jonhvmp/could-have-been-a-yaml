---
title: What check says
description: Every message of the validator, what it means and how to fix it.
---

# What `check` says

`check` prints one line per problem, with the file in front. Most fixes take a minute, and your agent can do them: "run check and fix it".

## Files and fields

| Message | Fix |
|---|---|
| `template not filled, {placeholders} left` | fill or delete what is still between braces |
| `missing headline` | the field is required. See the [field reference](/tool/schema) |
| `unknown field phone` | the field does not exist. Remove it, or add it to the schema |
| `relation=friend not allowed, use one of …` | choose one of the values listed |
| `id differs from the path` | the `id` inside must be the name of the file |
| `id is not kebab-case` | lowercase letters, numbers and hyphens |
| `date differs from the path` | the date inside must be the one in the folder name |

## Links between records

| Message | Fix |
|---|---|
| `unknown person noor-hadad` | the id has a typo, or the person has no file yet |
| `unknown src 2026-04-07-intro` | no call has this id. Copy it from the folder name |
| `broken link proposal.md` | the summary points to a file that is not there |
| `owner alex has no record in people/` | fix `owner` in `config.yaml` |

## Transcript

| Message | Fix |
|---|---|
| ``transcript.md missing and no `original` saying where it is`` | add the transcript, write in `original` where it is, or set `recorder: none` |

## Ledger

| Message | Fix |
|---|---|
| `duplicate id` | two lines have the same id |
| `replaces unknown d-2026-03-03-9` | the older decision does not exist |
| `done without evidence` | write in `evidence` how you know, or use `unverified` |

## Privacy

| Message | Fix |
|---|---|
| `e-mail found, keep it out of records` | delete it. The same for phone and national id |

A number that only looks like a phone? Write it another way, such as with words.

## The map

| Message | Fix |
|---|---|
| ``index.yaml: stale, run `calls.py index` `` | run it. It appears after any change |

## Errors that stop everything

`invalid YAML near line 12` means the file cannot be read. The usual cause is a `:` or a quote inside text without quotes. Put the text between double quotes:

```yaml
claim: "She said: not now."
```
