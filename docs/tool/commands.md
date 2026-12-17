---
title: Commands
description: Everything calls.py does, with real output.
---

# Commands

One file, `tools/calls.py`. It needs Python 3.9 or newer and PyYAML.

```bash
python3 tools/calls.py <command>
```

After the first day you will rarely type these. Your agent does. The examples below run on the fictional base, with `--root examples/demo`.

| To | Use |
|---|---|
| set up a new base | [`init`](#init) |
| know about someone | [`brief`](#brief) |
| search | [`find`](#find) |
| see what is owed | [`open`](#open) |
| see what is missing | [`gaps`](#gaps) |
| start a file | [`new`](#new) |
| follow a call | [`live`](#live) |
| save a transcript | [`pull`](#pull) |
| rebuild the map | [`index`](#index) |
| validate | [`check`](#check) |

## brief

Everything that matters about a person, a company or a project. Accepts ids, names, parts of names and aliases.

```console
$ python3 tools/calls.py --root examples/demo brief quillmere-invoices
# Quillmere Foods, invoice checking (project quillmere-invoices, engagement, active)
Six weeks for four people to check supplier invoices without depending on one.
stage: approved on the call of 2026-03-10; starts on 2026-03-23
next_step: Theo sends the week-by-week plan; Ines picks the four people.
org: quillmere-foods. Food distributor with 80 people. First client of the invoice project.

## Terms
- number: 6,000 in total, fixed price, six weeks, four people. [2026-03-10-quillmere-foods-plan]
...
```

| Option | Does |
|---|---|
| `--limit 8` | how many calls and decisions to show |

If the name matches more than one record, it lists the ids, and you run it again with one of them. If it matches none, it says so. Both end with an error.

## open

Promises not kept yet, with the late ones marked.

```bash
python3 tools/calls.py open
```

| Option | Does |
|---|---|
| `--owner theo-park` | only what this person owes |
| `--all` | also the old ones nobody checked |

## find

Looks for lines that contain **all** the words. Ignores accents and capitals.

```console
$ python3 tools/calls.py --root examples/demo find hours price
meetings/2026/2026-03-10-quillmere-foods-plan/meeting.md:16: summary: "Ines confirms the problem and the hours, hears the price after that, and approves six weeks."
...
```

| Option | Does |
|---|---|
| `--transcripts` | also look inside transcripts |
| `--limit 30` | stop after this many lines |

## gaps

Who still needs research, and the open questions. People in live projects come first. See [research people](/guide/research).

```bash
python3 tools/calls.py gaps
```

## init

Run once, on a new base.

```bash
python3 tools/calls.py init "Your Name" --company "Your Company"
```

Creates your record and your company's, and writes `owner` in `config.yaml`. `--company` is optional.

## new

Creates a file from the template.

```bash
python3 tools/calls.py new meeting 2026-04-07-pedalwick-intro
python3 tools/calls.py new person noor-haddad
python3 tools/calls.py new organization pedalwick
python3 tools/calls.py new project pedalwick-stock
```

It never overwrites. The file comes with `{blanks}` to fill, and `check` complains until they are gone.

## live

Prints the transcript of the call that is happening, line by line, until it ends.

```bash
python3 tools/calls.py live
```

| Option | Does |
|---|---|
| `--source wispr` | where to read: `wispr`, `slaiky` or `file` |
| `--name` | the recording, or the path when the source is `file`. Default: the newest |
| `--host` | `local`, or an SSH alias of the computer that records |
| `--since 12:30` | skip what came before |
| `--every 20` | seconds between readings |
| `--once` | read once and stop |

It prints `END_OF_CALL` when the recorder finishes, and a `WARNING` after three minutes without new lines. With `--source file` it cannot know the call ended: stop it yourself.

More in [transcripts](/tool/transcripts).

## pull

Saves a finished transcript into the folder of a call. Create the call first, with `new meeting`.

```bash
python3 tools/calls.py pull 2026-04-07-pedalwick-intro
```

Takes `--source`, `--name` and `--host`, like `live`. It does not replace a transcript that exists, unless you add `--force`.

## index

Rebuilds `index.yaml`, the map the agent reads to find things. Run it after any change.

```bash
python3 tools/calls.py index
```

## check

Validates everything and lists what is wrong.

```console
$ python3 tools/calls.py --root examples/demo check
ok: 3 meetings, 4 people, 2 organizations, 1 projects, 3 decisions, 4 commitments
```

It ends with an error when something is wrong, so you can use it in an automation. Each message is explained in [what check says](/tool/check).

## --root

Works on another base. It comes **before** the command:

```bash
python3 tools/calls.py --root ~/another-base open
```
