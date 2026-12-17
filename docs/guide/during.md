---
title: During a call
description: Your agent reads the live transcript and sends you the next line to say.
---

# During a call

Your agent reads the transcript while you talk and sends you short points: what they just said, what it means, the line to say next.

> I am on a call with Ines now. Follow it.

In Claude Code: `/follow-call`.

## What a good point looks like

> **She said:** "We never measured it."
>
> **Say:** "Shall we estimate it together now? How many hours last month?"

You read it in three seconds. One point at a time, and silence when there is nothing to add.

## What it watches for

| Signal | What you get |
|---|---|
| you explain the product before any pain | a question to bring it back to them |
| a pain without a number | one question: hours, people or rework |
| the price comes up before they agree on the problem | a short recap and "is this what you need?" |
| someone promises what does not exist | a warning and the honest version |
| "I need to talk to my partner" | an offer to prepare the page they will show |

The full list is in `playbooks/live-call-copilot.md`. See [playbooks](/agents/playbooks).

## What you need

1. A recorder that writes text **while** the call happens. See [transcripts](/tool/transcripts).
2. An agent that can run a command in the background and react to new lines. Claude Code does. With others, ask again whenever you want an update.

Try it with a file, without any call:

```console
$ python3 tools/calls.py --root examples/demo live --source file --name examples/demo/meetings/2026/2026-03-10-quillmere-foods-plan/transcript.md --once --since 0:22
reading file: examples/demo/meetings/2026/2026-03-10-quillmere-foods-plan/transcript.md
[00:22] Ines Duarte: Yes, that is it.
[00:25] Sam Rivera: How many hours a month go into it today?
[00:30] Ines Duarte: We never measured. Maybe sixty.
[00:41] Sam Rivera: Then we measure in week one and again in week six. It is six weeks, four people, six thousand in total.
[01:02] Ines Duarte: Fine. Send me the weeks and I will pick the people.
```

Without `--once` it keeps reading. With Wispr Flow and Slaiky the command ends by itself, soon after the call. With a file, you stop it.

## Good to know

- The text arrives late, from a few seconds to a minute. Some points will miss the moment.
- Names in live transcripts are often wrong. The agent reads by content and can still get it wrong.
- **Tell people you are recording.** In many places the law requires it, and it is fair anyway.
