---
name: follow-call
description: Follow a call in progress and send the owner short points with the exact line to say. Use when the owner says a call is happening now, gives a live transcript, or asks to be accompanied.
---

1. Load `playbooks/live-call-copilot.md`. Someone may buy: load `playbooks/pain-first-call.md` too.
2. Run `python3 tools/calls.py live --once` to read what was already said, and `brief` the people you recognize.
3. Start `python3 tools/calls.py live --since <last mm:ss read>` in a background monitor. Transcript in another place: `--source file --name <path>`.
4. Send the first useful point now. Then one point per event, only when it helps.
5. At `END_OF_CALL`, use the `file-call` skill.
