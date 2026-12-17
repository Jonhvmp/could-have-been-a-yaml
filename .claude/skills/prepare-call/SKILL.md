---
name: prepare-call
description: Prepare the owner for an upcoming call using this calls base. Use when the owner names a person or company they are about to meet, or asks what to say, what is pending or who someone is.
---

1. Run `python3 tools/calls.py brief <each person and company>`.
2. Someone has no record, or `research` is not `done`: follow `PROTOCOL.md` §4. Search name + company only.
3. Read `playbooks/live-call-copilot.md` §1, and `playbooks/pain-first-call.md` when someone may buy.
4. Answer with, in this order and in the owner's language:
   - who will be there and what each one decides;
   - what we owe them and what they owe us;
   - the one fact that changes the conversation;
   - the opening line, three questions and the closing line, ready to say;
   - what must not be said.
5. Save new facts with their source, then run `python3 tools/calls.py index` and `check`.
