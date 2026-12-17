---
title: Questions
description: Short answers to what people ask first.
---

# Questions

## Does it cost anything?

The repository is free, with the MIT license. You pay for your agent and your recorder, if they are paid.

## Does it record my calls?

No. It uses the text your recorder makes.

## Where is my data?

In the folder, wherever you put it. What your agent reads goes to the company behind the model. See [privacy](/base/privacy).

## Do I need Claude Code?

No. Any agent that reads files and runs commands works. Claude Code also has three shortcuts.

## Can I use it without an agent?

Yes. Write the files by hand and use the commands. It is more work, and it works.

## Does it work on Windows?

The tool is Python and should run there, but nobody tested it on Windows. `live` and `pull` look for Wispr Flow and Slaiky in Mac folders and use `bash`. On Windows, paste the transcript to your agent.

## How many calls can it hold?

Nobody has tested the limit. The author uses it with a little over twenty. The transcripts are only read when someone searches them.

## Why not a database?

Because agents read files well, you can open them without any app, and Git shows what changed. If you need reports or many people writing at once, a database is better.

## Why is the index generated?

So it never lies. A list kept by hand goes stale the first time someone forgets it.

## Can it send messages to people?

No. The rules forbid the agent to send anything from the base. Drafts are fine, and sending is yours.

## Why that name?

"This meeting could have been an email." Here, the call becomes a YAML.
