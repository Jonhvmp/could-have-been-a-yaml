---
title: Something is wrong
description: What to do when the tool or the agent does not behave.
---

# Something is wrong

## The tool

**`PyYAML is missing`**

```bash
pip install -r requirements.txt
```

If your system refuses, use a separate environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

**`already set up for …`**

`init` runs once. To change the owner, edit `config.yaml`.

**`brief` says "which one?"**

The name matches more than one record. Use one of the ids it lists.

**`brief` says "not found"**

Search with `find`. The name may be misspelled in the transcript. If the person exists, add the spelling to `aliases`.

**`check` prints a long list**

Start with the first line. One broken file can cause many messages. Each one is explained in [what check says](/tool/check).

## The live transcript

**`FAILED to read the transcript`**

- Is the recorder running, and is there a call?
- With `host`, does `ssh your-alias echo ok` answer without a password?
- With a file, is the path right?

**`WARNING: 3 minutes without new lines`**

Nobody is talking, or the recorder stopped. Look at it: some stop when you change the microphone or the window.

**The text stops in the middle of the call**

The recorder closed the file. Start it again, or paste the rest to your agent later.

## The agent

**It does not follow the rules**

Say "read AGENTS.md and PROTOCOL.md, then do it again". In a long conversation, start a new one.

**It created the same person twice**

Say "Ines and Agnes are the same person. Join them." Then check `aliases`.

**It wrote something nobody said**

Ask "which line of the transcript says this?". If there is none, tell it to remove the fact and write a question.

**It says it is done, but `check` complains**

It is not done. Say "run check until it prints ok".

## Still stuck?

[Open an issue](https://github.com/Jonhvmp/could-have-been-a-yaml/issues). Write the command, what it printed and your system. **Never paste your calls**: reproduce it with `--root examples/demo`.
