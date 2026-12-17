---
title: Facts and sources
description: The rule that keeps the base honest. No source, no fact.
---

# Facts and sources

**No source, no fact.** It is the rule that makes the rest work.

```yaml
- {type: pain, claim: "Only Paulo knows how to match supplier invoices.", src: 2026-03-03-quillmere-foods-discovery, confidence: high}
```

## What can be a source

| `src` | When |
|---|---|
| the id of a call | it was said there |
| the name of a file in `notes/` | a text that joins several calls |
| a link with `https://` | public research |
| `owner` | you told the agent directly |

More than one source? Use a list: `src: [2026-03-03-…, 2026-03-10-…]`.

## How sure are we

| `confidence` | Means |
|---|---|
| `high` | the person said it, or it was read at the source |
| `medium` | someone else said it, or the transcript may have mixed up who spoke |
| `low` | a guess, and the claim must say so |

`brief` shows the ones that are not `high`.

## Numbers

Write who said it. "About 60 hours a month, **her own estimate**" is different from 60 hours measured.

A number used to explain an idea is an example. In the fictional base, Mara says 10,000 "as an example of a price". It stays in the summary of that call, marked, and never becomes a term.

## Quotes

Keep the words and the language. If the transcriber got a word wrong, the fix goes in brackets: `"we use [Claude] every day"`.

## When you do not know

Write the question.

```yaml
open_questions:
  - "What is the limit she can approve alone?"
```

A good question is worth more than a wrong fact, and it already tells you what to say in the next call.
