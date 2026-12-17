---
title: Transcripts
description: Where the text comes from, and how to connect your recorder.
---

# Transcripts

The base needs text. It does not record.

| Your case | Do this |
|---|---|
| Wispr Flow on a Mac | nothing, it is the default |
| Slaiky on a Mac | `source: slaiky` under `live`, in `config.yaml` |
| an app that writes a text file | `--source file --name path` |
| Google Meet, Zoom, Teams | export or copy the transcript, then use a file or paste it to your agent |
| nothing | tell the agent what happened, and use `recorder: none` |

## Settings

```yaml [config.yaml]
owner: alex-kim

live:
  source: wispr        # wispr | slaiky | file
  host: local          # or an SSH alias
  every_seconds: 20
```

Options in the command win over this file.

## Wispr Flow

Reads the meeting files in `~/Library/Application Support/Wispr Flow/meetings`. `live` follows the text as it arrives. `pull` uses the improved version when Wispr has finished it, usually some time after the call.

::: warning
This is an internal format of the app, not a public one. An update can change it. If it breaks, copy the text from the app and use a file.
:::

## Slaiky

Reads the transcripts in `~/Documents/Slaiky/Transcripts`.

## Any text file

One line per turn. These all work:

```text
[01:02] Ana: hello
[00:01:02] Ana: hello
**[01:02] Ana:** hello
01:02 hello
```

A line without a time joins the one above. Lines before the first time are ignored.

```bash
python3 tools/calls.py live --source file --name ~/Desktop/call.txt
python3 tools/calls.py pull 2026-04-07-pedalwick-intro --source file --name ~/Desktop/call.txt
```

## Agent on another computer

Your agent runs on a server, and the recorder on your laptop? Set `host` to an SSH alias of the laptop:

```text [~/.ssh/config]
Host laptop
  HostName 192.168.0.20
  User alex
```

```yaml [config.yaml]
owner: alex-kim

live:
  source: wispr
  host: laptop
```

Test it: `ssh laptop echo ok` must answer without asking for a password.

## Wrong names

Automatic transcripts swap speakers and write names by ear. So:

- set `speaker_labels: unreliable` in the call;
- add the wrong spellings to `aliases`;
- when it matters who said it, check the audio or ask.
