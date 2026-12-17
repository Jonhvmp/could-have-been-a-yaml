---
layout: page
sidebar: false
home: true
title: This call could have been a YAML
titleTemplate: could-have-been-a-yaml
description: A folder that remembers your calls, so your AI agent can tell you who said what, what was decided and who owes what.

call:
  title: ["This call could have been a", "YAML."]
  lead: "Your AI agent writes down every call in small text files. Next time, it already knows the person."
  start: { text: Get started, link: /guide/get-started }
  template: { text: Use the template on GitHub, link: "https://github.com/Jonhvmp/could-have-been-a-yaml" }
  said: What people said
  written: What stays
  note: "A real example from the repository. The people are fiction."
  again: Play again
  pairs:
    - { at: "00:31", say: "Paulo matches every supplier invoice. When he is out, we just wait.", file: people/ines-duarte.yaml, key: pain, claim: "Only Paulo knows how to match supplier invoices." }
    - { at: "00:52", say: "The close slipped four days.", file: organizations/quillmere-foods.yaml, key: pain, claim: "The monthly close slips whenever the invoice specialist is away." }
    - { at: "01:27", say: "We bought a tool last year and the team dropped it in three weeks.", file: people/ines-duarte.yaml, key: objection, claim: "Was burned by a tool the team dropped in three weeks." }
    - { at: "01:27", say: "come back with a plan, not a price list.", file: ledger/commitments.yaml, key: what, claim: "Come back with a plan, not a price list." }

ask:
  title: Ask by name
  lead: "Each answer shows which call it came from."
  questions: ["Who is Ines?", "What is late?", "What don't we know?"]

when:
  title: Before, during and after
  steps:
    - { key: before, link: /guide/before, say: "I talk to Ines in 20 minutes.", text: "You get what she said, what you owe her and what to ask." }
    - { key: during, link: /guide/during, say: "I am on a call. Follow it.", text: "Your agent reads along and sends you the next line to say." }
    - { key: after, link: /guide/after, say: "The call ended. File it.", text: "The transcript becomes people, decisions and promises." }

files:
  title: It is only a folder
  lead: "Open any file. This is all there is."

not:
  title: What it does not do
  lines:
    - "It does not record. You need a transcript from your recorder."
    - "It does not work alone. An agent does it when you ask, and it can be wrong."
    - "It is not public. Your copy holds other people's words, so keep it private."

start:
  title: Three steps to the first call
  steps: ["Make a private copy of the template.", "Tell it your name.", "Give your agent a transcript and say “file it”."]
  text: Get started
  link: /guide/get-started
  explain: { text: Explain it to someone, link: /guide/explain }

end: "end of file"
---

<Home />
