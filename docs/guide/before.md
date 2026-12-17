---
title: Before a call
description: Walk in knowing what they said, what you owe them and what to ask.
---

# Before a call

Say to your agent:

> I talk to Ines in 20 minutes. Prepare me.

In Claude Code you can also type `/prepare-call`.

## What you should get

1. **Who will be there** and what each one decides.
2. **What is owed**, in both directions.
3. **The one fact that changes the conversation.** Something they said, a date you missed, a person you both know.
4. **What to say:** an opening line, three questions, a closing line.
5. **What not to say:** promises you cannot keep, numbers you cannot prove.

## Do it yourself

```console
$ python3 tools/calls.py --root examples/demo brief ines
...
## How to talk
- Start from the invoice close, not from the tool.
- She answers with examples. Ask for the last time it happened.

## Open questions
- What is the limit she can approve alone?
...
```

You can ask for several names at once: the person, the company and the project.

```bash
python3 tools/calls.py brief ines quillmere-foods quillmere-invoices
```

Misspelled names work too, when the misspelling is in `aliases`.

## Nobody on file yet?

The agent should say so and [research the person](/guide/research) with public, professional sources. Two minutes before a call, the company's site is enough.

## Start the week

```console
$ python3 tools/calls.py --root examples/demo open
LATE c-2026-03-10-1 [open] theo-park: Send the week-by-week plan. (due 2026-03-13) [2026-03-10-quillmere-foods-plan]
LATE c-2026-03-10-2 [open] ines-duarte: Pick the four people who join. (due 2026-03-18) [2026-03-10-quillmere-foods-plan]
c-2026-03-05-1 [open] sam-rivera: Tell her how the new opening worked. [2026-03-05-mentor-pricing]
```

`LATE` means the date has passed. Add `--owner your-id` to see only what you owe.
