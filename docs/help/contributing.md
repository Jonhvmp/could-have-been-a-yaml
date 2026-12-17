---
title: Contribute
description: Fix a word, support a recorder, add a language.
---

# Contribute

The project is open: [github.com/Jonhvmp/could-have-been-a-yaml](https://github.com/Jonhvmp/could-have-been-a-yaml).

## Good first contributions

- **Another recorder.** Read its text in `fetch`, inside `tools/calls.py`, and add a test.
- **Windows.** Nobody tested it. Tell us what happens.
- **Another language** for these pages.
- **A confusing sentence.** If you had to read it twice, it is a bug.

## Never send real calls

Use fiction in examples, tests and issues. Invent the company too: search the name first, so it is not a real one.

## Run it

```bash
git clone https://github.com/Jonhvmp/could-have-been-a-yaml.git
cd could-have-been-a-yaml
pip install -r requirements.txt
python3 -m unittest discover -s tests
```

For this site you also need Node.js 20 or newer:

```bash
cd docs
npm install
npm run dev
```

## How these pages are checked

The tests run the examples on these pages and compare the output. If you change the tool and a page now shows something else, the test fails and says where.

- Blocks marked `console` run. A line with `...` accepts anything.
- Blocks marked `bash` do not run. Use them for things that depend on the reader's computer.
- English and Portuguese must have the same pages and the same sections.

## What we try to keep

- One file for the tool, with PyYAML as the only dependency.
- Plain words.
- Nothing that sends data anywhere.
