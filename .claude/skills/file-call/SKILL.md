---
name: file-call
description: File a finished call into this base, with people, companies, projects, decisions and commitments. Use when a call ended, or the owner pastes or points to a transcript or meeting notes.
---

Follow `PROTOCOL.md` §2, all nine steps. Do not stop at the summary: the records and the ledger are what the next call uses.

- `python3 tools/calls.py new meeting <yyyy-mm-dd-slug>` then `python3 tools/calls.py pull <same id>`.
- Before creating a person, run `python3 tools/calls.py find <name>`: transcribers misspell names.
- A number used as an example is not a price. An idea is not a decision.
- Finish only when `python3 tools/calls.py check` prints `ok`.
