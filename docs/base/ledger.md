---
title: Decisions and commitments
description: Two lists for all calls. What holds today, and who owes what.
---

# Decisions and commitments

Two files join what was spread over many calls. They live in `ledger/`, an old word for an account book.

## Decisions

<<< ../../examples/demo/ledger/decisions.yaml

| `status` | Means |
|---|---|
| `holds` | true today |
| `replaced` | a later decision ended it |
| `proposed` | someone suggested it, and it is not settled |

`replaces` points to the decision that ended. In the example, the monthly price lived for two days. `brief` shows only the ones that hold, so the old price does not come back by accident.

**An idea is not a decision.** If nobody said "let's do it", it is `proposed` or it stays in the summary.

## Commitments

<<< ../../examples/demo/ledger/commitments.yaml

| `status` | Means |
|---|---|
| `open` | still owed |
| `done` | delivered, with `evidence` |
| `dropped` | nobody wants it anymore |
| `unverified` | old, and nobody checked what happened |

- `owner` is who owes. It can be more than one person: `[sam-rivera, theo-park]`.
- `to` is who is waiting.
- `due` only when a date was said.

**`done` needs `evidence`.** The tool refuses it otherwise. "I think we sent it" is `unverified`.

## See what is open

```console
$ python3 tools/calls.py --root examples/demo open --owner theo-park
LATE c-2026-03-10-1 [open] theo-park: Send the week-by-week plan. (due 2026-03-13) [2026-03-10-quillmere-foods-plan]
```

Add `--all` to include the `unverified` ones.
