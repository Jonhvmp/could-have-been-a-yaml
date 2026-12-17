---
title: Calls
description: One folder per call. The summary says what changed, the transcript keeps the words.
---

# Calls

```
meetings/2026/2026-03-10-quillmere-foods-plan/
├── meeting.md       what changed
└── transcript.md    the words
```

You can add other files to the folder, such as a proposal or notes.

## The summary

<<< ../../examples/demo/meetings/2026/2026-03-10-quillmere-foods-plan/meeting.md

### The top part

| Field | What to write |
|---|---|
| `kind` | `sales`, `client`, `partner`, `mentor`, `internal`, `community` or `vendor` |
| `participants` | who was there |
| `mentioned` | who was only talked about, if they have a record |
| `follows` | the earlier call this one continues |
| `recorder` | where the text came from, or `none` |
| `speaker_labels` | `reliable`, `unreliable` or `none` |
| `original` | where the transcript is, when it is not in the folder |
| `summary` | one line: what changed because of this call |

All fields are in the [field reference](/tool/schema).

### The body

Headings can be in your language. Keep the order:

1. In short
2. What each person said
3. Decisions
4. What our side said: price, promise, deadline
5. Corrections
6. Open

**Corrections** is the part people skip and later need. It is where you write "we said next week, and it was not possible".

## The transcript

It stays as it came. One line per turn:

```text
[00:22] Ines Duarte: Yes, that is it.
[00:25] Sam Rivera: How many hours a month go into it today?
```

The agent never reads it whole. It searches for a line when it needs the exact words:

```console
$ python3 tools/calls.py --root examples/demo find sixty --transcripts
meetings/2026/2026-03-10-quillmere-foods-plan/transcript.md:8: [00:30] Ines Duarte: We never measured. Maybe sixty.
...
```

## The summary is history

Fix mistakes in it, but do not update it with later news. What is true **today** lives in people, projects and the ledger.
