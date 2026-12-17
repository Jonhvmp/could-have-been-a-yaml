---
title: Get started
description: Make your private copy, set your name and ask your first question.
---

# Get started

You need two things on your computer:

- **An agent that reads files and runs commands**, such as [Claude Code](https://code.claude.com/docs) or [Codex](https://developers.openai.com/codex). [How each one works here](/agents/).
- **[Python](https://www.python.org/downloads/) 3.9 or newer.** On some computers the command is `python`, not `python3`.

## 1. Make a private copy

On [GitHub](https://github.com/Jonhvmp/could-have-been-a-yaml), click **Use this template**, then **Create a new repository**, and choose **Private**.

::: danger Choose Private
Your base will hold what other people told you. A public copy publishes it.
:::

Then download it:

```bash
git clone https://github.com/YOUR-NAME/YOUR-BASE.git
cd YOUR-BASE
pip install -r requirements.txt
```

GitHub asks you to sign in, because the copy is private. If `pip` refuses, see [something is wrong](/help/troubleshooting).

You can also skip GitHub: download the ZIP and keep the folder only on your computer.

## 2. Say who you are

```console
$ python3 tools/calls.py init "Alex Kim" --company "Kim Studio"
index.yaml written
ready, owner is alex-kim. Next: add how transcribers misspell the name to `aliases` in people/alex-kim.yaml
```

This creates your record and your company's. Your id, `alex-kim` here, is what you use to see only what you owe: `open --owner alex-kim`.

The `Next` line is optional. If your recorder writes your name wrong, put the wrong spelling in `aliases`, and the tool still finds you.

## 3. Look at a filled base

The repository comes with a small base where everything is fiction. Ask it something:

```console
$ python3 tools/calls.py --root examples/demo brief ines
# Ines Duarte (person ines-duarte, lead)
Operations director at Quillmere Foods and owner of the pain: invoices checked by hand by one person.
...
## Owed
- [open] theo-park: Send the week-by-week plan. (due 2026-03-13) [2026-03-10-quillmere-foods-plan]
- [open] ines-duarte: Pick the four people who join. (due 2026-03-18) [2026-03-10-quillmere-foods-plan]
...
```

That is the whole idea: one name in, everything that matters out.

## 4. File your first call

Open the folder with your agent and say:

> Here is the transcript of my call today. File it.

Paste the text, or point to the file. [Where the transcript comes from](/tool/transcripts). No transcript at hand? Use ours: `examples/first-call.txt`.

When the agent finishes, this must print `ok`:

```console
$ python3 tools/calls.py check
ok: 0 meetings, 1 people, 1 organizations, 0 projects, 0 decisions, 0 commitments
```

Your numbers will be higher after the first call.

## Next

- [Follow one call from text to files](/guide/first-call), step by step.
- [Use it in your day](/guide/before): before, during and after a call.
- [Keep private things private](/base/privacy).
