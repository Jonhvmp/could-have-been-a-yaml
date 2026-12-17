---
title: Explain it to someone
description: One sentence, one minute, five minutes. Ready to say.
---

# Explain it to someone

Words you can use as they are.

## In one sentence

> It is a folder where my AI agent writes down every call, so it knows who each person is, what we decided and who owes what.

## In one minute

> You know the joke about the meeting that could have been an email? Here every call becomes a few small text files.
>
> When a call ends, my agent reads the transcript and writes who was there, what hurts, what we decided and what we promised. Each line says which call it came from.
>
> Before the next call I type a name and get everything on one page. And during the call it can read along and suggest what to say.
>
> It is only text in a folder. No server and no subscription.

## In five minutes, on screen

Share your terminal and use the fictional base. Nothing private appears.

1. **Show the mess.** Open `examples/demo/meetings/2026/2026-03-03-quillmere-foods-discovery/transcript.md`. "This is what a call leaves behind."
2. **Ask for a person.**
   ```bash
   python3 tools/calls.py --root examples/demo brief ines
   ```
   "I typed four letters. Look at the end of each line: that is the call it came from."
3. **Ask what is late.**
   ```bash
   python3 tools/calls.py --root examples/demo open
   ```
   "Nobody had to remember this."
4. **Show a file.** Open `examples/demo/people/ines-duarte.yaml`. "It is text. I can read it without any app."
5. **File a call live.** Give your agent `examples/first-call.txt` and say "file it".

## Questions people ask

**"Does it record my calls?"** No. It uses the text your recorder already makes.

**"Where does my data go?"** The files stay where you put them. What your agent reads goes to the company behind that agent, as with any file you open with it.

**"Isn't that a CRM?"** A CRM tracks deals. This remembers people and promises, and an agent can read all of it.

**"What if the agent gets it wrong?"** It happens. That is why each fact has a source, and the tool refuses facts without one. You read and correct.

**"Do I need to code?"** No, but you need an agent like Claude Code or Codex and Python on your computer.
