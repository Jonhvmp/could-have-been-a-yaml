---
title: Privacy
description: The base holds other people's words. What to keep, what to leave out, where to store it.
---

# Privacy

Your base holds what other people told you in confidence. Treat it like that.

## Keep it private

- Your copy on GitHub must be **private**. Check it in **Settings → General**.
- Or do not use GitHub at all. The folder works on your disk.
- Think before sharing it with your team. Everyone who has the folder reads every call.

## What stays out of records

Never in `people/`, `organizations/`, `projects/` or `ledger/`:

- phone, personal e-mail, home address;
- documents and ID numbers;
- health, family, religion, politics;
- passwords and contract text.

`check` looks for common formats of e-mail, phone and ID numbers and refuses the record:

```text
people/ines-duarte.yaml: e-mail found, keep it out of records
```

::: warning What it does not see
`check` knows formats, not meaning. It will not notice "her son is sick". And it does not read transcripts or summaries.
:::

## Transcripts

They keep everything, including what people said by accident. You can:

- **Keep the summary and delete the transcript.** In `meeting.md`, write where it was or why it is gone in `original`.
- **Cut a passage.** Leave a mark, such as `[12:40] (personal, removed)`.

## Your agent

Files stay on your disk. What the agent **reads** goes to the company that runs the model, like any file you open with it. Check its terms, and your agreement with clients, before filing sensitive calls.

## Recording

Tell people you are recording. In many places you need their consent. The recorder is yours, and so is the responsibility.

## When someone asks you to forget them

1. Delete their file in `people/`.
2. Run `python3 tools/calls.py check`. It lists every place that still points to them.
3. Remove the name there, and in summaries and transcripts: `python3 tools/calls.py find "their name" --transcripts`.
4. If you use Git, the history still has the old files. Clean it too, or start a new repository.
