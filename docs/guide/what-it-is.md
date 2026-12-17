---
title: What it is
description: A folder that remembers your calls, so your AI agent can answer from them.
---

# What it is

A folder that remembers your calls. Your AI agent writes in it after each call and reads from it before the next one.

You finish a call. The agent turns the transcript into a few small files: who was there, what hurts, what was decided, who owes what. A week later you ask "what do we owe Ines?" and get an answer with the source of every line.

## The problem it solves

A transcript is a record of words. You need a record of facts.

- **It is too long.** An hour of talk is thousands of words. An agent that rereads ten calls wastes time on "can you hear me?".
- **It mixes people up.** Automatic transcripts swap who said what and misspell names.
- **It does not connect.** The promise is in Tuesday's file, the price in last month's, the person's role in neither.
- **It goes stale.** A price changes in the third call, and the first one still says the old price.

## What changes

| Without it | With it |
|---|---|
| search ten transcripts | `brief ines` |
| "I think we promised a plan" | who, what, until when, said in which call |
| an old price comes back | the old decision points to the one that replaced it |
| the agent guesses | every fact has a source, or becomes a question |

## What it is made of

- **Plain files.** Markdown for what you read, YAML for what you look up.
- **One small tool.** [`calls.py`](/tool/commands) collects, searches and checks.
- **Rules for the agent.** `AGENTS.md` and `PROTOCOL.md` say how to file, research and follow a call.

No server, no account, no database. Delete the tool and your files still make sense.

## What it is not

- **Not a recorder.** You need something that gives you text, such as Wispr Flow, Slaiky or the transcript of your video app. See [transcripts](/tool/transcripts).
- **Not a CRM.** There are no pipelines or reports. If you have a CRM, keep it.
- **Not automatic.** An agent does the work when you ask. The result depends on the agent, and you should read it.

## Who it is for

People who have many calls and already work with an agent that reads files, such as Claude Code or Codex: founders, consultants, freelancers, small sales teams, researchers.

Next: [get started](/guide/get-started).
