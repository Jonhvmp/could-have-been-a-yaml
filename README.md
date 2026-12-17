# could-have-been-a-yaml

**This call could have been a YAML. Now it is.**

A folder structure that lets your AI agent remember every call you have: who the people are, what they told you, what was decided and who owes what. Plain Markdown and YAML, one small Python tool, no server.

**[Read the docs](https://jonhvmp.github.io/could-have-been-a-yaml/)** · [Em português](README.pt-BR.md)

> **Keep your copy private.** A filled base holds other people's words. Click **Use this template → Create a new repository → Private**, or just keep it on your disk.

## What you get

Ask your agent "who is Ines and what do we owe her?" and it runs one command instead of rereading transcripts:

```
$ python3 tools/calls.py --root examples/demo brief ines

# Ines Duarte (person ines-duarte, lead)
Operations director at Quillmere Foods and owner of the pain: invoices checked by hand by one person.

## Facts
- pain: Only Paulo knows how to match supplier invoices. 'When he is out, we just wait.' [2026-03-03-quillmere-foods-discovery]
- number: About 60 hours a month on invoice checking, her own estimate. [2026-03-10-quillmere-foods-plan]
...
## Owed
- [open] theo-park: Send the week-by-week plan. (due 2026-03-13) [2026-03-10-quillmere-foods-plan]
```

(Shortened. The people and companies in `examples/demo` are fiction.)

- **Before a call:** a short pack on each person and company, with open promises and what to ask.
- **During:** the agent follows the live transcript and sends you the next line to say.
- **After:** the call becomes a summary, updated people, decisions and commitments.

## Start

You need Python 3.9+ and an agent that reads files and runs commands, such as Claude Code or Codex.

```bash
pip install -r requirements.txt
python3 tools/calls.py init "Your Name" --company "Your Company"
```

Open the folder with your agent and say:

> Here is the transcript of my call today. File it.

`AGENTS.md` tells the agent the rest. Claude Code also gets three skills: `/prepare-call`, `/follow-call` and `/file-call`.

## Structure

| Path | Holds |
|---|---|
| `AGENTS.md` | where every agent starts |
| `PROTOCOL.md` | how to file a call, follow one live, research people, and what counts as true |
| `meetings/` | one folder per call: summary and transcript |
| `people/`, `organizations/`, `projects/` | one YAML file each, every fact with its source |
| `ledger/` | decisions and commitments across all calls |
| `playbooks/` | how to help in a live call, and how to open a sales call on the client's pain |
| `schema/records.yaml` | allowed fields and values |
| `index.yaml` | generated map of everything |
| `examples/demo/` | a filled base, all fiction |

File names and keys are in English. What people said stays in their language.

## Commands

| `python3 tools/calls.py …` | Does |
|---|---|
| `brief <name>` | everything that matters about a person, company or project |
| `open [--owner id]` | open commitments |
| `find <words> [--transcripts]` | search |
| `gaps` | who still needs research, and what to ask them |
| `new meeting\|person\|organization\|project <id>` | start a record |
| `live` | stream the transcript of the call happening now |
| `pull <meeting id>` | save a finished transcript |
| `index`, `check` | rebuild the map, validate everything |

## Transcripts

| `--source` | Reads | Tested |
|---|---|---|
| `wispr` | Wispr Flow meeting files on a Mac | yes; it is an internal format that may change |
| `slaiky` | Slaiky transcripts on a Mac | yes |
| `file` | any growing text file with lines like `[01:02] Ana: hello` | yes |

Agent on another machine? Set `host` in `config.yaml` to an SSH alias of the computer that records. Other recorder? Export the text and use `file`, or paste it to your agent.

## Why it works this way

- **Markdown to read, YAML to query.** The agent loads a short pack, not a 20,000-token transcript.
- **Every fact has a source.** What nobody knows becomes a question for the next call.
- **Numbers used as examples are marked.** A price said in a brainstorm never becomes an offer.
- **Decisions keep their history.** Each one points to the decision it replaced.
- **`check` refuses guesses.** Unknown sources, broken links, "done" without evidence, and common e-mail, phone and ID formats inside records all fail.

## Limits

- `check` catches common patterns of private data in records. It does not read transcripts or replace your judgment.
- Automatic transcripts swap speakers. The protocol makes agents read by content, and they can still get it wrong.
- The playbooks come from public sources and a few real calls. Nobody measured them in a controlled test.
- Tell people when you record, and follow the consent law where you and they are.

## License

[MIT](LICENSE)
