---
title: Your first call
description: One short call, from raw text to files. Your agent does this; here you see each step.
---

# Your first call

A one-minute call becomes a handful of files. Your agent does all of this when you say "file it". Follow it once, and you will know good work when you see it.

This page starts from a base where you ran `init "Alex Kim" --company "Kim Studio"`:

```console
$ python3 tools/calls.py init "Alex Kim" --company "Kim Studio"
...
```

## The call

It is in `examples/first-call.txt`. Noor and the bikes are fiction.

<<< ../../examples/first-call.txt{text}

Read it and underline what you would want to know in a month. Probably this: two hours every Monday, a partner who signs, a plan promised for Friday.

## 1. Open a folder for it

```console
$ python3 tools/calls.py new meeting 2026-04-07-pedalwick-intro
meetings/2026/2026-04-07-pedalwick-intro/meeting.md
$ python3 tools/calls.py pull 2026-04-07-pedalwick-intro --source file --name examples/first-call.txt
meetings/2026/2026-04-07-pedalwick-intro/transcript.md: 8 lines, until 01:04. First words: Hi Noor, thanks for calling. What made you write to us?
```

The first command creates the summary from a template. The second saves the conversation, word for word. It only joins lines in a row from the same person.

## 2. Write what changed

```md [meetings/2026/2026-04-07-pedalwick-intro/meeting.md]
---
id: 2026-04-07-pedalwick-intro
date: 2026-04-07
title: "Pedalwick: first conversation"
kind: sales
participants: [noor-haddad, alex-kim]
organizations: [pedalwick, kim-studio]
projects: [pedalwick-stock]
language: en
recorder: none
speaker_labels: reliable
summary: "Noor loses two hours every Monday joining three spreadsheets. Alex promised a one-page plan by Friday."
---

# Pedalwick: first conversation

## In short
Stock lives in three spreadsheets that never match. It costs two hours a week and wrong orders.

## Open
- How long until the shops do it without her? She asked. We did not answer.
```

The part between the `---` lines is for the tool. The `summary` says what changed because of the call, in one line.

## 3. Write who she is

```yaml [people/noor-haddad.yaml]
id: noor-haddad
name: Noor Haddad
aliases: [Noor]
relation: lead
organizations: [{org: pedalwick, role: "owner"}]
headline: "Runs Pedalwick, three bike rental shops. Joins the stock sheets by hand."
facts:
  - {type: pain, claim: "Two hours every Monday joining three spreadsheets that never match.", src: 2026-04-07-pedalwick-intro, confidence: high}
  - {type: decision_power, claim: "She decides, but her partner Elias signs anything that costs money.", src: 2026-04-07-pedalwick-intro, confidence: high}
open_questions:
  - "What did the extra helmets cost?"
research: {status: none}
updated: 2026-04-07
```

Every fact carries `src`, the call it came from. What nobody said became a question.

## 4. Write the company and the project

```yaml [organizations/pedalwick.yaml]
id: pedalwick
name: Pedalwick
relation: lead
headline: "Bike rental with three shops."
facts:
  - {type: pain, claim: "Ordered helmets it already had, because the sheets did not match.", src: 2026-04-07-pedalwick-intro}
research: {status: none}
updated: 2026-04-07
```

```yaml [projects/pedalwick-stock.yaml]
id: pedalwick-stock
name: Pedalwick, one stock list
kind: deal
status: active
stage: "plan promised"
headline: "One list the three shops keep, without Noor joining sheets."
organizations: [pedalwick]
people: [noor-haddad, alex-kim]
next_step: "Alex sends the one-page plan."
updated: 2026-04-07
```

## 5. Write who owes what

```yaml [ledger/commitments.yaml]
- {id: c-2026-04-07-1, owner: alex-kim, to: noor-haddad, what: "Send a one-page plan, with how long until the shops do it alone.", due: 2026-04-10, projects: [pedalwick-stock], src: 2026-04-07-pedalwick-intro, status: open}
```

"By Friday" became a date. Nobody has to remember which Friday.

## 6. Check

```console
$ python3 tools/calls.py index
index.yaml written
$ python3 tools/calls.py check
ok: 1 meetings, 2 people, 2 organizations, 1 projects, 0 decisions, 1 commitments
```

## Now ask

```console
$ python3 tools/calls.py brief pedalwick
# Pedalwick (organization pedalwick, lead)
Bike rental with three shops.

## Facts
- pain: Ordered helmets it already had, because the sheets did not match. [2026-04-07-pedalwick-intro]

## Projects
- pedalwick-stock (active): Alex sends the one-page plan.

## Meetings, newest first
- 2026-04-07-pedalwick-intro: Noor loses two hours every Monday joining three spreadsheets. Alex promised a one-page plan by Friday.

## Owed
- [open] alex-kim: Send a one-page plan, with how long until the shops do it alone. (due 2026-04-10) [2026-04-07-pedalwick-intro]
...
```

## How to tell good work from bad

- The summary says what **changed**, not what was talked about.
- No fact without a source, and no source that does not say it.
- Promises have an owner and, when it was said, a date.
- Doubts are written as questions.
