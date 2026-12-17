---
title: After a call
description: File it the same day. Nine steps for the agent, one minute of reading for you.
---

# After a call

> The call ended. File it.

In Claude Code: `/file-call`.

## What the agent does

1. Creates the folder of the call.
2. Saves the transcript, word for word.
3. Writes the summary: what was said, decided, promised, and what your side got wrong.
4. Updates each person, only with new facts.
5. Updates the company and the project.
6. Writes decisions and commitments.
7. Notes who needs research.
8. Runs `index` and `check` until it prints `ok`.
9. Tells you in five lines what was decided, what you owe and what stayed open.

The rules are in `PROTOCOL.md`, section 2. [Your first call](/guide/first-call) shows the files.

## What you do

Read the five lines and ask yourself:

- **Is a decision missing?** Or is an idea written as if it were decided?
- **Is every price real?** People invent numbers to explain something. Those must be marked as examples.
- **Is there anything that should not be there?** See [privacy](/base/privacy).

Correct it by talking: "the price was an example, not an offer". The agent fixes the record.

## When something changes

A new fact that contradicts an old one does not erase it. The old one gets an end date:

```yaml
facts:
  - {type: role, claim: "Head of sales.", src: 2026-02-10-intro, until: 2026-06-01}
  - {type: role, claim: "Runs operations.", src: 2026-06-01-catch-up}
```

A new decision points to the one it ended, so the old price never comes back:

```yaml
- {id: d-2026-03-05-1, date: 2026-03-05, what: "Fixed price.", replaces: [d-2026-03-03-1], src: 2026-03-05-mentor-pricing, status: holds}
```

## No transcript?

File it from memory. Set `recorder: none` and tell the agent what happened. It is worth more than nothing, and the record says where it came from.

## A pile of old calls

Put the files in `inbox/` and say:

> File everything in the inbox, oldest first.

Oldest first matters: later calls correct earlier ones. Old promises that nobody checked get the status `unverified`, not `open`.
